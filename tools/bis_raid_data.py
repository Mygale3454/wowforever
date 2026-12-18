# BiS niveau 60 AVEC le butin de raid (Repaire d'Onyxia, Profondeurs des tertres, Sommet d'Hyjal).
# Seules les spés dont les guides ont déjà une vraie liste de raid sont ici ; les autres reprennent la liste hors raid.
# Sources : guides BiS Wowhead WoW Forever (11-13 déc. 2026) et Conquest Capped (14 déc. 2026).
# id 0 = objet dont le numéro n'est pas encore connu : lien vers la recherche Wowhead.
# Pour chaque emplacement, les objets donnés passent en premier ; le reste est complété avec la liste hors raid.
HS, BD, ONY = "Sommet d'Hyjal", "Profondeurs des tertres", "Repaire d'Onyxia"
def T1(boss): return "Jeton Tier 1, " + boss
TBC = "Raid (boss pas encore confirmé)"
CRAFT_HYJAL = "Métier (recette d'Aisarra Nightmeadow, Mont Hyjal)"
MANA = {"tete": (280455, "Manaflare Crown", T1("Onyxia, " + ONY)), "epaules": (280454, "Manaflare Mantle", T1("Kathris, " + HS)),
        "torse": (280450, "Manaflare Robes", T1("The Wild King, " + HS)), "mains": (280451, "Manaflare Gloves", CRAFT_HYJAL),
        "jambes": (280453, "Manaflare Pants", CRAFT_HYJAL), "pieds": (280452, "Manaflare Boots", T1("Tracker Stillwind, " + HS))}
ASTRAL = (278539, "Astral Veil", "Time-Lost Battalion, " + HS)
PRISM = (278304, "Prism of Duality", "Anara Chillwind, " + HS)
WAILS = (278226, "Wand of Forgotten Wails", "Old Gloomlurker, " + HS)
SORROW = (278667, "Sorrow's Reflection", "Well of Sorrow, " + BD)
KINGS = (278495, "King's Covenant", "The Wild King, " + HS)
BOUND = (278395, "Band of the Bound Wyrm", "Nythus the Dreambound, " + HS)
GLOOMRING = (278426, "Gloomrunner's Ring", "Old Gloomlurker, " + HS)
VIOLET = (278921, "Ring of Violet Diamonds", "Amethrax, " + BD)
WILDWEAVE = (278389, "Wildweave Pants", "Tracker Stillwind, " + HS)
MOONWAKE = (278210, "Moonwake Bands", "Bandalar, " + HS)
GRIMOIRE = (17067, "Ancient Cornerstone Grimoire", "Onyxia, " + ONY)
UNERRING = (278412, "Cloak of the Unerring", "Tracker Stillwind, " + HS)
HORNBOW = (278666, "Crystalstring Hornbow", "Chillhowl, " + BD)
SHATSTAR = (278303, "Shattering Star Girdle", "Anara Chillwind, " + HS)

RAID = {
 ("mage", "fire"): {
  "tete": [MANA["tete"], (278615, "Crown of the Hollow Queen", "Chillhowl, " + BD)],
  "cou": [(278546, "Shockseed Amulet", "Sylvestris Dusksong, " + HS), KINGS],
  "epaules": [MANA["epaules"], (278312, "Frozen Shoulderpads", "Elder Minderel, " + HS)],
  "dos": [ASTRAL, (17078, "Sapphiron Drape", "Onyxia, " + ONY)],
  "torse": [MANA["torse"], (278236, "Robe of Withered Boughs", "Ancient of Decay, " + HS)],
  "poignets": [(279047, "Black Court Bindings", "Onyxia, " + ONY), MOONWAKE],
  "mains": [MANA["mains"]],
  "taille": [(18405, "Belt of the Archmage", "Couture (295)"), (278659, "Webwoven Sash", "Khalith the Dreadspinner, " + BD)],
  "jambes": [WILDWEAVE, (278520, "Moonscribe Trousers", "Time-Lost Battalion, " + HS)],
  "pieds": [MANA["pieds"], (278254, "Footwraps of the Fallen Watch", "Time-Lost Battalion, " + HS)],
  "doigts": [(22339, "Rune Band of Wizardry", "Seigneur Valthalak, {pic-rochenoire|Pic Rochenoire}"), GLOOMRING, BOUND, VIOLET],
  "bijoux": [PRISM, (272438, "Weakness Analyzer", "Pix Xizzix, Vallée de Strangleronce"), (17064, "Shard of the Scale", "Onyxia, " + ONY)],
  "md": [(22383, "Sageblade", "Forge (maître fabricant d'épées)")], "mg": [GRIMOIRE],
  "dist": [WAILS, SORROW]},
 ("mage", "arcane"): {
  "tete": [MANA["tete"]], "cou": [KINGS], "epaules": [MANA["epaules"]], "dos": [ASTRAL], "torse": [MANA["torse"]],
  "poignets": [MOONWAKE], "mains": [MANA["mains"]], "taille": [(18405, "Belt of the Archmage", "Couture (295)")],
  "jambes": [WILDWEAVE], "pieds": [MANA["pieds"]],
  "doigts": [(272406, "Channeler's Ring", "Pix Xizzix, Vallée de Strangleronce"), BOUND],
  "bijoux": [(22268, "Draconic Infused Emblem", "Général Drakkisath, {pic-rochenoire|Pic Rochenoire}"), PRISM],
  "md": [(22383, "Sageblade", "Forge (maître fabricant d'épées)")], "mg": [GRIMOIRE], "dist": [WAILS, SORROW]},
 ("mage", "frost"): {
  "tete": [MANA["tete"]], "cou": [KINGS], "epaules": [MANA["epaules"]], "dos": [ASTRAL],
  "torse": [(14152, "Robe of the Archmage", "Couture (300)"), MANA["torse"]],
  "mains": [MANA["mains"]], "taille": [(278659, "Webwoven Sash", "Khalith the Dreadspinner, " + BD)],
  "jambes": [MANA["jambes"], WILDWEAVE], "pieds": [MANA["pieds"]],
  "doigts": [(272406, "Channeler's Ring", "Pix Xizzix, Vallée de Strangleronce"), BOUND],
  "bijoux": [(272438, "Weakness Analyzer", "Pix Xizzix, Vallée de Strangleronce"), PRISM],
  "dist": [WAILS, SORROW]},
 ("warrior", "arms"): {
  "tete": [(12640, "Lionheart Helm", "Forge"), (0, "Helm of Glory", T1("Onyxia, " + ONY))],
  "cou": [(18404, "Onyxia Tooth Pendant", "Quête « La tête d'Onyxia »"), (278271, "Seed of Unreason", "Ancient of Decay, " + HS)],
  "epaules": [(280903, "Shoulders of Glory", T1("Kathris, " + HS)), (278297, "Thundercrest Pauldrons", "Sylvestris Dusksong, " + HS)],
  "dos": [UNERRING, (18204, "Eskhandar's Pelt", "Chillhowl, " + BD)],
  "torse": [(278452, "Warplate of Burden", TBC), (278935, "Scarletfang Vest", "Khalith the Dreadspinner, " + BD)],
  "poignets": [(278322, "Bearclaw Bracers", "Elder Minderel, " + HS)],
  "mains": [(278239, "Grips of Fading Life", "Ancient of Decay, " + HS), (278537, "Great-Horn Gauntlets", "Sylvestris Dusksong, " + HS)],
  "taille": [SHATSTAR, (272403, "Valiant's Waistguard", "Pix Xizzix, Vallée de Strangleronce")],
  "jambes": [(278486, "Mortal King Legguards", TBC)],
  "pieds": [(280900, "Greaves of Glory", T1("Tracker Stillwind, " + HS))],
  "doigts": [GLOOMRING, (19325, "Don Julio's Band", "Garde Foudrepique / Clan Loup-de-givre, exalté")],
  "bijoux": [(13965, "Blackhand's Breadth", "Quête « La chute du général Drakkisath », {pic-rochenoire|Pic Rochenoire}"),
             (22321, "Heart of Wyrmthalak", "Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}")],
  "dm": [(278614, "Strataspike", "Amethrax, " + BD), (647, "Destiny", "Butin du monde (lié quand équipé)")],
  "dist": [HORNBOW]},
 ("warrior", "prot"): {
  "tete": [(0, "Greathelm of Glory", T1("Onyxia, " + ONY)), (278315, "Helm of the Unbreakable", "Elder Minderel, " + HS)],
  "cou": [(275736, "Horn of Ve'han", "Quête « Work Well Done », Mont Hyjal"), (278475, "Gorget of Remorse", "Nythus the Dreambound, " + HS)],
  "epaules": [(0, "Pauldrons of Glory", T1("Kathris, " + HS)), (278297, "Thundercrest Pauldrons", "Sylvestris Dusksong, " + HS)],
  "dos": [(18204, "Eskhandar's Pelt", "Chillhowl, " + BD), UNERRING],
  "torse": [(278207, "Ironoak Breastplate", "Bandalar, " + HS), (0, "Chestguard of Glory", T1("The Wild King, " + HS))],
  "poignets": [(278445, "Vambraces of Bound Spirit", "Kathris the Haunted, " + HS)],
  "mains": [(278418, "Suffocating Gauntlets", "Old Gloomlurker, " + HS), (279493, "Chillhowl's Dominion", "Chillhowl, " + BD)],
  "taille": [(278513, "Belt of Fallen Kingdoms", "Bandalar, " + HS), SHATSTAR],
  "jambes": [(0, "Legplates of Vigilance", "Jarien et Sothos, {stratholme|Stratholme}")],
  "pieds": [(0, "Sabatons of Glory", "Forge (lié quand équipé)"), (278439, "Monolith Sabatons", "Gharalis the Abyssal, " + HS)],
  "doigts": [(0, "Warden's Signet of Vigilance", "Les Guetteurs, exalté"), GLOOMRING, (278269, "Basaltus' Seal", "Time-Lost Battalion, " + HS)],
  "bijoux": [(278208, "Seed of Eternity", "Bandalar, " + HS), (0, "Defender's Grip Stabilizer", "Pix Xizzix, Vallée de Strangleronce")],
  "md": [(0, "Ironwood Blade", "Forge (plans des " + BD + ")")], "mg": [(278992, "Barrow Bastion", BD)],
  "dist": [(278260, "Wraithfang Knives", "Time-Lost Battalion, " + HS)]},
 ("warlock", "affli"): {
  "tete": [(279484, "Shawl of the Seventh Vision", "Ancient of Decay, " + HS)],
  "cou": [KINGS, (278504, "Gharalis' Nightmare", "Gharalis the Abyssal, " + HS)],
  "epaules": [(280882, "Demonheart Spaulders", T1("Kathris, " + HS)), (278441, "Dreamless Sky Epaulets", "Gharalis the Abyssal, " + HS)],
  "dos": [ASTRAL, (278215, "Drape of the Black Thorn", "Bandalar, " + HS)],
  "torse": [(14153, "Robe of the Void", "Couture (295), démonistes couturiers"), (278541, "Vest of Unshackled Beasts", "Elder Minderel, " + HS)],
  "poignets": [(19595, "Dryad's Wrist Bindings", "Sentinelles d'Aile-argent / Voltigeurs Chanteguerre, exalté"), MOONWAKE],
  "mains": [(280888, "Demonheart Gloves", CRAFT_HYJAL), (278413, "Mirewoven Mitts", "Old Gloomlurker, " + HS)],
  "jambes": [(279495, "Leggings of Overwhelming Power", "Well of Sorrow, " + BD)],
  "pieds": [(278463, "Shriekstep Slippers", "Kathris the Haunted, " + HS), (278501, "Blackthorne Boots", "Elder Minderel, " + HS)],
  "doigts": [BOUND, VIOLET, (18403, "Dragonslayer's Signet", "Onyxia, " + ONY)],
  "bijoux": [PRISM],
  "dm": [(278229, "Soulrip Staff", "Kathris the Haunted, " + HS)],
  "dist": [WAILS, SORROW]},
}
# --- Listes tirées des préréglages du simulateur WoWSims Forever (github.com/wowsims/forever, 16 déc. 2026) ---
RAID[("hunter", "mm")] = {
  "tete": [(252605, 'Black Dragonscale Helm', 'Travail du cuir (300)')],
  "cou": [(278271, 'Seed of Unreason', "Ancient of Decay, " + HS)],
  "epaules": [(280897, "Wildstalker's Spaulders", T1("Kathris, " + HS))],
  "dos": [(278259, 'Phantom Commander Cloak', "Vaelorian, " + HS)],
  "torse": [(280896, "Wildstalker's Breastplate", T1("The Wild King, " + HS))],
  "poignets": [(278499, 'Kindred Bands', "Sylvestris Dusksong, " + HS)],
  "mains": [(278205, 'Longwatch Handguards', "Bandalar, " + HS)],
  "taille": [(278308, 'Moonsplitter Cord', "Anara Chillwind, " + HS)],
  "jambes": [(278436, 'Leggings of Borrowed Flesh', "Gharalis the Abyssal, " + HS)],
  "pieds": [(280894, "Wildstalker's Greaves", T1("Tracker Stillwind, " + HS))],
  "doigts": [(278433, 'Loop of Lingering Echoes', "Gharalis the Abyssal, " + HS), (19325, "Don Julio's Band", 'Garde Foudrepique / Clan Loup-de-givre, exalté')],
  "bijoux": [(22321, 'Heart of Wyrmthalak', 'Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}'), (13965, "Blackhand's Breadth", 'Quête « La chute du général Drakkisath », {pic-rochenoire|Pic Rochenoire}')],
  "dm": [(278614, 'Strataspike', "Amethrax, " + BD)],
  "dist": [(278666, 'Crystalstring Hornbow', "Chillhowl, " + BD)],
}
RAID[("hunter", "bm")] = {
  "tete": [(252605, 'Black Dragonscale Helm', 'Travail du cuir (300)')],
  "cou": [(278271, 'Seed of Unreason', "Ancient of Decay, " + HS)],
  "epaules": [(280897, "Wildstalker's Spaulders", T1("Kathris, " + HS))],
  "dos": [(278962, 'Omenfur Pelt', "Elder Tangleclaw, " + BD)],
  "torse": [(252483, 'Dawn Armor', 'Travail du cuir (300)')],
  "poignets": [(278499, 'Kindred Bands', "Sylvestris Dusksong, " + HS)],
  "mains": [(278205, 'Longwatch Handguards', "Bandalar, " + HS)],
  "taille": [(278308, 'Moonsplitter Cord', "Anara Chillwind, " + HS)],
  "jambes": [(278436, 'Leggings of Borrowed Flesh', "Gharalis the Abyssal, " + HS)],
  "pieds": [(280894, "Wildstalker's Greaves", T1("Tracker Stillwind, " + HS))],
  "doigts": [(278433, 'Loop of Lingering Echoes', "Gharalis the Abyssal, " + HS), (19325, "Don Julio's Band", 'Garde Foudrepique / Clan Loup-de-givre, exalté')],
  "bijoux": [(13965, "Blackhand's Breadth", 'Quête « La chute du général Drakkisath », {pic-rochenoire|Pic Rochenoire}'), (22321, 'Heart of Wyrmthalak', 'Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}')],
  "dm": [(278669, 'Blackmaw Chopper', "Elder Tangleclaw, " + BD)],
  "dist": [(278219, 'Featherstorm Longbow', "Sylvestris Dusksong, " + HS)],
}
RAID[("hunter", "surv")] = {
  "tete": [(278488, 'Thaloruun, Crown of the Wild King', "The Wild King, " + HS + " (objet rare, ~3 %)")],
  "cou": [(18205, "Eskhandar's Collar", "Onyxia, " + ONY)],
  "epaules": [(280897, "Wildstalker's Spaulders", T1("Kathris, " + HS))],
  "dos": [(18204, "Eskhandar's Pelt", "Chillhowl, " + BD)],
  "torse": [(278935, 'Scarletfang Vest', "Khalith the Dreadspinner, " + BD)],
  "poignets": [(278499, 'Kindred Bands', "Sylvestris Dusksong, " + HS)],
  "mains": [(278205, 'Longwatch Handguards', "Bandalar, " + HS)],
  "taille": [(278308, 'Moonsplitter Cord', "Anara Chillwind, " + HS)],
  "jambes": [(278436, 'Leggings of Borrowed Flesh', "Gharalis the Abyssal, " + HS)],
  "pieds": [(280894, "Wildstalker's Greaves", T1("Tracker Stillwind, " + HS))],
  "doigts": [(278433, 'Loop of Lingering Echoes', "Gharalis the Abyssal, " + HS), (19325, "Don Julio's Band", 'Garde Foudrepique / Clan Loup-de-givre, exalté')],
  "bijoux": [(22321, 'Heart of Wyrmthalak', 'Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}'), (19289, "Darkmoon Card: Maelstrom", "Foire de Sombrelune (Jeu des Élémentaires)")],
  "md": [(17068, 'Deathbringer', "Onyxia, " + ONY)],
  "mg": [(18202, "Eskhandar's Left Claw", "Bandalar, " + HS)],
  "dist": [(278666, 'Crystalstring Hornbow', "Chillhowl, " + BD)],
}
RAID[("paladin", "ret")] = {
  "tete": [(278488, 'Thaloruun, Crown of the Wild King', "The Wild King, " + HS + " (objet rare, ~3 %)")],
  "cou": [(278475, 'Gorget of Remorse', "Nythus the Dreambound, " + HS)],
  "epaules": [(280929, 'Justice Spaulders', T1("Kathris, " + HS))],
  "dos": [(278446, 'Cloak of the Verdant Conclave', "Butin, " + HS)],
  "torse": [(280928, 'Justice Breastplate', T1("The Wild King, " + HS))],
  "poignets": [(280211, 'Bracers of Borrowed Power', TBC)],
  "mains": [(280925, 'Justice Gauntlets', CRAFT_HYJAL)],
  "taille": [(278308, 'Moonsplitter Cord', "Anara Chillwind, " + HS)],
  "jambes": [(280927, 'Justice Leggings', CRAFT_HYJAL)],
  "pieds": [(280926, 'Justice Greaves', T1("Tracker Stillwind, " + HS))],
  "doigts": [(278311, 'Ring of Last Light', "Anara Chillwind, " + HS), (278921, 'Ring of Violet Diamonds', "Amethrax, " + BD)],
  "bijoux": [(22321, 'Heart of Wyrmthalak', 'Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}'), (270275, "Cleansed Vilebranch Medallion", "Quête « Saving Sharpbeak », Les Hinterlands")],
  "dm": [(278217, "Wyr'raendor, the Rotcleaver", "Ancient of Decay, " + HS)],
  "dist": [(23203, 'Libram of Fervor', "Butin du monde (lié quand équipé)")],
}


# --- Listes tirées des préréglages du simulateur WoWSims Forever (mise à jour du 17 déc. 2026 : voleurs et guerrier Fureur) ---
RAID[("rogue", "sub")] = {
  "tete": [(278488, 'Thaloruun, Crown of the Wild King', "The Wild King, " + HS + " (objet rare, ~3 %)")],
  "cou": [(18205, "Eskhandar's Collar", "Onyxia, " + ONY)],
  "epaules": [(280876, 'Grimstitch Spaulders', T1("Kathris, " + HS))],
  "dos": [(18204, "Eskhandar's Pelt", "Chillhowl, " + BD)],
  "torse": [(280879, 'Grimstitch Chestpiece', T1("The Wild King, " + HS))],
  "poignets": [(278977, 'Nightwarden Bindings', "Sonya Darkhallow, " + BD)],
  "mains": [(280875, 'Grimstitch Gloves', CRAFT_HYJAL)],
  "taille": [(278308, 'Moonsplitter Cord', "Anara Chillwind, " + HS)],
  "jambes": [(280872, 'Grimstitch Pants', CRAFT_HYJAL)],
  "pieds": [(280878, 'Grimstitch Boots', T1("Tracker Stillwind, " + HS))],
  "doigts": [(280212, 'Band of Fallen Ambition', "Butin, " + BD), (278945, 'The Uncertain Circle', "Butin, " + BD)],
  "bijoux": [(22321, 'Heart of Wyrmthalak', 'Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}')],
  "md": [(17068, 'Deathbringer', "Onyxia, " + ONY)],
  "mg": [(18202, "Eskhandar's Left Claw", "Bandalar, " + HS)],
  "dist": [(278260, 'Wraithfang Knives', "Vaelorian, " + HS)],
}
RAID[("rogue", "combat")] = {
  "tete": [(278488, 'Thaloruun, Crown of the Wild King', "The Wild King, " + HS + " (objet rare, ~3 %)")],
  "cou": [(18205, "Eskhandar's Collar", "Onyxia, " + ONY)],
  "epaules": [(280876, 'Grimstitch Spaulders', T1("Kathris, " + HS))],
  "dos": [(18204, "Eskhandar's Pelt", "Chillhowl, " + BD)],
  "torse": [(280879, 'Grimstitch Chestpiece', T1("The Wild King, " + HS))],
  "poignets": [(278977, 'Nightwarden Bindings', "Sonya Darkhallow, " + BD)],
  "mains": [(280875, 'Grimstitch Gloves', CRAFT_HYJAL)],
  "taille": [(278308, 'Moonsplitter Cord', "Anara Chillwind, " + HS)],
  "jambes": [(280872, 'Grimstitch Pants', CRAFT_HYJAL)],
  "pieds": [(280878, 'Grimstitch Boots', T1("Tracker Stillwind, " + HS))],
  "doigts": [(280212, 'Band of Fallen Ambition', "Butin, " + BD), (278945, 'The Uncertain Circle', "Butin, " + BD)],
  "bijoux": [(22321, 'Heart of Wyrmthalak', 'Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}')],
  "md": [(278218, 'Rumination', "Vaelorian, " + HS)],
  "mg": [(18202, "Eskhandar's Left Claw", "Bandalar, " + HS)],
  "dist": [(278260, 'Wraithfang Knives', "Vaelorian, " + HS)],
}
RAID[("rogue", "assa")] = {
  "tete": [(278488, 'Thaloruun, Crown of the Wild King', "The Wild King, " + HS + " (objet rare, ~3 %)")],
  "cou": [(279498, 'Locket of Forbidden Love', "Ravus et Darlissa, " + BD)],
  "epaules": [(280876, 'Grimstitch Spaulders', T1("Kathris, " + HS))],
  "dos": [(18204, "Eskhandar's Pelt", "Chillhowl, " + BD)],
  "torse": [(280879, 'Grimstitch Chestpiece', T1("The Wild King, " + HS))],
  "poignets": [(278977, 'Nightwarden Bindings', "Sonya Darkhallow, " + BD)],
  "mains": [(280875, 'Grimstitch Gloves', CRAFT_HYJAL)],
  "taille": [(278308, 'Moonsplitter Cord', "Anara Chillwind, " + HS)],
  "jambes": [(280872, 'Grimstitch Pants', CRAFT_HYJAL)],
  "pieds": [(280878, 'Grimstitch Boots', T1("Tracker Stillwind, " + HS))],
  "doigts": [(280212, 'Band of Fallen Ambition', "Butin, " + BD), (278945, 'The Uncertain Circle', "Butin, " + BD)],
  "bijoux": [(22321, 'Heart of Wyrmthalak', 'Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}')],
  "md": [(278461, "Secare'alas, Edge of Shattering Skies", "Butin de raid (boss à confirmer)")],
  "mg": [(12590, 'Felstriker', 'Chef de guerre Rend Blackhand, {pic-rochenoire|Pic Rochenoire}')],
  "dist": [(278260, 'Wraithfang Knives', "Vaelorian, " + HS)],
}
RAID[("warrior", "fury")] = {
  "tete": [(278488, 'Thaloruun, Crown of the Wild King', "The Wild King, " + HS + " (objet rare, ~3 %)")],
  "cou": [(279498, 'Locket of Forbidden Love', "Ravus et Darlissa, " + BD)],
  "epaules": [(280903, 'Shoulders of Glory', T1("Kathris, " + HS))],
  "dos": [(278412, 'Cloak of the Unerring', "Tracker Stillwind, " + HS)],
  "torse": [(278452, 'Warplate of Burden', "Butin, " + HS)],
  "poignets": [(278977, 'Nightwarden Bindings', "Sonya Darkhallow, " + BD)],
  "mains": [(278537, 'Great-Horn Gauntlets', "Sylvestris Dusksong, " + HS)],
  "taille": [(278308, 'Moonsplitter Cord', "Anara Chillwind, " + HS)],
  "jambes": [(278486, 'Mortal King Legguards', "Butin, " + HS)],
  "pieds": [(280900, 'Greaves of Glory', T1("Tracker Stillwind, " + HS))],
  "doigts": [(278311, 'Ring of Last Light', "Anara Chillwind, " + HS), (280212, 'Band of Fallen Ambition', "Butin, " + BD)],
  "bijoux": [(11815, 'Hand of Justice', 'Empereur Dagran Thaurissan, {profondeurs-de-rochenoire|Profondeurs de Rochenoire}'), (22321, 'Heart of Wyrmthalak', 'Seigneur Wyrmthalak, {pic-rochenoire|Pic Rochenoire}')],
  "md": [(17068, 'Deathbringer', "Onyxia, " + ONY)],
  "mg": [(278218, 'Rumination', "Vaelorian, " + HS)],
  "dist": [(278666, 'Crystalstring Hornbow', "Chillhowl, " + BD)],
  "dm": [(278217, "Wyr'raendor, the Rotcleaver", "Ancient of Decay, " + HS)],
}


# --- Mages : ensembles de raid « finalisés » par WoWSims Forever le 18 déc. 2026 (mis en 1er choix ;
#     les anciens choix des guides passent en alternatives) ---
WILD = "The Wild King, " + HS
DARK = (278981, "Signet of Darkhallow", "Sonya Darkhallow, " + BD)
WARDEN = (275982, "Warden's Signet of Brilliance", "Les Guetteurs, exalté")
UNMADE = (280208, "Bracers of the Unmade King", WILD)
DRAPE = (278270, "Decayer's Drape", "Ancient of Decay, " + HS)
MOONSCRIBE = (278520, "Moonscribe Trousers", "Time-Lost Battalion, " + HS)
SOULRIP = (278229, "Soulrip Staff", "Kathris, " + HS)
MAGE_WS = {
 "arcane": {"cou": [KINGS], "dos": [DRAPE], "poignets": [UNMADE], "jambes": [MOONSCRIBE],
            "doigts": [DARK, BOUND], "bijoux": [(272438, "Weakness Analyzer", "Pix Xizzix, Vallée de Strangleronce"), (278304, "Prism of Duality", "Anara Chillwind, " + HS)],
            "dm": [SOULRIP]},
 "fire": {"cou": [KINGS], "dos": [DRAPE], "poignets": [(279047, "Black Court Bindings", "Onyxia, " + ONY)], "jambes": [MOONSCRIBE],
          "doigts": [DARK, WARDEN], "bijoux": [(272438, "Weakness Analyzer", "Pix Xizzix, Vallée de Strangleronce"), (278304, "Prism of Duality", "Anara Chillwind, " + HS)],
          "dm": [SOULRIP]},
 "frost": {"cou": [(278546, "Shockseed Amulet", "Sylvestris Dusksong, " + HS)], "dos": [(280205, "Cloak of Wild Majesty", WILD)],
           "poignets": [UNMADE], "taille": [(18405, "Belt of the Archmage", "Couture (295)")],
           "doigts": [WARDEN, DARK], "md": [(228166, "Key to the Kingdom", "Onyxia, " + ONY)]},
}
for _s, _new in MAGE_WS.items():
    _r = RAID[("mage", _s)]
    for _k, _items in _new.items():
        _old = [x for x in _r.get(_k, []) if x[0] not in {i[0] for i in _items}]
        _r[_k] = list(_items) + _old

SOURCES = {("mage", "fire"): "simulateur WoWSims, 18 déc., et Conquest Capped", ("mage", "arcane"): "simulateur WoWSims, 18 déc., et Wowhead", ("mage", "frost"): "simulateur WoWSims, 18 déc., et Wowhead",
           ("warrior", "arms"): "Wowhead, 13 déc. et Conquest Capped, 14 déc.", ("warrior", "prot"): "Conquest Capped, 14 déc.",
           ("warlock", "affli"): "Wowhead, 14 déc.",
           ("hunter", "mm"): "simulateur WoWSims, 16 déc. (tir entre les coups)", ("hunter", "bm"): "simulateur WoWSims, 16 déc. (tir à l'arrêt)",
           ("hunter", "surv"): "simulateur WoWSims, 16 déc. (mêlée)",
           ("rogue", "sub"): "simulateur WoWSims, 17 déc.", ("rogue", "combat"): "simulateur WoWSims, 17 déc.", ("rogue", "assa"): "simulateur WoWSims, 17 déc.", ("warrior", "fury"): "simulateur WoWSims, 17 déc.", ("paladin", "ret"): "simulateur WoWSims, 16 déc."}

def merge(c, s, pre):
    r = RAID.get((c, s))
    if not r: return pre, False
    out = {}
    for k in set(pre) | set(r):
        if k.startswith("_"): continue
        n = 4 if k in ("doigts", "bijoux") else 3
        lst = list(r.get(k, []))
        ids = {i for i, _, _ in lst if i}; names = {en for _, en, _ in lst}
        for it in pre.get(k, []):
            if len(lst) >= n: break
            if it[0] not in ids and it[1] not in names: lst.append(it)
        out[k] = lst
    out["_main"] = "dm" if "dm" in r else ("md" if "md" in r else pre.get("_main", "dm" if "dm" in pre else "md"))
    return out, True
