# Génère tools/bis_extra.py : des choix supplémentaires (jusqu'à 5 par emplacement) pour les pages BiS,
# classés avec les poids de caractéristiques (EP) du simulateur WoWSims Forever.
# Usage : python3 tools/bis_fill_gen.py <chemin de wowsims/forever> <base sqlite (noms FR)>
# Les poids viennent des préréglages WoWSims (ui/specs/*/presets.ts) ; pour les spés sans poids publiés
# (mages, démonistes, paladins Sacré et Protection, soigneurs druide et chaman) ils sont estimés à la main.
import json, sys, sqlite3, collections, re, os
sys.path.insert(0, os.path.dirname(__file__))
import bis_data as B
import bis_raid_data as R
from bis_wowsims import add_ws

WS, DBP = sys.argv[1], sys.argv[2]
db = json.load(open(os.path.join(WS, "assets/database/db.json")))
IT = {i["id"]: i for i in db["items"]}
NPC = {n["id"]: n for n in db["npcs"]}
ZEN = {z["id"]: z["name"] for z in db["zones"]}
FAC = {f["id"]: f["name"] for f in db["factions"]}
con = sqlite3.connect(DBP)
FR = collections.defaultdict(dict)
for t, i, n in con.execute("select entity_type, id, name from l10n where locale='frFR'"):
    FR[t][i] = n
QUAL = {i: q for i, q in con.execute("select id, quality from m_item") if q is not None}  # qualité réelle dans le client Forever

S = dict(Str=0, Agi=1, Sta=2, Int=3, Heal=4, SP=5, Arc=6, Fire=7, Frost=8, Holy=9, Nat=10, Sha=11, Pierce=12, Spi=13,
         AP=14, RAP=15, FAP=16, Hit=17, Crit=18, Haste=19, ArP=20, Exp=21, Def=22, BlockR=23, BlockV=24, Dodge=25,
         Parry=26, Armor=27, BonusArmor=28, MP5=31, HP5=39)
def W(**kw): return kw
# poids : clés = abréviations ci-dessus, MH/OH/RNG = DPS des armes
EP = {
 ("warrior", "fury"): W(Str=2.2, Agi=1.7, AP=1, ArP=.39, Hit=1.69, Haste=1.76, Crit=2.26, Exp=2.35, MH=12.59, OH=2.66),
 ("warrior", "arms"): W(Str=2.2, Agi=1.76, AP=1, ArP=.46, Hit=5.03, Haste=1.29, Crit=2.32, Exp=1.57, MH=16.71),
 ("warrior", "prot"): W(Sta=1.15, HP5=.07, Str=.63, Agi=.58, AP=.27, Crit=.43, Haste=.26, Exp=2.06, ArP=.11, Def=.41, BlockV=.8, Dodge=.11, Parry=.13, Armor=.07, BonusArmor=.07, MH=1.38),
 ("paladin", "holy"): W(Heal=1, Int=.5, Crit=.6, MP5=.7, Spi=.1, Haste=.3),
 ("paladin", "prot"): W(Sta=1.1, Str=.5, Agi=.45, AP=.2, Def=.6, BlockV=.6, Dodge=.15, Parry=.12, Armor=.07, BonusArmor=.07, SP=.45, Holy=.45, Int=.15, Hit=.5, Exp=1.5, MH=1.2),
 ("paladin", "ret"): W(Str=2.4, Agi=1.91, Int=1.48, SP=1.95, Holy=1.59, Pierce=.66, AP=1, Hit=7.76, Crit=2.74, Haste=3.53, ArP=.23, Exp=5.45, MH=14.14),
 ("hunter", "mm"): W(Agi=1, Str=.22, Int=.44, Spi=.03, AP=.2, RAP=.19, ArP=.14, Hit=1.43, Crit=.83, Haste=.52, Exp=.64, MP5=.1, MH=2.93, RNG=1.63),
 ("hunter", "bm"): W(Agi=1, Int=.81, Spi=.21, RAP=.34, ArP=.12, Hit=1.32, Crit=.87, Haste=.71, MP5=.66, RNG=3.29),
 ("hunter", "surv"): W(Agi=1, Str=.38, Int=.69, AP=.34, RAP=.14, ArP=.15, Hit=2.32, Crit=1.13, Haste=.83, Exp=1.84, MP5=.22, MH=4.5, OH=1.08, RNG=.23),
 ("rogue", "combat"): W(Agi=1.96, Str=1.1, Crit=1.7, Haste=1.72, Hit=2.42, Exp=2.55, ArP=.41, AP=1, MH=10.57, OH=2.93),
 ("rogue", "assa"): W(Agi=2.06, Str=1.1, Crit=2.02, Haste=1.93, Hit=2.8, Exp=2.77, ArP=.4, AP=1, MH=8.44, OH=4.16),
 ("rogue", "sub"): W(Agi=1.93, Str=1.1, Crit=1.63, Haste=1.43, Hit=2.12, Exp=2.42, ArP=.33, AP=1, MH=10.47, OH=2.27),
 ("priest", "holy"): W(Heal=1, Crit=.23, Haste=.48, Int=.3, Spi=.25, MP5=.6),
 ("priest", "disc"): W(Heal=1, Crit=.48, Haste=.1, Int=.2, Spi=.1, MP5=.19),
 ("priest", "shadow"): W(Int=.26, SP=1, Sha=1, Pierce=2.49, Hit=1.2, Crit=.99),
 ("shaman", "ele"): W(Int=.19, Spi=.02, SP=1, Fire=.31, Nat=.69, Pierce=1.81, Hit=1.18, Crit=.61, Haste=1.23, MP5=.04),
 ("shaman", "enh"): W(Str=2.2, Agi=1.54, Int=2.21, Spi=.28, AP=1, Hit=7.7, Crit=2.91, Haste=2.52, Exp=5.02, ArP=.39, SP=1.38, Fire=.69, Nat=.69, Pierce=3.09, MH=14.44),
 ("shaman", "resto"): W(Heal=1, Int=.45, MP5=.7, Crit=.4, Haste=.4, Spi=.1),
 ("mage", "frost"): W(SP=1, Frost=1, Int=.2, Hit=1.2, Crit=.75, Haste=.9),
 ("mage", "fire"): W(SP=1, Fire=1, Int=.25, Hit=1.2, Crit=.8, Haste=.9, Pierce=.5),
 ("mage", "arcane"): W(SP=1, Arc=1, Int=.45, Spi=.1, Hit=1.2, Crit=.7, Haste=1, MP5=.2),
 ("warlock", "destro"): W(SP=1, Sha=.9, Fire=.3, Int=.15, Hit=1.2, Crit=.8, Haste=.9),
 ("warlock", "affli"): W(SP=1, Sha=1, Int=.15, Hit=1.3, Crit=.4, Haste=.9, Pierce=1),
 ("warlock", "demo"): W(SP=1, Sha=.9, Fire=.3, Int=.15, Sta=.05, Hit=1.1, Crit=.6, Haste=.8),
 ("druid", "bear"): W(Str=.46, Agi=.44, Sta=1.11, AP=.21, Hit=.73, Crit=.35, Haste=.15, ArP=.07, Exp=2.15, Def=1.87, Dodge=.22, Armor=.2, BonusArmor=.2, HP5=.05, FAP=.21),
 ("druid", "cat"): W(Str=.6, Agi=.68, Int=.05, Spi=.02, AP=.24, Hit=.58, Crit=.53, Haste=.21, ArP=.08, Exp=.55, MP5=.07, FAP=.24),
 ("druid", "balance"): W(Int=.23, Spi=.02, SP=1, Arc=.62, Nat=.38, Hit=1.15, Crit=.72, Haste=1, MP5=.08),
 ("druid", "resto"): W(Heal=1, Int=.35, Spi=.45, MP5=.5, Crit=.2, Haste=.4),
}
CID = dict(warrior=1, paladin=2, hunter=3, rogue=4, priest=5, shaman=7, mage=8, warlock=9, druid=11)
ROLE = {}
for k in EP:
    c, s = k
    if s in ("prot", "bear"): ROLE[k] = "tank"
    elif s in ("holy", "disc", "resto"): ROLE[k] = "heal"
    elif c in ("mage", "warlock") or s in ("shadow", "ele", "balance"): ROLE[k] = "caster"
    else: ROLE[k] = "phys"
ARMOR = dict(warrior=4, paladin=4, hunter=3, shaman=3, rogue=2, druid=2, priest=1, mage=1, warlock=1)
def armor_ok(c, s, at):
    if not at: return True
    r = ROLE[(c, s)]
    if r == "caster": return at == 1
    if r == "heal": return at <= ARMOR[c]
    return 2 <= at <= ARMOR[c] if ARMOR[c] >= 2 else at == 1
# armes : 1 Hache, 2 Dague, 3 Poing, 4 Masse, 5 Tenu en main gauche, 6 Arme d'hast, 7 Bouclier, 8 Bâton, 9 Épée
ONE = dict(warrior={1, 2, 3, 4, 9}, paladin={1, 4, 9}, hunter={1, 2, 3, 9}, rogue={2, 3, 4, 9}, priest={2, 4},
           shaman={1, 2, 3, 4}, mage={2, 9}, warlock={2, 9}, druid={2, 3, 4})
TWO = dict(warrior={1, 4, 6, 8, 9}, paladin={1, 4, 6, 9}, hunter={1, 6, 8, 9}, rogue=set(), priest={8},
           shaman={1, 4, 8}, mage={8}, warlock={8}, druid={4, 8})
RNG = dict(warrior={1, 2, 3, 4}, rogue={1, 2, 3, 4}, hunter={1, 2, 3}, priest={5}, mage={5}, warlock={5},
           paladin={7}, shaman={8}, druid={6})
# options d'armes : "both" = deux mains ET une main + main gauche ; "2h" ; "1h"
# main gauche : dw = arme, held = objet tenu en main gauche, shield = bouclier
WEAP = {("warrior", "fury"): ("both", "dw"), ("warrior", "arms"): ("2h", None), ("warrior", "prot"): ("1h", "shield"),
        ("paladin", "holy"): ("1h", "shield+held"), ("paladin", "prot"): ("1h", "shield"), ("paladin", "ret"): ("2h", None),
        ("hunter", "mm"): ("both", "dw"), ("hunter", "bm"): ("both", "dw"), ("hunter", "surv"): ("both", "dw"),
        ("rogue", "combat"): ("1h", "dw"), ("rogue", "assa"): ("1h", "dw"), ("rogue", "sub"): ("1h", "dw"),
        ("shaman", "enh"): ("2h", None), ("shaman", "resto"): ("both", "shield+held"), ("shaman", "ele"): ("both", "shield+held"),
        ("druid", "bear"): ("2h", None), ("druid", "cat"): ("2h", None)}
def weap(c, s): return WEAP.get((c, s), ("both", "held"))

RAIDZ = {2159, 16597, 16871}
def ilvl(it): return max([o.get("ilvl", 0) for o in it["scalingOptions"].values()] + [0])
def stats(it):
    o = it["scalingOptions"].get("0") or next(iter(it["scalingOptions"].values()))
    return o.get("stats", {}), o.get("unroundedDps", 0)
def ep(it, w, slot):
    st, dps = stats(it)
    v = sum(w.get(k, 0) * st.get(str(S[k]), 0) for k in S)
    if slot in ("md", "dm"): v += w.get("MH", 0) * dps
    elif slot == "mg": v += w.get("OH", 0) * dps
    elif slot == "dist": v += w.get("RNG", 0) * dps
    return v
# objets qui demandent d'avoir tué un boss de raid (tête d'Onyxia, écaille d'Onyxia, Quel'Serrar...)
RAIDGATED = {18404, 18403, 18406, 18348, 15141, 18405, 14152}
def is_raid(it):
    if it["id"] in RAIDGATED: return True
    return any(next(iter(s.values())).get("zoneId") in RAIDZ for s in it.get("sources", []))
HORDE = re.compile(r"\b(Scout|Grunt|Stone Guard|Blood Guard|Legionnaire|Centurion|Champion|General|Warlord|Outrider|Defiler|Frostwolf|Warsong|Darkspear|Orgrimmar|Mokvar)", re.I)
TIERNAMES = {p for _, _, ps in B.TIER.values() for p in ps} | {n for v in R.RAID.values() for l in v.values() for _, n, so in l if "Jeton" in so}

DUNG = {"Blackrock Spire": "pic-rochenoire|Pic Rochenoire", "Stratholme": "stratholme|Stratholme", "Scholomance": "scholomance|Scholomance",
        "Dire Maul": "hache-tripes|Hache-Tripes", "Blackrock Depths": "profondeurs-de-rochenoire|Profondeurs de Rochenoire",
        "Zul'Farrak": "zul-farrak|Zul'Farrak", "Maraudon": "maraudon|Maraudon", "Sunken Temple": "temple-englouti|Temple englouti",
        "The Temple of Atal'Hakkar": "temple-englouti|Temple englouti", "Uldaman": "uldaman|Uldaman"}
ZFR = {"Hyjal Summit": "Sommet d'Hyjal", "The Barrow Deeps": "Profondeurs des tertres", "Onyxia's Lair": "Repaire d'Onyxia",
       "The Shaper's Terrace": "La terrasse du Façonneur"}
FACFR = {"The League of Arathor": "Ligue d'Arathor", "Theramore Expeditionary Force": "Troupe d'intervention de Theramore",
         "The Watchers": "Les Guetteurs", "Silverwing Sentinels": "Sentinelles d'Aile-argent", "Stormpike Guard": "Garde Foudrepique",
         "Timbermaw Hold": "Grumegueules", "Argent Dawn": "Aube d'argent", "Cenarion Circle": "Cercle cénarien",
         "Thorium Brotherhood": "Confrérie du thorium", "Hydraxian Waterlords": "Les Hydraxiens", "Zandalar Tribe": "Tribu Zandalar",
         "Brood of Nozdormu": "Progéniture de Nozdormu", "Gelkis Clan Centaur": "Centaures Gelkis", "Magram Clan Centaur": "Centaures Magram"}
PROF = {1: "Alchimie", 2: "Forge", 3: "Enchantement", 4: "Ingénierie", 8: "Travail du cuir", 11: "Couture"}
REPL = {4: "amical", 5: "honoré", 6: "révéré", 7: "exalté"}
def zname(zid):
    en = ZEN.get(zid, "")
    if en in DUNG: return "{" + DUNG[en] + "}"
    return ZFR.get(en) or FR["zone"].get(zid) or en
def source(it):
    srcs = sorted(it.get("sources", []), key=lambda x: next(iter(x.values())).get("faction") == 2)
    for s in srcs:
        k, v = next(iter(s.items()))
        if k == "drop":
            n = FR["npc"].get(v.get("npcId")) or NPC.get(v.get("npcId"), {}).get("name", "")
            z = zname(v.get("zoneId"))
            return (n + ", " + z) if n else ("Butin, " + z if z else None)
        if k == "quest":
            q = FR["quest"].get(v.get("id")) or v.get("name", "")
            return f"Quête « {q} »" + (f", {zname(v['zoneId'])}" if v.get("zoneId", 0) > 0 and zname(v["zoneId"]) else "")
        if k == "crafted": return PROF.get(v.get("profession"), "Métier")
        if k == "soldBy":
            n = FR["npc"].get(v.get("npcId")) or v.get("npcName", "")
            return f"Marchand : {n}" + (f", {zname(v['zoneId'])}" if v.get("zoneId") and zname(v["zoneId"]) else "")
        if k == "rep":
            f = FAC.get(v.get("repFactionId"), "")
            return f"Réputation {FACFR.get(f, f)}, {REPL.get(v.get('repLevel'), '')}".strip(", ")
        if k == "pvp": return "Récompense JcJ (rangs d'honneur)"
    return None

SLOTT = dict(tete=1, cou=2, epaules=3, dos=4, torse=5, poignets=6, mains=7, taille=8, jambes=9, pieds=10, doigts=11, bijoux=12)
def usable(c, s, it, slot):
    if it.get("phase", 1) > 1 or it.get("reqLvl", 0) > 60 or QUAL.get(it["id"], it.get("quality", 0)) < 3: return False
    if it.get("factionRestriction") == 2 or it.get("randomSuffixOptions") or it.get("requiredProfession"): return False
    if it.get("classAllowlist") and CID[c] not in it["classAllowlist"]: return False
    if not it.get("sources") or ilvl(it) < 52: return False
    if HORDE.search(it["name"]) or it["name"] in TIERNAMES: return False
    if any("pvp" in x for x in it["sources"]): return False
    t = it.get("type")
    if slot in SLOTT:
        return t == SLOTT[slot] and (slot == "dos" or armor_ok(c, s, it.get("armorType")))
    if slot == "dist":
        return t == 14 and it.get("rangedWeaponType") in RNG[c]
    if t != 13: return False
    wt, ht = it.get("weaponType"), it.get("handType")
    if slot == "dm": return ht == 4 and wt in TWO[c]
    if slot == "md": return ht in (1, 2) and wt in ONE[c]
    if slot == "mg":
        mode = weap(c, s)[1] or ""
        if "dw" in mode and ht in (2, 3) and wt in ONE[c]: return True
        if "shield" in mode and wt == 7: return True
        if "held" in mode and wt == 5: return True
    return False

# réserve de bijoux par rôle : ceux déjà choisis par les guides et le simulateur pour des spés du même rôle
TPOOL = collections.defaultdict(collections.Counter)
for c, lst in B.SPECS.items():
    for s, _, d in lst:
        for i, _, _ in d.get("bijoux", []):
            if i: TPOOL[ROLE[(c, s)]][i] += 1; TPOOL[(c, s)][i] += 3
for k, v in R.RAID.items():
    for i, _, _ in v.get("bijoux", []):
        if i: TPOOL[ROLE[k]][i] += 1; TPOOL[k][i] += 3

SLOTS = list(SLOTT) + ["md", "mg", "dm", "dist"]
def fill(c, s, d, raid):
    w = EP[(c, s)]; out = {}
    d = {k: v for k, v in d.items() if not k.startswith("_")}
    used = {i for v in d.values() for i, _, _ in v if i}
    usedn = {n for v in d.values() for _, n, _ in v}
    for slot in SLOTS:
        cur = d.get(slot, [])
        need = 5 - len(cur)
        if need <= 0: continue
        if slot == "bijoux":
            cand = [i for i, _ in (TPOOL[(c, s)] + TPOOL[ROLE[(c, s)]]).most_common() if i in IT]
        else:
            cand = sorted((i for i, it in IT.items() if usable(c, s, it, slot)), key=lambda i: -ep(IT[i], w, slot))
        add = []
        npvp = sum(1 for x in cur if "JcJ" in x[2])
        for i in cand:
            it = IT[i]
            if i in used or it["name"] in usedn or (not raid and is_raid(it)): continue
            if slot == "bijoux" and ((it.get("classAllowlist") and CID[c] not in it["classAllowlist"]) or QUAL.get(i, 3) < 3): continue
            so = source(it)
            if not so: continue
            if "JcJ" in so:
                if npvp >= 1: continue
                npvp += 1
            if slot != "bijoux" and ep(it, w, slot) <= 0: continue
            if HORDE.search(it["name"]) or HORDE.search(so): continue
            add.append((i, it["name"], so)); used.add(i); usedn.add(it["name"])
            if len(add) >= need: break
        if add: out[slot] = add
    return out

EXTRA = {}
for c, lst in B.SPECS.items():
    for s, _, d in lst:
        d0 = add_ws(c, s, d)
        dr, _ = R.merge(c, s, d0)
        EXTRA[(c, s)] = {"pre": fill(c, s, d0, False), "raid": fill(c, s, dr, True)}
L = ["# Généré par tools/bis_fill_gen.py (ne pas modifier à la main) : choix 4 et 5 (et armes manquantes) classés",
     "# avec les poids de caractéristiques du simulateur WoWSims Forever. pre = page hors raid, raid = page raid.",
     "EXTRA = {"]
for k, v in EXTRA.items():
    L.append(f" {k!r}: {{")
    for mode in ("pre", "raid"):
        L.append(f"  {mode!r}: {{")
        for sl, items in v[mode].items():
            L.append(f"   {sl!r}: {items!r},")
        L.append("  },")
    L.append(" },")
L.append("}")
L.append("# options d'armes affichées : both = deux mains et une main + main gauche")
L.append("WEAP = " + repr({f"{c}|{s}": weap(c, s)[0] for (c, s) in EP}))
open(os.path.join(os.path.dirname(__file__), "bis_extra.py"), "w").write("\n".join(L) + "\n")
print("ok", len(EXTRA), "spés")
