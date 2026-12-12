"""Génère bis.html : BiS niveau 60 par classe (phase 1, avant le butin de raid) + ensembles de raid Tier 1.
Listes d'après les guides BiS Wowhead WoW Forever (relevés le 12 décembre 2026), recoupées avec Kami Labs.
Les noms français sont mis par l'info-bulle Wowhead (renameLinks), ou repris de la base Factoruide.
Usage : python3 tools/bis2.py <f.sqlite de Factoruide>"""
import html, os, re, sqlite3, sys
ROOT = os.path.dirname(os.path.abspath(__file__)) + "/.."
os.chdir(ROOT); e = html.escape
DB = sqlite3.connect(sys.argv[1]) if len(sys.argv) > 1 else None
FRI = {i: n for i, n in DB.execute("select id,name from l10n where entity_type='item' and locale='frFR'")} if DB else {}
QUAL = {i: q for i, q in DB.execute("select id,quality from m_item_stats")} if DB else {}
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bis_alts import ALTS

S = ["Tête", "Cou", "Épaules", "Dos", "Torse", "Poignets", "Mains", "Taille", "Jambes", "Pieds", "Doigt", "Doigt", "Bijou", "Bijou", "Main droite", "Main gauche", "À distance"]
PIX = "Pix Xizzix, Vallée de Strangleronce"
T05 = "Quêtes du Tier 0.5"
# {slug|Texte} = lien vers le guide du donjon
BIS = {
"warrior": ("Guerrier", "#C69B6D", "guerrier", "Dégâts (Fureur)", "Glory", "Harbinger", [
 (12640, "Lionheart Helm", "Forge (300)"), (15411, "Mark of Fordring", "Quête « En rêves », Maleterres de l'Ouest"),
 (22241, "Dark Warder's Pauldrons", "Gardien Stilgiss, {profondeurs-de-rochenoire|Profondeurs de Rochenoire}"), (272414, "Howler's Furs", PIX),
 (252484, "Timbermaw Tunic", "Travail du cuir"), (12936, "Battleborn Armbraces", "Chef de guerre Rend Blackhand, {pic-rochenoire|Pic Rochenoire supérieur}"),
 (272095, "Raider Gauntlets", "Creeg Bothunk"), (272403, "Valiant's Waistguard", PIX),
 (15062, "Devilsaur Leggings", "Travail du cuir"), (287033, "Furbolg Berserker's Boots", "Repaire des Noiregueules"),
 (272408, "Cutthroat's Signet", PIX), (19325, "Don Julio's Band", "Garde Foudrepique / Clan Loup-de-givre, exalté"),
 (13965, "Blackhand's Breadth", "Quête « La chute du général Drakkisath », {pic-rochenoire|Pic Rochenoire}"), (22321, "Heart of Wyrmthalak", "Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire inférieur}"),
 (22384, "Persuader", "Forge (300)"), (22384, "Persuader", "Forge (300)"), (19107, "Bloodseeker", "Quête « Héros des Foudrepique », Alterac")]),
"paladin": ("Paladin", "#D9619C", "paladin", "Tank (Protection)", "Justice", "Sentinel", [
 (250599, "Stalwart Helm", "Forge"), (275736, "Horn of Ve'han", "Quête « Work Well Done », Mont Hyjal"),
 (14552, "Stockade Pauldrons", "Butin du monde (lié quand équipé)"), (272411, "Arcanoweave Cloak", PIX),
 (226992, "Soulforge Chestguards", T05), (226985, "Soulforge Wristguards", T05), (226990, "Soulforge Handguards", T05),
 (250573, "Warder's Waistguard", "Forge"), (22753, "Sentinel's Lamellar Legguards", "Sentinelles d'Aile-argent, exalté"),
 (226974, "Soulforge Warboots", T05), (19325, "Don Julio's Band", "Garde Foudrepique / Clan Loup-de-givre, exalté"),
 (272409, "Ring of Awareness", PIX), (14557, "The Lion Horn of Stormwind", "Butin du monde (lié quand équipé)"),
 (272437, "Adaptive Combat Assistant", PIX), (22383, "Sageblade", "Forge (300)"),
 (19321, "The Immovable Object", "Garde Foudrepique / Clan Loup-de-givre, exalté"), (23203, "Libram of Fervor", "Butin du monde (lié quand équipé)")]),
"hunter": ("Chasseur", "#7FAE3E", "chasseur", "Dégâts (Précision)", "Wildstalker", "Warden", [
 (252605, "Black Dragonscale Helm", "Travail du cuir (300)"), (22340, "Pendant of Celerity", "Seigneur Valthalak, {pic-rochenoire|Pic Rochenoire}"),
 (271956, "Theramore Epaulets", "Troupe d'intervention de Theramore, exalté"), (13340, "Cape of the Black Baron", "Baron Rivendare, {stratholme|Stratholme}"),
 (252483, "Dawn Armor", "Travail du cuir (300)"), (22011, "Beastmaster's Bindings", T05),
 (15063, "Devilsaur Gauntlets", "Travail du cuir"), (272397, "Ranger's Belt", PIX),
 (15062, "Devilsaur Leggings", "Travail du cuir"), (13967, "Windreaver Greaves", "Kirtonos le Héraut, {scholomance|Scholomance}"),
 (19325, "Don Julio's Band", "Garde Foudrepique / Clan Loup-de-givre, exalté"), (272408, "Cutthroat's Signet", PIX),
 (13965, "Blackhand's Breadth", "Quête, {pic-rochenoire|Pic Rochenoire}"), (22321, "Heart of Wyrmthalak", "Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire inférieur}"),
 (250619, "Legionite Glaive", "Forge"), None, (13023, "Eaglehorn Long Bow", "Butin du monde (lié quand équipé)")]),
"rogue": ("Voleur", "#D4B82A", "voleur", "Dégâts (Combat)", "Grimstitch", "Sentinel", [
 (226829, "Darkmantle Cap", "Quête « Garder le meilleur pour la fin » (T0.5)"), (15411, "Mark of Fordring", "Quête « En rêves », Maleterres de l'Ouest"),
 (271955, "Theramore Pauldrons", "Troupe d'intervention de Theramore, exalté"), (272414, "Howler's Furs", PIX),
 (252483, "Dawn Armor", "Travail du cuir (300)"), (18375, "Bracers of the Eclipse", "Prince Tortheldrin, {hache-tripes|Hache-Tripes Ouest}"),
 (15063, "Devilsaur Gauntlets", "Travail du cuir"), (272395, "Assassin's Waistguard", PIX),
 (15062, "Devilsaur Leggings", "Travail du cuir"), (226831, "Darkmantle Footpads", "Quête « Les adieux d'Anthion » (T0.5)"),
 (19325, "Don Julio's Band", "Garde Foudrepique / Clan Loup-de-givre, exalté"), (272408, "Cutthroat's Signet", PIX),
 (22321, "Heart of Wyrmthalak", "Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire inférieur}"), (260205, "Highborne Research Tablet", "Quête « Your Final Reward », Azshara"),
 (1728, "Teebu's Blazing Longsword", "Butin du monde (lié quand équipé)"), (871, "Flurry Axe", "Butin du monde (lié quand équipé)"),
 (2100, "Precisely Calibrated Boomstick", "Butin du monde (lié quand équipé)")]),
"priest": ("Prêtre", "#9A9A9A", "pretre", "Soins (Sacré)", "Conviction", "Sentinel", [
 (226947, "Virtuous Crown", T05), (1443, "Jeweled Amulet of Cainwyn", "Butin du monde (lié quand équipé)"),
 (226951, "Virtuous Mantle", T05), (18510, "Hide of the Wild", "Travail du cuir (295)"),
 (14154, "Truefaith Vestments", "Couture (285)"), (226949, "Virtuous Bracers", "Quête « An Earnest Proposition » (T0.5)"),
 (226950, "Virtuous Mitts", T05), (272394, "Penitent's Cinch", PIX),
 (226946, "Virtuous Skirt", T05), (226952, "Virtuous Sandals", T05),
 (16058, "Fordring's Seal", "Quête « En rêves », Maleterres de l'Ouest"), (272407, "Blessed Band of Light", PIX),
 (272439, "Serenity Field", PIX), (18469, "Royal Seal of Eldre'Thalas", "Quête de classe, {hache-tripes|Hache-Tripes}"),
 (13360, "Gift of the Elven Magi", "Balnazzar, {stratholme|Stratholme}"), (15805, "Penelope's Rose", "Kirtonos le Héraut, {scholomance|Scholomance}"),
 (22254, "Wand of Eternal Light", "Coffre secret, {profondeurs-de-rochenoire|Profondeurs de Rochenoire}")]),
"shaman": ("Chaman", "#0070DD", "chaman", "Dégâts à distance (Élémentaire)", "Spiritcaller", "Harbinger", [
 (227002, "Coif of The Five Thunders", T05), (22403, "Nacreous Shell Necklace", "Maître canonnier Willey, {stratholme|Stratholme}"),
 (227003, "Pauldrons of The Five Thunders", T05), (272411, "Arcanoweave Cloak", PIX),
 (280057, "Robes of Dark Summons", "Diablaan l'Enfermeur, Repaire des Noiregueules"), (227001, "Bindings of The Five Thunders", "Quête « An Earnest Proposition » (T0.5)"),
 (227006, "Gauntlets of The Five Thunders", T05), (227008, "Cord of The Five Thunders", T05),
 (252486, "Ironfeather Leggings", "Travail du cuir"), (227007, "Slippers of The Five Thunders", T05),
 (272406, "Channeler's Ring", PIX), (22339, "Rune Band of Wizardry", "Seigneur Valthalak, {pic-rochenoire|Pic Rochenoire}"),
 (272438, "Weakness Analyzer", PIX), (18471, "Royal Seal of Eldre'Thalas", "Quête de classe, {hache-tripes|Hache-Tripes}"),
 (272856, "Premier Grand Marshal's Mageblade", "Marchand JcJ (Alliance ; Horde : Premier High Warlord's Spellblade)"), (19315, "Therazane's Touch", "Garde Foudrepique / Clan Loup-de-givre, exalté"),
 (23199, "Totem of the Storm", "Butin du monde (lié quand équipé)")]),
"mage": ("Mage", "#2BA9CC", "mage", "Dégâts (Givre)", "Manaflare", "Warden", [
 (226935, "Sorcerer's Crown", "Quête « Garder le meilleur pour la fin » (T0.5)"), (22403, "Nacreous Shell Necklace", "Maître canonnier Willey, {stratholme|Stratholme}"),
 (226936, "Sorcerer's Mantle", T05), (272411, "Arcanoweave Cloak", PIX),
 (14152, "Robe of the Archmage", "Couture (300)"), (226929, "Sorcerer's Bindings", "Quête « An Earnest Proposition » (T0.5)"),
 (226930, "Sorcerer's Gauntlets", T05), (18405, "Belt of the Archmage", "Couture (295)"),
 (226933, "Sorcerer's Leggings", T05), (226931, "Sorcerer's Sandals", T05),
 (272406, "Channeler's Ring", PIX), (12543, "Songstone of Ironforge", "Quête « La surprise de la princesse », {profondeurs-de-rochenoire|Profondeurs de Rochenoire}"),
 (13968, "Eye of the Beast", "Quête, {pic-rochenoire|Pic Rochenoire}"), (272438, "Weakness Analyzer", PIX),
 (944, "Elemental Mage Staff", "Butin du monde (lié quand équipé)"), None,
 (19108, "Wand of Biting Cold", "Quête « Héros des Foudrepique », Alterac")]),
"warlock": ("Démoniste", "#7072D6", "demoniste", "Dégâts (Destruction)", "Demonheart", "Harbinger", [
 (22267, "Spellweaver's Turban", "Général Drakkisath, {pic-rochenoire|Pic Rochenoire supérieur}"), (19426, "Orb of the Darkmoon", "Foire de Sombrelune (1200 bons)"),
 (19050, "Mantle of the Timbermaw", "Couture (290), Grumegueules révéré"), (272411, "Arcanoweave Cloak", PIX),
 (280057, "Robes of Dark Summons", "Diablaan l'Enfermeur, Repaire des Noiregueules"), (19595, "Dryad's Wrist Bindings", "Sentinelles d'Aile-argent / Voltigeurs Chanteguerre, exalté"),
 (14146, "Gloves of Spell Mastery", "Couture (295)"), (18405, "Belt of the Archmage", "Couture (295)"),
 (22752, "Sentinel's Silk Leggings", "Sentinelles d'Aile-argent, exalté (Horde : Voltigeurs Chanteguerre)"), (10247, "Master's Boots of Magic", "Butin du monde (lié quand équipé)"),
 (22339, "Rune Band of Wizardry", "Seigneur Valthalak, {pic-rochenoire|Pic Rochenoire}"), (272406, "Channeler's Ring", PIX),
 (272438, "Weakness Analyzer", PIX), (13968, "Eye of the Beast", "Quête, {pic-rochenoire|Pic Rochenoire}"),
 (22383, "Sageblade", "Forge (300)"), (19315, "Therazane's Touch", "Garde Foudrepique / Clan Loup-de-givre, exalté"),
 (13938, "Bonecreeper Stylus", "Sombre maître Gandling, {scholomance|Scholomance}")]),
"druid": ("Druide", "#E86E08", "druide", "Tank (Combat farouche, ours)", "Grovekeeper", "Warden", [
 (226801, "Feralheart Faceguard", T05), (19491, "Amulet of the Darkmoon", "Foire de Sombrelune (1200 bons)"),
 (226798, "Feralheart Pauldrons", T05), (272415, "Stalwart Cloak", PIX),
 (226804, "Feralheart Armor", T05), (226796, "Feralheart Wristguards", "Quête « An Earnest Proposition » (T0.5)"),
 (13258, "Slaghide Gauntlets", "Urok Hurleruine, {pic-rochenoire|Pic Rochenoire inférieur}"), (287040, "Dinosaur Hide Belt", "La terrasse du Façonneur (butin, lié quand équipé)"),
 (226799, "Feralheart Legguards", T05), (226803, "Feralheart Treads", T05),
 (15855, "Ring of Protection", "Quête « Hidden Treasures »"), (260216, "Ouroboros Ring", "Quête « Blackmaw Reclamation »"),
 (272437, "Adaptive Combat Assistant", PIX), (20071, "Talisman of Arathor", "Ligue d'Arathor"),
 (9449, "Manual Crowd Pummeler", "Broie-foule 9-60, {gnomeregan|Gnomeregan}"), None,
 (23198, "Idol of Brutality", "Magistrat Barthilas, {stratholme|Stratholme}")]),
}
# Ensembles Tier 1 : pièces dans l'ordre Tête, Épaules, Torse, Mains, Jambes, Pieds
TIER = {
 "warrior": ("Glory (Armes / Fureur)", ["Helm of Glory", "Shoulders of Glory", "Breastplate of Glory", "Gauntlets of Glory", "Legplates of Glory", "Greaves of Glory"]),
 "paladin": ("Justice (Protection)", ["Justice Greathelm", "Justice Pauldrons", "Justice Chestguard", "Justice Handguards", "Justice Legguards", "Justice Sabatons"]),
 "hunter": ("Wildstalker", ["Wildstalker's Helm", "Wildstalker's Spaulders", "Wildstalker's Breastplate", "Wildstalker's Gauntlets", "Wildstalker's Legguards", "Wildstalker's Greaves"]),
 "rogue": ("Grimstitch", ["Grimstitch Mask", "Grimstitch Spaulders", "Grimstitch Chestpiece", "Grimstitch Gloves", "Grimstitch Pants", "Grimstitch Boots"]),
 "priest": ("Conviction (Sacré / Discipline)", ["Halo of Conviction", "Pauldrons of Conviction", "Robes of Conviction", "Handguards of Conviction", "Leggings of Conviction", "Boots of Conviction"]),
 "shaman": ("Spiritcaller (Élémentaire)", ["Spiritcaller Headdress", "Spiritcaller Mantle", "Spiritcaller Embrace", "Spiritcaller Gloves", "Spiritcaller Kilt", "Spiritcaller Boots"]),
 "mage": ("Manaflare Regalia", ["Manaflare Crown", "Manaflare Mantle", "Manaflare Robes", "Manaflare Gloves", "Manaflare Pants", "Manaflare Boots"]),
 "warlock": ("Demonheart", ["Demonheart Skullcap", "Demonheart Spaulders", "Demonheart Robes", "Demonheart Gloves", "Demonheart Leggings", "Demonheart Boots"]),
 "druid": ("Grovekeeper (ours)", ["Grovekeeper Headdress", "Grovekeeper Spaulders", "Grovekeeper Armor", "Grovekeeper Gauntlets", "Grovekeeper Leggings", "Grovekeeper Treads"]),
}
TSLOT = [("Tête", "Helm", "Onyxia, Repaire d'Onyxia"), ("Épaules", "Pauldrons", "Kathris, Sommet d'Hyjal"),
         ("Torse", "Chestguard", "The Wild King, Sommet d'Hyjal"), ("Mains", "Gloves", "boss pas encore confirmé"),
         ("Jambes", "Leggings", "boss pas encore confirmé"), ("Pieds", "Boots", "Tracker Stillwind, Sommet d'Hyjal")]

QC = {2: "#1eff00", 3: "#0070dd", 4: "#a335ee", 5: "#ff8000"}
def src(s):
    s = e(s)
    return re.sub(r"\{([a-z-]+)\|([^}]+)\}", lambda m: f'<a href="donjon-{m.group(1)}.html">{m.group(2)}</a>', s)
def ilink(iid, en):
    return (f'<a href="https://www.wowhead.com/forever/fr/item={iid}" target="_blank" rel="noopener" data-wowhead="item={iid}&domain=fr.forever" '
            f'style="color:{QC.get(QUAL.get(iid, 3), "#0070dd")}">{e(FRI.get(iid, en))}</a>')
def slotbox(slot, it, alts=()):
    if not it: return f'<li class="bs empty"><span class="bs-s">{slot}</span><span class="bs-n">—</span></li>'
    iid, en, so = it
    al = "".join(f'<span class="bs-alt"><b>{n}</b> {ilink(i, n2)} <i>{src(s2)}</i></span>' for n, (i, n2, s2) in enumerate(alts, 2))
    return f'<li class="bs"><span class="bs-s">{slot}</span><span class="bs-n">{ilink(iid, en)}</span><span class="bs-src">{src(so)}</span>{al}</li>'

tabs = "".join(f'<button type="button" class="cbtn{" on" if i == 0 else ""}" data-c="{c}" style="--c:{d[1]}"><img src="images/icons/class_{c}.jpg" alt="">{d[0]}</button>' for i, (c, d) in enumerate(BIS.items()))
panels = ""
for i, (c, (nom, col, img, spec, _, grp, items)) in enumerate(BIS.items()):
    KEYS = ["tete", "cou", "epaules", "dos", "torse", "poignets", "mains", "taille", "jambes", "pieds", None, "doigts", None, "bijoux", "md", "mg", "dist"]
    two = items[14] and not items[15]
    if two: KEYS[14] = "dm"
    A = ALTS.get(c, {})
    mains = {it[0] for it in items if it}
    def alts(k): return [a for a in A.get(k, []) if a[0] not in mains][:2] if k else []
    sl = [[slot, it, alts(k)] for slot, it, k in zip(S, items, KEYS)]
    left = "".join(slotbox(*x) for x in sl[:8]); right = "".join(slotbox(*x) for x in sl[8:14]); bw = sl[14:]
    if two: bw[0][0] = "Deux mains"; del bw[1]
    if c == "paladin": bw[-1][0] = "Libram"
    if c == "shaman": bw[-1][0] = "Totem"
    if c == "druid": bw[-1][0] = "Idole"
    if c in ("priest", "mage", "warlock"): bw[-1][0] = "Baguette"
    bottom = "".join(slotbox(*x) for x in bw)
    tname, pieces = TIER[c]
    trows = "".join(f'<tr><td>{s}</td><td>{e(p)}</td><td>Corrupted {tok} of the {grp}</td><td>{e(b)}</td></tr>' for (s, tok, b), p in zip(TSLOT, pieces))
    panels += f'''<section class="bisp" id="bis-{c}" style="--c:{col}"{"" if i == 0 else " hidden"}>
  <h2>{nom} <span class="pp-lv">{e(spec)}</span></h2>
  <div class="bisd"><ul class="bcol">{left}</ul><div class="bfig"><img src="images/bis/{img}.webp" alt="{nom} (illustration)" loading="lazy"></div><ul class="bcol">{right}</ul></div>
  <ul class="bbot">{bottom}</ul>
  <h3 style="margin:18px 0 8px">Étape suivante : l'ensemble de raid Tier 1 « {e(tname)} »</h3>
  <div class="table-wrap"><table class="rtable"><thead><tr><th>Emplacement</th><th>Pièce</th><th>Jeton</th><th>Qui le lâche</th></tr></thead><tbody>{trows}</tbody></table></div>
</section>'''

body = f'''<main><div class="wrap">
<div class="crumbs"><a href="index.html">News</a> › Équipement › BiS niveau 60</div>
<h1 class="page-title">Meilleur équipement (BiS) niveau 60</h1>
<p class="page-lead">Pour chaque classe, la meilleure pièce à viser dans chaque emplacement avant le butin de raid : donjons, quêtes du Tier 0.5, réputations, marchand de Pix Xizzix et métiers. Puis, pour chaque classe, l'ensemble de raid Tier 1 et les boss qui le lâchent. Sous chaque objet, les <b>2e et 3e choix</b> si tu n'as pas encore le premier. Passe la souris sur un objet pour voir ses caractéristiques.</p>
<div class="info"><b>Mis à jour le 12 décembre 2026</b>, avec les listes des joueurs depuis le lancement : beaucoup de nouveaux objets de Forever (marchand <b>Pix Xizzix</b> dans la Vallée de Strangleronce, contre des <i>Tarnished Undermine Real</i>), les pièces du <a href="news-tier-0-5.html">Tier 0.5</a>, les réputations de Theramore et d'Alterac, et le <a href="donjon-hache-tripes.html">Hache-Tripes</a>. Les objets de raid arrivent dans la partie Tier 1 de chaque classe.</div>
<nav class="cls-tabs" id="bis-tabs">{tabs}</nav>
{panels}
<div class="info" style="margin-top:18px"><b>Comment marche le Tier 1 ?</b> Les boss des trois raids lâchent des <b>jetons corrompus</b>, partagés par trois groupes de classes : <b>Warden</b> (chasseur, mage, druide), <b>Harbinger</b> (guerrier, chaman, démoniste) et <b>Sentinel</b> (paladin, voleur, prêtre). Porte le jeton à <b>Loren Ravenlock</b>, au Mont Hyjal (68.6, 47.6, près du sommet, à côté de la boîte aux lettres de la tour), et fais sa petite quête dans un donjon du niveau 60 : Pic Rochenoire supérieur (tête), Stratholme (épaules), La terrasse du Façonneur (torse), Hache-Tripes Ouest (mains), Hache-Tripes Nord (jambes) et Scholomance (pieds). Tu reçois la pièce de ta classe et de ta spé. Les boss des gants et des jambières ne sont pas encore confirmés.</div>
<p class="small">Listes d'après les guides BiS de <a href="https://www.wowhead.com/forever/guides" target="_blank" rel="noopener">Wowhead</a> (une spécialisation par classe), recoupées avec <a href="https://kami-labs.fr/bis-list-wow-forever/" target="_blank" rel="noopener">Kami Labs</a> ; ensembles Tier 1 d'après Method et Conquest Capped. Noms français et caractéristiques dans les info-bulles Wowhead. Pour d'autres spécialisations, l'outil de Kami Labs compose la liste de chaque spé. Illustrations des classes : ForeverWoW.</p>
</div>'''
tpl = open("legacy.html", encoding="utf-8").read()
head = tpl[:tpl.index("<main>")]
head = re.sub(r"<title>.*?</title>", "<title>BiS niveau 60 : meilleur équipement par classe – ForeverWoW</title>", head)
head = re.sub(r'name="description" content=".*?"', 'name="description" content="Le meilleur équipement (BiS) du niveau 60 pour chaque classe de WoW Forever, mis à jour le 12 décembre : objets, où les obtenir, et ensembles de raid Tier 1."', head)
tail = re.sub(r'<script src="js/heritage\.js[^"]*"></script>\n?', '', tpl[tpl.index("</main>"):])
js = '''<script>document.getElementById("bis-tabs").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;
document.querySelectorAll("#bis-tabs button").forEach(x=>x.classList.toggle("on",x===b));
document.querySelectorAll(".bisp").forEach(p=>p.hidden=p.id!=="bis-"+b.dataset.c);history.replaceState(null,"","#"+b.dataset.c)});
const h=location.hash.slice(1);if(h){const b=document.querySelector(`#bis-tabs [data-c="${h}"]`);if(b)b.click()}</script>
<script>const whTooltips = {colorLinks: false, iconizeLinks: true, renameLinks: true, iconSize: "small"};</script>
<script src="https://wow.zamimg.com/js/tooltips.js"></script>
</body>'''
tail = tail.replace("</body>", js, 1)
open("bis.html", "w", encoding="utf-8").write(head + body + tail)
print("ok bis.html")
