"""Une petite scène animée par boss (voir strat_anim.py). Couleurs : tank bleu, soigneur vert, mêlée rouge, distance orange."""
from strat_anim import circle_path, angle
import math

T, S, M, Dc = "#3b82f6", "#22c55e", "#ef4444", "#f59e0b"
PINK, ICE, PURPLE, GREEN, RED, YEL, WHITE = "#ec4899", "#93c5fd", "#a855f7", "#4ade80", "#ef4444", "#fde68a", "#e5e7eb"


def ob(x, y, x2, y2, t0, t1, t2, t3):
    """aller de (x,y) à (x2,y2) entre t0 et t1, rester, revenir entre t2 et t3"""
    return [(0, (x, y)), (t0, (x, y)), (t1, (x2, y2)), (t2, (x2, y2)), (t3, (x, y))]


def spacing(sc, pts, r, t0, t1, color=YEL):
    for x, y in pts: sc.ring(x, y, r, color, sc.win(t0, t1), width=1.5, dash="4 4", pulse=False)


# ------------------------------------------------------------------ Profondeurs des tertres
def ravus(sc):
    sc.step(0, 4.5, "1 · Chaque tank garde son boss à un bout de la salle")
    sc.step(4.5, 10, "2 · Ravus charme le joueur le plus loin de lui : on le gèle au centre")
    sc.step(10, 16, "3 · Bombe rose : on va la déposer au bord de la salle")
    for x in (125, 435): sc.ring(x, 190, 14, ICE, sc.win(0.3, 4.3))
    sc.take_raw(r'<circle cx="150" cy="330" r="22"[^>]*/>')
    sc.line(496, 236, 112, 192, PINK, sc.win(4.8, 8.2, op=.8), width=1.5)
    sc.zone(280, 195, 26, "rgba(147,197,253,.55)", "#bfdbfe", sc.win(8, 9.5))
    heart = '<text x="505" y="228" font-size="14" text-anchor="middle" fill="#ec4899" opacity="0">♥' + sc.anim("opacity", sc.win(4.9, 8.7)) + "</text>"
    ice = '<circle cx="505" cy="240" r="13" fill="rgba(147,197,253,.55)" stroke="#bfdbfe" stroke-width="2" opacity="0">' + sc.anim("opacity", sc.win(7.95, 9.3, .05)) + "</circle>"
    sc.mover(505, 240, [(0, (505, 240)), (5, (505, 240)), (8, (280, 195)), (9.2, (280, 195)), (10, (505, 240))], extra="")
    sc.group(heart + ice, None, [(0, (505, 240)), (5, (505, 240)), (8, (280, 195)), (9.2, (280, 195)), (10, (505, 240))], (505, 240))
    sc.label(280, 150, "Gelé ! Il ne rejoint pas Ravus", "#bfdbfe", sc.win(8.1, 9.8))
    bomb = '<circle cx="240" cy="170" r="16" fill="rgba(236,72,153,.35)" stroke="#ec4899" stroke-width="2" opacity="0">' + sc.anim("opacity", sc.win(10.4, 13.5, .1)) + "</circle>"
    path = ob(240, 170, 150, 325, 11, 13, 13.8, 15.3)
    sc.group(bomb, None, path, (240, 170))
    sc.mover(240, 170, path)
    sc.boom(150, 325, 5, 45, 13.5, "#f472b6", fill="rgba(236,72,153,.4)")
    sc.zone(150, 330, 22, "rgba(236,72,153,.28)", PINK, [(0, 0), (13.6, 0), (14, 1), (15.6, 1), (16, 0)])
    sc.label(150, 298, "la flaque reste au bord", "#f9a8d4", sc.win(14, 15.8))


def chillhowl(sc):
    sc.step(0, 5, "1 · Écartés de 5 à 8 m autour de Chillhowl")
    sc.step(5, 10, "2 · Boule de neige : la cible sort de l'ombre")
    sc.step(10, 16, "3 · Bourrasque : tout le monde court à plus de 20 m")
    sc.take_raw(r'<circle cx="430" cy="250" r="22"[^>]*/>')
    sc.take_raw(r'<line x1="430" y1="250"[^>]*/>')
    pts = [p for p in sc.tokens() if p != (430, 250)]
    spacing(sc, pts, 16, 0.5, 4.6)
    sc.zone(430, 250, 22, "rgba(239,68,68,.3)", RED, sc.win(5.2, 8.4))
    snow = ob(430, 250, 475, 292, 5.8, 7, 9, 10)
    sc.mover(430, 250, snow)
    sc.boom(430, 250, 6, 40, 8.3, WHITE)
    sc.zone(430, 250, 18, "rgba(125,211,252,.35)", "#7dd3fc", [(0, 0), (8.4, 0), (8.8, 1), (15.6, 1), (16, 0)])
    sc.ring(280, 190, 120, ICE, sc.win(10.4, 15.2), width=3, dash="8 6")
    cx, cy = 280, 190
    for x, y in pts:
        a = math.atan2(y - cy, x - cx); d = 140
        sc.mover(x, y, ob(x, y, cx + d * math.cos(a), cy + d * math.sin(a), 10.5, 12.3, 14.6, 16))
    sc.label(280, 340, "dehors avant que le vent retombe", "#bae6fd", sc.win(12.3, 14.6))
    sc.boom(280, 190, 24, 120, 13.6, "#bae6fd", dur=1)


def tangleclaw(sc):
    sc.step(0, 4, "1 · Le tank tient le boss, les distances écartées de 5 m")
    sc.step(4, 12, "2 · Les totems un par un : Feu → Vent → Eau → Terre")
    sc.step(12, 16, "3 · Entre deux totems, tout le monde revient sur le boss")
    rng = [(150, 260), (210, 290), (350, 290), (410, 260), (280, 305), (120, 215)]
    spacing(sc, rng, 18, 0.4, 3.8)
    tot = [(420, 110, r'<rect x="411" y="96"[^>]*/>', 4), (450, 170, r'<rect x="441" y="156"[^>]*/>', 6),
           (110, 110, r'<rect x="101" y="96"[^>]*/>', 8), (90, 170, r'<rect x="81" y="156"[^>]*/>', 10)]
    for x, y, pat, t in tot:
        sc.raw(pat, [(0, 1), (t + 1.6, 1), (t + 2, .15), (15.6, .15), (16, 1)])
        sc.ring(x, y, 20, YEL, sc.win(t, t + 2))
        for sx, sy in [(150, 260), (210, 290), (350, 290), (410, 260)]:
            sc.line(sx, sy, x, y, YEL, sc.win(t + .2, t + 1.8, .2, .55), width=1.3)
        sc.boom(x, y, 8, 30, t + 1.7, "#fca5a5")
    for sx, sy in [(150, 260), (210, 290), (350, 290), (410, 260), (250, 185), (310, 185)]:
        sc.line(sx, sy, 280, 150, YEL, sc.win(12.3, 15.6, .3, .55), width=1.3)


def khalith(sc):
    sc.step(0, 6, "1 · La cible de Khalith la promène en rond autour du raid")
    sc.step(6, 11, "2 · On ralentit Khalith en permanence")
    sc.step(11, 16, "3 · Piège de toile : les DPS les plus proches libèrent le joueur")
    sc.take_raw(r'<path d="M390,105 A125[^>]*/>')
    sc.take_raw(r'<text x="395" y="142"[^>]*>[^<]*</text>')
    sc.take_raw(r'<text x="425" y="181"[^>]*>[^<]*</text>')
    kh = sc.take_raw(r'<circle cx="425" cy="155" r="13"[^>]*/>')
    cx, cy, r = 280, 190, 128
    a0 = angle(cx, cy, 395, 120)
    run = circle_path(cx, cy, r, a0, a0 - 360, 0, 16, 48)
    sc.mover(395, 120, [(t, p) for t, p in run])
    chase = circle_path(cx, cy, r, a0 + 28, a0 + 28 - 360, 0, 16, 48)
    p0 = chase[0][1]
    khalith = (f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="13" fill="#be123c" stroke="#fcd34d" stroke-width="2"/>'
               f'<text x="{p0[0]:.1f}" y="{p0[1] + 25:.1f}" font-size="10" fill="#fecdd3" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="700" stroke="#111" stroke-width="3" paint-order="stroke">Khalith</text>')
    sc.group(khalith, None, chase, p0)
    slow = f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="19" fill="rgba(147,197,253,.3)" stroke="{ICE}" stroke-width="2" stroke-dasharray="3 3"/><text x="{p0[0]:.1f}" y="{p0[1] - 20:.1f}" font-size="11" fill="#bfdbfe" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="700" stroke="#111" stroke-width="3" paint-order="stroke">ralentie</text>'
    sc.group(slow, sc.win(6, 11), chase, p0)
    web = '<circle cx="330" cy="290" r="15" fill="rgba(229,231,235,.25)" stroke="#f3f4f6" stroke-width="1.5" stroke-dasharray="2 2"/><path d="M315,290 H345 M330,275 V305 M319,279 L341,301 M341,279 L319,301" stroke="#f3f4f6" stroke-width="1"/>'
    sc.group(web, sc.win(11.4, 14.3, .2))
    for sx, sy in [(360, 250), (315, 225)]:
        sc.line(sx, sy, 330, 290, YEL, sc.win(12, 14, .2, .7))
    sc.boom(330, 290, 10, 34, 14.1, WHITE)
    sc.label(330, 322, "libéré !", "#f3f4f6", sc.win(14.2, 15.6))


def amethrax(sc):
    sc.step(0, 5, "1 · Brise-cristal : seul le tank actif devant, dos au mur")
    sc.step(5, 9, "2 · Le 2e tank provoque tout de suite après le coup")
    sc.step(9, 16, "3 · Gros cristal : on s'en éloigne, puis on revient taper")
    sc.raw(r'<path d="M280,135 L248.5[^>]*/>', [(0, .6), (2.5, .6), (3, 1), (3.6, 1), (4.2, .6), (16, .6)])
    sc.boom(280, 68, 9, 28, 3.2, "#c4b5fd")
    sc.label(280, 30, "Brise-cristal !", "#ddd6fe", sc.win(3, 5))
    sc.ring(385, 125, 14, YEL, sc.win(5.2, 8.8))
    sc.line(385, 125, 290, 133, YEL, sc.win(5.6, 8.6, .2, .8))
    sc.label(385, 100, "Provocation !", YEL, sc.win(5.6, 8.6))
    crys = '<polygon points="330,226 345,238 340,258 320,258 315,238" fill="#a855f7" stroke="#e9d5ff" stroke-width="2"/><circle cx="330" cy="244" r="38" fill="rgba(168,85,247,.18)" stroke="#a855f7" stroke-width="1.5"/>'
    sc.group(crys, [(0, 0), (9.3, 0), (9.8, 1), (15.4, 1), (16, 0)])
    sc.boom(330, 244, 10, 50, 9.4, "#d8b4fe")
    for (x, y), (x2, y2) in [((310, 270), (290, 320)), ((360, 255), (420, 230)), ((320, 175), (360, 160))]:
        sc.mover(x, y, ob(x, y, x2, y2, 9.8, 11.2, 13.6, 15))
    sc.label(330, 300, "on s'éloigne du cristal", "#e9d5ff", sc.win(10.4, 13.5))


def well(sc):
    sc.step(0, 5, "1 · Le tank reste toujours au contact du Puits")
    sc.step(5, 10, "2 · Une Larme arrive : on la tue à un nouvel endroit")
    sc.step(10, 16, "3 · Trop de charges : on va les retirer dans une flaque verte")
    sc.ring(280, 150, 14, ICE, sc.win(0.3, 4.7))
    tear = sc.token_svg(280, 330, "#64748b", "L", 8)
    sc.group(tear, [(0, 0), (5, 0), (5.3, 1), (8.6, 1), (8.9, 0), (16, 0)], [(0, (280, 340)), (5, (280, 340)), (7, (215, 320)), (16, (215, 320))], (280, 330))
    for sx, sy in [(171.9, 150.7), (252.2, 78.4), (240, 215)]:
        sc.line(sx, sy, 215, 312, YEL, sc.win(6.8, 8.7, .2, .6), width=1.3)
    sc.boom(215, 312, 8, 30, 8.7, GREEN)
    sc.zone(215, 318, 20, "rgba(74,222,128,.3)", GREEN, [(0, 0), (8.8, 0), (9.2, 1), (15.6, 1), (16, 0)])
    sc.label(215, 350, "nouvelle flaque", "#86efac", sc.win(9, 10.5))
    stack = '<text x="320" y="200" font-size="11" fill="#fca5a5" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" stroke="#111" stroke-width="3" paint-order="stroke">×18</text>'
    path = ob(320, 215, 450, 296, 10.4, 12.2, 13.4, 15.2)
    sc.group(stack, [(0, 0), (10, 0), (10.3, 1), (12.9, 1), (13.1, 0), (16, 0)], path, (320, 215))
    sc.mover(320, 215, path)
    sc.boom(450, 296, 10, 32, 12.6, GREEN)
    sc.label(450, 268, "charges retirées", "#86efac", sc.win(12.8, 14.6))


# ------------------------------------------------------------------ Mont Hyjal
def onyxia(sc):
    sc.step(0, 5, "Phase 1 · Seul le tank devant Onyxia, personne derrière (sa queue)")
    sc.step(5, 10.5, "Phase 2 · Souffle profond : on quitte la bande sur le côté")
    sc.step(10.5, 16, "Phase 2 · Tout le monde écarté, les dragonnets sur les tanks")
    sc.raw(r'<rect x="170" y="140" width="60" height="70"[^>]*/>', [(0, .5), (1.5, .5), (2, 1), (3.5, 1), (4, .5), (16, .5)])
    sc.boom(200, 180, 10, 45, 2.3, "#fca5a5")
    sc.label(200, 240, "coup de queue !", "#fecaca", sc.win(2.2, 4.6))
    sc.raw(r'<rect x="550" y="40" width="60" height="320"[^>]*/>', [(0, .25), (7, .25), (7.4, 1), (9.2, 1), (9.8, .25), (16, .25)])
    for x, y, x2, lab, col in [(575, 220, 515, "D", Dc), (590, 300, 650, "S", S)]:
        sc.new_token(x, y, col, lab, ob(x, y, x2, y, 5.6, 6.9, 15.9, 16), [(0, 0), (5, 0), (5.3, 1), (10.2, 1), (10.5, 0), (16, 0)])
    sc.label(580, 196, "elle se tourne…", YEL, sc.win(5.3, 7))
    for cx, cy, tx, ty in [(413, 140, 455, 165), (413, 260, 455, 175), (747, 140, 700, 240), (747, 260, 700, 248)]:
        sc.new_token(cx, cy, "#7c2d12", "", [(0, (cx, cy)), (10.8, (cx, cy)), (12.6, (tx, ty)), (16, (tx, ty))], [(0, 0), (10.8, 0), (11, 1), (14, 1), (14.3, 0), (16, 0)], r=7)
    sc.boom(455, 168, 10, 36, 13.9, YEL)
    sc.boom(700, 244, 10, 36, 13.9, YEL)
    sc.boom(690, 120, 8, 34, 12, "#fb923c", fill="rgba(251,146,60,.3)")
    sc.label(690, 100, "Boule de feu", "#fdba74", sc.win(12, 14))


def anara(sc):
    sc.step(0, 8, "1 · Tout le raid tourne lentement, sens inverse des aiguilles")
    sc.step(8, 16, "2 · Un joueur marqué va au bord, devant le raid, pour être dissipé")
    cx, cy = 280, 200
    ring = [p for p in sc.tokens() if math.hypot(p[0] - cx, p[1] - cy) > 100 and p != (470, 260)]
    for x, y in ring:
        a, rr = angle(cx, cy, x, y), math.hypot(x - cx, y - cy)
        path = circle_path(cx, cy, rr, a, a - 24, 0, 15, 12) + [(16, (x, y))]
        sc.mover(x, y, path, show=[(0, 1), (15, 1), (15.3, 0), (15.7, 0), (16, 1)])
    sc.raw(r'<path d="M120,130 A170[^>]*/>', [(0, 1), (16, 1)])
    sc.ring(470, 260, 24, ICE, sc.win(8.2, 12.2), fill="rgba(147,197,253,.18)")
    sc.label(470, 232, "marqué", "#bfdbfe", sc.win(8.4, 12))
    sc.line(375.8, 119.7, 470, 260, GREEN, sc.win(11, 12.4, .15, .9), width=2.5, dash="")
    sc.boom(470, 260, 10, 32, 12.2, GREEN)
    sc.label(470, 232, "dissipé !", "#86efac", sc.win(12.3, 14.5))


def ancient(sc):
    sc.step(0, 5, "1 · Les tanks gardent le souffle de l'Ancient loin du raid")
    sc.step(5, 10, "2 · Mycose : on va au bord du sol propre se faire dissiper")
    sc.step(10, 16, "3 · Putréfaction : tout le monde, boss compris, va sur du sol propre")
    sc.take_raw(r'<line x1="365" y1="240"[^>]*/>')
    sc.take_token(420, 200)
    shift = (-70, -25)
    boss = (sc.take_raw(r'<path d="M280,150 L239.8[^>]*/>') + sc.take_raw(r'<circle cx="280" cy="150" r="26"[^>]*/>')
            + sc.take_raw(r'<text x="280" y="154"[^>]*>[^<]*</text>'))
    bp = ob(280, 150, 280 + shift[0], 150 + shift[1], 10.8, 12.6, 14.6, 16)
    sc.group(boss, None, bp, (280, 150))
    sc.boom(280, 108, 20, 60, 2.6, "#bef264", fill="rgba(190,242,100,.25)")
    sc.label(280, 85, "souffle vers le mur", "#d9f99d", sc.win(2.4, 4.6))
    spore = '<circle cx="360" cy="250" r="14" fill="rgba(163,230,53,.3)" stroke="#a3e635" stroke-width="1.5" stroke-dasharray="3 3"/>'
    myc = ob(360, 250, 420, 200, 5.6, 7, 8.6, 10)
    sc.group(spore, sc.win(5.2, 8.4, .2), myc, (360, 250))
    sc.line(330, 305, 420, 200, GREEN, sc.win(7.6, 8.4, .15, .9), width=2.5, dash="")
    sc.zone(428, 196, 16, "rgba(163,230,53,.25)", "#a3e635", [(0, 0), (8.3, 0), (8.7, 1), (15.6, 1), (16, 0)])
    sc.zone(280, 215, 110, "rgba(163,230,53,.14)", "#a3e635", [(0, 0), (10.5, 0), (11.2, 1), (15, 1), (15.8, 0), (16, 0)])
    sc.label(280, 330, "le sol pourrit : on part !", "#d9f99d", sc.win(11, 14.5))
    for x, y in sc.tokens():
        p = myc if (x, y) == (360, 250) else ob(x, y, x + shift[0], y + shift[1], 10.8, 12.6, 14.6, 16)
        if (x, y) == (360, 250):
            p = [(0, (360, 250)), (5.6, (360, 250)), (7, (420, 200)), (8.6, (420, 200)), (10, (360, 250)), (10.8, (360, 250)), (12.6, (290, 225)), (14.6, (290, 225)), (16, (360, 250))]
        sc.mover(x, y, p)


def council(sc):
    sc.step(0, 5, "1 · Un tank par druide, les trois druides à plus de 20 m")
    sc.step(5, 10, "2 · Écorce : dès qu'un druide l'a, on change de cible")
    sc.step(10, 16, "3 · Tréants : un tank les ramasse, on les tue en zone")
    for x, y in [(110, 200), (470, 125), (560, 115), (520, 175)]: sc.ring(x, y, 22, YEL, sc.win(0.3, 4.7))
    rd = [(220, 170), (290, 190), (250, 230), (200, 240)]
    for sx, sy in rd:
        sc.line(sx, sy, 520, 175, YEL, sc.win(5.2, 7.4, .2, .55), width=1.3)
        sc.line(sx, sy, 470, 125, YEL, sc.win(7.6, 9.8, .2, .55), width=1.3)
    sc.ring(520, 175, 22, "#a16207", sc.win(7.2, 9.8), width=4, pulse=False)
    sc.label(520, 210, "Écorce", "#fcd34d", sc.win(7.2, 9.8))
    tre = [(300, 320), (320, 330), (285, 335)]
    for x, y in tre:
        sc.take_raw(rf'<circle cx="{x}" cy="{y}" r="7"[^>]*/>')
        sc.new_token(x, y, "#65a30d", "", [(0, (x + 60, y + 40)), (10.2, (x + 60, y + 40)), (12, (x, y)), (16, (x, y))], [(0, 0), (10.2, 0), (10.5, 1), (14.2, 1), (14.5, 0), (16, 0)], r=7)
    sc.mover(340, 300, ob(340, 300, 305, 322, 11, 12, 15, 16))
    sc.zone(302, 328, 34, "rgba(250,204,21,.22)", "#facc15", sc.win(12, 14.6))
    sc.label(302, 290, "Consécration", "#fde047", sc.win(12.2, 14.4))
    sc.boom(302, 328, 15, 45, 14.2, "#fde047")


def minderel(sc):
    sc.step(0, 6, "Phase 1 · Un tank par chasseresse, les soigneurs sur Ala'ro")
    sc.step(6, 11, "Phase 1 · Le 3e tank garde les adds loin de l'eau")
    sc.step(11, 16, "Phase 2 · Cyclone : il part devant Minderel et revient")
    for sx, sy in [(130, 300), (200, 315), (270, 300)]:
        sc.line(sx, sy, 200, 222, GREEN, sc.win(0.5, 5.6, .3, .8), width=2)
    sc.ring(200, 210, 22, GREEN, sc.win(0.5, 5.6))
    for x, y in [(80, 120), (320, 120)]: sc.ring(x, y, 14, ICE, sc.win(0.5, 5.6))
    sc.raw(r'<rect x="20" y="40" width="360" height="26"[^>]*/>', [(0, 1), (6.3, 1), (6.6, .3), (7, 1), (7.4, .3), (7.8, 1), (16, 1)])
    sc.label(200, 90, "pas d'adds dans l'eau !", "#7dd3fc", sc.win(6.3, 8.2))
    sc.ring(250, 200, 14, ICE, sc.win(8, 10.8))
    sc.line(250, 200, 140, 175, YEL, sc.win(8.4, 10.6, .2, .7), width=1.5)
    sc.line(250, 200, 265, 180, YEL, sc.win(8.4, 10.6, .2, .7), width=1.5)
    sw = '<circle cx="580" cy="150" r="13" fill="rgba(226,232,240,.35)" stroke="#e2e8f0" stroke-width="2" stroke-dasharray="6 3"/>'
    sc.group(sw, [(0, 0), (11.2, 0), (11.5, 1), (15.4, 1), (15.7, 0), (16, 0)], [(0, (580, 150)), (11.5, (580, 150)), (13.3, (465, 100)), (15.4, (580, 150)), (16, (580, 150))], (580, 150))
    sc.raw(r'<path d="M580,150 L451[^>]*/>', [(0, .55), (11, .55), (11.4, 1), (15.4, 1), (15.8, .55), (16, .55)])
    sc.label(480, 70, "aller… et retour !", "#e2e8f0", sc.win(12.5, 15.4))


def gharalis(sc):
    sc.step(0, 5, "1 · Avant le combat : les perles sur les 4 piédestaux")
    sc.step(5, 11, "2 · Le tank fait tourner Gharalis, souffle loin du raid")
    sc.step(11, 16, "3 · Miasme : sauter dans l'eau, puis revenir")
    for i, (x, y) in enumerate([(280, 62), (418, 200), (280, 338), (142, 200)]):
        t = 0.6 + i
        sc.zone(x, y, 7, "#f0f9ff", "#7dd3fc", [(0, 0), (t, 0), (t + .3, 1), (15.6, 1), (16, 0)])
        sc.boom(x, y, 6, 24, t, "#bae6fd")
    sc.raw(r'<path d="M280,150 L248.5[^>]*/>', [(0, .5), (6, .5), (6.4, 1), (7.4, 1), (7.8, .5), (9, .5), (9.4, 1), (10.4, 1), (10.8, .5), (16, .5)])
    sc.zone(222, 128, 15, "rgba(132,204,22,.3)", "#84cc16", [(0, 0), (8, 0), (8.4, 1), (15.6, 1), (16, 0)])
    sc.label(222, 106, "acide laissé derrière", "#bef264", sc.win(8.4, 10.8))
    sc.take_raw(r'<line x1="370" y1="260"[^>]*/>')
    sc.take_token(480, 300)
    mi = ob(360, 240, 478, 300, 11.4, 12.8, 13.8, 15.4)
    sc.group('<circle cx="360" cy="240" r="15" fill="rgba(132,204,22,.35)" stroke="#84cc16" stroke-width="1.5"/>', [(0, 0), (11, 0), (11.3, 1), (13.1, 1), (13.3, 0), (16, 0)], mi, (360, 240))
    sc.mover(360, 240, mi)
    sc.boom(478, 300, 10, 34, 13.1, "#7dd3fc")
    sc.label(478, 335, "plouf, Miasme parti", "#bae6fd", sc.win(13.2, 15))


def kathris(sc):
    sc.step(0, 5, "1 · On coupe chaque Cri, échange de tanks sur chaque Trait voilé")
    sc.step(5, 10, "2 · Arrachement d'âme : les marqués partent du même côté")
    sc.step(10, 16, "3 · Lien d'âme : on étourdit les âmes et on les tue en zone")
    sc.label(280, 66, "Cri interrompu !", "#c4b5fd", sc.win(0.6, 2.4))
    sc.boom(280, 84, 9, 28, 3, "#a78bfa")
    sc.ring(316, 90, 14, YEL, sc.win(3.2, 5))
    sc.label(340, 66, "le 2e tank reprend", YEL, sc.win(3.3, 5))
    grp = [(110, 280), (130, 310), (95, 250), (150, 300), (115, 330)]
    for x, y in grp:
        sc.ring(x, y, 13, PURPLE, sc.win(5.2, 7.8), pulse=False, width=2.5)
        sc.zone(x, y, 12, "rgba(168,85,247,.35)", PURPLE, [(0, 0), (7.8, 0), (8.2, 1), (15.4, 1), (15.8, 0), (16, 0)])
        sc.mover(x, y, ob(x, y, x + 26, y - 6, 8.3, 9.2, 15, 16))
    for x, y in [(160, 250), (180, 230), (195, 270)]:
        sc.take_raw(rf'<circle cx="{x}" cy="{y}" r="7"[^>]*/>')
        p = [(0, (x - 40, y + 40)), (10.2, (x - 40, y + 40)), (12, (x, y)), (13.6, (x, y)), (16, (x, y))]
        sc.new_token(x, y, "#a78bfa", "", p, [(0, 0), (10.2, 0), (10.5, 1), (13.7, 1), (14, 0), (16, 0)], r=7)
        sc.ring(x, y, 11, YEL, sc.win(12, 13.6), dash="2 3", pulse=False)
    sc.label(185, 212, "étourdies", YEL, sc.win(12, 13.6))
    sc.boom(182, 250, 15, 55, 13.5, "#fde047")


def nythus(sc):
    sc.step(0, 5, "1 · Le tank tourne le souffle vers la gauche, loin du raid")
    sc.step(5, 10, "2 · Éclair d'émeraude : les 2 appâts au milieu le prennent")
    sc.step(10, 16, "3 · Ronces : on les tue dès qu'elles apparaissent")
    sc.raw(r'<path d="M200,190 L60.7[^>]*/>', [(0, .5), (1.5, .5), (2, 1), (3.6, 1), (4.2, .5), (16, .5)])
    sc.boom(120, 190, 15, 60, 2.4, "#86efac", fill="rgba(134,239,172,.2)")
    for t, (x, y) in [(6, (300, 165)), (7.6, (300, 235)), (9, (300, 165))]:
        sc.line(225, 190, x, y, "#34d399", sc.win(t, t + .7, .1), width=3, dash="")
        sc.boom(x, y, 9, 28, t + .5, "#34d399")
    for pat, (x, y) in [(r'<path d="M458,140 q12,-30 24,0"[^>]*/>', (470, 132)), (r'<path d="M468,310 q12,-30 24,0"[^>]*/>', (480, 302))]:
        sc.raw(pat, [(0, 0), (10.3, 0), (10.6, 1), (13.8, 1), (14.1, 0), (16, 0)])
        sc.ring(x, y, 16, "#a3e635", sc.win(10.6, 13.8))
        sc.boom(x, y, 10, 32, 13.8, "#a3e635")
    for sx, sy, x, y in [(390, 170, 470, 132), (450, 230, 470, 132), (390, 290, 480, 302), (450, 230, 480, 302)]:
        sc.line(sx, sy, x, y, YEL, sc.win(11, 13.8, .2, .6), width=1.3)


def gloomlurker(sc):
    sc.step(0, 5, "1 · Cri macabre : 30 m, seule la mêlée est touchée")
    sc.step(5, 10, "2 · Le 2e tank garde le Foglurker loin du boss")
    sc.step(10, 16, "3 · Horreur : tout le monde la tue dès qu'elle apparaît")
    sc.boom(280, 160, 24, 95, 1.2, "#c4b5fd", dur=1.2, fill="rgba(196,181,253,.15)")
    sc.boom(280, 160, 24, 95, 3.2, "#c4b5fd", dur=1.2, fill="rgba(196,181,253,.15)")
    sc.label(280, 285, "distances et soigneurs hors de portée", "#ddd6fe", sc.win(1.5, 4.8))
    sc.ring(470, 110, 24, YEL, sc.win(5.3, 9.7))
    sc.line(470, 110, 300, 155, "#fca5a5", sc.win(5.6, 9.5, .2, .8), width=1.5)
    sc.label(385, 120, "loin du boss", "#fecaca", sc.win(5.6, 9.5))
    sc.raw(r'<circle cx="110" cy="110" r="12"[^>]*/>', [(0, 0), (10.3, 0), (10.6, 1), (13.8, 1), (14.1, 0), (16, 0)])
    sc.ring(110, 110, 18, PURPLE, sc.win(10.6, 13.8))
    for sx, sy in [(140, 200), (140, 280), (200, 310), (255, 195), (430, 200)]:
        sc.line(sx, sy, 110, 110, YEL, sc.win(11, 13.8, .2, .6), width=1.3)
    sc.boom(110, 110, 10, 36, 13.8, "#d8b4fe")


def sylvestris(sc):
    sc.step(0, 5, "1 · Un tank sur chaque, le Spectre gardé à côté de Sylvestris")
    sc.step(5, 10, "2 · Ricochet : les distances restent écartées")
    sc.step(10, 16, "3 · Pluie de flèches : on en sort tout de suite")
    for x, y in [(220, 112), (320, 112)]: sc.ring(x, y, 14, ICE, sc.win(0.3, 4.7))
    sc.take_raw(r'<circle cx="120" cy="240" r="26"[^>]*/>')
    rng = [(120, 240), (190, 265), (270, 280), (350, 265), (420, 240)]
    spacing(sc, rng, 26, 5.2, 9.8)
    sc.line(220, 150, 190, 265, "#fbbf24", sc.win(6.2, 6.9, .1), width=2.5, dash="")
    sc.boom(190, 265, 9, 26, 6.7, "#fbbf24")
    sc.line(190, 265, 120, 240, "#fbbf24", sc.win(7, 7.7, .1, .5), width=2, dash="3 4")
    sc.label(155, 225, "trop loin : pas de rebond", "#fde68a", sc.win(7.6, 9.7))
    sc.take_raw(r'<circle cx="440" cy="300" r="24"[^>]*/>')
    sc.zone(420, 240, 28, "rgba(239,68,68,.3)", RED, sc.win(10.3, 14.6))
    sc.mover(420, 240, ob(420, 240, 478, 195, 10.8, 12, 14.8, 16))


def battalion(sc):
    sc.step(0, 5, "1 · Basaltus : le tank le tourne, le rocher part loin du raid")
    sc.step(5, 10, "2 · Attaque chaotique : 8 m entre chacun")
    sc.step(10, 16, "3 · Floraison arcanique : la cible sort du groupe")
    sc.raw(r'<path d="M280,140 L252.6[^>]*/>', [(0, .5), (1, .5), (1.4, 1), (4, 1), (4.4, .5), (16, .5)])
    sc.new_token(280, 140, "#78716c", "", [(0, (280, 140)), (1.6, (280, 140)), (3.6, (280, 58)), (16, (280, 58))], [(0, 0), (1.5, 0), (1.7, 1), (3.6, 1), (3.9, 0), (16, 0)], r=12)
    sc.boom(280, 58, 10, 40, 3.6, "#a8a29e")
    sc.take_raw(r'<circle cx="160" cy="220" r="24"[^>]*/>')
    sc.take_raw(r'<line x1="160" y1="200"[^>]*/>')
    spacing(sc, [(160, 220), (220, 240), (280, 250), (340, 240), (400, 220), (200, 290), (360, 290)], 22, 5.2, 9.8)
    sc.take_token(90, 140)
    sc.mover(160, 220, ob(160, 220, 90, 140, 10.4, 11.8, 13.8, 15.4))
    sc.boom(90, 140, 10, 45, 12.8, "#c084fc", fill="rgba(192,132,252,.25)")
    sc.ring(160, 220, 14, "#c084fc", sc.win(10.2, 12.8), path=ob(160, 220, 90, 140, 10.4, 11.8, 13.8, 15.4))


def stillwind(sc):
    sc.step(0, 5, "1 · Flèches multiples : on sort du cône, puis on revient")
    sc.step(5, 10, "2 · Chaque piège reste jusqu'à la fin : zone interdite")
    sc.step(10, 16, "3 · Vent hurlant : regroupés au centre, contre le vent")
    sc.raw(r'<path d="M280,190 L130.6[^>]*/>', [(0, .4), (1.6, .4), (2, 1), (3.4, 1), (3.8, .4), (16, .4)])
    sc.mover(220, 180, ob(220, 180, 232, 140, 0.6, 1.6, 4, 4.8))
    sc.boom(140, 140, 9, 30, 2.6, "#fbbf24")
    sc.zone(345, 285, 14, "rgba(125,211,252,.35)", "#7dd3fc", [(0, 0), (6, 0), (6.3, 1), (15.6, 1), (16, 0)])
    sc.boom(345, 285, 8, 30, 6, "#bae6fd")
    sc.label(345, 312, "nouveau piège", "#bae6fd", sc.win(6.3, 9.6))
    for i, y in enumerate((110, 170, 230, 290)):
        sc.group(f'<path d="M520,{y} h-60 m10,-6 l-10,6 l10,6" stroke="#e5e7eb" stroke-width="2" fill="none" opacity=".8"/>',
                 sc.win(10.4 + i * .15, 14.5), [(0, (0, 0)), (10.4, (0, 0)), (14.5, (-90, 0)), (16, (-90, 0))], (0, 0))
    cx, cy = 280, 195
    for x, y in sc.tokens():
        if (x, y) == (220, 180): continue
        sc.mover(x, y, ob(x, y, cx + (x - cx) * .78, cy + (y - cy) * .78, 10.6, 12, 14.6, 16))


def wildking(sc):
    sc.step(0, 5, "Phase 1 · Groupés derrière lui, un peu écartés pour sa charge")
    sc.step(5, 10, "Phase 1 · Les esprits sont ramenés vers le boss et tués en zone")
    sc.step(10, 16, "Phase 2 · Tank à l'écart, tout le monde hors des flaques vertes")
    sc.line(200, 150, 280, 240, "#fca5a5", sc.win(1.4, 2.6, .15), width=3, dash="")
    sc.boom(280, 240, 9, 30, 2.4, "#fca5a5")
    sc.label(280, 222, "charge", "#fecaca", sc.win(2.2, 4.2))
    sc.take_raw(r'<line x1="100" y1="170"[^>]*/>')
    sc.raw(r'<circle cx="90" cy="170" r="9"[^>]*/>', [(0, 0), (5.2, 0), (5.5, 1), (8.4, 1), (8.7, 0), (16, 0)], [(0, (90, 170)), (5.5, (90, 170)), (7.8, (170, 172)), (16, (170, 172))], (90, 170))
    sc.boom(175, 172, 12, 46, 8.2, "#7dd3fc")
    sc.zone(590, 280, 22, "rgba(74,222,128,.35)", GREEN, [(0, 0), (10.6, 0), (11, 1), (15.4, 1), (15.8, 0), (16, 0)])
    sc.mover(590, 280, ob(590, 280, 610, 330, 11.2, 12.2, 15.2, 16))
    sc.line(580, 170, 690, 90, "#a5f3fc", sc.win(13, 13.8, .1), width=2.5, dash="")
    sc.boom(690, 90, 9, 30, 13.6, "#a5f3fc")
    sc.label(690, 62, "Chaîne d'éclairs : tank seul", "#cffafe", sc.win(13.2, 15.6))


def dellynar(sc):
    sc.step(0, 6, "1 · Orbe arcanique : le groupe 1 se met entre le boss et son tank")
    sc.step(6, 10, "2 · Orbe suivante : c'est au tour du groupe 2")
    sc.step(10, 16, "3 · Avancée inexorable : tout le raid court au mur opposé")
    orb = '<circle cx="255" cy="170" r="8" fill="#c4b5fd" stroke="#fff" stroke-width="2"/>'
    sc.group(orb, [(0, 0), (1.2, 0), (1.4, 1), (4.4, 1), (4.6, 0), (16, 0)], [(0, (255, 170)), (1.4, (255, 170)), (4.4, (140, 170)), (16, (140, 170))], (255, 170))
    for x, y, t in [(200, 160, 2.2), (185, 180, 2.8), (165, 160, 3.5)]:
        sc.boom(x, y, 9, 24, t, "#c4b5fd")
    for x, y in [(200, 160), (185, 180), (165, 160)]:
        sc.ring(x, y, 13, PURPLE, sc.win(3.6, 9.6), pulse=False, width=2)
    sc.label(180, 210, "vulnérables 30 s", "#ddd6fe", sc.win(4.4, 6.2))
    sc.group(orb, [(0, 0), (6.2, 0), (6.4, 1), (9.2, 1), (9.4, 0), (16, 0)], [(0, (255, 170)), (6.4, (305, 170)), (9.2, (420, 170)), (16, (420, 170))], (255, 170))
    for x, y, t in [(360, 160, 7.2), (375, 180, 7.8), (395, 160, 8.5)]:
        sc.boom(x, y, 9, 24, t, "#c4b5fd")
    boss = sc.take_raw(r'<circle cx="280" cy="170" r="24"[^>]*/>') + sc.take_raw(r'<text x="280" y="174"[^>]*>[^<]*</text>')
    sc.group(boss, [(0, 1), (10.2, 1), (10.5, 0), (10.8, 0), (11.1, 1), (14.6, 1), (14.9, 0), (15.6, 0), (16, 1)],
             [(0, (280, 170)), (10.6, (280, 170)), (10.7, (70, 170)), (14, (400, 170)), (15.5, (400, 170)), (15.6, (280, 170)), (16, (280, 170))], (280, 170))
    for i, x in enumerate((110, 170, 230, 290, 350)):
        t = 11.3 + i * .55
        sc.zone(x, 170, 18, "rgba(167,139,250,.3)", PURPLE, [(0, 0), (t, 0), (t + .3, 1), (15.4, 1), (15.8, 0), (16, 0)])
    pts = sc.tokens()
    right = [(500, 70 + i * 26) for i in range(len(pts))]
    for (x, y), (x2, y2) in zip(sorted(pts, key=lambda p: p[1]), right):
        sc.mover(x, y, ob(x, y, x2, y2, 10.4, 11.6, 14.8, 16))
    sc.label(440, 52, "mur opposé", YEL, sc.win(11.6, 14.6))


SCENES = {
    "raid-ravus-darlissa.html": (ravus, "Ravus et Darlissa"),
    "raid-chillhowl.html": (chillhowl, "Chillhowl"),
    "raid-elder-tangleclaw.html": (tangleclaw, "Ancien Tangleclaw"),
    "raid-khalith.html": (khalith, "Khalith et Arrax"),
    "raid-amethrax.html": (amethrax, "Amethrax"),
    "raid-well-of-sorrow.html": (well, "Puits du Chagrin"),
    "raid-onyxia.html": (onyxia, "Onyxia"),
    "raid-anara.html": (anara, "Anara"),
    "raid-ancient-of-decay.html": (ancient, "Ancien de la décomposition"),
    "raid-council-of-thorns.html": (council, "Conseil des épines"),
    "raid-elder-minderel.html": (minderel, "Ancien Minderel"),
    "raid-gharalis.html": (gharalis, "Gharalis"),
    "raid-kathris.html": (kathris, "Kathris"),
    "raid-nythus.html": (nythus, "Nythus"),
    "raid-old-gloomlurker.html": (gloomlurker, "Vieux Gloomlurker"),
    "raid-sylvestris.html": (sylvestris, "Sylvestris"),
    "raid-time-lost-battalion.html": (battalion, "Bataillon perdu dans le temps"),
    "raid-tracker-stillwind.html": (stillwind, "Pisteur Mortebrise"),
    "raid-wild-king.html": (wildking, "Roi sauvage"),
    "raid-dellynar.html": (dellynar, "Del'lynar Chantebois"),
}
