# Choix du simulateur WoWSims Forever (préréglages github.com/wowsims/forever, 16 déc. 2026) absents de nos listes hors raid.
# Ajoutés en 2e choix (on garde le 1er choix des guides). Le paladin et le prêtre Sacré ne sont pas concernés (préréglages de test).
T05 = "Quêtes du Tier 0.5"
WS = {
 ("warrior", "arms"): {
  "pieds": [(226857, 'Battleboots of Heroism', 'Quêtes du Tier 0.5')],
 },
 ("warrior", "prot"): {
  "cou": [(275736, "Horn of Ve'han", 'Quête « Work Well Done », Mont Hyjal')],
 },
 ("paladin", "prot"): {
  "taille": [(226986, 'Soulforge Waistguard', T05)],
  "pieds": [(287033, "Furbolg Berserker's Boots", 'Repaire des Noiregueules')],
  "doigts": [(22339, 'Rune Band of Wizardry', 'Seigneur Valthalak, {pic-rochenoire|Pic Rochenoire}')],
 },
 ("hunter", "mm"): {
  "epaules": [(272640, 'Premier Chain Shoulders', "Source pas encore confirmée")],
  "pieds": [(272496, 'Premier Chain Boots', "Source pas encore confirmée")],
  "dm": [(12784, 'Arcanite Reaper', 'Forge')],
 },
 ("hunter", "bm"): {
  "cou": [(22340, 'Pendant of Celerity', 'Seigneur Valthalak, {pic-rochenoire|Pic Rochenoire}')],
  "epaules": [(18686, 'Bone Golem Shoulders', 'Cliquettripes, {scholomance|Scholomance}')],
  "poignets": [(226885, "Beastmaster's Bindings", 'Quête « An Earnest Proposition » (T0.5)')],
  "pieds": [(13967, 'Windreaver Greaves', 'Kirtonos le Héraut, {scholomance|Scholomance}')],
 },
 ("hunter", "surv"): {
  "epaules": [(18686, 'Bone Golem Shoulders', 'Cliquettripes, {scholomance|Scholomance}')],
  "jambes": [(15062, 'Devilsaur Leggings', 'Travail du cuir')],
  "pieds": [(226881, "Beastmaster's Treads", 'Quêtes du Tier 0.5')],
  "dist": [(18323, "Satyr's Bow", 'Zevrim Thornhoof, {hache-tripes|Hache-Tripes}')],
 },
 ("rogue", "combat"): {
  "epaules": [(226826, 'Darkmantle Spaulders', T05)],
 },
 ("rogue", "assa"): {
  "epaules": [(15058, 'Stormshroud Shoulders', 'Travail du cuir')],
  "torse": [(15056, 'Stormshroud Armor', 'Travail du cuir')],
 },
 ("rogue", "sub"): {
  "epaules": [(226826, 'Darkmantle Spaulders', T05)],
 },
 ("shaman", "ele"): {
 },
 ("warlock", "destro"): {
  "cou": [(22403, 'Nacreous Shell Necklace', 'Maître canonnier Willey, {stratholme|Stratholme}')],
  "epaules": [(18681, 'Burial Shawl', 'Boss de {scholomance|Scholomance}')],
  "poignets": [(18497, 'Sublime Wristguards', 'Gardes de {hache-tripes|Hache-Tripes}')],
  "jambes": [(13170, 'Skyshroud Leggings', 'Généralissime Omokk, {pic-rochenoire|Pic Rochenoire}')],
  "pieds": [(11822, 'Omnicast Boots', 'Seigneur golem Argelmach, {profondeurs-de-rochenoire|Profondeurs de Rochenoire}')],
 },
 ("warlock", "affli"): {
  "epaules": [(18681, 'Burial Shawl', 'Boss de {scholomance|Scholomance}')],
  "poignets": [(18497, 'Sublime Wristguards', 'Gardes de {hache-tripes|Hache-Tripes}')],
  "doigts": [(22433, "Don Mauricio's Band of Domination", 'Sombre maître Gandling, {scholomance|Scholomance}'), (12545, 'Eye of Orgrimmar', "Quête « La princesse sauvée ? », {profondeurs-de-rochenoire|Profondeurs de Rochenoire} (Horde)")],
 },
 ("warlock", "demo"): {
  "epaules": [(18681, 'Burial Shawl', 'Boss de {scholomance|Scholomance}')],
  "poignets": [(18497, 'Sublime Wristguards', 'Gardes de {hache-tripes|Hache-Tripes}')],
  "jambes": [(226910, 'Deathmist Leggings', T05)],
  "doigts": [(22339, 'Rune Band of Wizardry', 'Seigneur Valthalak, {pic-rochenoire|Pic Rochenoire}')],
 },
 ("druid", "bear"): {
  "taille": [(226797, 'Feralheart Waistguard', T05)],
 },
 ("druid", "cat"): {
  "epaules": [(226790, 'Feralheart Epaulets', T05)],
  "poignets": [(226788, 'Feralheart Bands', T05)],
  "pieds": [(226794, 'Feralheart Walkers', T05)],
 },
}

def add_ws(c, s, d):
    """Insère les choix WoWSims en 2e position, sans dépasser 3 objets (4 pour anneaux et bijoux)."""
    w = WS.get((c, s))
    if not w: return d
    d = {k: list(v) for k, v in d.items()}
    for k, lst in w.items():
        cur = d.setdefault(k, [])
        n = 4 if k in ("doigts", "bijoux") else 3
        for it in lst:
            if any(x[0] == it[0] for x in cur): continue
            pos = 2 if k in ("doigts", "bijoux") else 1
            cur.insert(min(pos, len(cur)), it)
            del cur[n:]
    return d
