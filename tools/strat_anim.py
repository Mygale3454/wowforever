"""Schémas de placement animés des pages de boss (raid-*.html).
Le schéma fixe d'origine est gardé dans tools/strat_maps/<page>.svg ; chaque boss a sa petite
scène dans tools/strat_scenes.py. Lancer :  python3 tools/strat_anim.py  (régénère toutes les pages)."""
import re, math, os, sys

F = 'font-family="Inter,Arial,sans-serif"'
BAND = 34  # hauteur du bandeau d'étapes ajouté en haut


def _num(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Scene:
    def __init__(self, svg, D=16):
        self.svg, self.D, self.add, self.steps = svg, D, [], []
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
        self.W, self.H = float(m.group(1)), float(m.group(2))

    # ---------- temps ----------
    def kv(self, pairs):
        pairs = sorted(pairs, key=lambda p: p[0])
        if pairs[0][0] > 0: pairs = [(0, pairs[0][1])] + pairs
        if pairs[-1][0] < self.D: pairs = pairs + [(self.D, pairs[-1][1])]
        return ";".join(f"{min(max(t, 0), self.D) / self.D:.4f}" for t, _ in pairs), ";".join(str(v) for _, v in pairs)

    def anim(self, attr, pairs):
        k, v = self.kv(pairs)
        return f'<animate attributeName="{attr}" dur="{self.D}s" repeatCount="indefinite" keyTimes="{k}" values="{v}"/>'

    def win(self, t0, t1, f=0.3, op=1):
        """visible de t0 à t1 avec fondu f"""
        return [(0, 0), (t0, 0), (t0 + f, op), (t1 - f, op), (t1, 0), (self.D, 0)]

    def move(self, path, origin):
        ox, oy = origin
        pts = [(t, f"{_num(x - ox)} {_num(y - oy)}") for t, (x, y) in path]
        k, v = self.kv(pts)
        return f'<animateTransform attributeName="transform" type="translate" dur="{self.D}s" repeatCount="indefinite" keyTimes="{k}" values="{v}"/>'

    # ---------- bandeau ----------
    def step(self, t0, t1, text):
        self.steps.append((t0, t1, text))

    # ---------- éléments du schéma d'origine ----------
    def take_token(self, x, y):
        """retire un jeton (cercle r=9 + lettre) du schéma fixe et renvoie (couleur, lettre)"""
        for m in re.finditer(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="9" fill="([^"]+)"[^>]*/><text [^>]*>([^<]*)</text>', self.svg):
            if abs(float(m.group(1)) - x) < 1.5 and abs(float(m.group(2)) - y) < 1.5:
                self.svg = self.svg.replace(m.group(0), "", 1)
                return m.group(3), m.group(4)
        raise ValueError(f"jeton introuvable {x},{y}")

    def tokens(self):
        return [(float(m.group(1)), float(m.group(2))) for m in re.finditer(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="9" fill="#(?:3b82f6|22c55e|ef4444|f59e0b)"[^>]*/><text', self.svg)
                if float(m.group(2)) < self.H - 30]

    def take_raw(self, pattern):
        """retire un élément du schéma fixe (regex) et le renvoie"""
        m = re.search(pattern, self.svg)
        if not m: raise ValueError("introuvable : " + pattern)
        self.svg = self.svg.replace(m.group(0), "", 1)
        return m.group(0)

    def raw(self, pattern, show=None, path=None, origin=(0, 0)):
        """anime un élément du schéma d'origine : opacité (show) et/ou déplacement (path)"""
        el = self.take_raw(pattern)
        self.group(el, show, path, origin)

    # ---------- nouveaux éléments ----------
    def group(self, inner, show=None, path=None, origin=(0, 0)):
        g = "<g"
        if show is not None: g += ' opacity="0"'
        g += ">"
        if path: g += self.move(path, origin)
        if show is not None: g += self.anim("opacity", show)
        self.add.append(g + inner + "</g>")

    def token_svg(self, x, y, color, label, r=9):
        return (f'<circle cx="{_num(x)}" cy="{_num(y)}" r="{r}" fill="{color}" stroke="#111" stroke-width="1.5"/>'
                f'<text x="{_num(x)}" y="{_num(y + 4)}" font-size="10" fill="#fff" text-anchor="middle" {F} font-weight="700">{label}</text>')

    def mover(self, x, y, path, show=None, extra=""):
        """déplace un jeton existant ; path = [(t,(x,y)),…] en positions absolues"""
        c, l = self.take_token(x, y)
        self.group(extra + self.token_svg(x, y, c, l), show, path, (x, y))

    def new_token(self, x, y, color, label, path=None, show=None, r=9):
        self.group(self.token_svg(x, y, color, label, r), show, path, (x, y))

    def ring(self, x, y, r, color, show, width=2, fill="none", dash="", pulse=True, path=None):
        a = self.anim("r", [(t, r if i % 2 == 0 else r * 1.35) for i, t in enumerate([x / 2 for x in range(0, self.D * 2 + 1)])]) if pulse else ""
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.group(f'<circle cx="{_num(x)}" cy="{_num(y)}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{d}>{a}</circle>', show, path, (x, y))

    def boom(self, x, y, r0, r1, t, color, dur=0.8, fill="none"):
        self.add.append(f'<circle cx="{_num(x)}" cy="{_num(y)}" r="{r0}" fill="{fill}" stroke="{color}" stroke-width="2.5" opacity="0">'
                        + self.anim("opacity", [(0, 0), (t - 0.01, 0), (t, 1), (t + dur, 0)]) + self.anim("r", [(0, r0), (t, r0), (t + dur, r1)]) + "</circle>")

    def zone(self, x, y, r, fill, stroke, show):
        self.group(f'<circle cx="{_num(x)}" cy="{_num(y)}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>', show)

    def label(self, x, y, text, color, show, size=11):
        self.group(f'<text x="{_num(x)}" y="{_num(y)}" font-size="{size}" fill="{color}" text-anchor="middle" {F} font-weight="700" stroke="#111" stroke-width="3" paint-order="stroke">{text}</text>', show)

    def line(self, x1, y1, x2, y2, color, show, width=2, dash="5 4"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.group(f'<line x1="{_num(x1)}" y1="{_num(y1)}" x2="{_num(x2)}" y2="{_num(y2)}" stroke="{color}" stroke-width="{width}"{d} stroke-linecap="round"/>', show)

    # ---------- rendu ----------
    def render(self, aria):
        W, H = self.W, self.H
        inner = re.sub(r"^<svg[^>]*>|</svg>$", "", self.svg.strip())
        band = f'<rect x="0" y="0" width="{_num(W)}" height="{BAND + 14}" fill="#171b21"/><rect x="30" y="6" width="{_num(W - 60)}" height="26" rx="8" fill="#000" opacity=".6"/>'
        for t0, t1, txt in self.steps:
            band += (f'<text x="{_num(W / 2)}" y="24" font-size="12.5" fill="#fde68a" text-anchor="middle" {F} font-weight="700" opacity="0">{txt}'
                     + self.anim("opacity", [(0, 1 if t0 == 0 else 0), (max(t0 - .001, 0), 1 if t0 == 0 else 0), (t0, 1), (t1 - .001, 1), (t1, 0 if t1 < self.D else 1)]) + "</text>")
        bar = (f'<rect x="30" y="{BAND - 2}" width="0" height="3" fill="#fde68a" opacity=".7">' + self.anim("width", [(0, 0), (self.D, W - 60)]) + "</rect>")
        return (f'<svg viewBox="0 0 {_num(W)} {_num(H + BAND)}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}">'
                f'<g transform="translate(0,{BAND})">{inner}{"".join(self.add)}</g>{band}{bar}</svg>')


def circle_path(cx, cy, r, a0, a1, t0, t1, n=24):
    """positions sur un cercle (angles en degrés, repère SVG) entre t0 et t1"""
    out = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        out.append((t0 + (t1 - t0) * i / n, (cx + r * math.cos(a), cy + r * math.sin(a))))
    return out


def angle(cx, cy, x, y):
    return math.degrees(math.atan2(y - cy, x - cx))


def apply(page, scene_fn, title, caption=None):
    svg = open(f"tools/strat_maps/{page.replace('.html', '.svg')}", encoding="utf-8").read()
    sc = Scene(svg)
    scene_fn(sc)
    new = sc.render("Animation de la strat : " + title)
    s = open(page, encoding="utf-8").read()
    i = s.find('<figure class="strat-map'); a = s.find("<svg", i); b = s.find("</svg>", a) + 6
    s = s[:i] + '<figure class="strat-map anim">' + s[s.find(">", i) + 1:a] + new + s[b:]
    if caption:
        i = s.find('<figure class="strat-map anim">')
        s = re.sub(r"(<figure class=\"strat-map anim\">.*?<figcaption>).*?(</figcaption>)", lambda m: m.group(1) + caption + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r"<h2>Le placement en image</h2>", "<h2>La strat en animation</h2>", s, count=1)
    open(page, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import strat_scenes
    only = sys.argv[1:]
    for page, (fn, title) in strat_scenes.SCENES.items():
        if only and not any(o in page for o in only): continue
        apply(page, fn, title)
        print("ok", page)
