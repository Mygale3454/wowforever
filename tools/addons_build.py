"""Page Addons : la liste compacte (addons.html) et une page détaillée par addon (addon-<id>.html).
La source détaillée est tools/addons_source.html (menu, titres de catégories, fiches <article class="addon">).
Pour ajouter ou modifier un addon : édite la source, puis lance  python3 tools/addons_build.py"""
import re, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_page import page  # change le dossier courant vers la racine du site

DATE = "29 décembre 2026"
src = open("tools/addons_source.html", encoding="utf-8").read()
THUMB = {"araneaeplanner": "images/addons/araneaeplanner-capture.webp"}

def text(h): return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()
def short(p, n=125):
    t = text(p); m = re.match(r"(.+?[.!?])(\s|$)", t); t = m.group(1) if m and len(m.group(1)) > 40 else t
    if len(t) > n: t = t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return t

cats, items = [], []
for m in re.finditer(r'<div class="sec-title" id="([^"]+)"><h2>(.*?)</h2></div>|<article class="addon" id="([^"]+)" style="--c:([^"]+)">(.*?)</article>', src, re.S):
    if m.group(1): cats.append((m.group(1), m.group(2), [])); continue
    aid, col, body = m.group(3), m.group(4), m.group(5)
    name = re.search(r"<h2>(.*?)</h2>", body).group(1)
    badge = re.search(r'<span class="badge">(.*?)</span>', body); badge = badge.group(1) if badge else ""
    figs = re.findall(r'<figure class="addon-shot">.*?</figure>', body, re.S)
    imgs = re.findall(r'<img src="([^"]+)"', body)
    p1 = re.search(r"<p>(.*?)</p>", body, re.S)
    it = dict(id=aid, c=col, name=name, badge=badge, figs=figs, thumb=THUMB.get(aid, imgs[0] if imgs else ""),
              p1=p1.group(0) if p1 else "", short=short(p1.group(1)) if p1 else "", body=body)
    cats[-1][2].append(it); items.append(it)

# ---------- pages détaillées ----------
for cat_id, cat_name, lst in cats:
    for it in lst:
        b = it["body"]
        b = re.sub(r'\s*<div class="addon-head">.*?</div></div>', "", b, count=1, flags=re.S)
        b = re.sub(r'\s*<figure class="addon-shot">.*?</figure>', "", b, flags=re.S)
        rest = b.replace(it["p1"], "", 1).strip()
        figs = "\n".join(sorted(it["figs"], key=lambda f: 'width="300"' in f))
        body = (f'<p><span class="badge" style="background:{it["c"]}">{it["badge"]}</span> · Catégorie <a href="addons.html#{cat_id}">{cat_name}</a></p>\n'
                f'{it["p1"]}\n{figs}\n{rest}\n'
                f'<p style="margin-top:22px"><a href="addons.html">← Tous les addons pour WoW Forever</a></p>')
        f = f'addon-{it["id"]}.html'
        page(f, f'{text(it["name"])} : addon pour WoW Forever', it["short"],
             '<a href="addons.html">Addons</a> › ' + it["name"], it["name"], "Fiche addon",
             html.escape(it["short"], quote=False), it["thumb"] or "images/addons/couverture.jpg", "", body)
        s = open(f, encoding="utf-8").read()
        s = re.sub(r'\s*<div class="cover"><img[^>]*></div>', "", s, count=1)
        open(f, "w", encoding="utf-8").write(s)

# ---------- liste compacte ----------
def card(it):
    th = (f'<img src="{it["thumb"]}" alt="" loading="lazy">' if it["thumb"]
          else f'<span class="acard-mono">{text(it["name"])[0]}</span>')
    return (f'<a class="acard" id="{it["id"]}" href="addon-{it["id"]}.html" style="--c:{it["c"]}">'
            f'<span class="acard-img">{th}</span><span class="acard-txt"><b>{it["name"]}</b>'
            f'<span class="badge">{it["badge"]}</span><span class="acard-desc">{html.escape(it["short"], quote=False)}</span></span></a>')

menu = '<nav class="jumps addons-menu">' + "".join(
    f'<a class="jump" href="#{c}" style="--c:var(--accent)">{n} <small>({len(l)})</small></a>' for c, n, l in cats) + \
    '<a class="jump" href="#installer" style="--c:var(--accent)">Installer un addon</a></nav>'
grid = "\n".join(f'<div class="sec-title" id="{c}"><h2>{n}</h2></div>\n<div class="acards">\n' + "\n".join(card(i) for i in l) + "\n</div>" for c, n, l in cats)

s = open("addons.html", encoding="utf-8").read()
inst = re.search(r"<div class=\"article install-box\"[^>]*>.*?\n</div>\n", s, re.S).group(0)
s = s.replace(inst, "")
s = re.sub(r'\s*<div class="cover"><img src="images/addons/couverture.jpg"[^>]*></div>', "", s, count=1)
a = s.index('<nav class="jumps'); b = s.index("\n</div></main>")
inst = re.sub(r"<div class=\"article install-box\"[^>]*>", "<div class=\"article install-box\" id=\"installer\">", inst, count=1)
s = s[:a] + menu + "\n" + grid + "\n\n" + inst + s[b:]
open("addons.html", "w", encoding="utf-8").write(s)
print(len(items), "addons,", len(cats), "catégories")
