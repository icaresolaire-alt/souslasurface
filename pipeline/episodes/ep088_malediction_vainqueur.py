"""La malédiction du vainqueur : gagner une enchère peut te faire perdre. Même structure que le pilote.

Sources (vérifiées le 31 déc. 2026) :
- Expérience du bocal : M. H. Bazerman et W. F. Samuelson, « I Won the Auction But Don't Want the Prize »,
  Journal of Conflict Resolution 27(4), 618-634, déc. 1983 (copie : cs.princeton.edu, cours COS444) :
  « M.B.A. students (N = 419) in 12 microeconomics classes at Boston University », quatre enchères sous pli
  par classe (48 enchères) ; bocaux de 800 pennies, 160 nickels, ou trombones valorisés, chacun « $8.00 » ;
  « the average value estimate was $5.13 ($2.87 below the true value) » ; « The mean AWB for the 48 auctions
  was $10.01 [...] Thus the average auction resulted in a loss of $2.01 to the winning bidder » ;
  « the bidder who most greatly overestimates the value of the commodity will typically win the auction ».
  Mêmes chiffres résumés par Thaler, « Anomalies: The Winner's Curse », JEP 2(1), 1988 (non relu ici).
- Origine : E. C. Capen, R. V. Clapp, W. M. Campbell (Arco), « Competitive bidding in high risk situations »,
  Journal of Petroleum Technology 23, 641-653, 1971 (référence citée par Bazerman et Samuelson) ; AAPG
  Explorer « Bid Winners Can Face 'Curse' » : « three employees of Arco », « That article coined the term
  'winner's curse' », « winning bids for leases were too high to allow for a decent profit ».
  Kagel (AAPG) : « the winner is the person who has overestimated the most ».
- Autres terrains : Bazerman et Samuelson citent « the free agent market in major league baseball » et les
  « corporate takeovers ».
Les barres d'enchères et le nuage d'estimations sont des schémas ; seuls 8 $, 5,13 $, 10,01 $, 2,01 $,
419 et 48 sont des chiffres mesurés.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
COVER = dict(tag='Argent', l1='Pourquoi gagner une enchère', l2='peut te faire perdre')

WOOD = '#8a5a3b'
GLASS = '#2c4a5e'
COPPER = '#c98a4a'


def gavel(f, x, y, s, a, ang):
    """Marteau de commissaire-priseur : pivot (x, y), angle en radians (0 = horizontal)."""
    if a <= 0: return
    L = 260 * s
    hx = x + L * math.cos(ang); hy = y - L * math.sin(ang)
    f.line([(x, y), (hx, hy)], WOOD, a, 22 * s)
    px, py = -math.sin(ang), -math.cos(ang)
    f.line([(hx - 70 * s * px, hy - 70 * s * py), (hx + 70 * s * px, hy + 70 * s * py)], WOOD, a, 70 * s)
    f.line([(hx - 74 * s * px, hy - 74 * s * py), (hx - 60 * s * px, hy - 60 * s * py)], SPARK, a, 72 * s)
    f.line([(hx + 60 * s * px, hy + 60 * s * py), (hx + 74 * s * px, hy + 74 * s * py)], SPARK, a, 72 * s)


def jar(f, x, y, a, fill, t):
    """Bocal en verre centré en x, fond à y, rempli de pièces selon fill (0..1)."""
    if a <= 0: return
    w, h = 360, 440
    f.rect(x - w / 2, y - h, w, h, GLASS, a * 0.55, 40)
    f.rect(x - w / 2 + 30, y - h - 50, w - 60, 56, CAPITAL, a, 14)
    n = int(70 * fill)
    for k in range(n):
        r, c = divmod(k, 7)
        cx = x - w / 2 + 50 + c * 43 + (21 if r % 2 else 0)
        cy = y - 36 - r * 38
        if cx > x + w / 2 - 30: continue
        f.circle(cx, cy, 20, COPPER if k % 3 else SPARK, a)
    f.rect(x - w / 2 + 24, y - h + 30, 20, h - 80, INK, a * 0.12, 10)


def bidder(f, x, y, a, col=CAPITAL):
    if a <= 0: return
    f.circle(x, y, 34, col, a)
    f.rect(x - 50, y + 44, 100, 90, col, a, 40)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi le gagnant perd ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : le marteau tombe, le prix grimpe
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Gagner une enchère', 430, 86, 0.05, INK, t_out=o)
        words(f, 'peut te faire', 545, 92, 0.5, SPARK, t_out=o)
        words(f, 'perdre.', 655, 92, 0.8, SPARK, t_out=o)
        g = ease(seg(t, 0.0, 0.3)) * fo
        v = lerp(1.0, 10.01, ease(seg(t, 0.0, 2.4)))
        f.text(f'{v:.2f} $'.replace('.', ','), W/2, 830, 110, SPARK, g, MONO, True)
        hit = seg(t, 2.4, 2.6)
        ang = lerp(0.9, 0.05, ease(hit)) + 0.08 * math.sin(t * 6) * (1 - hit)
        f.rect(W/2 - 220, 1380, 440, 60, WOOD, g, 16)
        gavel(f, W/2 + 230, 1330, 1.0, g, math.pi - ang)
        f.text('Adjugé !', W/2, 1530, 60, INK, g * ease(seg(t, 2.6, 2.9)), DISPLAY, True)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Tu remportes l’objet.', 430, 84, 4.2, INK, t_out=o1)
            words(f, 'Bonne nouvelle ?', 545, 92, 4.7, SPARK, t_out=o1)
            for k in range(5):
                xb = W/2 + (k - 2) * 170
                win = k == 4
                jump = 30 * abs(math.sin((t - 5.0) * 4)) if (win and t > 5.0) else 0
                bidder(f, xb, 1000 - jump, g1, SPARK if win else CAPITAL)
            f.text('le plus offrant gagne', W/2, 1300, 44, MUTED, g1 * ease(seg(t, 5.4, 5.7)), DISPLAY, True)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Souvent, non.', 430, 92, 7.9, INK, t_out=o2)
            words(f, 'Tu l’as payé trop cher.', 545, 84, 8.3, SPARK, t_out=o2)
            big_center(f, 'prix > valeur', 1000, 100, RED, g2 * ease(seg(t, 8.8, 9.1)), bump(t, 8.8, 0.16))
            f.text('et c’est presque une règle', W/2, 1250, 44, MUTED, g2 * ease(seg(t, 9.4, 9.7)), DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Pourquoi', 800, 100, 11.0, INK, t_out=12.5)
        words(f, 'le gagnant perd ?', 930, 96, 11.3, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30) : l'expérience du bocal
    if 13.4 <= t < 30.0:
        oa = 21.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Boston, 1983.', 430, 92, 13.6, INK, t_out=17.6)
            words(f, 'Un bocal à vendre.', 545, 84, 14.0, SPARK, t_out=17.6)
            words(f, 'Ils estiment :', 430, 92, 17.8, INK, t_out=oa)
            words(f, '5,13 $ en moyenne.', 545, 84, 18.2, SPARK, t_out=oa)
            jar(f, W/2, 1260, ga, ease(seg(t, 13.8, 16.4)), t)
            va = ga * ease(seg(t, 15.0, 15.3))
            f.text('valeur réelle : 8,00 $', W/2, 1380, 52, INK, va, MONO, True)
            f.text('pièces ou trombones', W/2, 1450, 38, MUTED, va * (1 - seg(t, 17.4, 17.7)), DISPLAY, True)
            f.text('trop bas, et de loin', W/2, 1450, 40, MUTED, ga * ease(seg(t, 19.0, 19.3)), DISPLAY, True)
        ob = 29.5
        gb = ease(seg(t, 22.1, 22.5)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, '419 étudiants', 430, 92, 22.2, INK, t_out=25.6)
            words(f, 'enchérissent sous pli.', 545, 80, 22.6, SPARK, t_out=25.6)
            words(f, 'Le plus offrant', 430, 92, 25.8, INK, t_out=ob)
            words(f, 'emporte le bocal.', 545, 84, 26.2, SPARK, t_out=ob)
            x0, yb, bw, gap = 145, 1320, 90, 28
            heights = [0.42, 0.58, 0.35, 0.66, 0.50, 0.95, 0.47]
            ymax = 560  # pixels pour 12 $
            for k, hgt in enumerate(heights):
                p = ease(seg(t, 23.0 + 0.25 * k, 24.2 + 0.25 * k))
                hh = ymax * hgt * p
                win = k == 5 and t > 27.0
                f.rect(x0 + k * (bw + gap), yb - hh, bw, hh, SPARK if win else CAPITAL, gb, 10)
            y8 = yb - ymax * 8 / 12
            la = gb * ease(seg(t, 24.6, 24.9))
            f.line([(110, y8), (W - 110, y8)], INK, la, 5, dash=(18, 12))
            f.text('8 $', 110, y8 - 20, 40, INK, la, MONO, True, align='left')
            wa = gb * ease(seg(t, 27.0, 27.3))
            f.text('le gagnant', x0 + 5 * (bw + gap) + bw / 2, yb - ymax * 0.95 - 30, 38, SPARK, wa, DISPLAY, True)
            f.text('48 enchères en tout', W/2, 1420, 40, MUTED, gb * ease(seg(t, 25.0, 25.3)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.1, 30.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Prix gagnant moyen :', 430, 84, 30.0, INK, t_out=o)
        v = 10.01 * ease(seg(t, 30.3, 31.4))
        big_center(f, f'{v:.2f} $'.replace('.', ','), 760, 200, SPARK, a, bump(t, 31.4, 0.14))
        f.text('pour un bocal à 8,00 $', W/2, 900, 52, INK, a * ease(seg(t, 31.8, 32.1)), DISPLAY, True)
        pa = a * ease(seg(t, 32.6, 32.9))
        f.rect(240, 1040, 600, 170, OCEAN, pa, 28)
        f.text('− 2,01 $', W/2, 1150, 90, RED, pa, MONO, True)
        f.text('perdus, en moyenne, par chaque gagnant', W/2, 1300, 40, MUTED, a * ease(seg(t, 33.2, 33.5)), DISPLAY, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 110, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Le gagnant est celui', 430, 84, 38.2, INK, t_out=oa)
            words(f, 'qui a le plus surestimé.', 545, 70, 38.6, SPARK, t_out=oa)
            # nuage d'estimations sur un axe 0 → 14 $
            ax0, ax1, ya = 120, W - 120, 1150
            def X(v): return ax0 + (ax1 - ax0) * v / 14
            f.line([(ax0, ya), (ax1, ya)], LINE, ga, 6)
            for v in (0, 4, 8, 12):
                f.text(f'{v} $', X(v), ya + 70, 34, MUTED, ga, MONO, True)
            ests = [2.6, 3.4, 3.9, 4.4, 4.8, 5.1, 5.4, 5.8, 6.3, 6.9, 7.6, 8.9, 10.6]
            for k, v in enumerate(ests):
                p = ease(seg(t, 39.0 + 0.12 * k, 39.3 + 0.12 * k))
                win = k == len(ests) - 1 and t > 41.2
                yy = ya - 60 - (k % 3) * 46
                f.circle(X(v), lerp(yy - 200, yy, p), 24 if win else 18, SPARK if win else CAPITAL, ga * p)
            ta = ga * ease(seg(t, 40.4, 40.7))
            f.line([(X(8), ya - 260), (X(8), ya + 20)], INK, ta, 5, dash=(16, 10))
            f.text('vraie valeur', X(8), ya - 290, 38, INK, ta, DISPLAY, True)
            ma = ga * ease(seg(t, 40.8, 41.1))
            f.line([(X(5.13), ya - 20), (X(5.13), ya + 20)], MUTED, ma, 8)
            f.text('moyenne 5,13 $', X(5.13), ya + 130, 36, MUTED, ma, MONO, True)
            wa = ga * ease(seg(t, 41.3, 41.6))
            f.text('lui gagne', X(10.6), ya - 220, 40, SPARK, wa, DISPLAY, True)
        gb_ = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, 47.9, 48.2))
        if gb_ > 0:
            words(f, 'Gagner est un indice :', 430, 84, 43.3, INK, t_out=47.9)
            words(f, 'tu as visé trop haut.', 545, 84, 43.7, SPARK, t_out=47.9)
            # balance qui penche : ce que tu paies > ce que ça vaut
            tilt = 0.22 * ease(seg(t, 44.4, 45.4))
            cx, cy, L = W/2, 1000, 300
            lx, ly = cx - L * math.cos(tilt), cy + L * math.sin(tilt)
            rx, ry = cx + L * math.cos(tilt), cy - L * math.sin(tilt)
            f.rect(cx - 14, cy, 28, 300, CAPITAL, gb_, 8)
            f.rect(cx - 120, cy + 290, 240, 30, CAPITAL, gb_, 10)
            f.line([(lx, ly), (rx, ry)], INK, gb_, 12)
            f.rect(lx - 100, ly + 10, 200, 26, SPARK, gb_, 10)
            f.rect(rx - 100, ry + 10, 200, 26, MUTED, gb_, 10)
            f.text('ton prix', lx, ly + 110, 42, SPARK, gb_ * ease(seg(t, 45.0, 45.3)), DISPLAY, True)
            f.text('sa valeur', rx, ry + 110, 42, MUTED, gb_ * ease(seg(t, 45.0, 45.3)), DISPLAY, True)

    # S7 — l'escalade (48–56.4)
    if 48.0 <= t < 56.4:
        o1 = 52.2
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, '1971 : trois ingénieurs', 430, 80, 48.1, INK, t_out=o1)
            words(f, 'du pétrolier Arco', 545, 84, 48.5, SPARK, t_out=o1)
            words(f, 'lui donnent son nom.', 650, 84, 48.9, SPARK, t_out=o1)
            # plateformes en mer
            ys = 1250
            for k in range(3):
                xp = W/2 + (k - 1) * 300
                q = g1 * ease(seg(t, 49.2 + 0.25 * k, 49.6 + 0.25 * k))
                f.rect(xp - 90, ys - 170, 180, 30, CAPITAL, q, 6)
                f.line([(xp - 70, ys - 140), (xp - 70, ys + 40)], CAPITAL, q, 12)
                f.line([(xp + 70, ys - 140), (xp + 70, ys + 40)], CAPITAL, q, 12)
                f.line([(xp, ys - 170), (xp, ys - 330)], INK, q, 8)
                f.line([(xp - 40, ys - 170), (xp, ys - 330), (xp + 40, ys - 170)], INK, q, 5)
            for k in range(6):
                yy = ys + 10 + k * 14
                f.line([(100 + 40 * math.sin(t * 2 + k), yy), (W - 100, yy)], GLASS, g1 * 0.8, 6)
            f.text('concessions pétrolières en mer', W/2, 1440, 40, MUTED, g1 * ease(seg(t, 49.8, 50.1)), DISPLAY, True)
        o2 = 56.0
        g2 = ease(seg(t, 52.4, 52.8)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Même piège ailleurs :', 430, 84, 52.5, INK, t_out=o2)
            words(f, 'joueurs de baseball,', 545, 80, 52.9, SPARK, t_out=o2)
            words(f, 'rachats d’entreprises.', 650, 80, 53.3, SPARK, t_out=o2)
            qa = g2 * ease(seg(t, 53.6, 54.0))
            bx, by = W/2 - 220, 1080
            f.circle(bx, by, 110, INK, qa)
            f.line([(bx - 60, by - 90), (bx - 30, by), (bx - 60, by + 90)], RED, qa, 6)
            f.line([(bx + 60, by - 90), (bx + 30, by), (bx + 60, by + 90)], RED, qa, 6)
            qb = g2 * ease(seg(t, 54.0, 54.4))
            ox = W/2 + 220
            f.rect(ox - 110, by - 160, 220, 300, CAPITAL, qb, 10)
            for r in range(4):
                for c in range(3):
                    f.rect(ox - 80 + c * 60, by - 130 + r * 66, 40, 40, SPARK, qb * 0.8, 4)
            f.text('le plus offrant paie souvent trop', W/2, 1400, 40, MUTED, g2 * ease(seg(t, 54.6, 54.9)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        gavel(f, W/2 + 200, 760, 0.6, a, math.pi - 0.05)
        f.rect(W/2 - 140, 800, 280, 40, WOOD, a, 12)
        words(f, 'Le gagnant n’est pas', 1010, 76, 56.3, INK)
        words(f, 'le plus malin.', 1100, 76, 56.9, INK)
        words(f, 'C’est le plus optimiste.', 1200, 72, 58.0, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1300, 600, 150, OCEAN, a, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1300, 600, 150, SPARK, a * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1395, 62, INK, a)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(2.5, clink())]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.5, 29.6, 47.9, 55.9)]
    ev += [(11.0, pop(520))]
    ev += [(27.0, pop(440, 0.15))]
    ev += [(31.4, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(41.3, pop(200, 0.2))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
