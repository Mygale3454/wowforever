"""Ajoute aux pages news-ensembles-t0.html et news-tier-0-5.html des onglets par classe :
pièces (liens Wowhead : les stats s'affichent au survol), où les obtenir, et bonus d'ensemble.
Données : pages d'ensembles Wowhead WoW Forever (décembre 2026).
Usage : python3 tools/sets_pages.py /tmp/f.sqlite"""
import html, os, re, sqlite3, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
e = html.escape
DB = sqlite3.connect(sys.argv[1])
FRI = dict(DB.execute("select id,name from l10n where entity_type='item' and locale='frFR'"))
EN2FR = {}
for i, n in DB.execute("select id,name from m_item where id between 22000 and 23000"):
    if i in FRI: EN2FR[n] = FRI[i]

CLS = [("general", "Général", None), ("warrior", "Guerrier", "#C69B6D"), ("paladin", "Paladin", "#D9619C"),
       ("hunter", "Chasseur", "#7FAE3E"), ("rogue", "Voleur", "#D4B82A"), ("priest", "Prêtre", "#9A9A9A"),
       ("shaman", "Chaman", "#0070DD"), ("mage", "Mage", "#2BA9CC"), ("warlock", "Démoniste", "#7072D6"),
       ("druid", "Druide", "#E86E08")]
SLOTS = ["Tête", "Épaules", "Torse", "Poignets", "Mains", "Taille", "Jambes", "Pieds"]
KW = [("Tête", "crown cap helm coif cowl mask faceguard greathelm face headdress"),
      ("Épaules", "mantle spaulders pauldrons epaulets shoulders"),
      ("Torse", "robe robes tunic breastplate chestguard chestguards vest chain embrace gown armor chest"),
      ("Poignets", "bindings bracers wristguards wraps bands"),
      ("Mains", "gauntlets gloves mitts fists grips handguards hands grasp"),
      ("Taille", "belt cord girdle sash waistguard"),
      ("Jambes", "leggings legplates pants skirt kilt legguards trousers"),
      ("Pieds", "boots sandals treads slippers galoshes sabatons footpads greaves warboots battleboots walkers")]
def slot(cls, name):
    w = re.sub(r"[^a-z' ]", " ", name.lower().replace("'s", "")).split()
    if cls == "warlock" and "wraps" in w: return "Mains"
    for s, k in KW:
        if any(x in k.split() for x in w): return s
    raise ValueError(name)
SCH, STR, BRS = "{scholomance|Scholomance}", "{stratholme|Stratholme}", "{pic-rochenoire|Pic Rochenoire}"
BRSI, BRSS = "{pic-rochenoire|Bas du Pic Rochenoire}", "{pic-rochenoire|Pic Rochenoire supérieur}"
GAND, DRAK, BARON = "Sombre Maître Gandling, " + SCH, "Général Drakkisath, " + BRSS, "Baron Vaillefendre, " + STR
MOB_BRS = "Monstres du " + BRS
# T0 : ensemble, ID d'ensemble, pièces (id, nom EN), source par emplacement, bonus
T0 = {
 "warrior": ("Tenue de combat de vaillance", "Battlegear of Valor", 189, range(16730, 16738),
   {"Tête": GAND, "Épaules": "Chef de guerre Rend Main-noire, " + BRSS, "Torse": DRAK, "Poignets": MOB_BRS,
    "Mains": "Ramstein Grandgosier, " + STR, "Taille": "Monstres du " + BRS + " et de " + STR, "Jambes": BARON, "Pieds": "Kirtonos le Héraut, " + SCH},
   ["+8 à toutes les résistances.", "+15 Force.", "10 % de chances de supprimer un effet de désarmement quand tu es touché (1 fois par minute).",
    "Chance en mêlée de te soigner de 88 à 132 points de vie et de générer 10 points de rage.", "Rend 15 points de vie toutes les 5 s."]),
 "paladin": ("Armure de Sancteforge", "Lightforge Armor", 188, range(16722, 16730),
   {"Tête": GAND, "Épaules": "La Bête, " + BRSS, "Torse": DRAK, "Poignets": "Seigneur Alexei Barov, " + SCH + ", et monstres de " + STR,
    "Mains": "Timmy le Cruel, " + STR, "Taille": "Monstres de " + STR, "Jambes": BARON, "Pieds": "Balnazzar, " + STR},
   ["+8 à toutes les résistances.", "Jusqu'à +18 aux dégâts et soins des sorts.", "7 % de chances, quand un sort te touche, de réduire son lanceur au silence pendant 3 s (1 fois par minute).",
    "Chance, sur tes attaques automatiques et tes sorts, de gagner jusqu'à +65 aux dégâts et soins des sorts pendant 10 s.", "Rend 8 points de mana toutes les 5 s."]),
 "hunter": ("Armure du bestiaire", "Beaststalker Armor", 186, range(16674, 16682),
   {"Tête": GAND, "Épaules": "Seigneur Wyrmthalak, " + BRSI, "Torse": DRAK, "Poignets": "Monstres du " + BRS + " et de " + STR,
    "Mains": "Maître de guerre Voone, " + BRSI, "Taille": MOB_BRS, "Jambes": BARON, "Pieds": "Nerub'enkan, " + STR},
   ["+8 à toutes les résistances.", "+30 puissance d'attaque.", "8 % de chances de te libérer d'un effet d'immobilisation quand tu es touché (1 fois par minute).",
    "5 % de chances, sur tes attaques automatiques de mêlée et à distance, de te rendre 200 points de mana.", "Rend 8 points de mana toutes les 5 s."]),
 "rogue": ("Armure Sombreruse", "Shadowcraft Armor", 184, list(range(16707, 16714)) + [16721],
   {"Tête": GAND, "Épaules": "Maître canonnier Willey, " + STR, "Torse": DRAK, "Poignets": "Instructeur Malicia, " + SCH + ", et monstres",
    "Mains": "Chasseur des ombres Vosh'gajin, " + BRSI, "Taille": MOB_BRS, "Jambes": BARON, "Pieds": "Cliquettripes, " + SCH},
   ["+8 à toutes les résistances.", "+30 puissance d'attaque.", "5 % de chances de te libérer d'un effet de ralentissement quand tu es touché (1 fois par minute).",
    "Chance, en mêlée, de te rendre 20 points d'énergie.", "Rend 15 points de vie toutes les 5 s."]),
 "priest": ("Habits du dévot", "Vestments of the Devout", 182, range(16690, 16698),
   {"Tête": GAND, "Épaules": "Solakar Voluteflamme, " + BRSS, "Torse": DRAK, "Poignets": "Monstres de " + STR,
    "Mains": "Archiviste Galford, " + STR, "Taille": MOB_BRS, "Jambes": BARON, "Pieds": "Maleki le Blafard, " + STR},
   ["+8 à toutes les résistances.", "Jusqu'à +18 aux dégâts et soins des sorts.", "2 % de chances, quand tu es touché, de t'entourer d'un bouclier qui absorbe 488 points de dégâts (1 fois par minute).",
    "5 % de chances, quand tu lances un sort, de te rendre 200 points de mana.", "Rend 8 points de mana toutes les 5 s."]),
 "shaman": ("Les Éléments", "The Elements", 187, range(16666, 16674),
   {"Tête": GAND, "Épaules": "Gyth, " + BRSS, "Torse": DRAK, "Poignets": "Monstres de " + SCH + " et de " + STR,
    "Mains": "Pyrogarde Prophète ardent, " + BRSS, "Taille": MOB_BRS, "Jambes": BARON, "Pieds": "Généralissime Omokk, " + BRSI},
   ["+8 à toutes les résistances.", "Jusqu'à +18 aux dégâts et soins des sorts.", "5 % de chances, quand un ennemi te frappe en mêlée, de le désarmer pendant 4 s (1 fois par minute).",
    "Chance, sur tes attaques automatiques et tes sorts, de gagner jusqu'à +65 aux dégâts et soins des sorts pendant 10 s.", "Rend 8 points de mana toutes les 5 s."]),
 "mage": ("Tenue de parade de magistère", "Magister's Regalia", 181, range(16682, 16690),
   {"Tête": GAND, "Épaules": "Ras Murmegivre, " + SCH, "Torse": DRAK, "Poignets": MOB_BRS,
    "Mains": "Docteur Theolen Krastinov, " + SCH, "Taille": "Monstres du " + BRS + ", de " + SCH + " et de " + STR, "Jambes": BARON, "Pieds": "Chanteloge Forresten (rare), " + STR},
   ["+8 à toutes les résistances.", "Jusqu'à +18 aux dégâts et soins des sorts.", "2 % de chances, quand tu es touché, de geler l'attaquant sur place pendant 3 s (1 fois par minute).",
    "5 % de chances, quand tu lances un sort, de te rendre 200 points de mana.", "Rend 8 points de mana toutes les 5 s."]),
 "warlock": ("Grande tenue de Brume-funeste", "Dreadmist Raiment", 183, range(16698, 16706),
   {"Tête": GAND, "Épaules": "Jandice Barov, " + SCH, "Torse": DRAK, "Poignets": MOB_BRS,
    "Mains": "Gardien du savoir Polkelt, " + SCH, "Taille": "Monstres de " + SCH + " et de " + STR, "Jambes": BARON, "Pieds": "Baronne Anastari, " + STR},
   ["+8 à toutes les résistances.", "Jusqu'à +18 aux dégâts et soins des sorts.", "2 % de chances, quand tu es touché, de faire fuir l'attaquant de terreur pendant 2 s (1 fois par minute).",
    "5 % de chances, quand tu lances un sort, de te soigner de 270 à 330 points de vie.", "Rend 8 points de mana toutes les 5 s."]),
 "druid": ("Grande tenue du Cœur-sauvage", "Wildheart Raiment", 185, [16706] + list(range(16714, 16721)),
   {"Tête": GAND, "Épaules": "Gizrul l'Esclavagiste, " + BRSI, "Torse": DRAK, "Poignets": "Monstres de " + SCH + " et de " + STR,
    "Mains": "Le Condamné, " + STR + ", et monstres", "Taille": "Le Voracien, " + SCH + ", et monstres", "Jambes": BARON, "Pieds": "Mère Fumetoile, " + BRSI},
   ["+8 à toutes les résistances.", "Jusqu'à +18 aux dégâts et soins des sorts et +30 puissance d'attaque.", "5 % de chances, quand tu es touché, de gagner 10 % de vitesse de déplacement pendant 8 s (1 fois par minute).",
    "Chance de rendre 200 points de mana sur un sort, 20 points d'énergie sur 5 s en mêlée, ou 10 points de rage quand tu es frappé en mêlée.", "Rend 8 points de mana toutes les 5 s."]),
}
T0NAMES = {i: n for i, n in DB.execute("select id,name from m_item where id between 16666 and 16737")}
# T0.5 : nom EN de l'ensemble, ID d'ensemble Wowhead, versions [(libellé, [(id, nom EN)])], bonus 2..6
H = lambda ids_names: [(int(i), n) for i, n in (x.split(":", 1) for x in ids_names.split("|"))]
T05 = {
 "warrior": ("Battlegear of Heroism", 1778, [
   ("Armes / Fureur", H("226860:Crown of Heroism|226858:Spaulders of Heroism|226862:Breastplate of Heroism|226863:Bracers of Heroism|226861:Gauntlets of Heroism|226864:Belt of Heroism|226859:Legplates of Heroism|226857:Battleboots of Heroism")),
   ("Protection", H("226869:Faceguard of Heroism|226867:Pauldrons of Heroism|226872:Chestguard of Heroism|226865:Wristguards of Heroism|226870:Handguards of Heroism|226866:Waistguard of Heroism|226868:Legguards of Heroism|226871:Sabatons of Heroism"))],
   ["+8 à toutes les résistances.", "Rend 15 points de vie toutes les 5 s.", "Chance en mêlée de te soigner de 88 à 132 points de vie et de générer 10 points de rage.",
    "10 % de chances de supprimer un effet de désarmement quand tu es touché (1 fois par minute).", "+20 Force."]),
 "paladin": ("Soulforge Armor", 1673, [
   ("Vindicte", H("226976:Soulforge Greathelm|226969:Soulforge Spaulders|226973:Soulforge Breastplate|226970:Soulforge Bracers|226975:Soulforge Gauntlets|226971:Soulforge Belt|226972:Soulforge Legplates|226974:Soulforge Warboots")),
   ("Sacré", H("226981:Soulforge Crown|226979:Soulforge Epaulets|226984:Soulforge Embrace|226977:Soulforge Bindings|226982:Soulforge Fists|226978:Soulforge Cord|226980:Soulforge Leggings|226983:Soulforge Treads")),
   ("Protection", H("226989:Soulforge Faceguard|226987:Soulforge Pauldrons|226992:Soulforge Chestguards|226985:Soulforge Wristguards|226990:Soulforge Handguards|226986:Soulforge Waistguard|226988:Soulforge Legguards|226991:Soulforge Sabatons"))],
   ["+8 à toutes les résistances.", "Rend 8 points de mana toutes les 5 s.", "Chance, sur tes attaques automatiques et tes sorts, de gagner jusqu'à +65 aux dégâts et soins des sorts pendant 10 s.",
    "7 % de chances, quand un sort te touche, de réduire son lanceur au silence pendant 3 s (1 fois par minute).", "Jusqu'à +23 aux dégâts et soins des sorts."]),
 "hunter": ("Beastmaster Armor", 1669, [("Toutes les spés", H("226887:Beastmaster's Cap|226884:Beastmaster's Mantle|226886:Beastmaster's Tunic|226885:Beastmaster's Bindings|226883:Beastmaster's Gauntlets|226888:Beastmaster's Belt|226882:Beastmaster's Pants|226881:Beastmaster's Treads"))],
   ["+8 à toutes les résistances.", "Rend 8 points de mana toutes les 5 s.", "5 % de chances, sur tes attaques automatiques de mêlée et à distance, de te rendre 200 points de mana.",
    "8 % de chances de te libérer d'un effet d'immobilisation quand tu es touché (1 fois par minute).", "+40 puissance d'attaque."]),
 "rogue": ("Darkmantle Armor", 1676, [("Toutes les spés", H("226829:Darkmantle Cap|226826:Darkmantle Spaulders|226825:Darkmantle Tunic|226830:Darkmantle Bracers|226828:Darkmantle Grips|226832:Darkmantle Belt|226827:Darkmantle Pants|226831:Darkmantle Footpads"))],
   ["+8 à toutes les résistances.", "Rend 15 points de vie toutes les 5 s.", "Chance, en mêlée, de te rendre 20 points d'énergie.",
    "5 % de chances de te libérer d'un effet de ralentissement quand tu es touché (1 fois par minute).", "+40 puissance d'attaque."]),
 "priest": ("Vestments of the Virtuous", 1675, [
   ("Sacré / Discipline", H("226947:Virtuous Crown|226951:Virtuous Mantle|226945:Virtuous Robe|226949:Virtuous Bracers|226950:Virtuous Mitts|226948:Virtuous Belt|226946:Virtuous Skirt|226952:Virtuous Sandals")),
   ("Ombre", H("226957:Virtuous Cowl|226955:Virtuous Epaulets|226960:Virtuous Gown|226953:Virtuous Wraps|226958:Virtuous Hands|226954:Virtuous Cord|226956:Virtuous Leggings|226959:Virtuous Slippers"))],
   ["+8 à toutes les résistances.", "Rend 8 points de mana toutes les 5 s.", "5 % de chances, quand tu lances un sort, de te rendre 200 points de mana.",
    "2 % de chances, quand tu es touché, de t'entourer d'un bouclier qui absorbe 488 points de dégâts (1 fois par minute).", "Jusqu'à +23 aux dégâts et soins des sorts."]),
 "shaman": ("The Five Thunders", 1679, [
   ("Élémentaire", H("227002:Coif of The Five Thunders|227003:Pauldrons of The Five Thunders|227004:Vest of The Five Thunders|227001:Bindings of The Five Thunders|227006:Gauntlets of The Five Thunders|227008:Cord of The Five Thunders|227005:Kilt of The Five Thunders|227007:Slippers of The Five Thunders")),
   ("Amélioration", H("227021:Face of The Five Thunders|227019:Spaulders of The Five Thunders|227024:Chain of The Five Thunders|227017:Bands of The Five Thunders|227022:Fists of The Five Thunders|227018:Girdle of The Five Thunders|227020:Legplates of The Five Thunders|227023:Treads of The Five Thunders")),
   ("Restauration", H("227013:Crown of The Five Thunders|227011:Mantle of The Five Thunders|227016:Tunic of The Five Thunders|227009:Bracers of The Five Thunders|227014:Grasp of The Five Thunders|227010:Sash of The Five Thunders|227012:Leggings of The Five Thunders|227015:Greaves of The Five Thunders"))],
   ["+8 à toutes les résistances.", "Rend 8 points de mana toutes les 5 s.", "Chance, sur tes attaques automatiques et tes sorts, de gagner jusqu'à +65 aux dégâts et soins des sorts pendant 10 s.",
    "5 % de chances, quand un ennemi te frappe en mêlée, de le désarmer pendant 4 s (1 fois par minute).", "Jusqu'à +23 aux dégâts et soins des sorts."]),
 "mage": ("Sorcerer's Regalia", 1671, [("Toutes les spés", H("226935:Sorcerer's Crown|226936:Sorcerer's Mantle|226932:Sorcerer's Robes|226929:Sorcerer's Bindings|226930:Sorcerer's Gauntlets|226934:Sorcerer's Belt|226933:Sorcerer's Leggings|226931:Sorcerer's Sandals"))],
   ["+8 à toutes les résistances.", "Rend 8 points de mana toutes les 5 s.", "5 % de chances, quand tu lances un sort, de te rendre 200 points de mana.",
    "2 % de chances, quand tu es touché, de geler l'attaquant sur place pendant 3 s (1 fois par minute).", "Jusqu'à +23 aux dégâts et soins des sorts."]),
 "warlock": ("Deathmist Raiment", 1681, [("Toutes les spés", H("226909:Deathmist Mask|226912:Deathmist Mantle|226906:Deathmist Robe|226907:Deathmist Bracers|226911:Deathmist Wraps|226905:Deathmist Belt|226910:Deathmist Leggings|226908:Deathmist Sandals"))],
   ["+8 à toutes les résistances.", "Rend 8 points de mana toutes les 5 s.", "5 % de chances, quand tu lances un sort, de te soigner de 270 à 330 points de vie.",
    "2 % de chances, quand tu es touché, de faire fuir l'attaquant de terreur pendant 2 s (1 fois par minute).", "Jusqu'à +23 aux dégâts et soins des sorts."]),
 "druid": ("Feralheart Raiment", 1667, [
   ("Équilibre", H("226773:Feralheart Cowl|226778:Feralheart Spaulders|226776:Feralheart Vest|226775:Feralheart Wraps|226777:Feralheart Hands|226772:Feralheart Sash|226779:Feralheart Kilt|226774:Feralheart Galoshes")),
   ("Restauration", H("226786:Feralheart Headdress|226785:Feralheart Mantle|226783:Feralheart Embrace|226782:Feralheart Bindings|226784:Feralheart Gauntlets|226780:Feralheart Cord|226787:Feralheart Pants|226781:Feralheart Sandals")),
   ("Farouche (félin)", H("226792:Feralheart Cap|226790:Feralheart Epaulets|226795:Feralheart Tunic|226788:Feralheart Bands|226793:Feralheart Fists|226789:Feralheart Girdle|226791:Feralheart Trousers|226794:Feralheart Walkers")),
   ("Farouche (ours)", H("226801:Feralheart Faceguard|226798:Feralheart Pauldrons|226804:Feralheart Armor|226796:Feralheart Wristguards|226802:Feralheart Grips|226797:Feralheart Waistguard|226799:Feralheart Legguards|226803:Feralheart Treads"))],
   ["+8 à toutes les résistances.", "Rend 8 points de mana toutes les 5 s.", "Chance de rendre 200 points de mana sur un sort, 20 points d'énergie sur 5 s en mêlée, ou 10 points de rage quand tu es frappé en mêlée.",
    "5 % de chances, quand tu es touché, de gagner 10 % de vitesse de déplacement pendant 8 s (1 fois par minute).", "Jusqu'à +23 aux dégâts et soins des sorts et +40 puissance d'attaque."]),
}
STEP = {"Poignets": "1. Brassards", "Taille": "2. Ceinture et gants", "Mains": "2. Ceinture et gants", "Pieds": "3. Anthion",
        "Jambes": "3. Anthion", "Épaules": "3. Anthion", "Tête": "4. Valthalak", "Torse": "4. Valthalak"}

def src(s): return re.sub(r"\{([a-z-]+)\|([^}]+)\}", lambda m: f'<a href="donjon-{m.group(1)}.html">{m.group(2)}</a>', e(s))
def link(i, en, fr=None):
    return (f'<a href="https://www.wowhead.com/forever/fr/item={i}" target="_blank" rel="noopener" class="q4" '
            f'data-wowhead="item={i}&domain=fr.forever">{e(fr or en)}</a>')
def bonus(lst):
    return '<ul class="set-bonus">' + "".join(f"<li><b>{n} pièces</b> : {e(t)}</li>" for n, t in zip(range(2, 7), lst)) + "</ul>"
def tabs(pid):
    return f'<nav class="cls-tabs" id="{pid}">' + "".join(
        f'<button type="button" class="cbtn{" on" if i == 0 else ""}" data-c="{c}"' + (f' style="--c:{col}"' if col else "") + ">"
        + (f'<img src="images/icons/class_{c}.jpg" alt="">' if col else "") + f"{lab}</button>" for i, (c, lab, col) in enumerate(CLS)) + "</nav>"
JS = '''<script>(()=>{document.querySelectorAll(".set-tabs").forEach(root=>{const nav=root.querySelector(".cls-tabs");
const show=(c,s)=>{const p=root.querySelector('.setp[data-c="'+c+'"]');if(!p)return;nav.querySelectorAll("button").forEach(x=>x.classList.toggle("on",x.dataset.c===c));
root.querySelectorAll(".setp").forEach(x=>x.hidden=x!==p);const st=p.querySelector(".spec-tabs");
if(st){if(!s||!p.querySelector('.setv[data-s="'+s+'"]'))s=(st.querySelector(".on")||st.querySelector("button")).dataset.s;
st.querySelectorAll("button").forEach(x=>x.classList.toggle("on",x.dataset.s===s));p.querySelectorAll(".setv").forEach(x=>x.hidden=x.dataset.s!==s)}
history.replaceState(null,"",c==="general"?location.pathname:"#"+c+(st?"-"+s:""))};
nav.addEventListener("click",ev=>{const b=ev.target.closest("button");if(b)show(b.dataset.c)});
root.querySelectorAll(".spec-tabs").forEach(n=>n.addEventListener("click",ev=>{const b=ev.target.closest("button");if(b)show(n.closest(".setp").dataset.c,b.dataset.s)}));
const h=location.hash.slice(1).split("-");if(h[0]&&root.querySelector('.setp[data-c="'+h[0]+'"]'))show(h[0],h[1])})})()</script>
<script>const whTooltips = {colorLinks: true, iconizeLinks: true, renameLinks: false, iconSize: "small"};</script>
<script src="https://wow.zamimg.com/js/tooltips.js"></script>'''
TIP = '<p class="small">Passe la souris sur une pièce (ou touche-la sur téléphone) pour voir toutes ses caractéristiques, à jour des derniers changements de Forever.</p>'

def t0_panel(c):
    fr, en, sid, ids, srcs, bon = T0[c]
    rows = {}
    for i in ids:
        n = T0NAMES[i]; rows[slot(c, n)] = (i, n)
    tr = "".join(f"<tr><td>{s}</td><td>{link(*rows[s], FRI.get(rows[s][0]))}</td><td>{src(srcs[s])}</td></tr>" for s in SLOTS)
    return (f'<h2>{e(fr)} <span class="pp-lv">{e(en)}</span></h2>{TIP}'
            f'<div class="table-wrap"><table class="rtable"><thead><tr><th>Emplacement</th><th>Pièce</th><th>Où la trouver</th></tr></thead><tbody>{tr}</tbody></table></div>'
            f'<h3>Bonus d\'ensemble</h3>{bonus(bon)}'
            f'<p class="small">Toutes les pièces : <a href="https://www.wowhead.com/forever/fr/item-set={sid}" target="_blank" rel="noopener">l\'ensemble sur Wowhead ↗</a></p>')
def t05_panel(c):
    en, sid, vers, bon = T05[c]
    t0fr = T0[c][0]
    out = f'<h2>{e(en)} <span class="pp-lv">T0.5 · amélioration de « {e(t0fr)} »</span></h2>{TIP}'
    if len(vers) > 1:
        out += '<p>Dans Forever, tu choisis la version de ta spé à chaque rendu (les autres versions s\'achètent ensuite chez Deliana ou Mokvar). Toutes les versions comptent pour le même bonus.</p>'
        out += '<nav class="spec-tabs">' + "".join(f'<button type="button"{" class=\"on\"" if j == 0 else ""} data-s="v{j}">{e(l)}</button>' for j, (l, _) in enumerate(vers)) + "</nav>"
    for j, (l, items) in enumerate(vers):
        rows = {slot(c, n): (i, n) for i, n in items}
        assert len(rows) == 8, (c, l, rows.keys())
        tr = "".join(f"<tr><td>{s}</td><td>{link(*rows[s], EN2FR.get(rows[s][1]))}</td><td>{STEP[s]}</td></tr>" for s in SLOTS)
        hid = "" if j == 0 else " hidden"
        out += (f'<div class="setv" data-s="v{j}"{hid}>' + (f"<h3>Version {e(l)}</h3>" if len(vers) > 1 else "")
                + f'<div class="table-wrap"><table class="rtable"><thead><tr><th>Emplacement</th><th>Pièce</th><th>Étape de la quête</th></tr></thead><tbody>{tr}</tbody></table></div></div>')
    out += (f'<h3>Bonus d\'ensemble</h3>{bonus(bon)}'
            f'<p class="small">Toutes les versions : <a href="https://www.wowhead.com/forever/fr/item-set={sid}" target="_blank" rel="noopener">l\'ensemble sur Wowhead ↗</a></p>')
    return out
def wrap(general, panel_fn, pid):
    s = f'<div class="set-tabs">{tabs(pid)}<div class="setp" data-c="general">{general}</div>'
    for c, lab, col in CLS[1:]:
        s += f'<div class="setp" data-c="{c}" style="--c:{col}" hidden>{panel_fn(c)}</div>'
    return s + "</div>\n" + JS
def set_body(f, body):
    s = open(f, encoding="utf-8").read()
    a = s.index('<div class="article">') + len('<div class="article">')
    b = s.index('\n    </div>\n  </div>\n  <aside data-sidebar>')
    open(f, "w", encoding="utf-8").write(s[:a] + "\n" + body + s[b:])
    print("ok", f)

# ---------- T0 ----------
g0 = '''<p>Le Tier 0 (ou « Set de donjon 1 ») est l'ensemble de donjon du niveau 60 de chaque classe : 8 pièces à récupérer à <a href="donjon-scholomance.html">Scholomance</a>, <a href="donjon-stratholme.html">Stratholme</a> et au <a href="donjon-pic-rochenoire.html">Pic Rochenoire</a>. Dans Forever, ses bonus ont été revus : ils arrivent dès 2, 3, 4, 5 et 6 pièces, au lieu de 2, 4, 6 et 8. <b>Choisis ta classe ci-dessus</b> pour voir chaque pièce, où elle tombe et les bonus exacts.</p>
<h2>Les neuf ensembles</h2>
<div class="table-wrap"><table class="rtable"><thead><tr><th>Classe</th><th>Ensemble</th></tr></thead><tbody>''' + "".join(
    f'<tr><td><a href="#{c}">{lab}</a></td><td>{e(T0[c][0])} <span class="small">({e(T0[c][1])})</span></td></tr>' for c, lab, _ in CLS[1:]) + '''</tbody></table></div>
<h2>Les bonus en résumé</h2>
<ul><li><b>2 pièces</b> : +8 à toutes les résistances, pour tout le monde.</li>
<li><b>3 pièces</b> : jusqu'à +18 aux dégâts et soins des sorts pour les lanceurs de sorts, +30 puissance d'attaque pour le chasseur et le voleur, +15 Force pour le guerrier (le druide a les deux).</li>
<li><b>4 pièces</b> : un effet défensif une fois par minute (désarmement, immobilisation, silence, bouclier, gel…).</li>
<li><b>5 pièces</b> : un effet de ressource ou de dégâts (mana, énergie, rage ou +65 aux sorts pendant 10 s).</li>
<li><b>6 pièces</b> : +8 mana toutes les 5 s, ou +15 points de vie toutes les 5 s pour le guerrier et le voleur.</li></ul>
<h2>Où tombent les pièces</h2>
<ul><li><b>Tête</b> : Sombre Maître Gandling (<a href="donjon-scholomance.html">Scholomance</a>), pour toutes les classes.</li>
<li><b>Torse</b> : Général Drakkisath (Pic Rochenoire supérieur).</li>
<li><b>Jambes</b> : Baron Vaillefendre (<a href="donjon-stratholme.html">Stratholme</a>).</li>
<li><b>Brassards, ceinture</b> (et parfois les gants) : sur les monstres de ces donjons. Ces pièces sont liées quand équipées : on les trouve aussi à l'hôtel des ventes.</li>
<li>Les épaules, les gants et les bottes tombent sur un boss différent pour chaque classe : voir l'onglet de ta classe.</li></ul>
<div class="info">Garde tes pièces T0 : elles servent à la suite de quêtes du <a href="news-tier-0-5.html">Tier 0.5</a>, qui les transforme en meilleures pièces. Pour le reste de ton équipement, vois notre liste <a href="bis.html">BiS niveau 60</a>.</div>
<p class="small">Sources : ensembles WoW Forever sur Wowhead (décembre 2026), <a href="https://wowforever.judgehype.com/article/ensembles-t0-sur-wow-forever-pieces-bonus-et-donjons/" target="_blank" rel="noopener">JudgeHype</a>, Warcraft Tavern.</p>'''
set_body("news-ensembles-t0.html", wrap(g0, t0_panel, "t0-tabs"))

# ---------- T0.5 ----------
f = "news-tier-0-5.html"
s = open(f, encoding="utf-8").read()
a = s.index('<div class="article">') + len('<div class="article">'); b = s.index('\n    </div>\n  </div>\n  <aside data-sidebar>')
old = s[a:b]
if '<div class="set-tabs">' in old:   # déjà généré : on récupère l'onglet Général
    old = old.split('<div class="setp" data-c="general">', 1)[1].split('</div><div class="setp" data-c="warrior"', 1)[0]
step3 = '''<h2 id="etape3">L'étape 3 en détail : Anthion Harmon (bottes, jambières, épaulières)</h2>
<p>C'est l'étape la plus longue. Garde le <b>Révélateur de fantômes extradimensionnel</b> obtenu à l'étape 2 : sans lui, tu ne vois pas Anthion.</p>
<ol><li><b>Trouver Anthion</b> (« In Search of Anthion ») : Deliana ou Mokvar t'envoie à la grande porte de <a href="donjon-stratholme.html">Stratholme</a>. Utilise le Révélateur : le fantôme d'<b>Anthion Harmon</b> apparaît devant l'entrée (30.9, 17.2).</li>
<li><b>Sauver Ysida</b> (« Anthion's Strange Request ») : fais Stratholme côté mort-vivant et tue le <b>Baron Vaillefendre en moins de 45 minutes</b>. Le chrono démarre quand la grille de la Grand-place s'ouvre ; s'il tombe à zéro, Ysida est exécutée et il faut recommencer une autre fois. Ysida sauvée te donne son médaillon pour Anthion.</li>
<li><b>Le vieil ami d'Anthion</b> (« Anthion's Old Friend ») : va voir <b>Falrin Arbrefaçonneur</b> dans la bibliothèque de <a href="donjon-hache-tripes.html">Hache-Tripes</a> Ouest. Il te demande des perles de guerre ogres (sur les ogres de Hache-Tripes) et te donne en échange la <b>Bannière de provocation</b>.</li>
<li><b>Le défi</b> (« The Challenge ») : dans l'<b>Arène de la Loi</b> des <a href="donjon-profondeurs-de-rochenoire.html">Profondeurs de Rochenoire</a>, plante la bannière pendant qu'on lit ta sentence. <b>Theldren</b> et ses gladiateurs (niveau 60) apparaissent. Ils n'ont pas de table de menace et foncent sur les soigneurs : tue d'abord la prêtresse Va'jashini, puis le chaman Korv, les mages, le voleur Lefty, le chasseur et l'ingénieur, et Theldren en dernier. Tu récupères le <b>haut de l'Amulette du seigneur Valthalak</b>, à montrer à Anthion.</li>
<li><b>Les dernières paroles d'Anthion</b> (« Anthion's Parting Words ») : rapporte à Deliana ou Mokvar tes <b>bottes, jambières et épaulières T0</b>. Tu reçois les 3 pièces T0.5 correspondantes : tu en es à 6 sur 8.</li></ol>
<div class="info">Les pièces T0 de cette étape sont liées quand ramassées : il faut les looter toi-même. Où elles tombent pour ta classe : voir l'onglet de ta classe sur notre page <a href="news-ensembles-t0.html">Ensembles T0</a> (les jambières, c'est toujours le Baron Vaillefendre).</div>
'''
if 'id="etape3"' not in old:
    old = old.replace('<h2 id="viel">', step3 + '<h2 id="viel">', 1)
old = old.replace('le combat contre Theldren dans l\'Arène de la Loi (Profondeurs de Rochenoire).</td>',
                  'le combat contre Theldren dans l\'Arène de la Loi (Profondeurs de Rochenoire) : <a href="#etape3">tout le détail</a>.</td>')
old = old.replace("<p>Le Tier 0.5", "<p><b>Choisis ta classe ci-dessus</b> pour voir les pièces de chaque version, leurs caractéristiques et les bonus d'ensemble.</p>\n<p>Le Tier 0.5", 1) if "Choisis ta classe ci-dessus" not in old else old
set_body(f, wrap(old.strip(), t05_panel, "t05-tabs"))
