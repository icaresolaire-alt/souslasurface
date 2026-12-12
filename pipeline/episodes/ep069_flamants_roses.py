"""Pourquoi les flamants sont roses. Même structure que le pilote.

Sources (vérifiées le 12 déc. 2026) :
- Poussins gris/blanc-gris à l'éclosion : Smithsonian's National Zoo « Why are flamingos pink? And other flamingo
  facts » ; San Diego Zoo Wildlife Alliance « Flamingo » (« gray down feathers ») ; Live Science « Why are
  flamingos pink? ». Plusieurs années pour devenir roses : National Zoo (« several years ») ; LA Zoo (« about two
  years »). À l'écran : « Il lui faut des années pour rosir ».
- Le rose vient des caroténoïdes de l'alimentation (algues microscopiques, artémias / petites crevettes) :
  National Zoo ; Science Focus « Why are flamingos pink? » (Dr Paul Rose, le foie transforme les caroténoïdes en
  pigments) ; Live Science (bêta-carotène des algues) ; Scientific American blog « Flamingo hows, wheres and whys ».
- Même famille de pigments que la carotte : San Diego Zoo (« like the pigments of carrots ») ; National Zoo.
- Plus de pigments dans l'alimentation = plus rose (de rose pâle à cramoisi) : Live Science. Sans caroténoïdes, les
  nouvelles plumes poussent plus pâles : Live Science.
- Au zoo, nourriture enrichie en pigment (canthaxanthine) pour garder la couleur : LA Zoo ; San Diego Zoo (granulés).
- Les deux parents nourrissent le poussin avec du « lait de jabot » et pâlissent pendant ce temps (rose pâle ou
  blanc), puis reprennent leur couleur : San Diego Zoo ; Scientific American ; National Zoo (« both parents »).
"""
import math
import cairo
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep068 précédent).
COVER = dict(tag='Science', l1='Les flamants naissent gris.', l2='D’où vient leur rose ?')

GREY = '#9aa3a6'
PINK = '#f2849f'
CRIMSON = '#e0476a'
PALE = '#f5d3db'
ORANGE = '#ff8a3d'
ALGA = '#4a9b7a'
WATER = '#1d4a66'
BEAK = '#e9e2d6'


def mix(c1, c2, p):
    p = clamp(p)
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{int(round(lerp(x, y, p))):02x}' for x, y in zip(a, b))


def ell(f, x, y, rx, ry, col, a, rot=0.0):
    if a <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry)
    c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    f.color(col, a); c.fill()


def poly(f, pts, col, a):
    if a <= 0: return
    c = f.c; f.color(col, a)
    for i, (x, y) in enumerate(pts):
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.close_path(); c.fill()


def curve(f, p0, p1, p2, p3, col, a, w):
    if a <= 0: return
    c = f.c; f.color(col, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(*p0); c.curve_to(*p1, *p2, *p3); c.stroke()


def bez(p0, p1, p2, p3, u):
    v = 1 - u
    return (v**3 * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u**3 * p3[0],
            v**3 * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u**3 * p3[1])


def neck_pts(x, y, s, feed):
    """Points de contrôle du cou : debout (feed=0) ou tête dans l'eau (feed=1)."""
    p0 = (x + 85 * s, y - 25 * s)
    up = [(x + 160 * s, y - 120 * s), (x - 30 * s, y - 220 * s), (x + 40 * s, y - 330 * s)]
    dn = [(x + 200 * s, y - 140 * s), (x + 290 * s, y - 60 * s), (x + 270 * s, y + 170 * s)]
    p1, p2, p3 = [(lerp(u[0], d[0], feed), lerp(u[1], d[1], feed)) for u, d in zip(up, dn)]
    return p0, p1, p2, p3


def flamingo(f, a, x, y, s, col, t=0.0, feed=0.0):
    """Flamant debout sur une patte ; (x, y) = centre du corps."""
    if a <= 0: return
    bob = 4 * s * math.sin(t * 2.0)
    y = y + bob
    # pattes
    f.line([(x - 5 * s, y + 50 * s), (x - 5 * s, y + 360 * s - bob)], mix(col, '#c96b80', 0.4), a, 7 * s)
    f.line([(x + 15 * s, y + 50 * s), (x + 30 * s, y + 160 * s), (x - 20 * s, y + 200 * s),
            (x + 15 * s, y + 220 * s)], mix(col, '#c96b80', 0.4), a, 7 * s)
    # queue + corps
    poly(f, [(x - 100 * s, y - 20 * s), (x - 175 * s, y + 5 * s), (x - 105 * s, y + 35 * s)], mix(col, '#000000', 0.25), a)
    ell(f, x, y, 125 * s, 62 * s, col, a, -0.08)
    ell(f, x - 15 * s, y - 8 * s, 80 * s, 36 * s, mix(col, '#000000', 0.12), a, -0.12)
    # cou
    p0, p1, p2, p3 = neck_pts(x, y, s, feed)
    curve(f, p0, p1, p2, p3, col, a, 24 * s)
    # tête + bec
    hx, hy = p3
    f.circle(hx, hy, 30 * s, col, a)
    d = 1 - 2 * feed
    poly(f, [(hx + 15 * s, hy - 18 * s * d), (hx + 75 * s, hy - 4 * s * d), (hx + 85 * s, hy + 30 * s * d),
             (hx + 70 * s, hy + 45 * s * d), (hx + 20 * s, hy + 12 * s * d)], BEAK, a)
    poly(f, [(hx + 72 * s, hy + 2 * s * d), (hx + 85 * s, hy + 30 * s * d), (hx + 70 * s, hy + 45 * s * d),
             (hx + 62 * s, hy + 20 * s * d)], '#1a1a1a', a)
    f.circle(hx + 6 * s, hy - 8 * s * d, 5 * s, '#1a1a1a', a)


def chick(f, a, x, y, s, t):
    """Poussin gris tout rond, bec droit."""
    if a <= 0: return
    hop = abs(math.sin(t * 4.0)) * 18 * s
    y = y - hop
    f.line([(x - 20 * s, y + 70 * s), (x - 20 * s, y + 130 * s + hop)], '#7d8689', a, 8 * s)
    f.line([(x + 20 * s, y + 70 * s), (x + 20 * s, y + 130 * s + hop)], '#7d8689', a, 8 * s)
    ell(f, x, y, 95 * s, 82 * s, GREY, a)
    for k in range(7):
        ang = k * 0.9 + t * 0.6
        ell(f, x + 70 * s * math.cos(ang), y + 55 * s * math.sin(ang), 26 * s, 22 * s, mix(GREY, INK, 0.15), a * 0.7)
    f.circle(x + 55 * s, y - 95 * s, 48 * s, GREY, a)
    poly(f, [(x + 95 * s, y - 105 * s), (x + 150 * s, y - 95 * s), (x + 95 * s, y - 85 * s)], '#6f7275', a)
    f.circle(x + 68 * s, y - 108 * s, 7 * s, '#1a1a1a', a)


def water(f, a, t, y, h=360):
    if a <= 0: return
    f.rect(60, y, W - 120, h, WATER, a * 0.85, 22)
    for k in range(3):
        pts = [(80 + (W - 160) * i / 40, y + 30 + k * 70 + 8 * math.sin(i * 0.7 + t * 2.4 + k * 1.3))
               for i in range(41)]
        f.line(pts, INK, a * 0.2, 4)


def alga(f, a, x, y, r, p):
    """Cellule d'algue ; p = remplissage en pigments."""
    if a <= 0: return
    f.circle(x, y, r, ALGA, a)
    for k in range(5):
        if p * 5 > k:
            ang = k * 1.26 + 0.4
            f.circle(x + r * 0.45 * math.cos(ang), y + r * 0.45 * math.sin(ang), r * 0.22, ORANGE,
                     a * clamp(p * 5 - k))


def shrimp(f, a, x, y, s, col, t, flip=False):
    if a <= 0: return
    d = -1 if flip else 1
    pts = [(x + d * (60 - 12 * i) * s, y + 25 * s * math.sin(i * 0.45) + 3 * math.sin(t * 6 + i)) for i in range(11)]
    for i, (px, py) in enumerate(pts):
        f.circle(px, py, (14 - i * 0.8) * s, col, a)
    f.line([pts[0], (pts[0][0] + d * 50 * s, pts[0][1] - 25 * s)], col, a, 3)
    f.line([pts[0], (pts[0][0] + d * 55 * s, pts[0][1] - 5 * s)], col, a, 3)
    f.circle(pts[0][0] + d * 4 * s, pts[0][1] - 6 * s, 3.5 * s, '#1a1a1a', a)


def carrot(f, a, x, y, s):
    if a <= 0: return
    poly(f, [(x - 40 * s, y - 90 * s), (x + 40 * s, y - 90 * s), (x, y + 140 * s)], ORANGE, a)
    for dx in (-22, 0, 22):
        f.line([(x, y - 90 * s), (x + dx * s * 1.6, y - 160 * s)], ALGA, a, 10 * s)
    for k in range(3):
        yy = y - 40 * s + k * 50 * s
        f.line([(x - 22 * s + k * 6 * s, yy), (x - 5 * s, yy + 6 * s)], '#c9662a', a, 4)


def feather(f, a, x, y, s, col):
    if a <= 0: return
    ell(f, x, y, 26 * s, 70 * s, col, a, 0.35)
    f.line([(x - 22 * s, y + 70 * s), (x + 22 * s, y - 70 * s)], mix(col, '#000000', 0.25), a, 4)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('D’où vient le rose ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : un poussin gris qui sautille dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Un flamant naît', 430, 92, 0.05, INK, t_out=o)
        words(f, 'tout gris.', 545, 100, 0.45, SPARK, t_out=o)
        chick(f, fo * ease(seg(t, 0.0, 0.25)), W/2 - 40, 1030, 1.6 * (0.85 + 0.15 * ease(seg(t, 0, 0.6))), t)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Adulte, il devient', 430, 88, 4.2, INK, t_out=o1)
            words(f, 'rose vif.', 545, 104, 4.7, SPARK, t_out=o1)
            p = ease_io(seg(t, 5.0, 6.8))
            flamingo(f, g1, W/2 - 60, 1040, 1.1, mix(GREY, PINK, p), t)
            f.text('Il lui faut des années.', W/2, 1510, 46, MUTED, g1 * ease(seg(t, 6.2, 6.5)), DISPLAY, True)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Ce rose,', 430, 96, 7.9, INK, t_out=o2)
            words(f, 'il ne le fabrique pas.', 545, 80, 8.3, SPARK, t_out=o2)
            flamingo(f, g2, W/2 - 60, 1040, 1.1, PINK, t)
            for k, (qx, qy) in enumerate([(220, 800), (860, 760), (900, 1120)]):
                q = ease(seg(t, 8.8 + 0.25 * k, 9.1 + 0.25 * k))
                f.text('?', qx, qy - 10 * math.sin(t * 3 + k), 90, SPARK, g2 * q, DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'D’où vient', 820, 110, 11.0, INK, t_out=12.5)
        words(f, 'ce rose ?', 950, 120, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : algues microscopiques pleines de pigments (13.6–19.6)
        oa = 19.6
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Dans l’eau salée,', 430, 84, 13.6, INK, t_out=16.4)
            words(f, 'des algues minuscules.', 545, 74, 14.0, SPARK, t_out=16.4)
            words(f, 'Elles sont pleines', 430, 84, 16.6, INK, t_out=oa)
            words(f, 'de pigments orange.', 545, 80, 17.0, SPARK, t_out=oa)
            water(f, ga, t, 760, 640)
            p = ease_io(seg(t, 16.8, 18.6))
            for k in range(9):
                ax = 210 + (k % 3) * 330 + 30 * math.sin(t * 0.8 + k)
                ay = 900 + (k // 3) * 180 + 20 * math.cos(t * 0.9 + k * 1.7)
                alga(f, ga * ease(seg(t, 14.0 + 0.12 * k, 14.4 + 0.12 * k)), ax, ay, 62, p)
            f.text('au microscope', W/2, 1450, 38, MUTED, ga * ease(seg(t, 14.8, 15.1)), DISPLAY, True)
        # B : les petites crevettes mangent les algues (19.8–24.6)
        ob = 24.6
        gb = ease(seg(t, 19.7, 20.1)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'De petites crevettes', 430, 80, 19.8, INK, t_out=ob)
            words(f, 'mangent ces algues.', 545, 80, 20.2, SPARK, t_out=ob)
            water(f, gb, t, 760, 640)
            p = ease_io(seg(t, 21.0, 23.8))
            for k in range(3):
                sx = lerp(180, 860, (seg(t, 19.8, 24.6) + k * 0.33) % 1.0)
                sy = 920 + k * 190
                shrimp(f, gb, sx, sy, 1.5, mix('#c9c2b0', ORANGE, p), t)
                for j in range(3):
                    axx = sx + 120 + j * 70
                    eaten = axx < sx + 140 + 260 * p
                    if not eaten:
                        alga(f, gb, axx, sy + 10, 18, 1.0)
            f.text('des artémias', W/2, 1450, 38, MUTED, gb * ease(seg(t, 20.8, 21.1)), DISPLAY, True)
        # C : le flamant filtre les crevettes et rosit (24.8–29.6)
        oc = 29.5
        gc = ease(seg(t, 24.7, 25.1)) * (1 - seg(t, oc, oc + 0.3))
        if gc > 0:
            words(f, 'Le flamant filtre', 430, 88, 24.8, INK, t_out=oc)
            words(f, 'les crevettes.', 545, 88, 25.2, SPARK, t_out=oc)
            water(f, gc, t, 1110, 300)
            feed = ease_io(seg(t, 25.2, 26.0)) * (1 - ease_io(seg(t, 28.6, 29.3)))
            p = ease_io(seg(t, 26.2, 28.6))
            fx, fy, fs = 330, 960, 1.05
            flamingo(f, gc, fx, fy, fs, mix(GREY, PINK, p), 0.0, feed)
            # pigments qui remontent le long du cou
            if 26.0 < t < 28.8:
                pts = neck_pts(fx, fy, fs, feed)
                for k in range(6):
                    u = 1 - ((t * 0.9 + k / 6) % 1.0)
                    x, y = bez(*pts, u)
                    f.circle(x, y, 9, ORANGE, gc)
            # jauge de rose
            f.rect(870, 760, 60, 420, LINE, gc, 30)
            f.rect(870, 760 + 420 * (1 - p), 60, 420 * p, PINK, gc, 30)
            f.text('rose', 900, 735, 40, MUTED, gc, DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Son rose vient', 500, 84, 30.0, INK, t_out=o)
        big_center(f, 'de son assiette.', 700, 112, SPARK, a, bump(t, 31.0, 0.14), font=DISPLAY)
        b = a * ease(seg(t, 32.0, 32.3))
        f.rect(140, 860, 800, 560, OCEAN, b * 0.9, 30)
        f.text('Des caroténoïdes :', W/2, 950, 56, INK, b, DISPLAY, True)
        f.text('la même famille', W/2, 1030, 48, MUTED, a * ease(seg(t, 32.5, 32.8)), DISPLAY, True)
        f.text('que dans la carotte.', W/2, 1090, 48, MUTED, a * ease(seg(t, 32.7, 33.0)), DISPLAY, True)
        cs = ease(seg(t, 33.0, 33.4))
        carrot(f, a * cs, W/2, 1260 + 8 * math.sin(t * 2.5), 0.8 * (0.8 + 0.2 * cs))

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 120, 36.1, SPARK, t_out=37.9)
        # A : le foie transforme, les plumes neuves se colorent (38.1–42.4)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Son foie transforme', 430, 80, 38.2, INK, t_out=oa)
            words(f, 'ces pigments.', 545, 88, 38.6, SPARK, t_out=oa)
            # chaîne : pigment -> foie -> plumes
            f.circle(220, 900, 50, ORANGE, ga * ease(seg(t, 38.9, 39.2)))
            f.text('pigment', 220, 1000, 36, MUTED, ga * ease(seg(t, 38.9, 39.2)), DISPLAY, True)
            ell(f, 540, 900, 110, 70, '#8a3b3b', ga * ease(seg(t, 39.4, 39.7)))
            f.text('foie', 540, 913, 40, INK, ga * ease(seg(t, 39.4, 39.7)), DISPLAY, True)
            f.text('plumes neuves', 860, 1000, 36, MUTED, ga * ease(seg(t, 40.0, 40.3)), DISPLAY, True)
            for k in range(2):
                q = seg(t, 39.2 + 0.9 * k, 39.8 + 0.9 * k)
                if 0 < q < 1:
                    x0, x1 = (280, 420) if k == 0 else (660, 790)
                    f.circle(lerp(x0, x1, q), 900, 12, ORANGE, ga)
            for k in range(3):
                pc = ease(seg(t, 40.4 + 0.35 * k, 40.9 + 0.35 * k))
                feather(f, ga * ease(seg(t, 40.0, 40.3)), 800 + 60 * k, 890 + 8 * math.sin(t * 2 + k), 0.9,
                        mix(GREY, PINK, pc))
            f.rect(140, 1150, 800, 130, OCEAN, ga * ease(seg(t, 40.8, 41.1)) * 0.9, 28)
            f.text('Elles poussent roses.', W/2, 1232, 54, INK, ga * ease(seg(t, 41.0, 41.3)), DISPLAY, True)
        # B : plus il en mange, plus il est rose (42.6–47.9)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Plus il en mange,', 430, 88, 42.7, INK, t_out=ob)
            words(f, 'plus il est rose.', 545, 88, 43.1, SPARK, t_out=ob)
            cols = [PALE, '#f5b3c3', PINK, '#ea6585', CRIMSON]
            for k, col in enumerate(cols):
                q = ease(seg(t, 43.5 + 0.35 * k, 43.9 + 0.35 * k))
                flamingo(f, gb * q, 140 + 200 * k, 1000 + 15 * (1 - q), 0.42, col, t + k)
            f.line([(140, 1240), (940, 1240)], LINE, gb, 8)
            p = ease_io(seg(t, 45.2, 46.8))
            f.line([(140, 1240), (lerp(140, 940, p), 1240)], SPARK, gb, 8)
            f.text('peu de pigments', 140, 1300, 34, MUTED, gb * ease(seg(t, 45.0, 45.3)), DISPLAY, True, align='left')
            f.text('beaucoup', 940, 1300, 34, MUTED, gb * ease(seg(t, 46.5, 46.8)), DISPLAY, True, align='right')

    # S7 — l'escalade (48–56.4)
    if 48.0 <= t < 56.4:
        o1 = 52.4
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Au zoo, on ajoute', 430, 84, 48.1, INK, t_out=o1)
            words(f, 'ce pigment au repas.', 545, 78, 48.5, SPARK, t_out=o1)
            p = ease_io(seg(t, 49.2, 50.4))
            r = ease_io(seg(t, 50.8, 52.0))
            flamingo(f, g1, 330, 960, 0.95, mix(mix(PINK, PALE, p), PINK, r), t)
            # gamelle
            bw = ease(seg(t, 50.4, 50.7))
            poly(f, [(640, 1180), (940, 1180), (900, 1260), (680, 1260)], CAPITAL, g1 * bw)
            for k in range(7):
                f.circle(690 + 34 * k, 1172 - 6 * (k % 2), 16, ORANGE, g1 * bw)
            f.text('sinon, il pâlit', 790, 900, 42, MUTED, g1 * ease(seg(t, 49.4, 49.7)) * (1 - seg(t, 50.6, 50.9)),
                   DISPLAY, True)
            f.text('il reste rose', 790, 900, 42, SPARK, g1 * ease(seg(t, 51.0, 51.3)), DISPLAY, True)
        o2 = 55.9
        g2 = ease(seg(t, 52.6, 52.9)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Et les parents qui', 430, 84, 52.7, INK, t_out=o2)
            words(f, 'nourrissent pâlissent.', 545, 78, 53.1, SPARK, t_out=o2)
            p = ease_io(seg(t, 53.6, 55.2))
            flamingo(f, g2, 360, 960, 0.95, mix(PINK, PALE, p), t)
            chick(f, g2, 790, 1160, 0.85, t)
            for k in range(5):
                u = (t * 0.8 + k / 5) % 1.0
                f.circle(lerp(450, 760, u), lerp(700, 1030, u) - 60 * math.sin(math.pi * u), 9, ORANGE,
                         g2 * ease(seg(t, 53.4, 53.7)))
            f.rect(190, 1370, 700, 110, OCEAN, g2 * ease(seg(t, 54.0, 54.3)) * 0.9, 28)
            f.text('Le poussin prend leur rose.', W/2, 1440, 44, INK, g2 * ease(seg(t, 54.2, 54.5)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        flamingo(f, a, W/2 - 60, 620, 0.85, PINK, t)
        words(f, 'Un flamant rose,', 1030, 80, 56.3, INK)
        words(f, 'c’est un flamant bien nourri.', 1120, 62, 57.8, SPARK)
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
    ev += [(31.0, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(41.0, ding(880, amp=0.18))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
