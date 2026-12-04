"""Le biais de confirmation : on teste nos idées… avec des exemples qui ne peuvent que dire oui.
Même structure que le pilote.

Sources :
- P. C. Wason, « On the failure to eliminate hypotheses in a conceptual task », Quarterly Journal of
  Experimental Psychology 12(3), 129-140, 1960 : 29 étudiants en psychologie ; départ 2-4-6 ; règle
  « three numbers in increasing order of magnitude » ; « Only six of the 29 subjects gave the correct rule
  at their first announcement » ; exemple de triplet confirmatif « 8 10 12: continuous series of even
  numbers » ; ceux qui trouvent « tended to eliminate » leurs hypothèses.
- C. G. Lord, L. Ross et M. R. Lepper, « Biased assimilation and attitude polarization », Journal of
  Personality and Social Psychology 37(11), 2098-2109, 1979 (Stanford) : 24 partisans et 24 opposants à la
  peine de mort lisent deux études (une pour, une contre) ; chaque camp juge plus convaincante celle qui
  lui donne raison et ressort plus attaché à sa position initiale (« attitude polarization »).
Les triplets 20-22-24, 1-3-5, 1-2-3, 5-17-300 et 6-4-2 sont des exemples conformes à la règle de Wason.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep060 précédent).
COVER = dict(tag='Psychologie', l1='Ton cerveau ne cherche', l2='pas la vérité')


def triple(f, nums, y, a, verdict=None, va=0.0, x=W/2 - 90):
    """Une ligne de trois nombres dans une carte, avec un verdict OUI / NON à droite."""
    if a <= 0: return
    f.rect(x - 300, y - 70, 600, 130, OCEAN, a, 26)
    f.text('   '.join(str(n) for n in nums), x, y + 22, 66, INK, a, MONO, True)
    if verdict and va > 0:
        col = EARTH if verdict == 'OUI' else RED
        f.rect(x + 330, y - 60, 190, 110, col, a * va * 0.22, 22)
        f.text(verdict, x + 425, y + 18, 56, col, a * va, DISPLAY, True)


def crowd(f, cx, cy, n, col, a, spread, t, seed):
    """Petit groupe de points qui flottent."""
    for i in range(n):
        ang = i * 2.399 + seed
        r = spread * math.sqrt((i + 0.5) / n)
        x = cx + r * math.cos(ang) + 5 * math.sin(t * 2 + i)
        y = cy + r * math.sin(ang) + 5 * math.cos(t * 1.7 + i)
        f.circle(x, y, 13, col, a)


def stamp(f, text, col, x, y, t, t0, size=96):
    p = seg(t, t0, t0 + 0.35)
    if p <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(-0.12)
    s = lerp(1.6, 1.0, ease(p)); c.scale(s, s)
    w = f.width(text, size) + 70
    f.rect(-w / 2, -size * 0.78, w, size * 1.3, DEEP, 0.92 * ease(p), 8)
    c.set_line_width(10); f.color(col, ease(p)); c.rectangle(-w / 2, -size * 0.78, w, size * 1.3); c.stroke()
    f.text(text, 0, size * 0.32, size, col, ease(p))
    c.restore()


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Quelle est la règle ?', W/2, 296, 46, SPARK, ha)

    # S1 — accroche (0–4) : une loupe balaie, des coches tombent dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Tu crois vérifier', 470, 100, 0.05, INK, t_out=o)
        words(f, 'tes idées.', 590, 100, 0.6, INK, t_out=o)
        words(f, 'Tu te donnes raison.', 760, 90, 1.5, SPARK, t_out=o)
        lx = W/2 + 230 * math.sin(t * 1.6); ly = 1150
        f.circle(lx, ly, 120, SPARK, fo, stroke=16)
        f.line([(lx + 85, ly + 85), (lx + 190, ly + 190)], SPARK, fo, 24)
        for k in range(5):
            p = ease(seg(t, 0.2 + 0.4 * k, 0.5 + 0.4 * k))
            x = 220 + 160 * k; y = 1420
            f.line([(x - 30, y), (x - 8, y + 24), (x + 34, y - 26)], EARTH, fo * p, 12)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Ça s’appelle', 470, 90, 4.2, INK, t_out=o1)
            words(f, 'le biais', 600, 110, 4.7, SPARK, t_out=o1)
            words(f, 'de confirmation.', 730, 100, 5.0, SPARK, t_out=o1)
            # balance qui penche toujours du même côté
            tilt = 0.25 * ease(seg(t, 5.6, 6.6)) + 0.03 * math.sin(t * 3)
            cx, cy = W/2, 1050
            dx, dy = 300 * math.cos(tilt), 300 * math.sin(tilt)
            f.line([(cx, cy), (cx, cy + 320)], MUTED, g1, 10)
            f.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], MUTED, g1, 10)
            f.rect(cx - dx - 90, cy - dy + 30, 180, 30, INK, g1, 10)
            f.rect(cx + dx - 90, cy + dy + 30, 180, 30, SPARK, g1, 10)
            f.text('contre', cx - dx, cy - dy + 120, 36, MUTED, g1, MONO, True)
            f.text('pour', cx + dx, cy + dy + 120, 36, SPARK, g1, MONO, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Et un test simple', 470, 96, 7.9, INK, t_out=o2)
            words(f, 'le montre.', 600, 96, 8.4, SPARK, t_out=o2)
            for k, n in enumerate((2, 4, 6)):
                p = ease(seg(t, 8.8 + 0.3 * k, 9.2 + 0.3 * k))
                f.text(str(n), 300 + 240 * k, 1100 + 30 * (1 - p) + 10 * math.sin(t * 3 + k), 200,
                       INK, g2 * p, MONO, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Sauras-tu', 820, 120, 11.1, INK, t_out=12.7)
        words(f, 'trouver la règle ?', 950, 104, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30)
    if 13.5 <= t < 30.0:
        oa = 21.6
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '1960, Peter Wason.', 440, 80, 13.7, SPARK, t_out=oa)
            words(f, 'Ces nombres suivent une règle :', 540, 54, 14.4, INK, t_out=oa)
            big_center(f, '2  4  6', 760, 170, INK, ga * ease(seg(t, 15.0, 15.3)), bump(t, 15.0, 0.12))
            gq = ga * (1 - seg(t, 19.1, 19.4))
            f.text('Propose d’autres nombres.', W/2, 930, 58, INK, gq * ease(seg(t, 16.2, 16.5)), DISPLAY, True)
            f.text('On te dit oui ou non.', W/2, 1005, 58, SPARK, gq * ease(seg(t, 16.7, 17.0)), DISPLAY, True)
            f.text('Tu penses : +2 à chaque fois.', W/2, 970, 56, MUTED, ga * ease(seg(t, 19.4, 19.7)), DISPLAY, True)
            for k, nums in enumerate(((8, 10, 12), (20, 22, 24), (1, 3, 5))):
                t0 = 17.4 + 0.8 * k
                triple(f, nums, 1130 + 145 * k, ga * ease(seg(t, t0, t0 + 0.3)), 'OUI',
                       ease(seg(t, t0 + 0.4, t0 + 0.6)))
        ob = 29.4
        gb = ease(seg(t, 21.7, 22.1)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, '29 étudiants ont joué.', 440, 70, 21.8, INK, t_out=ob)
            words(f, 'Ils ont testé leur idée…', 560, 64, 22.6, INK, t_out=ob)
            words(f, '…avec des exemples qui collaient.', 660, 54, 23.6, SPARK, t_out=ob)
            for i in range(29):
                p = ease(seg(t, 24.4 + 0.06 * i, 24.7 + 0.06 * i))
                x = 210 + (i % 6) * 132; y = 860 + (i // 6) * 120
                f.circle(x, y + 4 * math.sin(t * 2 + i), 34, MUTED, gb * p)
                # chaque étudiant reçoit des « oui »
                q = ease(seg(t, 26.6 + 0.04 * i, 26.9 + 0.04 * i))
                f.line([(x - 14, y), (x - 4, y + 12), (x + 16, y - 12)], EARTH, gb * q, 7)
            f.text('8 10 12 · 14 16 18 · 100 102 104…', W/2, 1520, 34, MUTED,
                   gb * ease(seg(t, 27.4, 27.7)), MONO, False)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Du premier coup,', 470, 80, 30.0, INK, t_out=o)
        big_center(f, '6 sur 29', 790, 150, SPARK, a, bump(t, 30.8, 0.18))
        words(f, 'ont trouvé la règle.', 950, 70, 30.6, INK, t_out=o)
        f.rect(150, 1060, 780, 210, OCEAN, a * ease(seg(t, 32.2, 32.5)) * 0.9, 28)
        words(f, 'À peine', 1145, 62, 32.4, INK, t_out=o)
        words(f, '1 sur 5.', 1225, 66, 32.8, SPARK, t_out=o)
        f.text('Wason, 1960', W/2, 1360, 30, MUTED, a * ease(seg(t, 33.6, 33.9)), MONO, False)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'La règle ?', 900, 130, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Juste :', 440, 70, 38.2, INK, t_out=oa)
            words(f, 'trois nombres croissants.', 550, 76, 38.7, SPARK, t_out=oa)
            triple(f, (1, 2, 3), 820, ga * ease(seg(t, 39.6, 39.9)), 'OUI', ease(seg(t, 40.0, 40.2)))
            triple(f, (5, 17, 300), 1010, ga * ease(seg(t, 40.5, 40.8)), 'OUI', ease(seg(t, 40.9, 41.1)))
            f.text('Le « +2 » était trop étroit.', W/2, 1220, 52, MUTED, ga * ease(seg(t, 41.3, 41.6)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Le secret ?', 440, 84, 42.7, SPARK, t_out=ob)
            words(f, 'Tester un exemple', 560, 70, 43.4, INK, t_out=ob)
            words(f, 'qui peut dire non.', 650, 70, 43.9, SPARK, t_out=ob)
            triple(f, (6, 4, 2), 900, gb * ease(seg(t, 44.6, 44.9)), 'NON', ease(seg(t, 45.2, 45.4)))
            f.text('Là, tu apprends quelque chose.', W/2, 1110, 50, INK, gb * ease(seg(t, 45.9, 46.2)), DISPLAY, True)
            # flèche qui pointe le NON
            p = ease(seg(t, 45.4, 45.8)); bob = 10 * math.sin(t * 5)
            f.line([(W/2 + 335, 1030 + bob), (W/2 + 335, 990 + bob)], RED, gb * p, 10)

    # S7 — l'escalade (48–56.4) : mêmes preuves, deux camps plus sûrs d'eux
    if 48.0 <= t < 56.4:
        o1 = 52.2
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, '1979, Stanford.', 440, 76, 48.1, SPARK, t_out=o1)
            words(f, 'Deux camps opposés', 550, 64, 48.8, INK, t_out=o1)
            words(f, 'lisent les mêmes études.', 640, 64, 49.4, INK, t_out=o1)
            # deux documents identiques au centre
            for k in range(2):
                p = ease(seg(t, 50.0 + 0.3 * k, 50.3 + 0.3 * k))
                x = W/2 - 80 + 160 * k; y = 1000 + 20 * (1 - p)
                f.rect(x - 60, y - 80, 120, 160, INK, g1 * p * 0.9, 10)
                for j in range(4):
                    f.line([(x - 40, y - 50 + 30 * j), (x + 40, y - 50 + 30 * j)], DEEP, g1 * p, 5)
            crowd(f, 220, 1280, 12, MUTED, g1 * ease(seg(t, 49.6, 50.0)), 90, t, 0)
            crowd(f, 860, 1280, 12, SPARK, g1 * ease(seg(t, 49.6, 50.0)), 90, t, 1)
            f.text('Lord, Ross et Lepper', W/2, 1480, 30, MUTED, g1 * ease(seg(t, 50.6, 50.9)), MONO, False)
        g2 = ease(seg(t, 52.3, 52.6)) * (1 - seg(t, 55.9, 56.2))
        if g2 > 0:
            words(f, 'Résultat :', 440, 70, 52.4, INK, t_out=55.9)
            words(f, 'chaque camp en ressort', 550, 64, 52.9, INK, t_out=55.9)
            words(f, 'plus sûr de lui.', 640, 76, 53.4, SPARK, t_out=55.9)
            sp = ease_io(seg(t, 53.6, 55.0))
            crowd(f, lerp(330, 200, sp), 1100, 12, MUTED, g2, 90, t, 0)
            crowd(f, lerp(750, 880, sp), 1100, 12, SPARK, g2, 90, t, 1)
            f.line([(W/2 - 70, 1100), (W/2 - 70 - 120 * sp, 1100)], MUTED, g2 * sp, 8)
            f.line([(W/2 + 70, 1100), (W/2 + 70 + 120 * sp, 1100)], SPARK, g2 * sp, 8)
            stamp(f, 'POLARISÉS', SPARK, W/2, 1380, t, 54.2, 84)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        lx = W/2 + 160 * math.sin((t - 56) * 1.2); ly = 820
        f.circle(lx, ly, 110, SPARK, a * 0.8, stroke=14)
        f.line([(lx + 78, ly + 78), (lx + 170, ly + 170)], SPARK, a * 0.8, 20)
        words(f, 'Pour savoir si tu as raison,', 1120, 58, 56.3, INK)
        words(f, 'cherche où tu as tort.', 1205, 64, 57.8, SPARK)
        a2 = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1320, 600, 150, OCEAN, a2, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1320, 600, 150, SPARK, a2 * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1415, 62, INK, a2)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.7, 29.6, 47.9, 55.9)]
    ev += [(11.1, pop(520))]
    ev += [(30.8, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(45.2, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
