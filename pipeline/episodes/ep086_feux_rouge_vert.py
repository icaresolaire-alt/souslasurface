"""Pourquoi les feux de circulation sont rouge et vert. Même structure que le pilote.

Sources (vérifiées le 29 déc. 2026) :
- Code couleur des chemins de fer au XIXe siècle : rouge = danger, blanc = voie libre, vert = prudence :
  E. Tuttle, « Early Railway Signals », University of Denver (« Red indicated Danger, White indicated Safety,
  and Green indicated Caution », conférence de 1841) ; Mental Floss « The Reason Traffic Lights Are Red,
  Yellow, and Green » ; Today I Found Out « The Origin of the Green, Yellow, and Red Color Scheme » (2012).
- Rouge choisi car déjà couleur du danger : Today I Found Out (« red has for centuries been used to indicate
  danger ») ; Mental Floss (« most people associate it with something potentially perilous »).
- Problème du blanc : verre rouge tombé = lumière blanche prise pour « voie libre » : Mental Floss, Today I
  Found Out ; le vert, plus distinctif au milieu des éclairages, remplace le blanc « by about 1890 in Britain »
  (Tuttle) ; à l'écran : « à la fin du XIXe siècle ».
- Londres, décembre 1868, près de Westminster : feu de J. P. Knight, homme du rail (« railway manager »),
  bras de sémaphore le jour, lampes à gaz rouge et verte la nuit ; explosion moins d'un mois plus tard, agent
  gravement brûlé : Wikipedia « J. P. Knight », Smithsonian Magazine (« Less than a month after it was
  installed... exploded »), Today I Found Out. Date exacte (9 ou 10 déc.) divergente : seulement « 1868 ».
- Cleveland, 5 août 1914, feux électriques rouge et vert (James Hoge) : History.com « First electric traffic
  signal installed », Mental Floss. « Premier » contesté (Lester Wire, Salt Lake City 1912, Smithsonian) : on
  n'écrit pas « premier ».
- Detroit, 1920, policier William Potts, feu à trois couleurs : Wikipedia « William Potts (inventor) »,
  Mental Floss, Today I Found Out.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
COVER = dict(tag='Histoire', l1='Pourquoi ton feu rouge', l2='vient des trains')

LRED = '#e8473c'
LGREEN = '#3fcf7a'
LWHITE = '#f4f1e6'
LAMBER = '#f59a23'
METAL = '#2a3a46'


def glow(f, x, y, r, col, a):
    if a <= 0: return
    for k in range(5, 0, -1):
        f.circle(x, y, r * (1 + 0.28 * k), col, a * 0.07)
    f.circle(x, y, r, col, a)


def traffic(f, x, y, s, a, on, n=2):
    """Feu tricolore (n = 2 ou 3 lampes). on = dict couleur -> intensité."""
    if a <= 0: return
    cols = [LRED, LGREEN] if n == 2 else [LRED, LAMBER, LGREEN]
    h = (n * 120 + 40) * s
    f.rect(x - 22 * s, y + h / 2, 44 * s, 300 * s, METAL, a, 6)
    f.rect(x - 85 * s, y - h / 2, 170 * s, h, '#141f28', a, 30 * s)
    for i, c in enumerate(cols):
        cy = y - h / 2 + (80 + i * 120) * s
        f.circle(x, cy, 46 * s, '#0b1218', a)
        glow(f, x, cy, 44 * s, c, a * on.get(c, 0.0))
        if on.get(c, 0.0) < 0.3:
            f.circle(x, cy, 44 * s, c, a * 0.12)


def lantern(f, x, y, s, a, col, glass=1.0, dy_glass=0.0):
    """Lanterne de chemin de fer : flamme blanche derrière un verre coloré."""
    if a <= 0: return
    f.rect(x - 70 * s, y - 120 * s, 140 * s, 220 * s, METAL, a, 18 * s)
    f.rect(x - 30 * s, y - 160 * s, 60 * s, 40 * s, METAL, a, 8 * s)
    f.line([(x - 40 * s, y - 165 * s), (x, y - 210 * s), (x + 40 * s, y - 165 * s)], METAL, a, 10 * s)
    f.circle(x, y - 10 * s, 52 * s, '#0b1218', a)
    glow(f, x, y - 10 * s, 50 * s, LWHITE, a * (1 - glass) + a * 0.0)
    if glass > 0:
        glow(f, x, y - 10 * s + dy_glass, 50 * s, col, a * glass)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi rouge et vert ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : le feu passe au rouge, une lanterne de train glisse à côté
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Ton feu rouge', 430, 96, 0.05, INK, t_out=o)
        words(f, 'vient du train.', 550, 96, 0.5, SPARK, t_out=o)
        r = ease(seg(t, 0.1, 0.6))
        traffic(f, W/2 - 170 + 0 * t, 980, 1.15, fo, {LRED: r, LGREEN: 1 - r})
        lx = lerp(1250, W/2 + 220, ease(seg(t, 1.0, 2.2)))
        lantern(f, lx, 1000, 1.05, fo, LRED)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Rouge : tu t’arrêtes.', 430, 88, 4.2, INK, t_out=o1)
            words(f, 'Vert : tu passes.', 545, 88, 4.7, SPARK, t_out=o1)
            gr = ease(seg(t, 5.4, 5.7))
            traffic(f, W/2, 1000, 1.3, g1, {LRED: 1 - gr, LGREEN: gr})
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Pourquoi pas', 430, 92, 7.9, INK, t_out=o2)
            words(f, 'bleu ou blanc ?', 545, 92, 8.3, SPARK, t_out=o2)
            for k, c in enumerate(('#4a7bd8', LWHITE, '#a35bd0', LRED, LGREEN)):
                q = g2 * ease(seg(t, 8.6 + 0.15 * k, 8.9 + 0.15 * k))
                cx = 220 + k * 160
                cy = 1000 + 20 * math.sin(t * 3 + k)
                glow(f, cx, cy, 55, c, q * (1.0 if k >= 3 else 0.55))
            f.text('le choix a une histoire', W/2, 1300, 44, MUTED, g2 * ease(seg(t, 9.4, 9.7)), DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Alors pourquoi', 800, 96, 11.0, INK, t_out=12.5)
        words(f, 'rouge et vert ?', 930, 96, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30) : le code des trains
    if 13.4 <= t < 30.0:
        oa = 21.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Au XIXe siècle,', 430, 92, 13.6, INK, t_out=17.6)
            words(f, 'les trains ont un code.', 545, 84, 14.0, SPARK, t_out=17.6)
            words(f, 'Le rouge, déjà', 430, 92, 17.8, INK, t_out=oa)
            words(f, 'couleur du danger.', 545, 92, 18.2, SPARK, t_out=oa)
            # rails qui défilent
            for k in range(9):
                xx = (k * 140 - t * 220) % 1260 - 90
                f.rect(xx, 1395, 70, 22, METAL, ga * 0.9, 4)
            f.line([(0, 1380), (W, 1380)], MUTED, ga * 0.6, 6)
            labels = [(LRED, 'danger'), (LWHITE, 'voie libre'), (LGREEN, 'prudence')]
            for k, (c, lab) in enumerate(labels):
                q = ga * ease(seg(t, 14.6 + 0.8 * k, 14.9 + 0.8 * k))
                x = 230 + k * 310
                lantern(f, x, 1010, 0.95, q, c)
                hi = 1.0 if (t < 17.8 or k == 0) else 0.45
                f.text(lab, x, 1240, 50, c if c != LWHITE else INK, q * hi, DISPLAY, True)
            q = ga * ease(seg(t, 18.6, 18.9))
            f.text('= stop', 230, 1310, 44, LRED, q, DISPLAY, True)
        ob = 29.5
        gb = ease(seg(t, 22.1, 22.5)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Le piège du blanc :', 430, 92, 22.2, INK, t_out=25.6)
            words(f, 'un verre rouge tombe…', 545, 84, 22.6, SPARK, t_out=25.6)
            words(f, 'La lampe devient blanche.', 430, 78, 25.8, INK, t_out=ob)
            words(f, 'On croit la voie libre.', 545, 84, 26.2, SPARK, t_out=ob)
            fall = seg(t, 23.6, 24.6)
            lantern(f, W/2, 1020, 1.4, gb, LRED, glass=1 - ease(seg(t, 23.6, 24.0)))
            # le verre qui tombe et se brise
            if 0 < fall < 1:
                f.circle(W/2 + 40 * fall, 1006 + 380 * fall ** 2, 60, LRED, gb * (1 - fall * 0.5))
            if t >= 24.6:
                for k in range(6):
                    ang = -math.pi * (k + 0.5) / 6
                    d = 40 + 60 * ease(seg(t, 24.6, 25.0))
                    f.circle(W/2 + 40 + d * math.cos(ang) * 1.6, 1400 + d * math.sin(ang) * 0.3, 14, LRED, gb * 0.8)
            # train qui avance vers la lampe blanche
            if t > 26.4:
                p = ease_io(seg(t, 26.4, 29.2))
                tx = lerp(-300, 120, p)
                f.rect(tx, 1300, 260, 120, CAPITAL, gb, 14)
                f.rect(tx + 160, 1240, 90, 60, CAPITAL, gb, 8)
                for wx in (40, 130, 220):
                    f.circle(tx + wx, 1430, 26, METAL, gb)
                f.text('feu blanc = je passe', W/2 + 160, 1530, 40, MUTED,
                       gb * ease(seg(t, 27.0, 27.3)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.1, 30.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'La solution :', 430, 92, 30.0, INK, t_out=o)
        big_center(f, 'le vert', 690, 140, LGREEN, a, bump(t, 30.6, 0.14), font=DISPLAY)
        big_center(f, 'remplace le blanc.', 830, 100, SPARK, a, bump(t, 31.0, 0.14), font=DISPLAY)
        sw = ease(seg(t, 31.6, 32.4))
        lantern(f, W/2 - 200, 1170, 1.0, a * ease(seg(t, 31.0, 31.3)), LWHITE, glass=1 - sw)
        lantern(f, W/2 - 200, 1170, 1.0, a * sw, LGREEN)
        lantern(f, W/2 + 200, 1170, 1.0, a * ease(seg(t, 31.0, 31.3)), LRED)
        f.text('plus net au milieu des lampes', W/2, 1440, 42, MUTED, a * ease(seg(t, 32.8, 33.1)), DISPLAY, True)
        f.text('fin du XIXe siècle, sur les rails', W/2, 1510, 38, MUTED, a * ease(seg(t, 33.4, 33.7)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : Londres, 1868
    if 36.0 <= t < 48.4:
        words(f, 'Et la route ?', 900, 110, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        gb_ = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, 47.9, 48.2))
        g = max(ga, gb_)
        if ga > 0:
            words(f, 'Londres, 1868 :', 430, 92, 38.2, INK, t_out=oa)
            words(f, 'un homme du rail', 545, 88, 38.6, SPARK, t_out=oa)
            words(f, 'installe le premier feu.', 650, 76, 39.0, SPARK, t_out=oa)
        if g > 0:
            # mât de sémaphore avec bras et lampe à gaz
            x = W/2; base = 1450
            f.rect(x - 16, 880, 32, base - 880, METAL, g, 6)
            ang = -0.0 if t < 40.6 else -0.6 * ease(seg(t, 40.6, 41.2))
            if t > 41.8: ang = -0.6 * (1 - ease(seg(t, 41.8, 42.4)))
            c = f.c
            for sx in (-1, 1):
                c.save(); c.translate(x, 900); c.rotate(-ang * sx)
                f.rect(0 if sx > 0 else -220, -16, 220, 32, LRED, g, 6); c.restore()
            gas = 1.0 if t < 40.6 or t > 42.4 else 0.0
            glow(f, x, 1010, 38, LRED, g * gas)
            glow(f, x, 1010, 38, LGREEN, g * (1 - gas))
            f.text('bras le jour, gaz la nuit', W/2, 1530, 40, MUTED, ga * ease(seg(t, 39.8, 40.1)), DISPLAY, True)
        if gb_ > 0:
            words(f, 'Moins d’un mois après,', 430, 82, 43.3, INK, t_out=47.9)
            words(f, 'le gaz explose.', 545, 92, 43.7, SPARK, t_out=47.9)
            p = seg(t, 44.4, 45.2)
            if p > 0:
                for k in range(14):
                    ang = 2 * math.pi * k / 14
                    d = 30 + 220 * ease(p)
                    f.line([(W/2 + 30 * math.cos(ang), 1010 + 30 * math.sin(ang)),
                            (W/2 + d * math.cos(ang), 1010 + d * math.sin(ang))],
                           SPARK if k % 2 else LAMBER, gb_ * (1 - 0.6 * p), 10)
            f.text('l’agent qui le manœuvrait est brûlé', W/2, 1530, 38, MUTED,
                   gb_ * ease(seg(t, 45.6, 45.9)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : l'électricité, puis l'orange
    if 48.0 <= t < 56.4:
        o1 = 52.2
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Cleveland, 1914 :', 430, 92, 48.1, INK, t_out=o1)
            words(f, 'feux électriques.', 545, 92, 48.5, SPARK, t_out=o1)
            on = (math.floor((t - 48.8) / 0.9) % 2) if t > 48.8 else 0
            for k, x in enumerate((W/2 - 230, W/2 + 230)):
                v = on if k == 0 else 1 - on
                traffic(f, x, 1000, 1.0, g1 * ease(seg(t, 48.8 + 0.3 * k, 49.1 + 0.3 * k)), {LRED: v, LGREEN: 1 - v})
            f.text('encore rouge et vert', W/2, 1520, 44, MUTED, g1 * ease(seg(t, 49.8, 50.1)), DISPLAY, True)
        o2 = 56.0
        g2 = ease(seg(t, 52.4, 52.7)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Detroit, 1920 :', 430, 92, 52.4, INK, t_out=o2)
            words(f, 'un policier ajoute l’orange.', 545, 76, 52.8, SPARK, t_out=o2)
            ph = ((t - 53.4) / 0.8) if t > 53.4 else 0
            idx = int(ph) % 3
            cur = [LGREEN, LAMBER, LRED][idx]
            traffic(f, W/2, 1000, 1.1, g2, {cur: 1.0}, n=3)
            f.text('William Potts', W/2, 1530, 44, MUTED, g2 * ease(seg(t, 53.6, 53.9)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        traffic(f, W/2 - 140, 640, 0.7, a, {LRED: 1.0}, n=3)
        lantern(f, W/2 + 140, 700, 0.8, a, LRED)
        words(f, 'Chaque feu de ta rue', 1060, 76, 56.3, INK)
        words(f, 'parle la langue du train.', 1150, 76, 57.8, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1240, 600, 150, OCEAN, a, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1240, 600, 150, SPARK, a * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1335, 62, INK, a)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.5, 29.6, 47.9, 55.9)]
    ev += [(11.0, pop(520))]
    ev += [(23.6, clink())]
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(44.4, pop(200, 0.2))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
