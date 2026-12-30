"""Génère bis.html : BiS niveau 60 pour les 28 spécialisations (druide farouche en ours et en félin) (avant le butin de raid), avec 2e et 3e choix,
puis l'ensemble de raid Tier 1 de chaque spé. Données dans tools/bis_data.py (guides BiS Wowhead WoW Forever).
Noms français repris de la base Factoruide quand elle les a, sinon nom anglais.
Usage : python3 tools/bis2.py <f.sqlite de Factoruide>"""
import html, os, re, sqlite3, sys
ROOT = os.path.dirname(os.path.abspath(__file__)) + "/.."
os.chdir(ROOT); e = html.escape
RAIDMODE = "--raid" in sys.argv
ARGS = [a for a in sys.argv[1:] if a != "--raid"]
DB = sqlite3.connect(ARGS[0]) if ARGS else None
FRI = {i: n for i, n in DB.execute("select id,name from l10n where entity_type='item' and locale='frFR'")} if DB else {}
QUAL = {i: q for i, q in DB.execute("select id,quality from m_item_stats")} if DB else {}
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bis_data import SPECS, TIER
from bis_raid_data import merge, SOURCES
from bis_wowsims import add_ws
from bis_extra import EXTRA, WEAP

CLS = {"warrior": ("Guerrier", "#C69B6D", "guerrier"), "paladin": ("Paladin", "#D9619C", "paladin"),
       "hunter": ("Chasseur", "#7FAE3E", "chasseur"), "rogue": ("Voleur", "#D4B82A", "voleur"),
       "priest": ("Prêtre", "#9A9A9A", "pretre"), "shaman": ("Chaman", "#0070DD", "chaman"),
       "mage": ("Mage", "#2BA9CC", "mage"), "warlock": ("Démoniste", "#7072D6", "demoniste"),
       "druid": ("Druide", "#E86E08", "druide")}
DIST = {"paladin": "Libram", "shaman": "Totem", "druid": "Idole", "priest": "Baguette", "mage": "Baguette", "warlock": "Baguette"}
TSLOT = [("Tête", "Helm", "Onyxia, Repaire d'Onyxia"), ("Épaules", "Pauldrons", "Kathris, Sommet d'Hyjal"),
         ("Torse", "Chestguard", "The Wild King, Sommet d'Hyjal"), ("Mains", "Gloves", "Ravus et Darlissa, Profondeurs des tertres"),
         ("Jambes", "Leggings", "Sonya Darkhallow, Profondeurs des tertres"), ("Pieds", "Boots", "Tracker Stillwind, Sommet d'Hyjal")]
QC = {2: "#1eff00", 3: "#0070dd", 4: "#a335ee", 5: "#ff8000"}

def src(s):
    s = e(s)
    return re.sub(r"\{([a-z-]+)\|([^}]+)\}", lambda m: f'<a href="donjon-{m.group(1)}.html">{m.group(2)}</a>', s)
def plain(s): return re.sub(r"\{[a-z-]+\|([^}]+)\}", r"\1", s)
import bis_raid_data as _R
RAIDIDS = {i for v in _R.RAID.values() for l in v.values() for i, _, so in l
           if i and any(k in so for k in (_R.HS, _R.BD, _R.ONY, "Jeton", "Raid"))}
def col(iid): return QC.get(QUAL.get(iid, 4 if iid in RAIDIDS else 3), "#0070dd")
def name(iid, en): return FRI.get(iid, en)
def url(iid, en=""):
    return f"https://www.wowhead.com/forever/fr/item={iid}" if iid else "https://www.wowhead.com/forever/search?q=" + en.replace(" ", "+").replace("'", "%27")
def whattr(iid): return f' data-wowhead="item={iid}&domain=fr.forever"' if iid else ""
def ilink(iid, en):
    return (f'<a href="{url(iid, en)}" target="_blank" rel="noopener"{whattr(iid)} '
            f'style="color:{col(iid)}">{e(name(iid, en))}</a>')
def chip(n, it):
    iid, en, so = it
    tip = f"{n}e choix : {name(iid, en)} — {plain(so)}"
    return (f'<a class="bs-alt" href="{url(iid, en)}" target="_blank" rel="noopener"{whattr(iid)} '
            f'data-wh-icon-added="true" data-wh-rename-link="false" style="--q:{col(iid)}" data-tip="{e(tip)}" aria-label="{e(tip)}">{n}</a>')
def slotbox(slot, it, alts=(), first=2):
    if not it:
        return f'<li class="bs empty"><div class="bs-m"><span class="bs-s">{slot}</span><span class="bs-n">—</span></div></li>'
    iid, en, so = it
    ch = "".join(chip(n, a) for n, a in enumerate(alts, first))
    ch = f'<div class="bs-alts">{ch}</div>' if ch else ""
    return (f'<li class="bs"><div class="bs-m"><span class="bs-s">{slot}</span><span class="bs-n">{ilink(iid, en)}</span>'
            f'<span class="bs-src">{src(so)}</span></div>{ch}</li>')
def top(d, k):
    l = d.get(k, [])
    return (l[0] if l else None), l[1:5]
def fill5(c, s, d):
    """Complète chaque emplacement jusqu'à 5 objets avec les choix classés par le simulateur (tools/bis_extra.py)."""
    ex = EXTRA.get((c, s), {}).get("raid" if RAIDMODE else "pre", {})
    out = dict(d)
    for k, lst in ex.items():
        cur = list(out.get(k, []))
        ids = {x[0] for x in cur if x[0]}; names = {x[1] for x in cur}
        for it in lst:
            if len(cur) >= 5: break
            if it[0] not in ids and it[1] not in names: cur.append(it)
        out[k] = cur
    for k in out:
        if not k.startswith("_"): out[k] = out[k][:5]
    return out

LEFT = [("Tête", "tete"), ("Cou", "cou"), ("Épaules", "epaules"), ("Dos", "dos"), ("Torse", "torse"),
        ("Poignets", "poignets"), ("Mains", "mains"), ("Taille", "taille")]
tabs = "".join(f'<button type="button" class="cbtn{" on" if i == 0 else ""}" data-c="{c}" style="--c:{CLS[c][1]}">'
               f'<img src="images/icons/class_{c}.jpg" alt="">{CLS[c][0]}</button>' for i, c in enumerate(SPECS))
panels, nspec = "", 0
for i, (c, specs) in enumerate(SPECS.items()):
    nom, colr, img = CLS[c]
    stabs = "".join(f'<button type="button"{" class=\"on\"" if j == 0 else ""} data-s="{s}">{e(lab)}</button>' for j, (s, lab, _) in enumerate(specs))
    sub = ""
    for j, (s, lab, d) in enumerate(specs):
        nspec += 1
        badge = ""
        d = add_ws(c, s, d)
        d["_main"] = "dm" if "dm" in d else "md"
        if RAIDMODE:
            d, israid = merge(c, s, d)
            badge = (f' <span class="badge green" title="Source : {e(SOURCES[(c, s)])}">Liste raid</span>' if israid
                     else ' <span class="badge grey">Liste hors raid pour l\'instant</span>')
        d = fill5(c, s, d)
        left = "".join(slotbox(sl, *top(d, k)) for sl, k in LEFT)
        dg, bj = d["doigts"], d["bijoux"]
        right = (slotbox("Jambes", *top(d, "jambes")) + slotbox("Pieds", *top(d, "pieds")) +
                 slotbox("Doigt 1", dg[0]) + slotbox("Doigt 2", dg[1], dg[2:5], 3) +
                 slotbox("Bijou 1", bj[0]) + slotbox("Bijou 2", bj[1], bj[2:5], 3))
        mode = WEAP.get(f"{c}|{s}", "both")
        two = slotbox("Deux mains", *top(d, "dm")) if d.get("dm") else ""
        one = (slotbox("Main droite", *top(d, "md")) + slotbox("Main gauche", *top(d, "mg"))) if d.get("md") else ""
        if mode == "2h" and two: one = ""
        if mode == "1h" and one: two = ""
        if two and one:
            sep = '<li class="bor" aria-hidden="true">ou</li>'
            bottom = (two + sep + one) if d.get("_main") == "dm" else (one + sep + two)
            bottom = f'<li class="bwep"><span class="bs-s">Armes : deux options</span><ul>{bottom}</ul></li>'
        else:
            bottom = two + one
        bottom += slotbox(DIST.get(c, "À distance"), *top(d, "dist"))
        tname, grp, pieces = TIER.get((c, s)) or TIER[(c, None)]
        trows = "".join(f'<tr><td>{sl}</td><td>{e(p)}</td><td>Corrupted {tok} of the {grp}</td><td>{e(b)}</td></tr>'
                        for (sl, tok, b), p in zip(TSLOT, pieces))
        hid = "" if j == 0 else " hidden"
        sub += f'''<div class="bss" data-s="{s}"{hid}>
  <h2>{nom} <span class="pp-lv">{e(lab)}</span>{badge}</h2>
  <div class="bisd"><ul class="bcol">{left}</ul><div class="bfig"><img src="images/bis/{img}.webp" alt="{nom} (illustration)" loading="lazy"></div><ul class="bcol">{right}</ul></div>
  <ul class="bbot">{bottom}</ul>
  <h3 style="margin:18px 0 8px">Étape suivante : l'ensemble de raid Tier 1 « {e(tname)} »</h3>
  <div class="table-wrap"><table class="rtable"><thead><tr><th>Emplacement</th><th>Pièce</th><th>Jeton</th><th>Qui le lâche</th></tr></thead><tbody>{trows}</tbody></table></div>
</div>'''
    hid = "" if i == 0 else " hidden"
    panels += f'''<section class="bisp" id="bis-{c}" style="--c:{colr}"{hid}>
<nav class="spec-tabs" aria-label="Spécialisations">{stabs}</nav>
{sub}
</section>'''

ORIG_INTRO = '<p class="page-lead">Pour chaque classe et <b>chaque spécialisation</b>, la meilleure pièce à viser dans chaque emplacement avant le butin de raid : donjons, quêtes du Tier 0.5, réputations, marchand de Pix Xizzix et métiers. À droite de chaque objet, les petits numéros <b>2</b> à <b>5</b> sont les choix suivants : passe la souris dessus pour voir l\'objet et où l\'obtenir (sur téléphone, touche-les pour ouvrir la fiche). Puis l\'ensemble de raid Tier 1 de ta spé et les boss qui le lâchent.</p>\n<div class="info"><b>Mis à jour le 12 décembre 2026</b>, avec les listes des joueurs depuis le lancement : beaucoup de nouveaux objets de Forever (marchand <b>Pix Xizzix</b> dans la Vallée de Strangleronce, contre des <i>Tarnished Undermine Real</i>), les pièces du <a href="news-tier-0-5.html">Tier 0.5</a>, les réputations de Theramore et d\'Alterac, et le <a href="donjon-hache-tripes.html">Hache-Tripes</a>. Les objets de raid arrivent dans la partie Tier 1. Le 14 décembre, Blizzard a <a href="news-objets-raid-ameliores-14-decembre.html">amélioré plus de 350 objets de raid</a> : ça ne change pas ces listes hors raid. Le 16 décembre, on a recoupé les listes avec les ensembles du simulateur <a href="https://wowsims.com/forever/" target="_blank" rel="noopener">WoWSims Forever</a> : quand le simulateur préfère une pièce qu\'on n\'avait pas, elle apparaît en 2e choix.</div>'
if RAIDMODE:
    CRUMB, H1 = "BiS raid", "Meilleur équipement (BiS) niveau 60 avec le butin de raid"
    LEAD = ("La même page que notre <a href=\"bis.html\">BiS hors raid</a>, mais avec le butin du Repaire d'Onyxia, des Profondeurs des tertres et du Sommet d'Hyjal. "
            "À droite de chaque objet, les petits numéros <b>2</b> à <b>5</b> sont les choix suivants : passe la souris dessus pour voir l'objet (sur téléphone, touche-les).")
    INFO = ("<b>Mise à jour du 30 décembre 2026 :</b> les 27 spécialisations ont leur liste de raid (badge <span class=\"badge green\">Liste raid</span>), <b>chaman Restauration compris</b>. "
            "On a recoupé les listes avec les guides Wowhead mis à jour entre le 23 et le 29 décembre : nouvelles listes pour le guerrier Armes, le guerrier Protection et le paladin Protection (avec le butin d'Umbrinoth et de Del'lynar), et quelques pièces changées pour le paladin Sacré et les démonistes Affliction et Destruction. "
            "Les nouvelles listes (prêtres, chamans Élémentaire et Amélioration, druides, paladins Sacré et Protection, démonistes Démonologie et Destruction) viennent des guides BiS de raid Wowhead WoW Forever (16 au 22 décembre). "
            "Les chasseurs, voleurs, le guerrier Fureur, le paladin Vindicte et les mages s'appuient sur les ensembles testés par le simulateur WoWSims Forever. "
            "Les gants et jambières du Tier 1 viennent de jetons : Ravus et Darlissa (gants) et Sonya Darkhallow (jambes), aux Profondeurs des tertres. "
            "Quand une pièce de raid manque, l'emplacement est complété avec la liste hors raid.")
    OUT = "bis-raid.html"
else:
    CRUMB, H1, OUT = "BiS niveau 60", "Meilleur équipement (BiS) niveau 60", "bis.html"
body = f'''<main><div class="wrap">
<div class="crumbs"><a href="index.html">News</a> › Équipement › {CRUMB}</div>
<h1 class="page-title">{H1}</h1>
{('<p class="page-lead">' + LEAD + '</p>\n<div class="info">' + INFO + '</div>') if RAIDMODE else ORIG_INTRO}
<nav class="cls-tabs" id="bis-tabs">{tabs}</nav>
{panels}
<div class="info" style="margin-top:18px"><b>Comment marche le Tier 1 ?</b> Les boss des trois raids lâchent des <b>jetons corrompus</b>, partagés par trois groupes de classes : <b>Warden</b> (chasseur, mage, druide), <b>Harbinger</b> (guerrier, chaman, démoniste) et <b>Sentinel</b> (paladin, voleur, prêtre). Porte le jeton à <b>Loren Ravenlock</b>, au Mont Hyjal (68.6, 47.6, près du sommet, à côté de la boîte aux lettres de la tour), et fais sa petite quête dans un donjon du niveau 60 : Pic Rochenoire supérieur (tête), Stratholme (épaules), La terrasse du Façonneur (torse), Hache-Tripes Ouest (mains), Hache-Tripes Nord (jambes) et Scholomance (pieds). Tu reçois la pièce de ta classe et de ta spé. Les boss des gants et des jambières ne sont pas encore confirmés.</div>
<p class="small">Listes d'après les guides BiS de <a href="https://www.wowhead.com/forever/guides" target="_blank" rel="noopener">Wowhead</a> (toutes les spécialisations, hors butin de raid), recoupées avec <a href="https://kami-labs.fr/bis-list-wow-forever/" target="_blank" rel="noopener">Kami Labs</a> et les ensembles du simulateur <a href="https://wowsims.com/forever/" target="_blank" rel="noopener">WoWSims Forever</a> ; ensembles Tier 1 d'après Method et Conquest Capped. Les objets « Horde / Alliance » sont donnés dans leur version Alliance. Noms français et caractéristiques dans les info-bulles Wowhead. Illustrations des classes : ForeverWoW.</p>
</div>'''
tpl = open("legacy.html", encoding="utf-8").read()
head = tpl[:tpl.index("<main>")]
head = re.sub(r"<title>.*?</title>", "<title>BiS niveau 60 : meilleur équipement par classe et par spé – ForeverWoW</title>", head)
head = re.sub(r'name="description" content=".*?"', 'name="description" content="Le meilleur équipement (BiS) du niveau 60 pour les 28 spécialisations (druide farouche en ours et en félin) de WoW Forever, avec 2e et 3e choix, où les obtenir et ensembles de raid Tier 1. Mis à jour le 12 décembre."', head)
tail = re.sub(r'<script src="js/heritage\.js[^"]*"></script>\n?', '', tpl[tpl.index("</main>"):])
js = '''<script>(()=>{const show=(c,s)=>{const p=document.getElementById("bis-"+c);if(!p)return;
document.querySelectorAll("#bis-tabs button").forEach(x=>x.classList.toggle("on",x.dataset.c===c));
document.querySelectorAll(".bisp").forEach(x=>x.hidden=x!==p);
if(!s||!p.querySelector('.bss[data-s="'+s+'"]'))s=(p.querySelector(".spec-tabs .on")||p.querySelector(".spec-tabs button")).dataset.s;
p.querySelectorAll(".spec-tabs button").forEach(x=>x.classList.toggle("on",x.dataset.s===s));
p.querySelectorAll(".bss").forEach(x=>x.hidden=x.dataset.s!==s);history.replaceState(null,"","#"+c+"-"+s)};
document.getElementById("bis-tabs").addEventListener("click",e=>{const b=e.target.closest("button");if(b)show(b.dataset.c)});
document.querySelectorAll(".spec-tabs").forEach(n=>n.addEventListener("click",e=>{const b=e.target.closest("button");if(b)show(n.parentNode.id.slice(4),b.dataset.s)}));
const h=location.hash.slice(1).split("-");if(h[0])show(h[0],h[1])})()</script>
<script>const whTooltips = {colorLinks: false, iconizeLinks: true, renameLinks: false, iconSize: "small"};</script>
<script src="https://wow.zamimg.com/js/tooltips.js"></script>
</body>'''
tail = tail.replace("</body>", js, 1)
if RAIDMODE:
    head = head.replace("<title>BiS niveau 60 : meilleur équipement par classe et par spé – ForeverWoW</title>", "<title>BiS raid niveau 60 : meilleur équipement avec le butin de raid – ForeverWoW</title>")
    head = re.sub(r'name="description" content=".*?"', 'name="description" content="Le meilleur équipement (BiS) du niveau 60 de WoW Forever avec le butin d\'Onyxia, des Profondeurs des tertres et du Sommet d\'Hyjal, par classe et par spé. Mis à jour le 30 décembre."', head)
open(OUT, "w", encoding="utf-8").write(head + body + tail)
print("ok", OUT + ",", nspec, "spés")
