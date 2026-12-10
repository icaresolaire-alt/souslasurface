"""Pourquoi un billet survit à la machine à laver. Même structure que le pilote.

Sources :
- BCE, « Production of euro banknotes » (ecb.europa.eu/euro/banknotes/production) : billets de la série Europa
  imprimés sur du papier en fibres de coton pur, qui leur donne leur « crispness » et leur résistance à l'usure.
- De Nederlandsche Bank, « Euro banknotes of sustainable cotton » (dnb.nl, maj 10 fév. 2026) : « Always think
  that banknotes are made of paper? That is not the case. They are made of cotton. » ; « Cotton banknotes are
  stronger than paper ones » ; la DNB teste si un billet « can withstand the washing machine ».
- Bankenverband, « What are euro banknotes made out of? » : « The sheets are made of pure cotton ».
- Bureau of Engraving and Printing, FAQ (bep.gov/currency/faqs) : papier des dollars « 75 percent cotton and
  25 percent linen » ; « about 4,000 double folds (first forward and then backwards) before a note will tear ».
- Giesecke+Devrient, « All about the banknote: 10 unusual facts » (gi-de.com) : tests de résistance des billets
  de faible valeur « put through a washing machine cycle at 95°C and 900 spin revolutions per minute ».
- HowStuffWorks, « Why doesn't paper money disintegrate when it gets washed? » : papier ordinaire en cellulose
  du bois ; « Rag fibers are basically unaffected by water, whereas cellulose fibers absorb water and come apart
  when they get wet. »
- Biology Insights, « Does money dissolve in water? » (8 janv. 2026) : « The long, interwoven natural fibers of
  cotton and linen are highly resilient to water exposure ... compared to the shorter cellulose fibers found in
  wood pulp. »
- Réserve fédérale, « How long is the life span of U.S. paper money? » (données de mai 2025) : 1 $ 7,2 ans ;
  20 $ 11,1 ans ; 100 $ 24,0 ans.
Les fibres, la machine et le ticket sont schématiques.
"""
import math, random
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep066 précédent).
COVER = dict(tag='Argent', l1='Pourquoi ton billet survit', l2='à la machine à laver')

PAPER = '#d9dccf'


def billet(f, cx, cy, w, h, ang, a, sx=1.0, label='20 €'):
    if a <= 0: return
    c = f.c; c.save(); c.translate(cx, cy); c.rotate(ang); c.scale(sx, 1)
    f.rect(-w/2, -h/2, w, h, CAPITAL, a, 10 * w / 300)
    f.rect(-w/2 + w * 0.04, -h/2 + h * 0.08, w * 0.92, h * 0.84, EARTH, a * 0.35, 8 * w / 300)
    f.circle(-w * 0.22, 0, h * 0.28, SPARK, a * 0.35)
    f.text(label, w * 0.18, h * 0.14, h * 0.38, SPARK, a, MONO, True)
    c.restore()


def ticket(f, cx, cy, w, h, ang, a, broken=0.0, seed=3):
    """Ticket de caisse ; broken > 0 : il part en morceaux."""
    if a <= 0: return
    rnd = random.Random(seed)
    nx, ny = 3, 6
    pw, ph = w / nx, h / ny
    c = f.c
    for i in range(nx):
        for j in range(ny):
            vx, vy = rnd.uniform(-1, 1), rnd.uniform(-0.3, 1.2)
            rot = rnd.uniform(-2, 2)
            k = broken
            c.save(); c.translate(cx, cy); c.rotate(ang)
            px = -w/2 + (i + 0.5) * pw + vx * 160 * k
            py = -h/2 + (j + 0.5) * ph + vy * 160 * k
            c.translate(px, py); c.rotate(rot * k)
            sh = 1 - 0.35 * k
            f.rect(-pw/2 * sh, -ph/2 * sh, pw * sh, ph * sh, PAPER, a * (1 - 0.5 * k), 3)
            if j > 0:
                f.rect(-pw/2 * sh + 6, -3, pw * sh - 12, 6, MUTED, a * (1 - 0.5 * k) * 0.8)
            c.restore()


def machine(f, a, t, content='billet', broken=0.0, cy=1080, spin=1.0):
    if a <= 0: return
    x0, y0, w, h = 250, cy - 400, 580, 720
    f.rect(x0, y0, w, h, OCEAN, a, 40)
    f.rect(x0, y0, w, h, LINE, a * 0.6, 40)
    f.rect(x0 + 30, y0 + 30, w - 60, 70, DEEP, a, 16)
    for k in range(3):
        f.circle(x0 + w - 70 - k * 60, y0 + 65, 16, MUTED if k else SPARK, a)
    wx, wy, r = W/2, cy + 40, 210
    f.circle(wx, wy, r + 24, MUTED, a, 14)
    f.circle(wx, wy, r, DEEP, a)
    # eau qui tourne
    ang = t * 3.2 * spin
    for k in range(6):
        aa = ang + k * math.pi / 3
        f.line([(wx + 120 * math.cos(aa), wy + 120 * math.sin(aa)),
                (wx + 170 * math.cos(aa + 0.5), wy + 170 * math.sin(aa + 0.5))], CAPITAL, a * 0.8, 6)
    if content == 'billet':
        billet(f, wx, wy, 230, 115, ang * 0.8, a)
    elif content == 'ticket':
        ticket(f, wx, wy, 120, 210, ang * 0.8, a, broken)
    f.circle(wx, wy, r, INK, a * 0.06)


def cotton(f, cx, cy, s, a):
    if a <= 0: return
    for (dx, dy) in ((-40, 10), (40, 10), (0, -35), (-22, 40), (22, 40)):
        f.circle(cx + dx * s, cy + dy * s, 42 * s, INK, a)
    f.line([(cx, cy + 70 * s), (cx, cy + 150 * s)], EARTH, a, 10 * s)
    f.circle(cx - 35 * s, cy + 75 * s, 22 * s, EARTH, a)
    f.circle(cx + 35 * s, cy + 75 * s, 22 * s, EARTH, a)


SHORT = [(random.Random(i).uniform(200, 880), random.Random(i + 99).uniform(780, 1240),
          random.Random(i + 7).uniform(0, math.pi)) for i in range(46)]


def short_fibres(f, a, wet):
    for i, (x, y, th) in enumerate(SHORT):
        dx, dy = x - W/2, y - 1010
        d = math.hypot(dx, dy) + 1
        ox, oy = dx / d * 220 * wet, dy / d * 110 * wet
        L = 70
        x2, y2 = x + ox, y + oy
        th2 = th + wet * (1 if i % 2 else -1) * 0.8
        f.line([(x2 - L/2 * math.cos(th2), y2 - L/2 * math.sin(th2)),
                (x2 + L/2 * math.cos(th2), y2 + L/2 * math.sin(th2))], PAPER, a * (1 - 0.55 * wet), 7)


def long_fibres(f, a, t, wet, draw=1.0):
    for k in range(9):
        ph = k * 0.9
        y0 = 800 + k * 52
        pts = []
        n = int(60 * draw)
        for i in range(n + 1):
            u = i / 60
            x = 170 + 740 * u
            y = y0 + 110 * math.sin(u * 6.3 + ph) * (1 if k % 2 else -1) + 6 * wet * math.sin(t * 4 + u * 9)
            pts.append((x, y))
        if len(pts) > 1:
            f.line(pts, SPARK if k % 3 == 0 else INK, a * (0.95 if k % 3 == 0 else 0.8), 6)


def drops(f, a, t, t0):
    if a <= 0: return
    for i in range(14):
        x = 200 + (i * 53) % 690
        y = 700 + ((t - t0) * 420 + i * 97) % 600
        f.circle(x, y, 9, CAPITAL, a * 0.9)
        f.circle(x, y - 10, 5, CAPITAL, a * 0.9)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(90, 250, 900, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi le billet résiste au lavage ?', W/2, 310, 42, SPARK, ha)

    # S1 — accroche (0–4) : le tambour tourne dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Ton billet sort', 420, 104, 0.05, INK, t_out=o)
        words(f, 'de la machine.', 530, 104, 0.4, INK, t_out=o)
        machine(f, fo, t, 'billet', cy=1100)
        big_center(f, 'Intact.', 1520, 96, SPARK, fo * ease(seg(t, 1.6, 1.9)), bump(t, 1.6, 0.2), DISPLAY)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Un ticket de caisse,', 420, 90, 4.2, INK, t_out=o1)
            words(f, 'lui, part en miettes.', 530, 84, 4.8, RED, t_out=o1)
            machine(f, g1, t, 'ticket', broken=ease(seg(t, 5.4, 7.0)), cy=1100)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'L’intuition dit :', 440, 80, 7.9, INK, t_out=o2)
            words(f, 'c’est juste du papier épais.', 550, 66, 8.4, INK, t_out=o2)
            billet(f, W/2, 900, 520, 260, -0.05, g2 * ease(seg(t, 8.0, 8.4)))
            words(f, 'Raté.', 1300, 150, 9.6, RED, t_out=o2)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Pourquoi le billet', 820, 96, 11.1, INK, t_out=12.7)
        words(f, 'ne fond pas ?', 950, 96, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30)
    if 13.5 <= t < 30.0:
        oa = 21.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Les fabricants', 430, 90, 13.7, INK, t_out=oa)
            words(f, 'le testent en machine.', 540, 76, 14.3, SPARK, t_out=oa)
            f.text('test d’un imprimeur de billets', W/2, 610, 32, MUTED, ga * ease(seg(t, 15.0, 15.3)), MONO, False)
            machine(f, ga, t, 'billet', cy=1060, spin=1.6)
            temp = 95 * ease(seg(t, 15.6, 17.4))
            rpm = 900 * ease(seg(t, 17.0, 18.8))
            ta = ga * ease(seg(t, 15.6, 15.9))
            ra = ga * ease(seg(t, 17.0, 17.3))
            big_center(f, f'{temp:.0f} °C', 1480, 84, SPARK, ta, bump(t, 17.4, 0.15))
            big_center(f, f'{rpm:.0f} tours/min', 1570, 64, INK, ra, bump(t, 18.8, 0.15))
        ob = 29.4
        gb = ease(seg(t, 21.6, 22.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Et le pliage ?', 440, 96, 21.7, INK, t_out=ob)
            words(f, 'Plié, déplié, replié…', 550, 70, 22.4, SPARK, t_out=ob)
            ph = seg(t, 23.0, 27.0)
            sx = abs(math.cos(ph * math.pi * 12)) if 0 < ph < 1 else 1.0
            billet(f, W/2, 920, 560, 280, 0, gb * ease(seg(t, 22.4, 22.8)), sx=max(sx, 0.04), label='1 $')
            f.line([(W/2, 760), (W/2, 1080)], MUTED, gb * 0.5 * (1 if 0 < ph < 1 else 0.6), 3, dash=[12, 12])
            n = 4000 * ease_io(ph)
            na = gb * ease(seg(t, 23.0, 23.3))
            big_center(f, '≈ ' + fmt_int(round(n / 10) * 10), 1330, 120, SPARK if ph >= 1 else INK, na,
                       bump(t, 27.0, 0.15))
            f.text('doubles pliages avant', W/2, 1430, 46, INK, na, DISPLAY, True)
            f.text('qu’un dollar ne se déchire', W/2, 1495, 46, INK, na, DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Un billet en euros, c’est', 440, 66, 30.0, INK, t_out=o)
        cotton(f, W/2, 680, 1.1 * bump(t, 31.4, 0.12), a * ease(seg(t, 30.4, 30.8)))
        v = 100 * ease(seg(t, 30.6, 31.4))
        big_center(f, f'{v:.0f} % coton', 1040, 116, SPARK, a, bump(t, 31.4, 0.15))
        f.text('pas de bois', W/2, 1140, 56, INK, a * ease(seg(t, 31.8, 32.1)), DISPLAY, True)
        ya = a * ease(seg(t, 33.0, 33.3))
        f.rect(140, 1260, 800, 150, OCEAN, ya, 28)
        f.text('Le dollar :', W/2, 1320, 44, MUTED, ya, DISPLAY, True)
        f.text('75 % coton, 25 % lin', W/2, 1385, 52, INK, ya, MONO, True)

    # S6 — le retournement (36–48.4) : fibres courtes contre fibres longues
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Papier ordinaire :', 430, 84, 38.2, INK, t_out=oa)
            words(f, 'fibres de bois, courtes.', 540, 70, 38.8, MUTED, t_out=oa)
            wet = ease(seg(t, 39.8, 41.4))
            drops(f, ga * ease(seg(t, 39.4, 39.7)), t, 39.4)
            short_fibres(f, ga, wet)
            ma = ga * ease(seg(t, 40.6, 40.9))
            f.rect(110, 1385, 860, 100, DEEP, ma * 0.9, 30)
            f.text('Mouillées, elles se séparent.', W/2, 1452, 52, RED, ma, DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Coton :', 430, 96, 42.7, INK, t_out=ob)
            words(f, 'fibres longues, emmêlées.', 540, 70, 43.1, SPARK, t_out=ob)
            long_fibres(f, gb, t, ease(seg(t, 44.4, 45.0)), draw=ease(seg(t, 43.2, 44.4)))
            drops(f, gb * ease(seg(t, 44.4, 44.7)), t, 44.4)
            f.text('L’eau les mouille,', W/2, 1420, 54, INK, gb * ease(seg(t, 45.2, 45.5)), DISPLAY, True)
            f.text('mais ne les sépare pas.', W/2, 1495, 54, SPARK, gb * ease(seg(t, 45.6, 45.9)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : des années de circulation
    if 48.0 <= t < 56.4:
        g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, 55.9, 56.2))
        words(f, 'Résultat :', 440, 90, 48.1, INK, t_out=55.9)
        words(f, 'des années de poche en poche.', 545, 62, 48.6, SPARK, t_out=55.9)
        f.text('durée de vie moyenne, Réserve fédérale (2025)', W/2, 625, 28, MUTED, g * ease(seg(t, 49.2, 49.5)), MONO, False)
        rows = [('1 $', 7.2), ('20 $', 11.1), ('100 $', 24.0)]
        for i, (lab, yrs) in enumerate(rows):
            y = 800 + i * 210
            p = ease(seg(t, 49.6 + i * 0.9, 51.0 + i * 0.9))
            ra = g * ease(seg(t, 49.6 + i * 0.9, 49.9 + i * 0.9))
            billet(f, 200, y, 170, 85, 0, ra, label=lab.replace(' $', ''))
            f.rect(320, y - 32, 26 * yrs * p, 64, SPARK if yrs > 20 else CAPITAL, ra, 12)
            f.text(f'{yrs * p:.1f}'.replace('.', ',') + ' ans', 320 + 26 * yrs * p + 18 if yrs < 20 else 330,
                   y + 16 if yrs < 20 else y + 100, 44, INK, ra, MONO, True, align='left')
            f.text(lab, 200, y + 80, 30, MUTED, ra, MONO, True)
        sa = g * ease(seg(t, 53.4, 53.7))
        f.text('Le billet de 100 $ :', W/2, 1450, 50, INK, sa, DISPLAY, True)
        f.text('plus de 20 ans.', W/2, 1520, 50, SPARK, sa, DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        cotton(f, W/2 - 230, 760, 0.9, a)
        billet(f, W/2 + 150, 820, 360, 180, -0.08 + 0.04 * math.sin((t - 56) * 2), a)
        words(f, 'Ton billet n’est pas du papier.', 1120, 62, 56.3, INK)
        words(f, 'C’est du coton.', 1215, 80, 57.8, SPARK)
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
    ev += [(27.0, clink())]
    ev += [(31.4, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
