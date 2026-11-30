"""L'effet Dunning-Kruger : les moins compétents se surestiment… vraiment ? Même structure que le pilote.

Sources :
- J. Kruger et D. Dunning, « Unskilled and Unaware of It », Journal of Personality and Social Psychology
  77(6), 1121-1134, 1999 (Cornell) : « Across 4 studies… bottom quartile on tests of humor, grammar, and
  logic… Although their test scores put them in the 12th percentile, they estimated themselves to be in the
  62nd » ; le quartile du haut se sous-estime (étude 2 : 86e centile, estimé au 68e) ; les auteurs discutent
  déjà l'effet de régression ; « above-average effect ».
- Discover Magazine, E. Le Beau Lucchesi, 20 mars 2024 : 4 expériences (deux de logique, grammaire, humour),
  « People in the 12th percentile ranked themselves in the 62nd ».
- McGill Office for Science and Society, J. Jarry, 17 déc. 2020, « The Dunning-Kruger Effect Is Probably
  Not Real » : Nuhfer et al. (Numeracy, 2016 et 2017) reproduisent l'effet avec des données aléatoires ;
  simulations de P. McKnight et d'Ackerman et al. ; « most car drivers believe themselves to be well above
  average » ; « It's mostly about all of us ».
- J. R. Magnus et A. A. Peresetsky, « A Statistical Explanation of the Dunning-Kruger Effect », Frontiers
  in Psychology 13:840180, 2022 : effet « derived as a statistical artifact » ; Ackerman et al. (2002) et
  Nuhfer et al. (2016) obtiennent la même figure avec des variables aléatoires ; bornes de l'échelle ;
  « Most people think they drive better than average (Svenson, 1981) ».
- B. Fix, « The Dunning-Kruger Effect is Autocorrelation » : des données aléatoires sans effet produisent
  quand même la courbe ; « If you are close the floor, it is impossible for you to underestimate your rank ».
Courbes en schéma : seuls 12 % et 62 % sont des chiffres de l'étude.
"""
import math, random
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep056 précédent).
COVER = dict(tag='Psychologie', l1='Les plus nuls se croient', l2='les meilleurs. Vraiment ?')

_rng = random.Random(57)
DOTS = [(_rng.random(), _rng.random()) for _ in range(90)]


def gauge(f, x, y, w, h, lv, col, a, label):
    """Barre verticale qui se remplit, avec son étiquette."""
    if a <= 0: return
    f.rect(x, y - h, w, h, OCEAN, a, 18)
    f.rect(x, y - h, w, h, LINE, a * 0.5, 18)
    hh = max(14, h * clamp(lv))
    f.rect(x + 8, y - hh + 8, w - 16, hh - 16, col, a, 12)
    f.text(label, x + w / 2, y + 60, 38, MUTED, a, MONO, True)


def test_card(f, x, y, a, label, t, k):
    if a <= 0: return
    f.rect(x - 200, y - 70, 460, 140, OCEAN, a, 24)
    f.rect(x - 200, y - 70, 12, 140, SPARK, a, 6)
    f.text(label, x - 20, y + 16, 50, INK, a, DISPLAY, True)
    # petit crayon qui coche
    p = ease(seg(t, 17.0 + 0.3 * k, 17.5 + 0.3 * k))
    if p > 0:
        f.line([(x + 175, y), (x + 175 + 18 * p, y + 18 * p)], SPARK, a, 8)
        if p >= 1: f.line([(x + 193, y + 18), (x + 225, y - 22)], SPARK, a, 8)


def axes(f, x0, y0, w, h, a, ylab=True):
    f.line([(x0, y0 - h), (x0, y0), (x0 + w, y0)], LINE, a, 5)
    for i, lab in enumerate(['les +', '', '', 'les +']):
        pass
    f.text('les plus faibles', x0, y0 + 56, 32, MUTED, a, MONO, True, align='left')
    f.text('les plus forts', x0 + w, y0 + 56, 32, MUTED, a, MONO, True, align='right')


def curves(f, x0, y0, w, h, a, p_real, p_est):
    """Schéma Dunning-Kruger : rang réel (diagonale) et rang estimé (plat), par quart."""
    real = [0.12, 0.37, 0.62, 0.86]
    est = [0.62, 0.64, 0.67, 0.70]
    xs = [x0 + w * (0.12 + 0.25 * i) for i in range(4)]
    for vals, col, p, wd in ((real, MUTED, p_real, 8), (est, SPARK, p_est, 10)):
        if p <= 0: continue
        pts = [(x, y0 - h * v) for x, v in zip(xs, vals)]
        n = 30; full = []
        for i in range(3):
            for j in range(n):
                u = j / n
                full.append((lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u)))
        full.append(pts[-1])
        k = max(1, int(len(full) * p))
        f.line(full[:k + 1], col, a, wd)
        for i, (x, y) in enumerate(pts):
            if p >= (i / 3) - 0.01:
                f.circle(x, y, 14, col, a)


def car(f, x, y, a, s=1.0):
    if a <= 0: return
    f.rect(x - 50 * s, y - 22 * s, 100 * s, 36 * s, INK, a, 12 * s)
    f.rect(x - 28 * s, y - 46 * s, 56 * s, 28 * s, INK, a, 10 * s)
    f.circle(x - 28 * s, y + 16 * s, 13 * s, DEEP, a)
    f.circle(x + 28 * s, y + 16 * s, 13 * s, DEEP, a)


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
    f.text('Effet réel ou illusion ?', W/2, 296, 46, SPARK, ha)

    # S1 — accroche (0–4) : les deux jauges bougent dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Les plus nuls', 470, 110, 0.05, INK, t_out=o)
        words(f, 'se croient', 600, 110, 0.45, INK, t_out=o)
        words(f, 'les meilleurs.', 730, 110, 0.9, SPARK, t_out=o)
        gauge(f, 290, 1400, 200, 520, 0.12 + 0.02 * math.sin(t * 4), MUTED, fo, 'niveau')
        gauge(f, 590, 1400, 200, 520, lerp(0.15, 0.9, ease(seg(t, 0.0, 2.4))), SPARK, fo, 'confiance')

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'C’est l’effet', 470, 90, 4.2, INK, t_out=o1)
            words(f, 'Dunning-Kruger.', 590, 100, 4.6, SPARK, t_out=o1)
            # bulles « cité partout » qui s'empilent
            for k in range(6):
                p = ease(seg(t, 5.2 + 0.25 * k, 5.5 + 0.25 * k))
                x = 230 + (k % 3) * 310; y = 900 + (k // 3) * 220
                f.rect(x - 130, y - 70, 260, 140, OCEAN, g1 * p, 30)
                f.text('Dunning-', x, y - 6, 34, MUTED, g1 * p, MONO, True)
                f.text('Kruger !', x, y + 40, 34, SPARK, g1 * p, MONO, True)
            f.text('cité partout', W/2, 1400, 44, MUTED, g1 * ease(seg(t, 6.4, 6.7)), DISPLAY, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Mais est-ce', 470, 96, 7.9, INK, t_out=o2)
            words(f, 'vraiment vrai ?', 600, 96, 8.3, SPARK, t_out=o2)
            # loupe qui balaie
            lx = W/2 + 220 * math.sin((t - 8) * 1.8); ly = 1050
            f.circle(lx, ly, 130, SPARK, g2 * ease(seg(t, 8.6, 9.0)), stroke=16)
            f.line([(lx + 92, ly + 92), (lx + 200, ly + 200)], SPARK, g2 * ease(seg(t, 8.6, 9.0)), 24)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Effet réel…', 820, 120, 11.1, INK, t_out=12.7)
        words(f, '…ou illusion ?', 950, 120, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30)
    if 13.5 <= t < 30.0:
        oa = 21.6
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '1999, Cornell.', 440, 90, 13.7, SPARK, t_out=oa)
            words(f, 'Des étudiants passent des tests.', 550, 58, 14.4, INK, t_out=oa)
            for k, lab in enumerate(['Humour', 'Grammaire', 'Logique']):
                p = ease(seg(t, 15.4 + 0.35 * k, 15.8 + 0.35 * k))
                test_card(f, W/2, 760 + 180 * k, ga * p, lab, t, k)
            f.text('Puis chacun devine', W/2, 1360, 60, INK, ga * ease(seg(t, 18.4, 18.7)), DISPLAY, True)
            f.text('son rang sur 100.', W/2, 1440, 60, SPARK, ga * ease(seg(t, 18.9, 19.2)), DISPLAY, True)
        ob = 29.4
        gb = ease(seg(t, 21.7, 22.1)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Les 25 % les plus faibles.', 440, 70, 21.8, INK, t_out=ob)
            words(f, 'Leur rang réel :', 540, 60, 22.6, MUTED, t_out=ob)
            pr = ease_io(seg(t, 23.2, 24.4)); pe = ease_io(seg(t, 25.4, 27.4))
            gauge(f, 250, 1300, 220, 600, 0.12 * pr, MUTED, gb, 'réel')
            gauge(f, 610, 1300, 220, 600, 0.62 * pe, SPARK, gb * ease(seg(t, 24.8, 25.1)), 'estimé')
            f.text(f'{round(12 * pr)}', 360, 1300 - 600 * 0.12 * pr - 40, 64, INK, gb * ease(seg(t, 23.2, 23.4)), MONO, True)
            f.text(f'{round(62 * pe)}', 720, 1300 - 600 * 0.62 * pe - 40, 64, SPARK, gb * ease(seg(t, 25.4, 25.6)), MONO, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Ils se voyaient', 470, 80, 30.0, INK, t_out=o)
        big_center(f, '62e', 800, 280, SPARK, a, bump(t, 30.8, 0.18))
        words(f, 'sur 100.', 940, 76, 30.6, SPARK, t_out=o)
        f.rect(150, 1040, 780, 230, OCEAN, a * ease(seg(t, 32.2, 32.5)) * 0.9, 28)
        words(f, 'En réalité,', 1130, 62, 32.4, INK, t_out=o)
        words(f, 'ils étaient 12e.', 1215, 62, 32.9, SPARK, t_out=o)
        f.text('Kruger et Dunning, 1999 · rang moyen', W/2, 1360, 30, MUTED,
               a * ease(seg(t, 33.6, 33.9)), MONO, False)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le piège ?', 900, 130, 36.1, SPARK, t_out=37.9)
        X0, Y0, CW, CH = 170, 1380, 760, 620
        gc = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, 47.9, 48.2))
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Des chercheurs ont mis', 430, 70, 38.2, INK, t_out=oa)
            words(f, 'des notes au hasard.', 530, 76, 38.8, SPARK, t_out=oa)
        if gc > 0:
            axes(f, X0, Y0, CW, CH, gc)
            for i, (u, v) in enumerate(DOTS):
                p = ease(seg(t, 39.0 + 0.02 * i, 39.3 + 0.02 * i))
                jx = 6 * math.sin(t * 2 + i); jy = 6 * math.cos(t * 2.3 + i)
                f.circle(X0 + 20 + u * (CW - 40) + jx, Y0 - 20 - v * (CH - 40) + jy, 9, INK,
                         gc * p * (0.55 - 0.3 * seg(t, 43.0, 43.6)))
        ob = 45.2
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Et la même courbe', 430, 76, 42.7, INK, t_out=ob)
            words(f, 'est apparue.', 530, 84, 43.2, SPARK, t_out=ob)
        if t >= 43.0 and gc > 0:
            curves(f, X0, Y0, CW, CH, gc, ease_io(seg(t, 43.4, 44.4)), ease_io(seg(t, 43.8, 44.8)))
            f.text('Ackerman 2002 · Nuhfer 2016', W/2, Y0 + 120, 30, MUTED,
                   gc * ease(seg(t, 44.2, 44.5)), MONO, False)
        oc = 47.9
        gk = ease(seg(t, 45.4, 45.8)) * (1 - seg(t, oc, oc + 0.3))
        if gk > 0:
            words(f, 'Tout en bas, on ne peut', 430, 70, 45.5, INK, t_out=oc)
            words(f, 'que se surestimer.', 530, 76, 46.1, SPARK, t_out=oc)
            ay = Y0 - 20 - 40 * math.sin((t - 45.5) * 4) ** 2
            f.line([(X0 + 90, Y0 - 30), (X0 + 90, ay - 220)], SPARK, gk, 10)
            f.line([(X0 + 60, ay - 190), (X0 + 90, ay - 225), (X0 + 120, ay - 190)], SPARK, gk, 10)

    # S7 — l'escalade (48–56.4) : ce qui reste vrai
    if 48.0 <= t < 56.4:
        o1 = 52.2
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Ce qui reste vrai :', 430, 72, 48.1, SPARK, t_out=o1)
            words(f, 'la plupart des conducteurs', 540, 60, 48.8, INK, t_out=o1)
            words(f, 'se croient au-dessus', 630, 60, 49.4, INK, t_out=o1)
            words(f, 'de la moyenne.', 720, 60, 49.9, INK, t_out=o1)
            f.line([(140, 1080), (940, 1080)], MUTED, g1 * ease(seg(t, 50.2, 50.5)), 4, dash=[16, 14])
            f.text('moyenne', 940, 1130, 30, MUTED, g1 * ease(seg(t, 50.2, 50.5)), MONO, True, align='right')
            for k in range(6):
                p = ease(seg(t, 50.4 + 0.12 * k, 50.8 + 0.12 * k))
                car(f, 200 + 136 * k, lerp(1260, 1000, p), g1 * p, 1.0)
            f.text('Svenson, 1981', W/2, 1440, 30, MUTED, g1 * ease(seg(t, 50.8, 51.1)), MONO, False)
        g2 = ease(seg(t, 52.3, 52.6)) * (1 - seg(t, 55.9, 56.2))
        if g2 > 0:
            words(f, 'Les chiffres de 1999 existent.', 440, 60, 52.4, INK, t_out=55.9)
            words(f, 'Leur cause est discutée.', 540, 64, 53.0, SPARK, t_out=55.9)
            stamp(f, 'DÉBATTU', SPARK, W/2, 950, t, 53.8)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        gauge(f, 330, 950, 160, 300, 0.55 + 0.05 * math.sin(t * 2), MUTED, a * 0.8, 'toi')
        gauge(f, 590, 950, 160, 300, 0.75 + 0.05 * math.sin(t * 2 + 1), SPARK, a * 0.8, 'moi')
        words(f, 'Ce biais ne vise pas les nuls.', 1120, 58, 56.3, INK)
        words(f, 'Il nous concerne tous.', 1205, 62, 57.8, SPARK)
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
    ev += [(53.8, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
