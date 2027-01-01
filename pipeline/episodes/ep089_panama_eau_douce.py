"""Pourquoi le canal de Panama a besoin d'eau douce. Même structure que le pilote.

Sources :
- Japan Times (22 mars 2024), « water panama canal people » : « each vessel passing through the 80-kilometer
  transoceanic waterway uses some 193 million liters of water from Gatun Lake » ; « The lake also provides drinking
  water to about half of Panama's 4.5 million people » ; canal ouvert en 1914.
- MercoPress (7 juin 2023) : « each ship passing through the canal requires approximately 200 million liters of fresh
  water » ; « a dozen locks that elevate or lower ships by 26 meters » ; « The opening of the canal's locks releases
  millions of gallons of freshwater into the sea ».
- Linda Hall Library, « The Land Divided, the World United », Locks : « approximately 52 million gallons of fresh water
  for each ship » ; lac Gatún à 85 pieds ; « at the time, the largest man-made lake in the world ».
- ENR, « Panama Canal proposes new reservoir » : « about 50 million gallons of water with each transit » ; eau
  « lost to the open ocean » ; lac créé en 1913 en barrant le Chagres ; bassins d'économie des écluses néo-panamax
  (2016) « reuse 60% ».
- Ambassade du Panama, « The Panama Canal » : lac Gatún « 26 meters above sea level », voie de 80 km, ouverture 1914.
- Autorité du canal de Panama (pancanal.com, 3 oct. et 24 nov. 2023) : pluies d'octobre 2023 « the lowest on record
  since 1950 » ; « a gradual reduction to 18 daily transits would be necessary ».
- Seatrade Maritime (1er nov. 2023) : « normal capacity for 38 to 40 daily transits ».
Calculs : 193 à 200 millions de litres ≈ 200 millions ; piscine olympique 50 × 25 × 2 m = 2 500 m³ = 2,5 millions de L ;
200 ÷ 2,5 = 80 piscines (77 avec 193 millions : « environ 80 »). Profil du canal schématique (3 marches de chaque côté).
"""
import math
from lib import *
from kinetic import words, bump, big_center
from worldmap import WorldMap, PORTS

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro.
COVER = dict(tag='Mer', l1='Pourquoi le canal de Panama', l2='a besoin d’eau douce')

WATER = '#2f6f8f'
GROUND = '#1d3b50'
EDGE = '#2c5068'

AMERICAS = WorldMap(lon=(-120, -40), lat=(-8, 46), x=60, y=640, w=960)
ISTHME = WorldMap(lon=(-83.2, -76.8), lat=(7.2, 10.2), x=60, y=640, w=960)
CANAL = [(-79.92, 9.36), (-79.90, 9.27), (-79.82, 9.20), (-79.72, 9.13), (-79.66, 9.06),
         (-79.60, 8.99), (-79.56, 8.92), (-79.53, 8.86)]

# ---------- profil du canal ----------
SEA_Y = 1170; K = 13.5; FLOOR = 1290
L = [0.0, 26 / 3, 52 / 3, 26.0]
# (x0, x1, bas, haut, t_in, t_out, côté)
CH = [(200, 270, L[0], L[1], 15.6, 16.6, 'up'), (270, 340, L[1], L[2], 17.1, 18.1, 'up'),
      (340, 410, L[2], L[3], 18.6, 19.6, 'up'),
      (670, 740, L[2], L[3], 23.0, 23.9, 'down'), (740, 810, L[1], L[2], 24.4, 25.3, 'down'),
      (810, 880, L[0], L[1], 25.8, 26.7, 'down')]
KEYS = [(14.6, 110, 0), (15.6, 235, 0), (16.6, 235, L[1]), (17.1, 305, L[1]), (18.1, 305, L[2]),
        (18.6, 375, L[2]), (19.6, 375, L[3]), (23.0, 705, L[3]), (23.9, 705, L[2]), (24.4, 775, L[2]),
        (25.3, 775, L[1]), (25.8, 845, L[1]), (26.7, 845, 0), (27.7, 975, 0)]


def ship_state(t):
    if t <= KEYS[0][0]: return KEYS[0][1], KEYS[0][2]
    for (t0, x0, l0), (t1, x1, l1) in zip(KEYS, KEYS[1:]):
        if t <= t1:
            u = ease_io(seg(t, t0, t1))
            return lerp(x0, x1, u), lerp(l0, l1, u)
    return KEYS[-1][1], KEYS[-1][2]


def wy(level): return SEA_Y - level * K


def ship(f, x, y, s, a, col=INK):
    """Petit cargo vu de profil ; y = ligne de flottaison."""
    if a <= 0: return
    c = f.c
    c.move_to(x - 44 * s, y - 16 * s); c.line_to(x + 50 * s, y - 16 * s); c.line_to(x + 36 * s, y + 6 * s)
    c.line_to(x - 38 * s, y + 6 * s); c.close_path(); f.color(col, a); c.fill()
    f.rect(x - 36 * s, y - 34 * s, 22 * s, 18 * s, SPARK, a, 2)
    f.rect(x - 10 * s, y - 30 * s, 20 * s, 14 * s, RED, a, 2)
    f.rect(x + 14 * s, y - 30 * s, 20 * s, 14 * s, EARTH, a, 2)


def profile(f, t, a):
    if a <= 0: return
    sx, lev = ship_state(t)
    # mers et lac
    f.rect(80, wy(0), 120, FLOOR - wy(0), WATER, a)
    f.rect(880, wy(0), 120, FLOOR - wy(0), WATER, a)
    f.rect(410, wy(26), 260, FLOOR - 60 - wy(26), WATER, a)
    f.rect(410, FLOOR - 60, 260, 60 + 20, GROUND, a)
    for x0, x1, lo, hi, tin, tout, side in CH:
        if tin <= t <= tout: lv = lev
        elif side == 'up':
            lv = lo if t < tin else hi - (hi - lo) * ease(seg(t, tout + 0.3, tout + 1.5))
        else:
            lv = hi if t < tin else lo
        floor = wy(lo) + 50
        f.rect(x0, floor, x1 - x0, FLOOR + 20 - floor, GROUND, a)
        f.rect(x0 + 3, wy(lv), x1 - x0 - 6, floor - wy(lv), WATER, a)
        f.rect(x0 - 3, wy(hi) - 14, 6, floor - wy(hi) + 14, EDGE, a)
    f.rect(877, wy(L[1]) - 14, 6, wy(0) + 50 - wy(L[1]) + 14, EDGE, a)
    f.rect(407, wy(26) - 14, 6, 30, EDGE, a); f.rect(667, wy(26) - 14, 6, 30, EDGE, a)
    f.rect(60, FLOOR + 20, 960, 8, LINE, a)
    f.text('Atlantique', 140, wy(0) + 70, 28, INK, a, DISPLAY, True)
    f.text('Pacifique', 940, wy(0) + 70, 28, INK, a, DISPLAY, True)
    f.text('Lac Gatún', 540, wy(26) + 70, 34, INK, a, DISPLAY, True)
    ship(f, sx, wy(lev), 0.8, a)


def pipe_flow(f, pts, t, a, n=6, speed=1.2):
    f.line(pts, EDGE, a, 16)
    f.line(pts, WATER, a, 8)
    tot = sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
    for k in range(n):
        d = ((t * speed + k / n) % 1.0) * tot
        for p, q in zip(pts, pts[1:]):
            s = math.dist(p, q)
            if d <= s:
                u = d / s; f.circle(lerp(p[0], q[0], u), lerp(p[1], q[1], u), 7, INK, a * 0.9); break
            d -= s


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 250, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi de l’eau douce ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : 80 piscines qui se vident
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'À Panama, chaque navire', 400, 80, 0.05, INK, t_out=o)
        words(f, 'vide environ 80 piscines', 510, 80, 0.45, SPARK, t_out=o)
        words(f, 'd’eau douce.', 620, 80, 0.95, INK, t_out=o)
        p = seg(t, 0.0, 3.6)
        for k in range(80):
            i, j = k % 8, k // 8
            x = 180 + i * 92; y = 760 + j * 68
            f.rect(x, y, 80, 52, LINE, fo * 0.9, 8)
            full = 1 - clamp(p * 80 - k)
            if full > 0: f.rect(x + 4, y + 4 + 44 * (1 - full), 72, 44 * full, WATER, fo, 6)
        n = min(80, int(p * 80))
        f.text(f'{n}', W/2, 1520, 64, SPARK, fo * ease(seg(t, 0.3, 0.6)), MONO, True)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Le canal relie', 430, 84, 4.2, INK, t_out=o1)
            words(f, 'deux océans.', 540, 90, 4.6, SPARK, t_out=o1)
            AMERICAS.draw(f, g1)
            pa = g1 * ease(seg(t, 5.0, 5.3))
            AMERICAS.port(f, *PORTS['Panama'], '', pa, SPARK, 14)
            x, y = AMERICAS.xy(*PORTS['Panama'])
            f.circle(x, y, 14 + 30 * ((t - 5) % 1.2), SPARK, pa * 0.6 * (1 - ((t - 5) % 1.2) / 1.2), 3)
            f.text('Pacifique', 230, 1130, 40, INK, g1 * ease(seg(t, 5.5, 5.8)), DISPLAY, True)
            f.text('Atlantique', 860, 1000, 40, INK, g1 * ease(seg(t, 5.9, 6.2)), DISPLAY, True)
            f.text('80 km de canal, ouvert en 1914', W/2, 1440, 46, MUTED, g1 * ease(seg(t, 6.2, 6.5)), DISPLAY, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Logique :', 440, 80, 7.9, MUTED, t_out=o2)
            words(f, 'un fossé d’eau de mer.', 550, 84, 8.2, INK, t_out=o2)
            f.rect(80, 1000, 920, 260, GROUND, g2)
            f.rect(80, 960, 920, 180, WATER, g2)
            ship(f, lerp(160, 920, ease_io(seg(t, 8.4, 10.6))), 960, 1.2, g2)
            f.text('Pas besoin d’eau douce ?', W/2, 1400, 56, INK, g2 * ease(seg(t, 9.2, 9.5)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Alors pourquoi', 820, 96, 11.1, INK, t_out=12.7)
        words(f, 'de l’eau douce ?', 950, 96, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : le profil du canal, le navire monte et redescend
    if 13.5 <= t < 30.0:
        o = 29.4
        g = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, o, o + 0.3))
        sx, lev = ship_state(t)
        f.text(f'{lev:.0f} m', 300, 480, 80, SPARK, g, MONO, True)
        f.text('au-dessus de la mer', 300, 530, 32, MUTED, g, DISPLAY, False)
        done = sum(1 for c in CH if t >= c[5])
        f.text(f'{done}/6', 790, 480, 80, INK, g, MONO, True)
        f.text('sas franchis', 790, 530, 32, MUTED, g, DISPLAY, False)
        profile(f, t, g)
        lab = ''
        if t < 16.0: lab = 'Le canal est un escalier.'
        elif t < 20.0: lab = 'Ton navire monte de 26 m.'
        elif t < 23.0: lab = 'Il traverse un lac.'
        elif t < 27.0: lab = 'Puis il redescend.'
        else: lab = 'Chaque marche : un sas d’eau.'
        f.text(lab, W/2, 1460, 58, INK, g, DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Par navire, il faut', 560, 72, 30.0, INK, t_out=o)
        big_center(f, '≈ 200', 880, 240, SPARK, a, bump(t, 30.6, 0.15))
        f.text('millions de litres', W/2, 1010, 70, INK, a * ease(seg(t, 31.2, 31.5)), DISPLAY, True)
        f.text('d’eau douce du lac.', W/2, 1240, 54, MUTED, a * ease(seg(t, 32.4, 32.7)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : la gravité, puis la mer
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Aucune pompe.', 440, 84, 38.2, INK, t_out=oa)
            words(f, 'Juste la gravité.', 550, 84, 38.6, SPARK, t_out=oa)
            f.rect(120, 760, 420, 190, WATER, ga, 10)
            f.rect(120, 950, 420, 40, GROUND, ga)
            f.text('Lac Gatún', 330, 870, 40, INK, ga, DISPLAY, True)
            # sas en contrebas qui se remplit
            f.rect(600, 1060, 360, 320, GROUND, ga, 6)
            f.rect(620, 1060, 320, 300, DEEP, ga)
            u = ease_io(seg(t, 39.6, 42.2))
            top = lerp(1300, 1080, u)
            f.rect(620, top, 320, 1360 - top, WATER, ga)
            ship(f, 780, top, 1.1, ga * ease(seg(t, 39.0, 39.3)))
            if 39.4 < t < 42.4:
                pipe_flow(f, [(520, 980), (560, 980), (560, 1340), (620, 1340)], t, ga)
            f.text('l’eau descend dans le sas', W/2, 1480, 50, INK, ga * ease(seg(t, 39.8, 40.1)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Pour redescendre,', 440, 84, 43.3, INK, t_out=ob)
            words(f, 'on la vide dans la mer.', 550, 84, 43.7, SPARK, t_out=ob)
            f.rect(120, 760, 360, 400, GROUND, gb, 6)
            f.rect(140, 760, 320, 380, DEEP, gb)
            u = ease_io(seg(t, 44.4, 46.8))
            top = lerp(790, 1080, u)
            f.rect(140, top, 320, 1140 - top, WATER, gb)
            ship(f, 300, top, 1.1, gb)
            f.rect(600, 1240, 360, 160, WATER, gb, 10)
            f.text('Océan', 780, 1340, 44, INK, gb, DISPLAY, True)
            if 44.2 < t < 47.0:
                pipe_flow(f, [(460, 1120), (540, 1120), (540, 1280), (600, 1280)], t, gb)
            f.text('Elle ne remonte jamais.', W/2, 1520, 52, INK, gb * ease(seg(t, 45.4, 45.7)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : sécheresse 2023, eau potable
    if 48.0 <= t < 56.4:
        o = 55.9
        g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o, o + 0.3))
        oa = 52.0
        words(f, 'En 2023 : pluies au plus bas', 410, 66, 48.1, INK, t_out=oa)
        words(f, 'depuis 1950.', 510, 80, 48.6, SPARK, t_out=oa)
        words(f, 'Et la moitié des Panaméens', 410, 66, 52.3, INK, t_out=o)
        words(f, 'boit l’eau de ce lac.', 510, 80, 52.7, SPARK, t_out=o)
        ISTHME.draw(f, g)
        ISTHME.route(f, CANAL, ease(seg(t, 48.6, 49.6)), g, SPARK, 8, ghost=False)
        ISTHME.port(f, *CANAL[0], 'Colón', g, INK, 10, 32, -24)
        ISTHME.port(f, *CANAL[-1], 'Panama', g, INK, 10, 32, 50)
        ga = g * ease(seg(t, 49.6, 49.9)) * (1 - seg(t, 52.0, 52.3))
        if ga > 0:
            n = round(lerp(38, 18, ease_io(seg(t, 50.0, 51.4))))
            big_center(f, f'{n}', 1320, 190, SPARK if n < 38 else INK, ga, bump(t, 51.4, 0.12))
            f.text('navires par jour, contre 38 à 40 avant', W/2, 1420, 42, MUTED, ga, DISPLAY, True)
        gb = g * ease(seg(t, 52.4, 52.7))
        if gb > 0:
            for k in range(10):
                x = 165 + k * 83
                col = SPARK if k < 5 else LINE
                f.circle(x, 1250, 24, col, gb * ease(seg(t, 52.8 + k * 0.08, 53.1 + k * 0.08)))
                f.rect(x - 26, 1282, 52, 90, col, gb * ease(seg(t, 52.8 + k * 0.08, 53.1 + k * 0.08)), 20)
            f.text('le même lac que les navires', W/2, 1470, 46, MUTED, gb * ease(seg(t, 53.8, 54.1)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        ship(f, W/2 + 40 * math.sin((t - 56) * 0.8), 800, 2.2, a)
        f.rect(140, 806, 800, 14, WATER, a, 7)
        words(f, 'Le canal ne manque pas de mer.', 1030, 62, 56.3, INK)
        words(f, 'Il manque de pluie.', 1125, 76, 57.8, SPARK)
        a2 = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1300, 600, 150, OCEAN, a2, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1300, 600, 150, SPARK, a2 * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1395, 62, INK, a2)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.7, 29.6, 47.9, 55.9)]
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(51.4, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
