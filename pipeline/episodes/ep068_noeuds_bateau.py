"""Pourquoi la vitesse d'un bateau se compte en nœuds. Même structure que le pilote.

Sources :
- Le loch à bateau (chip log) : planche de bois lestée jetée à l'arrière, qui reste à peu près sur place pendant
  que la ligne file ; nœuds à intervalles réguliers comptés pendant un temps fixe mesuré au sablier :
  Royal Museums Greenwich « Knots: measuring speed at sea » ; Wikipedia « Chip log » ; Britannica « knot (measurement) ».
- Intervalle d'environ 14,4 m (47 pieds 3 pouces) et sablier de 28 secondes : Britannica « knot » ; sabliers de
  28 s « common » : Wikipedia « Chip log ». Vérification : 1 852 m / 3 600 s x 28 s = 14,40 m.
- Première description imprimée : William Bourne, « A Regiment for the Sea », 1574 (Wikipedia « Chip log »).
  À l'écran : « Fin du XVIe siècle ».
- 1 nœud = 1 mille marin par heure : NOAA Ocean Service « What is the difference between a nautical mile and a knot? » ;
  RMG ; Britannica.
- Mille marin = historiquement 1 minute (1/60 de degré) de latitude ; « 1' latitude = 1 nautical mile » (RMG) ;
  cartes en latitude/longitude, d'où la commodité (NOAA). Fixé à exactement 1 852 m en 1929 (Conférence
  hydrographique internationale extraordinaire, Monaco) : Wikipedia « Nautical mile », NOAA.
  Équateur → pôle : 90° x 60' = 5 400 minutes, soit environ 5 400 milles (calcul).
- Les pilotes d'avion comptent aussi en nœuds : MIT « Ask an engineer » ; Wikipedia « Chip log », « Nautical mile ».
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep067 précédent).
COVER = dict(tag='Mer', l1='Pourquoi la vitesse', l2='des bateaux se compte en nœuds')

WATER = '#1d4a66'
WOOD = '#b98a55'
ROPE = '#d9c9a3'
SEA_Y = 1040
BOARD_X = 130
SP = 90          # écart entre deux nœuds (14,4 m)


def poly(f, pts, col, a):
    if a <= 0: return
    c = f.c; f.color(col, a)
    for i, (x, y) in enumerate(pts):
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.close_path(); c.fill()


def sea(f, a, t, y=SEA_Y, h=420, speed=1.0):
    if a <= 0: return
    f.rect(60, y, W - 120, h, WATER, a * 0.85, 22)
    for k in range(3):
        pts = []
        for i in range(41):
            xx = 80 + (W - 160) * i / 40
            yy = y + 30 + k * 70 + 9 * math.sin(i * 0.7 + t * 3 * speed + k * 1.3)
            pts.append((xx, yy))
        f.line(pts, INK, a * 0.25, 4)


def boat(f, a, sx, t, y=SEA_Y):
    """Voilier, poupe à gauche (sx), proue à droite."""
    bob = 6 * math.sin(t * 2.2)
    yb = y + bob
    if a <= 0: return (sx + 10, yb - 50)
    poly(f, [(sx, yb - 60), (sx + 300, yb - 60), (sx + 250, yb + 10), (sx + 20, yb + 10)], INK, a)
    f.rect(sx + 140, yb - 330, 10, 272, INK, a)
    poly(f, [(sx + 155, yb - 320), (sx + 155, yb - 80), (sx + 290, yb - 80)], SPARK, a * 0.95)
    poly(f, [(sx + 135, yb - 300), (sx + 135, yb - 80), (sx + 40, yb - 80)], MUTED, a * 0.9)
    return (sx + 10, yb - 50)


def board(f, a, x, y, t):
    if a <= 0: return
    y = y + 5 * math.sin(t * 2.6 + 1)
    poly(f, [(x - 34, y - 16), (x + 34, y - 16), (x, y + 30)], WOOD, a)


def rope(f, a, bx, by, sx, sy, count_from=None):
    """Ligne entre la planche et la poupe, avec un nœud tous les SP px. Renvoie le nombre de nœuds filés."""
    if a <= 0: return 0
    f.line([(bx, by), (sx, sy)], ROPE, a, 4)
    L = math.hypot(sx - bx, sy - by)
    n = int(L // SP)
    for k in range(1, n + 1):
        u = k * SP / L
        x, y = lerp(bx, sx, u), lerp(by, sy, u)
        f.circle(x, y, 11, SPARK, a)
    return n


def sandglass(f, a, x, y, p, s=1.0):
    """Sablier ; p = part écoulée 0→1."""
    if a <= 0: return
    w, h = 90 * s, 120 * s
    f.rect(x - w - 10, y - h - 16, 2 * w + 20, 14, WOOD, a, 6)
    f.rect(x - w - 10, y + h + 2, 2 * w + 20, 14, WOOD, a, 6)
    f.line([(x - w, y - h), (x + w, y - h), (x - 8, y), (x + 8, y), (x - w, y + h), (x + w, y + h),
            (x + 8, y), (x - 8, y), (x - w, y - h)], INK, a * 0.8, 4)
    top = (1 - p)
    if top > 0.01:
        yt = y - h * top
        hw = w * top
        poly(f, [(x - hw, yt), (x + hw, yt), (x, y - 4)], SPARK, a)
    if p > 0.01:
        yb = y + h - h * 0.75 * p
        poly(f, [(x - w, y + h), (x + w, y + h), (x, yb)], SPARK, a)
        if p < 0.99:
            f.line([(x, y), (x, y + h)], SPARK, a, 3)


def globe(f, a, t, cx, cy, r, p):
    """Terre vue de côté : méridien, équateur, et un arc de 1 minute grossi."""
    if a <= 0: return
    f.circle(cx, cy, r, OCEAN, a)
    f.circle(cx, cy, r, LINE, a, stroke=4)
    for lat in (-60, -30, 30, 60):
        yy = cy - r * math.sin(math.radians(lat))
        hw = r * math.cos(math.radians(lat))
        f.line([(cx - hw, yy), (cx + hw, yy)], LINE, a, 3)
    f.line([(cx - r, cy), (cx + r, cy)], MUTED, a, 4)
    f.text('équateur', cx - r + 20, cy - 14, 32, MUTED, a, DISPLAY, True, align='left')
    # méridien (droite) de l'équateur au pôle
    pts = [(cx + r * math.cos(math.radians(d)), cy - r * math.sin(math.radians(d))) for d in range(0, 91, 3)]
    f.line(pts, INK, a * 0.5, 4)
    f.circle(cx, cy - r, 9, INK, a)
    f.text('pôle', cx, cy - r - 24, 34, INK, a, DISPLAY, True)
    # angle depuis le centre
    ang = 90 * ease_io(p)
    f.line([(cx, cy), (cx + r * 0.95, cy)], SPARK, a * 0.6, 3)
    f.line([(cx, cy), (cx + r * 0.95 * math.cos(math.radians(ang)), cy - r * 0.95 * math.sin(math.radians(ang)))],
           SPARK, a, 4)
    arc = [(cx + r * math.cos(math.radians(d)), cy - r * math.sin(math.radians(d)))
           for d in [ang * i / 30 for i in range(31)]]
    if len(arc) > 1:
        f.line(arc, SPARK, a, 9)


def calc_line(f, a, s, y, col=INK, size=56):
    f.text(s, W/2, y, size, col, a, MONO, True)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi des nœuds ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : le voilier file, la corde à nœuds se déroule dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Les marins mesurent', 430, 84, 0.05, INK, t_out=o)
        words(f, 'la vitesse avec une corde.', 540, 72, 0.5, SPARK, t_out=o)
        sea(f, fo, t, speed=1.6)
        sx = lerp(BOARD_X + 40, 560, ease_io(seg(t, 0.0, 3.8)))
        st = boat(f, fo, sx, t)
        board(f, fo, BOARD_X, SEA_Y + 10, t)
        rope(f, fo, BOARD_X, SEA_Y + 10, *st)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Pas en km/h.', 430, 96, 4.2, INK, t_out=o1)
            words(f, 'En nœuds.', 550, 110, 4.7, SPARK, t_out=o1)
            v = int(round(20 * ease_io(seg(t, 4.8, 6.6))))
            big_center(f, f'{v} nœud' + ('s' if v > 1 else ''), 950, 150, INK, g1, bump(t, 6.6, 0.12), font=MONO)
            f.text('un cargo, en vitesse de croisière', W/2, 1060, 40, MUTED, g1 * ease(seg(t, 6.0, 6.3)),
                   DISPLAY, True)
            sea(f, g1, t, y=1180, h=280, speed=2.0)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Des nœuds…', 430, 96, 7.9, INK, t_out=o2)
            words(f, 'de corde ?', 550, 96, 8.4, SPARK, t_out=o2)
            # une corde qui défile avec ses nœuds
            off = (t - 7.8) * 160
            y = 900
            f.line([(80, y), (W - 80, y)], ROPE, g2, 6)
            for k in range(11):
                x = 90 + ((k * SP + off) % (11 * SP))
                if x <= W - 90:
                    f.circle(x, y, 16, SPARK, g2)
            f.text('Oui. Vraiment.', W/2, 1180, 64, INK, g2 * ease(seg(t, 9.0, 9.3)), DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Pourquoi compter', 820, 100, 11.0, INK, t_out=12.5)
        words(f, 'des nœuds ?', 950, 110, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : la planche jetée à l'eau (13.6–19.6)
        oa = 19.6
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Fin du XVIe siècle.', 430, 80, 13.6, INK, t_out=16.4)
            words(f, 'Une planche à l’eau.', 540, 80, 14.0, SPARK, t_out=16.4)
            words(f, 'Elle reste sur place.', 430, 80, 16.6, INK, t_out=oa)
            words(f, 'Le bateau, lui, avance.', 540, 72, 17.0, SPARK, t_out=oa)
            sea(f, ga, t)
            sx = lerp(BOARD_X + 40, BOARD_X + 40 + 1.5 * SP, ease_io(seg(t, 16.8, 19.4)))
            st = boat(f, ga, sx, t)
            drop = ease(seg(t, 14.6, 15.4))
            by = lerp(SEA_Y - 120, SEA_Y + 10, drop)
            bx = lerp(sx + 10, BOARD_X, ease_io(seg(t, 14.6, 15.6)))
            board(f, ga, bx, by, t)
            if drop > 0.95:
                rope(f, ga, bx, by, *st)
            f.text('le loch', BOARD_X + 10, SEA_Y + 130, 42, WOOD, ga * ease(seg(t, 15.6, 15.9)), DISPLAY, True,
                   align='left')
        # B : la corde file, le sablier coule (19.8–29.6)
        ob = 29.5
        gb = ease(seg(t, 19.7, 20.1)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'La corde se déroule.', 430, 80, 19.8, INK, t_out=23.6)
            words(f, 'Un nœud tous les 14,4 m.', 540, 68, 20.2, SPARK, t_out=23.6)
            words(f, 'Un sablier de 28 s.', 430, 80, 23.8, INK, t_out=ob)
            words(f, 'On compte les nœuds.', 540, 76, 24.2, SPARK, t_out=ob)
            sea(f, gb, t, speed=1.0 + seg(t, 24.4, 24.8))
            p = ease_io(seg(t, 24.6, 28.2))
            sx = lerp(BOARD_X + 40 + 1.5 * SP, 560, ease_io(seg(t, 20.0, 23.4)))
            st = boat(f, gb, sx, t)
            bx = BOARD_X - 6 * SP * p          # la caméra suit le bateau : la planche s'éloigne
            board(f, gb, bx, SEA_Y + 10, t)
            n_out = rope(f, gb, bx, SEA_Y + 10, *st)
            n0 = int((570 - BOARD_X) // SP)
            n = max(0, n_out - n0) if t >= 24.6 else 0
            ca = gb * ease(seg(t, 24.0, 24.3))
            sandglass(f, ca, 200, 790, p, 0.75)
            f.text(f'{n}', 420, 830, 130, SPARK, ca, MONO, True)
            f.text('nœuds', 420, 885, 40, MUTED, ca, DISPLAY, True)
            f.text('14,4 m', BOARD_X + SP / 2, SEA_Y + 130, 38, MUTED,
                   gb * ease(seg(t, 20.8, 21.1)) * (1 - seg(t, 23.4, 23.7)), MONO, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, '6 nœuds comptés :', 560, 80, 30.0, INK, t_out=o)
        big_center(f, '6 nœuds', 860, 190, SPARK, a, bump(t, 31.0, 0.18), font=MONO)
        f.text('de vitesse', W/2, 970, 48, MUTED, a * ease(seg(t, 31.6, 31.9)), DISPLAY, True)
        f.rect(170, 1150, 740, 150, OCEAN, a * ease(seg(t, 32.6, 32.9)) * 0.9, 28)
        f.text('1 nœud = 1 852 m', W/2, 1222, 56, INK, a * ease(seg(t, 32.8, 33.1)), MONO, True)
        f.text('par heure', W/2, 1280, 40, MUTED, a * ease(seg(t, 33.2, 33.5)), DISPLAY, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 120, 36.1, SPARK, t_out=37.9)
        # A : 14,4 m en 28 s = 1 852 m en 1 h (38.1–42.4)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '14,4 m en 28 s,', 430, 84, 38.2, INK, t_out=oa)
            words(f, 'c’est 1 852 m en 1 h.', 540, 76, 38.6, SPARK, t_out=oa)
            f.rect(130, 700, 820, 520, OCEAN, ga * 0.9, 30)
            calc_line(f, ga * ease(seg(t, 39.0, 39.3)), '1 h = 3 600 s', 820)
            calc_line(f, ga * ease(seg(t, 39.7, 40.0)), '3 600 ÷ 28 ≈ 128,6', 940)
            calc_line(f, ga * ease(seg(t, 40.4, 40.7)), '128,6 × 14,4 m', 1060)
            calc_line(f, ga * ease(seg(t, 41.0, 41.3)), '≈ 1 852 m', 1170, SPARK, 70)
        # B : 1 852 m = 1 minute de latitude (42.6–47.9)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Et 1 852 m, c’est', 430, 80, 42.7, INK, t_out=ob)
            words(f, '1 minute de latitude.', 540, 76, 43.1, SPARK, t_out=ob)
            globe(f, gb, t, W/2, 1010, 300, seg(t, 43.6, 45.4))
            f.text('1 degré = 60 minutes', W/2, 1450, 48, INK, gb * ease(seg(t, 45.4, 45.7)), DISPLAY, True)

    # S7 — l'escalade (48–56.4)
    if 48.0 <= t < 56.4:
        o1 = 52.4
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'De l’équateur au pôle :', 430, 76, 48.1, INK, t_out=o1)
            words(f, '90° = 5 400 milles.', 540, 80, 48.5, SPARK, t_out=o1)
            # règle de latitude qui se remplit
            x0, y0, y1 = 300, 1400, 680
            f.line([(x0, y0), (x0, y1)], LINE, g1, 10)
            p = ease_io(seg(t, 49.0, 51.4))
            f.line([(x0, y0), (x0, lerp(y0, y1, p))], SPARK, g1, 10)
            for k in range(10):
                yy = lerp(y0, y1, k / 9)
                f.line([(x0 - 22, yy), (x0 + 22, yy)], MUTED, g1, 4)
                f.text(f'{k * 10}°', x0 - 40, yy + 14, 34, MUTED, g1, MONO, True, align='right')
            m = int(round(5400 * p / 10.0)) * 10
            f.text(f'{fmt_int(m)}', 680, 1000, 110, SPARK, g1, MONO, True)
            f.text('milles marins', 680, 1070, 42, MUTED, g1, DISPLAY, True)
            f.text('Pratique sur une carte.', 680, 1250, 44, INK, g1 * ease(seg(t, 51.0, 51.3)), DISPLAY, True)
        o2 = 55.9
        g2 = ease(seg(t, 52.6, 52.9)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Les avions aussi', 430, 84, 52.7, INK, t_out=o2)
            words(f, 'volent en nœuds.', 540, 84, 53.1, SPARK, t_out=o2)
            px = lerp(140, 940, ease_io(seg(t, 52.8, 55.8)))
            py = 920 - 60 * math.sin(seg(t, 52.8, 55.8) * math.pi * 0.5)
            f.line([(140, 940), (px - 80, py + 10)], LINE, g2, 4, dash=[14, 12])
            poly(f, [(px - 90, py - 10), (px + 60, py - 10), (px + 90, py), (px + 60, py + 10), (px - 90, py + 10)],
                 INK, g2)
            poly(f, [(px - 10, py), (px + 20, py), (px - 30, py + 70), (px - 50, py + 70)], INK, g2)
            poly(f, [(px - 10, py), (px + 20, py), (px - 30, py - 70), (px - 50, py - 70)], INK, g2)
            poly(f, [(px - 90, py - 8), (px - 70, py - 8), (px - 95, py - 45), (px - 105, py - 45)], SPARK, g2)
            f.rect(190, 1150, 700, 130, OCEAN, g2 * ease(seg(t, 53.8, 54.1)) * 0.9, 28)
            f.text('Fixé à 1 852 m en 1929', W/2, 1232, 46, INK, g2 * ease(seg(t, 54.0, 54.3)), MONO, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        y = 820
        f.line([(140, y), (W - 140, y)], ROPE, a, 6)
        for k in range(8):
            q = ease(seg(t, 56.3 + 0.18 * k, 56.6 + 0.18 * k))
            f.circle(190 + k * 100, y, 16 * (0.6 + 0.4 * q), SPARK, a * q)
        words(f, 'Une vitesse en nœuds,', 1030, 72, 56.3, INK)
        words(f, 'c’est une corde qu’on comptait.', 1120, 60, 57.8, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1220, 600, 150, OCEAN, a, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1220, 600, 150, SPARK, a * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1315, 62, INK, a)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.5, 29.6, 47.9, 55.9)]
    ev += [(11.0, pop(520))]
    ev += [(15.3, clink())]
    ev += [(31.0, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(41.0, ding(880, amp=0.18))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
