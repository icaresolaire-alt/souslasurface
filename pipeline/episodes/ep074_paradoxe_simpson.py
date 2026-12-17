"""Le paradoxe de Simpson : quand toutes les moyennes mentent. Même structure que le pilote.

Sources :
- Wikipedia « Simpson's paradox », section UC Berkeley gender bias : automne 1973, 12 763 candidatures ;
  hommes 8 442 (44 % admis), femmes 4 321 (35 % admis) ; tableau des six plus grandes filières (A à F,
  candidats et % admis) ; « small but statistically significant bias in favor of women » ; les femmes
  « tended to apply to more competitive departments with lower rates of admission ».
- D. Freedman, R. Pisani, R. Purves, Statistics (3e éd., chap. 2), extrait en ligne (J. Kazdan, UPenn) :
  « 8,442 men and 4,321 women », « About 44% of the men and 35% of the women were admitted » ; même tableau
  des six filières ; « if there was any bias it ran against the men ». Article d'origine : P. Bickel,
  E. Hammel, J. O'Connell, Science 187 (1975), 398-404.
- A. Reinhart, « Simpson's Paradox and Statistical Urban Legends », 8 mai 2016 : citation de P. Bickel
  (« fall of 1973 … about 44% of male applicants and 35% of female applicants ») ; pas de procès réel
  (on n'en parle donc pas à l'écran).
- Calculs rénaux : Charig et al., BMJ 1986, repris dans S. Bonovas et D. Piovani, J Clin Med 2023, 12(4):1633,
  tableau 1 : chirurgie ouverte / néphrolithotomie percutanée : < 2 cm 81/87 (93 %) / 234/270 (87 %) ;
  ≥ 2 cm 192/263 (73 %) / 55/80 (69 %) ; total 273/350 (78 %) / 289/350 (83 %). Mêmes chiffres sur Wikipedia.
Calculs faits ici : six filières, hommes 2 691 candidats, 44,5 % admis ; femmes 1 835, 30,3 % admises.
Part des candidatures dans A et B (filières à ~63 % d'admis) : hommes 1 385 / 2 691 = 51 % ;
femmes 133 / 1 835 = 7 %. Femmes devant dans 4 filières sur 6 (A, B, D, F).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro.
COVER = dict(tag='Maths', l1='Quand une moyenne', l2='accuse à tort')

MEN = '#5f8fb0'      # bleu acier
WOM = SPARK          # doré

DEPTS = [('A', 825, 62, 108, 82), ('B', 560, 63, 25, 68), ('C', 325, 37, 593, 34),
         ('D', 417, 33, 375, 35), ('E', 191, 28, 393, 24), ('F', 373, 6, 341, 7)]
_m = sum(d[1] for d in DEPTS); _w = sum(d[3] for d in DEPTS)
assert _m == 2691 and _w == 1835
assert round(sum(d[1] * d[2] for d in DEPTS) / _m) == 45 and round(sum(d[3] * d[4] for d in DEPTS) / _w) == 30
assert sum(d[4] > d[2] for d in DEPTS) == 4
EASY_M = round((825 + 560) / _m * 100)   # 51
EASY_W = round((108 + 25) / _w * 100)    # 7
assert (EASY_M, EASY_W) == (51, 7)


def pair_bars(f, y, vm, vw, a, p, x0=230, maxw=640, h=46, lab='', labsize=44, hl=None):
    """Deux barres horizontales (hommes / femmes) avec leurs pourcentages."""
    if a <= 0: return
    if lab:
        f.text(lab, 150, y + h + 8, labsize, INK, a, MONO, True)
    for k, (v, col) in enumerate(((vm, MEN), (vw, WOM))):
        yy = y + k * (h + 10)
        w = maxw * v / 100 * p
        f.rect(x0, yy, max(w, 4), h, col, a * (0.95 if hl is None or hl == k else 0.45), 8)
        if p > 0.9:
            f.text(f'{v} %', x0 + w + 16, yy + h - 10, 36, col, a, MONO, True, align='left')


def legend(f, y, a):
    if a <= 0: return
    f.rect(300, y - 30, 34, 34, MEN, a, 6)
    f.text('hommes', 350, y, 38, MEN, a, DISPLAY, True, align='left')
    f.rect(600, y - 30, 34, 34, WOM, a, 6)
    f.text('femmes', 650, y, 38, WOM, a, DISPLAY, True, align='left')


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 250, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Qui était favorisé ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : deux barres poussent dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Ces deux chiffres', 440, 104, 0.05, INK, t_out=o)
        words(f, 'mentent.', 570, 130, 0.5, RED, t_out=o)
        p = ease(seg(t, 0.0, 2.2))
        for k, (v, col) in enumerate(((44, MEN), (35, WOM))):
            x = 330 + k * 300; hgt = 600 * v / 50 * p
            f.rect(x, 1400 - hgt, 160, hgt, col, fo, 12)
            if p > 0.6:
                f.text(f'{round(v * p)} %', x + 80, 1400 - hgt - 24, 56, col, fo, MONO, True)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Berkeley, 1973.', 440, 104, 4.2, INK, t_out=o1)
            words(f, '12 763 candidats.', 560, 76, 4.7, SPARK, t_out=o1)
            p = ease(seg(t, 5.2, 6.4))
            pair_bars(f, 820, 44, 35, g1, p, h=90, x0=200, maxw=1100)
            f.text('admis', W/2, 1130, 40, MUTED, g1 * ease(seg(t, 5.6, 5.9)), MONO, False)
            legend(f, 1260, g1 * ease(seg(t, 5.8, 6.1)))
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'L’intuition dit :', 440, 84, 7.9, INK, t_out=o2)
            words(f, 'les femmes', 600, 110, 8.4, WOM, t_out=o2)
            words(f, 'sont défavorisées.', 730, 92, 8.8, INK, t_out=o2)
            f.text('44 % contre 35 %, c’est net.', W/2, 950, 52, MUTED, g2 * ease(seg(t, 9.6, 9.9)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Et filière par filière,', 820, 84, 11.1, INK, t_out=12.7)
        words(f, 'qui était favorisé ?', 950, 92, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30)
    if 13.5 <= t < 30.0:
        oa = 23.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Les 6 plus grandes filières', 430, 66, 13.7, INK, t_out=oa)
            legend(f, 520, ga * ease(seg(t, 14.4, 14.7)))
            for i, (lab, nm, pm, nw, pw) in enumerate(DEPTS):
                t0 = 15.0 + i * 0.9
                la = ga * ease(seg(t, t0, t0 + 0.25))
                hl = None
                if t > 20.8:
                    hl = 1 if pw > pm else 0
                pair_bars(f, 590 + i * 150, pm, pw, la, ease(seg(t, t0, t0 + 0.7)), x0=230, maxw=620,
                          h=50, lab=lab, hl=hl)
                if t > 20.8 and pw > pm:
                    f.circle(110, 590 + i * 150 + 55, 12, WOM, la * ease(seg(t, 20.8, 21.1)))
            f.text('Les femmes devant dans 4 sur 6.', W/2, 1545, 48, SPARK,
                   ga * ease(seg(t, 21.0, 21.3)), DISPLAY, True)
        ob = 29.4
        gb = ease(seg(t, 23.6, 24.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Mais additionne', 440, 96, 23.7, INK, t_out=ob)
            words(f, 'ces 6 filières…', 560, 96, 24.2, SPARK, t_out=ob)
            p = ease(seg(t, 25.0, 26.4))
            for k, (v, col, nm) in enumerate(((45, MEN, 'hommes'), (30, WOM, 'femmes'))):
                x = 330 + k * 300; hgt = 560 * v / 50 * p
                f.rect(x, 1360 - hgt, 160, hgt, col, gb, 12)
                f.text(nm, x + 80, 1420, 40, col, gb * ease(seg(t, 25.0, 25.3)), DISPLAY, True)
                if p > 0.6:
                    f.text(f'{round(v * p)} %', x + 80, 1360 - hgt - 24, 56, col, gb, MONO, True)
            f.text('Les hommes repassent devant.', W/2, 1540, 50, RED, gb * ease(seg(t, 27.0, 27.3)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'La réponse :', 470, 80, 30.0, INK, t_out=o)
        big_center(f, '4 sur 6', 880, 230, SPARK, a, bump(t, 30.6, 0.15), DISPLAY)
        f.text('filières où les femmes', W/2, 1040, 60, INK, a * ease(seg(t, 31.4, 31.7)), DISPLAY, True)
        f.text('passaient mieux.', W/2, 1115, 60, INK, a * ease(seg(t, 31.4, 31.7)), DISPLAY, True)
        f.text('Si biais il y avait, il visait les hommes.', W/2, 1260, 42, MUTED,
               a * ease(seg(t, 32.6, 32.9)), DISPLAY, False)

    # S6 — le retournement (36–48.4) : où chacun postulait
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Pas qui postulait.', 440, 92, 38.2, INK, t_out=oa)
            words(f, 'Mais où.', 560, 110, 38.8, SPARK, t_out=oa)
            # deux filières faciles contre quatre difficiles
            pe = ease(seg(t, 39.6, 40.2)); ph = ease(seg(t, 40.2, 40.8))
            f.rect(110, 760, 400, 300, EARTH, ga * 0.85 * pe, 24)
            f.text('A, B', 310, 860, 60, INK, ga * pe, MONO, True)
            f.text('~63 %', 310, 960, 76, INK, ga * pe, MONO, True)
            f.text('admis', 310, 1030, 36, INK, ga * pe, DISPLAY, False)
            f.rect(570, 760, 400, 300, RED, ga * 0.85 * ph, 24)
            f.text('C à F', 770, 860, 60, INK, ga * ph, MONO, True)
            f.text('6 à 37 %', 770, 960, 66, INK, ga * ph, MONO, True)
            f.text('admis', 770, 1030, 36, INK, ga * ph, DISPLAY, False)
            f.text('faciles', 310, 1130, 44, EARTH, ga * pe, DISPLAY, True)
            f.text('difficiles', 770, 1130, 44, RED, ga * ph, DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Part des candidatures', 440, 76, 42.7, INK, t_out=ob)
            words(f, 'dans les filières faciles', 540, 66, 43.2, SPARK, t_out=ob)
            for k, (v, col, nm) in enumerate(((EASY_M, MEN, 'hommes'), (EASY_W, WOM, 'femmes'))):
                y = 760 + k * 330
                p = ease(seg(t, 44.0 + k * 0.8, 45.0 + k * 0.8))
                f.text(nm, 110, y - 24, 44, col, gb * ease(seg(t, 43.8 + k * 0.8, 44.1 + k * 0.8)),
                       DISPLAY, True, align='left')
                f.rect(110, y, 860, 120, LINE, gb * 0.9, 16)
                f.rect(110, y, 860 * v / 100 * p, 120, EARTH, gb, 16)
                if p > 0.5:
                    f.text(f'{round(v * p)} %', 970, y - 24, 52, col, gb, MONO, True, align='right')
            f.text('Elles visaient les filières', W/2, 1440, 50, INK, gb * ease(seg(t, 46.2, 46.5)), DISPLAY, True)
            f.text('les plus dures.', W/2, 1505, 50, RED, gb * ease(seg(t, 46.2, 46.5)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : même piège en médecine
    if 48.0 <= t < 56.4:
        o = 55.9
        g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Même piège à l’hôpital.', 440, 80, 48.1, INK, t_out=o)
        words(f, 'Calculs rénaux, 1986.', 540, 62, 48.7, MUTED, t_out=o)
        rows = [('petits', 93, 87, 49.6), ('gros', 73, 69, 50.8), ('au total', 78, 83, 52.4)]
        lx = [(300, 'chirurgie'), (650, 'autre méthode')]
        for x, nm in lx:
            f.text(nm, x + 90, 680, 36, MUTED, g * ease(seg(t, 49.2, 49.5)), DISPLAY, True)
        for i, (nm, a1, b1, t0) in enumerate(rows):
            y = 820 + i * 220
            la = g * ease(seg(t, t0, t0 + 0.3))
            f.text(nm, 110, y, 44, INK, la, DISPLAY, True, align='left')
            win = 0 if a1 > b1 else 1
            for k, v in enumerate((a1, b1)):
                x = lx[k][0]
                col = SPARK if k == win else MUTED
                f.rect(x, y - 70, 180, 100, col, la * (0.25 if k == win else 0.12), 18)
                f.text(f'{v} %', x + 90, y, 60, col, la, MONO, True)
            if i == 1:
                f.line([(110, y + 80), (970, y + 80)], LINE, la, 3)
        f.text('Gagnante partout… perdante au total.', W/2, 1480, 46, RED, g * ease(seg(t, 53.4, 53.7)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        big_center(f, '44 % ≠ 35 %', 820, 110, MUTED, a * 0.55, 1.0)
        words(f, 'Une moyenne peut mentir.', 1100, 66, 56.3, INK)
        words(f, 'Regarde ce qu’elle mélange.', 1190, 66, 57.8, SPARK)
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
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(53.4, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
