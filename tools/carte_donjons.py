"""Insère la carte du monde cliquable (images/donjons/carte-monde.webp) dans donjons.html.
Positions en % calculées depuis les coordonnées d'entrée de tools/donjons_pages.py (tools/carte_donjons_pins.json)."""
import json, html, re
pins = json.load(open("tools/carte_donjons_pins.json", encoding="utf-8"))
import sys
sys.path.insert(0, "tools")
_src = open("tools/donjons_pages.py", encoding="utf-8").read()
_g = {"__name__": "x", "__file__": "tools/donjons_pages.py"}
exec(_src[:_src.index("\nfor slug, d in DONJONS.items():")], _g)
NEW = {s for s, d in _g["DONJONS"].items() if d.get("nouveau")}
seen = {}
items = []
for s, nom, niv, m, x, y in pins:
    k = (x, y)
    if k in seen: x += 1.3; y += 0.9               # deux entrées au même endroit (Rochenoire)
    seen[k] = 1
    cls = "dm-pin new" if s in NEW else "dm-pin"
    if x > 80: cls += " dm-r"
    elif x < 20: cls += " dm-l"
    sep = "à"
    items.append(f'<a class="{cls}" href="donjon-{s}.html" style="left:{x}%;top:{y}%" data-new="{1 if s in NEW else 0}">'
                 f'<span class="dm-tip"><b>{html.escape(nom)}</b> niv. {html.escape(niv or "")}</span></a>')
bloc = ('<!--carte-->\n<section class="dmap-box" aria-label="Carte des donjons">\n'
        '<div class="dmap"><img src="images/donjons/carte-monde.webp" alt="Carte de Kalimdor et des Royaumes de l\'Est avec l\'entrée des donjons" width="1573" height="1500" loading="lazy">'
        '<span class="dm-cont" style="left:22%;top:3%">Kalimdor</span><span class="dm-cont" style="left:78%;top:3%">Royaumes de l\'Est</span>\n'
        + "\n".join(items) +
        '\n</div>\n<p class="small dm-leg"><span class="dm-dot new"></span> nouveau donjon Forever <span class="dm-dot"></span> donjon Classic · Clique sur un point pour ouvrir le guide du donjon.</p>\n</section>\n<!--/carte-->')
p = "donjons.html"; t = open(p, encoding="utf-8").read()
if "<!--carte-->" in t:
    t = re.sub(r"<!--carte-->.*?<!--/carte-->", lambda m: bloc, t, flags=re.S)
else:
    t = t.replace('<div class="filters" id="dfilters">', bloc + '\n<div class="filters" id="dfilters">', 1)
open(p, "w", encoding="utf-8").write(t)
print(len(items), "points,", len(NEW), "nouveaux")
