"""Pourquoi il faut mélanger un jeu de cartes 7 fois. Même structure que le pilote.

Sources :
- D. Bayer et P. Diaconis, « Trailing the Dovetail Shuffle to Its Lair », The Annals of Applied Probability
  2(2), 294-313, 1992 (doi 10.1214/aoap/1177005705). Tableau 1, « Total variation distance for m shuffles of
  52 cards » : 1,000 1,000 1,000 1,000 0,924 0,614 0,334 0,167 0,085 0,043 (m = 1 à 10) ; « stays essentially
  at its maximum of 1 up to 5 shuffles, when it begins to decrease sharply by factors of 2 each time ».
- Wikipedia « Gilbert–Shannon–Reeds model » : modèle du mélange à l'américaine (on coupe en deux paquets, on
  entrelace) ; « for n = 52, five riffles … still close to one, while seven riffles give total variation
  distance 0.334 » ; recommandation de mélanger sept fois.
- Harvey Mudd College, Math Fun Facts « Seven Shuffles » (F. Su) : « after seven random riffle shuffles of a
  deck of 52 cards, every configuration is nearly equally likely » ; mélange par paquets (overhand) : « about
  2500 overhand shuffles ».
- USC Dornsife, 21 avril 2023 (J. Fulman, co-auteur avec Diaconis de « The Mathematics of Shuffling Cards ») :
  « just seven shuffles », mélange par paquets « 10,000 times ». Les deux sources divergent (2 500 / 10 000) :
  à l'écran, « des milliers ».
Calculs faits ici : 52! = 80 658 175 170 943 878 571 660 636 856 403 766 975 289 505 440 883 277 824 × 10^12
≈ 8 × 10⁶⁷ ; un mélange à l'américaine au plus double le nombre de suites montantes (chaque paquet reste dans
l'ordre), d'où au plus 2^m suites après m mélanges ; un ordre au hasard de 52 cartes en a en moyenne
(52 + 1) / 2 = 26,5 (vérifié par simulation). Les jeux dessinés sont simulés (modèle GSR, graine fixe).
"""
import math, random
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep070 précédent en chill).
COVER = dict(tag='Maths', l1='Pourquoi mélanger', l2='tes cartes 7\u00a0fois')

N = 52


def riffle(deck, rng):
    """Mélange à l'américaine (modèle Gilbert-Shannon-Reeds)."""
    k = sum(rng.random() < 0.5 for _ in range(len(deck)))
    a, b = deck[:k], deck[k:]
    out = []
    while a or b:
        if rng.random() < len(a) / (len(a) + len(b)):
            out.append(a.pop(0))
        else:
            out.append(b.pop(0))
    return out, k


RNG = random.Random(7)
DECKS = [list(range(N))]
CUTS = []
for _ in range(10):
    d, k = riffle(DECKS[-1], RNG)
    DECKS.append(d); CUTS.append(k)


def rising(d):
    pos = {c: i for i, c in enumerate(d)}
    return 1 + sum(pos[c + 1] < pos[c] for c in range(N - 1))


for m in range(1, 8):
    assert rising(DECKS[m]) <= 2 ** m

STOPS = ['#5f8fb0', '#4a9b7a', '#f2b544', '#e0705a']


def ccol(c):
    """Couleur d'une carte selon sa place de départ (dégradé)."""
    u = c / (N - 1) * (len(STOPS) - 1)
    i = min(int(u), len(STOPS) - 2); v = u - i
    h0, h1 = STOPS[i], STOPS[i + 1]
    rgb = [int(int(h0[1 + 2 * j:3 + 2 * j], 16) * (1 - v) + int(h1[1 + 2 * j:3 + 2 * j], 16) * v) for j in range(3)]
    return '#%02x%02x%02x' % tuple(rgb)


X0, CW = 92, 17.2   # 52 cartes x 17,2 px = 894 px


def row(f, deck, y, h, a, x0=X0, cw=CW, appear=1.0):
    if a <= 0: return
    nshow = N * appear
    for i, c in enumerate(deck):
        if i >= nshow: break
        f.rect(x0 + i * cw, y, cw - 3, h, ccol(c), a, 3)


def riffle_anim(f, m, p, y, h, a):
    """Anime le passage DECKS[m-1] -> DECKS[m] (p de 0 à 1) : coupe, écartement, entrelacement."""
    if a <= 0: return
    src, dst, k = DECKS[m - 1], DECKS[m], CUTS[m - 1]
    pos0 = {c: i for i, c in enumerate(src)}
    pos1 = {c: i for i, c in enumerate(dst)}
    lift = math.sin(math.pi * clamp(p)) * 70
    mv = ease_io(seg(p, 0.25, 0.85))
    for c in src:
        top = pos0[c] < k
        x = X0 + lerp(pos0[c], pos1[c], mv) * CW
        yy = y + (-lift if top else lift)
        f.rect(x, yy, CW - 3, h, ccol(c), a, 3)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 250, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Combien de mélanges ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : un jeu se mélange dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Tu mélanges', 440, 120, 0.05, INK, t_out=o)
        words(f, 'tes cartes mal.', 580, 104, 0.4, SPARK, t_out=o)
        g = fo * ease(seg(t, 0, 0.3))
        m = 1 + min(2, int(t / 1.3))
        riffle_anim(f, m, (t % 1.3) / 1.1, 950, 300, g)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, '3 ou 4 fois,', 440, 110, 4.2, INK, t_out=o1)
            words(f, 'ça a l’air mélangé.', 570, 86, 4.8, SPARK, t_out=o1)
            row(f, DECKS[3], 900, 300, g1, appear=seg(t, 5.0, 6.2))
            f.text('après 3 mélanges', W/2, 1270, 36, MUTED, g1 * ease(seg(t, 6.2, 6.5)), MONO, False)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'L’intuition dit :', 440, 84, 7.9, INK, t_out=o2)
            words(f, 'c’est le hasard.', 550, 84, 8.4, INK, t_out=o2)
            words(f, 'Faux.', 780, 150, 9.4, RED, t_out=o2)
            f.text('Le jeu garde une mémoire.', W/2, 980, 56, MUTED, g2 * ease(seg(t, 9.9, 10.2)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Combien de mélanges', 820, 92, 11.1, INK, t_out=12.7)
        words(f, 'pour un vrai hasard ?', 950, 92, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30)
    if 13.5 <= t < 30.0:
        oa = 21.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Un jeu rangé.', 440, 100, 13.7, INK, t_out=oa)
            words(f, 'Chaque couleur = sa place.', 550, 62, 14.3, SPARK, t_out=oa)
            # ligne 0 puis mélanges 1, 2, 3 animés, empilés
            ys = [680, 880, 1080, 1280]
            row(f, DECKS[0], ys[0], 130, ga, appear=seg(t, 14.4, 15.4))
            f.text('rangé', W/2, ys[0] - 20, 30, MUTED, ga * ease(seg(t, 14.6, 14.9)), MONO, False)
            for m in (1, 2, 3):
                t0 = 15.6 + (m - 1) * 1.6
                p = seg(t, t0, t0 + 1.4)
                la = ga * ease(seg(t, t0, t0 + 0.2))
                if p < 1:
                    riffle_anim(f, m, p, ys[m], 130, la)
                else:
                    row(f, DECKS[m], ys[m], 130, la)
                f.text(f'{m} mélange' + ('s' if m > 1 else ''), W/2, ys[m] - 20, 30, MUTED, la, MONO, False)
            f.text('L’œil ne voit plus l’ordre.', W/2, 1485, 48, INK, ga * ease(seg(t, 20.2, 20.5)), DISPLAY, True)
            f.text('Les maths, si.', W/2, 1548, 48, SPARK, ga * ease(seg(t, 20.6, 20.9)), DISPLAY, True)
        ob = 29.4
        gb = ease(seg(t, 21.6, 22.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Bayer et Diaconis, 1992 :', 440, 64, 21.7, INK, t_out=ob)
            words(f, 'l’écart avec le vrai hasard', 530, 58, 22.3, SPARK, t_out=ob)
            TV = [1.000, 1.000, 1.000, 1.000, 0.924, 0.614, 0.334, 0.167, 0.085, 0.043]
            base, hmax, bw, gap = 1330, 600, 70, 15
            x0 = (W - (10 * bw + 9 * gap)) / 2
            f.line([(x0 - 10, base), (x0 + 10 * bw + 9 * gap + 10, base)], MUTED, gb, 4)
            for i, v in enumerate(TV):
                p = ease(seg(t, 23.0 + i * 0.35, 23.4 + i * 0.35))
                x = x0 + i * (bw + gap)
                col = SPARK if i == 6 and t > 27.0 else (CAPITAL if i < 6 else MUTED)
                f.rect(x, base - hmax * v * p, bw, hmax * v * p, col, gb, 8)
                f.text(str(i + 1), x + bw / 2, base + 50, 36, SPARK if i == 6 and t > 27.0 else INK, gb * p, MONO, True)
                if p > 0.9:
                    f.text(f'{round(v * 100)}', x + bw / 2, base - hmax * v - 16, 26, MUTED, gb, MONO, False)
            f.text('nombre de mélanges', W/2, base + 110, 32, MUTED, gb * ease(seg(t, 23.2, 23.5)), MONO, False)
            f.text('Il s’effondre d’un coup.', W/2, 1540, 50, INK, gb * ease(seg(t, 27.0, 27.3)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'La réponse :', 470, 80, 30.0, INK, t_out=o)
        big_center(f, '7', 900, 420, SPARK, a, bump(t, 30.6, 0.15))
        f.text('mélanges à l’américaine', W/2, 1080, 60, INK, a * ease(seg(t, 31.4, 31.7)), DISPLAY, True)
        f.text('coupé en deux, puis entrelacé', W/2, 1160, 40, MUTED, a * ease(seg(t, 32.0, 32.3)), DISPLAY, False)
        row(f, DECKS[7], 1270, 200, a * ease(seg(t, 32.6, 33.0)), appear=seg(t, 32.6, 33.8))

    # S6 — le retournement (36–48.4) : chaque mélange ne fait que doubler les suites
    if 36.0 <= t < 48.4:
        words(f, 'Pourquoi 7 ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '1 mélange =', 440, 96, 38.2, INK, t_out=oa)
            words(f, '2 suites encore rangées.', 550, 70, 38.8, SPARK, t_out=oa)
            # le jeu après 1 mélange, puis les deux paquets séparés : chacun est resté dans l'ordre
            d1, k = DECKS[1], CUTS[0]
            sp = ease_io(seg(t, 39.8, 40.8))
            for i, c in enumerate(d1):
                top = c < k
                y = 800 + (-110 if top else 110) * sp
                f.rect(X0 + i * CW, y, CW - 3, 180, ccol(c), ga, 3)
            f.text('paquet du haut', W/2, 660 - 0 * sp, 32, MUTED, ga * sp, MONO, False)
            f.text('paquet du bas', W/2, 1240, 32, MUTED, ga * sp, MONO, False)
            f.text('Chaque paquet reste dans l’ordre.', W/2, 1420, 48, INK, ga * ease(seg(t, 41.0, 41.3)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Les suites doublent', 440, 86, 42.7, INK, t_out=ob)
            words(f, 'à chaque mélange, au plus.', 545, 62, 43.2, SPARK, t_out=ob)
            # barres 2, 4, 8 ... 128 contre le seuil de 26 (moyenne d'un ordre au hasard)
            base, sc = 1320, 600 / 128
            thr = base - 26.5 * sc
            for m in range(1, 8):
                v = 2 ** m
                p = ease(seg(t, 43.8 + (m - 1) * 0.35, 44.2 + (m - 1) * 0.35))
                x = 140 + (m - 1) * 118
                hgt = v * sc * p
                col = SPARK if v >= 26.5 else CAPITAL
                f.rect(x, base - hgt, 80, hgt, col, gb, 8)
                f.text(str(m), x + 40, base + 50, 34, INK, gb * p, MONO, True)
                if p > 0.9:
                    f.text(str(v), x + 40, base - hgt - 16, 30, col if v >= 26.5 else MUTED, gb, MONO, True)
            la = gb * ease(seg(t, 46.4, 46.7))
            f.line([(120, thr), (960, thr)], RED, la, 4, dash=(14, 10))
            f.text('hasard : ~26 suites', 130, thr - 14, 30, RED, la, MONO, True, align='left')
            f.text('mélanges', W/2, base + 105, 30, MUTED, gb * ease(seg(t, 43.8, 44.1)), MONO, False)

    # S7 — l'escalade (48–56.4)
    if 48.0 <= t < 56.4:
        oa = 52.2
        ga = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '52 cartes, c’est', 440, 90, 48.1, INK, t_out=oa)
            # le nombre d'ordres possibles s'écrit chiffre par chiffre
            s = '80658175170943878571660636856403766975289505440883277824000000000000'
            nd = int(len(s) * ease(seg(t, 48.8, 50.6)))
            for li in range(4):
                chunk = s[li * 17:(li + 1) * 17][:max(0, nd - li * 17)]
                f.text(chunk, W/2, 700 + li * 80, 56, SPARK, ga, MONO, True)
            f.text('ordres possibles', W/2, 1080, 56, INK, ga * ease(seg(t, 50.0, 50.3)), DISPLAY, True)
            big_center(f, '≈ 8 × 10⁶⁷', 1260, 110, SPARK, ga * ease(seg(t, 50.8, 51.1)), bump(t, 50.8, 0.12), DISPLAY)
        ob = 55.9
        gb = ease(seg(t, 52.4, 52.8)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Mélange par paquets ?', 440, 82, 52.5, INK, t_out=ob)
            words(f, 'Des milliers de fois.', 800, 96, 53.4, RED, t_out=ob)
            # petits paquets qui passent d'une main à l'autre, sans fin
            for j in range(5):
                u = ((t - 52.5) * 1.4 + j * 0.2) % 1.0
                x = lerp(300, 780, u); y = 1150 - math.sin(math.pi * u) * 120
                f.rect(x - 60, y - 40, 120, 80, ccol(10 * j + 5), gb * 0.9, 10)
            f.text('selon les études', W/2, 1400, 34, MUTED, gb * ease(seg(t, 54.0, 54.3)), MONO, False)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        row(f, DECKS[7], 640, 260, a * 0.9)
        words(f, '3 mélanges : un ordre déguisé.', 1120, 60, 56.3, INK)
        words(f, '7 : le vrai hasard.', 1205, 70, 57.8, SPARK)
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
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
