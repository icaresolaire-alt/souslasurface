"""Le paradoxe de l'amitié : tes amis ont (en moyenne) plus d'amis que toi. Même structure que le pilote.

Sources :
- S. L. Feld, « Why Your Friends Have More Friends Than You Do », American Journal of Sociology 96(6),
  1464-1477, mai 1991 (doi 10.1086/229693 ; texte : cs.umd.edu/~gasarch/Feld-FriendsFriends-1991.pdf).
  Fig. 1 / tableau 1 : huit lycéennes de « Marketville » (données de Coleman 1961), 20 relations d'amitié
  comptées (10 liens), moyenne 2,5 amies, moyenne chez leurs amies 3,0 ; « Of the eight girls, five (Betty,
  Jane, Pam, Dale, and Tina) have fewer friends than the average among their friends, while only two (Sue and
  Alice) have more » ; formule moyenne des amis des amis = moyenne + variance / moyenne (les plus entourés sont
  comptés autant de fois qu'ils ont d'amis). Degrés du tableau : Betty 1, Sue 4, Alice 4, Jane 2, Pam 3, Dale 3,
  Carol 2, Tina 1. Les liens dessinés sont reconstitués de façon à retrouver exactement les degrés et les
  moyennes des amies du tableau (Betty 4 ; Sue 2,75 ; Alice 3 ; Jane 3,5 ; Pam 3,3 ; Dale 3,3 ; Carol 2 ; Tina 2).
  Wikipedia « Friendship paradox » : observé pour la première fois par Feld en 1991.
- J. Ugander, B. Karrer, L. Backstrom, C. Marlow, « The Anatomy of the Facebook Social Graph », arXiv 1111.4503,
  2011 : environ 721 millions d'utilisateurs actifs (mai 2011) ; « 92.7% of users have less friends than the
  average friend count of their friends » (83,6 % par rapport à la médiane).
- N. A. Christakis et J. H. Fowler, « Social Network Sensors for Early Detection of Contagious Outbreaks »,
  PLoS ONE, 15 sept. 2010 (communiqué Harvard Medical School) : grippe 2009, 319 étudiants de Harvard tirés au
  hasard qui citent 425 amis ; « the friends group manifested the flu roughly two weeks prior to the random
  group ». Wikipedia « Friendship paradox » : détection « almost two weeks » avant la surveillance classique.
Les courbes de la grippe sont schématiques (seul l'écart d'environ deux semaines est sourcé).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep065 précédent).
COVER = dict(tag='Maths', l1='Pourquoi tes amis ont', l2='plus d’amis que toi')

# --- réseau réel de Feld (1991) : 8 lycéennes, 10 liens ---
NODES = {
    'Betty': (175, 1170), 'Sue': (345, 990), 'Alice': (720, 990), 'Pam': (530, 810),
    'Dale': (530, 1180), 'Jane': (870, 1230), 'Carol': (770, 730), 'Tina': (930, 610),
}
EDGES = [('Betty', 'Sue'), ('Sue', 'Pam'), ('Sue', 'Dale'), ('Sue', 'Alice'), ('Alice', 'Pam'),
         ('Alice', 'Dale'), ('Alice', 'Jane'), ('Jane', 'Dale'), ('Pam', 'Carol'), ('Carol', 'Tina')]
DEG = {n: sum(n in e for e in EDGES) for n in NODES}
NB = {n: [b if a == n else a for a, b in EDGES if n in (a, b)] for n in NODES}
FMEAN = {n: sum(DEG[m] for m in NB[n]) / DEG[n] for n in NODES}
assert DEG == dict(Betty=1, Sue=4, Alice=4, Jane=2, Pam=3, Dale=3, Carol=2, Tina=1)
assert sum(DEG.values()) == 20 and abs(sum(FMEAN.values()) / 8 - 2.99) < 0.01
LESS = [n for n in NODES if DEG[n] < FMEAN[n]]          # Betty, Jane, Pam, Dale, Tina
assert sorted(LESS) == sorted(['Betty', 'Jane', 'Pam', 'Dale', 'Tina'])


def net(f, a, dx=0, dy=0, s=1.0, edges_p=1.0, show_deg=0.0, less=0.0, glow=None, glow_a=0.0, names=1.0):
    """Réseau d'amitié. edges_p : part des liens tracés ; less : coloration des 5 qui ont moins d'amies
    que leurs amies ; glow : nom mis en avant (ses liens brillent)."""
    if a <= 0: return
    P = {n: (W/2 + (x - W/2) * s + dx, 900 + (y - 900) * s + dy) for n, (x, y) in NODES.items()}
    ne = len(EDGES) * edges_p
    for i, (u, v) in enumerate(EDGES):
        k = clamp(ne - i)
        if k <= 0: continue
        (x0, y0), (x1, y1) = P[u], P[v]
        hot = glow is not None and glow in (u, v)
        col = SPARK if hot and glow_a > 0 else CAPITAL
        f.line([(x0, y0), (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)], CAPITAL, a, 7 * s)
        if hot and glow_a > 0:
            f.line([(x0, y0), (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)], SPARK, a * glow_a, 9 * s)
    for n, (x, y) in P.items():
        r = 52 * s
        isl = n in LESS
        fill = OCEAN
        f.circle(x, y, r + 6 * s, DEEP, a)
        f.circle(x, y, r, fill, a)
        ring = SPARK if (isl and less > 0) or (glow == n and glow_a > 0) else MUTED
        ra = a * (less if isl and less > 0 else (glow_a if glow == n else 0.6))
        f.circle(x, y, r, MUTED, a * 0.6, 4 * s)
        if ra > 0 and ring == SPARK:
            f.circle(x, y, r, SPARK, ra, 7 * s)
        if show_deg > 0:
            f.text(str(DEG[n]), x, y + 18 * s, 50 * s, SPARK if (isl and less > 0.5) else INK,
                   a * show_deg, MONO, True)
        f.text(n, x, y + r + 40 * s, 30 * s, MUTED, a * names, DISPLAY, False)


def person(f, x, y, s, col, a):
    if a <= 0: return
    f.circle(x, y - 34 * s, 22 * s, col, a)
    f.rect(x - 30 * s, y - 6 * s, 60 * s, 52 * s, col, a, 24 * s)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(90, 250, 900, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi tes amis ont plus d’amis ?', W/2, 310, 42, SPARK, ha)

    # S1 — accroche (0–4) : un petit réseau pulse dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Tes amis ont', 440, 110, 0.05, INK, t_out=o)
        words(f, 'plus d’amis que toi.', 570, 90, 0.45, SPARK, t_out=o)
        cx, cy = W/2, 1050
        g = fo * ease(seg(t, 0, 0.4))
        pts = [(cx + 300 * math.cos(k * 2 * math.pi / 5 - 1.2), cy + 230 * math.sin(k * 2 * math.pi / 5 - 1.2))
               for k in range(5)]
        for i, (x, y) in enumerate(pts):
            k = ease(seg(t, 0.1 + 0.25 * i, 0.5 + 0.25 * i))
            f.line([(cx, cy), (cx + (x - cx) * k, cy + (y - cy) * k)], CAPITAL, g, 6)
        for i, (x, y) in enumerate(pts):
            person(f, x, y, 1.1, INK, g * ease(seg(t, 0.3 + 0.25 * i, 0.6 + 0.25 * i)))
        pul = 1 + 0.06 * math.sin(t * 7)
        person(f, cx, cy, 1.5 * pul, SPARK, g)
        f.text('toi', cx, cy + 120, 36, MUTED, g * ease(seg(t, 1.6, 1.9)), MONO, False)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Pas juste toi.', 440, 100, 4.2, INK, t_out=o1)
            words(f, 'Presque tout le monde.', 560, 76, 4.8, SPARK, t_out=o1)
            # une foule : chaque silhouette se compare à ses amis
            for i in range(12):
                x = 190 + (i % 4) * 233; y = 820 + (i // 4) * 230
                ap = ease(seg(t, 5.2 + 0.1 * i, 5.5 + 0.1 * i))
                person(f, x, y, 1.0, INK if i % 5 else MUTED, g1 * ap)
                f.text('–', x + 50, y - 40, 50, RED, g1 * ap * ease(seg(t, 6.4 + 0.05 * i, 6.7 + 0.05 * i)),
                       MONO, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'L’intuition dit :', 440, 80, 7.9, INK, t_out=o2)
            words(f, 'on est dans la moyenne.', 550, 76, 8.4, INK, t_out=o2)
            words(f, 'Faux.', 760, 150, 9.6, RED, t_out=o2)
            f.text('Et ce n’est pas un complexe.', W/2, 960, 52, MUTED, g2 * ease(seg(t, 10.0, 10.3)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Pourquoi tes amis', 820, 96, 11.1, INK, t_out=12.7)
        words(f, 'ont plus d’amis ?', 950, 96, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : le vrai réseau de Feld, 1991
    if 13.5 <= t < 30.0:
        oa = 21.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Un vrai lycée.', 440, 90, 13.7, INK, t_out=oa)
            words(f, '8 amies, qui est ami avec qui.', 545, 54, 14.4, SPARK, t_out=oa)
            f.text('Scott Feld, sociologue, 1991', W/2, 610, 32, MUTED, ga * ease(seg(t, 15.0, 15.3)), MONO, False)
            ep = seg(t, 15.2, 18.0)
            net(f, ga, dy=20, s=0.95, edges_p=ep, show_deg=ease(seg(t, 18.0, 18.5)))
            # moyenne qui grimpe jusqu'à 2,5
            m = 2.5 * ease(seg(t, 18.8, 19.8))
            ma = ga * ease(seg(t, 18.8, 19.1))
            f.text('chacune a en moyenne', W/2, 1380, 44, INK, ma, DISPLAY, True)
            big_center(f, f'{m:.1f}'.replace('.', ',') + ' amies', 1490, 76, INK, ma, bump(t, 19.8, 0.15))
        ob = 29.4
        gb = ease(seg(t, 21.6, 22.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Et leurs amies ?', 440, 90, 21.7, INK, t_out=ob)
            words(f, '3 amies en moyenne.', 545, 70, 22.6, SPARK, t_out=ob)
            # les 5 qui ont moins d'amies que leurs amies s'allument une à une
            lit = seg(t, 23.6, 26.6)
            net(f, gb, dy=20, s=0.95, show_deg=1.0, less=lit, names=1.0)
            n_lit = min(5, int(lit * 5 + 0.999)) if lit > 0 else 0
            sa = gb * ease(seg(t, 23.6, 23.9))
            big_center(f, f'{n_lit} sur 8', 1430, 96, SPARK if n_lit == 5 else INK, sa, bump(t, 26.6, 0.15))
            f.text('ont moins d’amies que leurs amies', W/2, 1520, 44, INK, sa, DISPLAY, True)

    # S5 — la réponse (30–36) : Facebook, 92,7 %
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Sur Facebook, en 2011 :', 440, 70, 30.0, INK, t_out=o)
        v = 92.7 * ease(seg(t, 30.4, 31.6))
        big_center(f, f'{v:.1f}'.replace('.', ',') + ' %', 720, 200, SPARK, a, bump(t, 31.6, 0.15))
        f.text('ont moins d’amis', W/2, 850, 60, INK, a * ease(seg(t, 31.8, 32.1)), DISPLAY, True)
        f.text('que leurs amis.', W/2, 930, 60, INK, a * ease(seg(t, 32.1, 32.4)), DISPLAY, True)
        # jauge de 100 points : 93 dorés
        for i in range(100):
            x = 170 + (i % 20) * 37; y = 1080 + (i // 20) * 37
            p = ease(seg(t, 32.4 + i * 0.012, 32.6 + i * 0.012))
            f.circle(x + 12, y, 13, SPARK if i < 93 else MUTED, a * p)
        f.text('721 millions d’utilisateurs étudiés', W/2, 1330, 36, MUTED, a * ease(seg(t, 33.6, 33.9)), MONO, False)

    # S6 — le retournement (36–48.4) : les populaires sont comptés plus souvent
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Sue a 4 amies.', 440, 90, 38.2, INK, t_out=oa)
            words(f, 'Elle est citée 4 fois.', 550, 76, 38.9, SPARK, t_out=oa)
            gl = ease(seg(t, 39.4, 39.8))
            net(f, ga, dy=40, s=0.9, show_deg=0.0, glow='Sue', glow_a=gl)
            # compteur de citations de Sue
            n = sum(1 for k in range(4) if t >= 40.0 + 0.45 * k)
            big_center(f, f'Sue × {n}', 1480, 80, SPARK, ga * ease(seg(t, 40.0, 40.3)), bump(t, 40.0 + 0.45 * max(n - 1, 0), 0.15))
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Betty, une seule fois.', 440, 80, 42.7, INK, t_out=ob)
            # barres : combien de fois chacune apparaît dans les listes d'amies
            order = ['Sue', 'Alice', 'Pam', 'Dale', 'Jane', 'Carol', 'Betty', 'Tina']
            for i, n in enumerate(order):
                y = 620 + i * 92
                p = ease(seg(t, 43.2 + i * 0.12, 43.6 + i * 0.12))
                f.text(n, 300, y + 18, 40, INK, gb * p, DISPLAY, True, align='right')
                f.rect(330, y - 22, 150 * DEG[n] * p, 50, SPARK if DEG[n] >= 3 else CAPITAL, gb, 10)
                f.text(str(DEG[n]), 330 + 150 * DEG[n] * p + 20, y + 18, 40, MUTED, gb * p, MONO, True, align='left')
            f.text('Les populaires pèsent plus', W/2, 1440, 56, INK, gb * ease(seg(t, 45.0, 45.3)), DISPLAY, True)
            f.text('dans la moyenne de tes amis.', W/2, 1515, 56, SPARK, gb * ease(seg(t, 45.4, 45.7)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : la grippe repérée plus tôt
    if 48.0 <= t < 56.4:
        g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, 55.9, 56.2))
        words(f, 'Harvard, grippe de 2009.', 440, 76, 48.1, INK, t_out=55.9)
        words(f, 'On suit leurs amis.', 545, 80, 48.8, SPARK, t_out=55.9)
        x0, x1, yb, hmax = 140, 940, 1300, 520
        f.line([(x0, yb), (x1, yb)], MUTED, g, 4)
        f.text('temps', x1, yb + 50, 32, MUTED, g, MONO, False, align='right')
        draw_p = seg(t, 49.6, 52.6)
        for shift, col, lab in ((0.0, MUTED, 'au hasard'), (-0.16, SPARK, 'leurs amis')):
            pts = []
            for i in range(int(80 * draw_p) + 1):
                u = i / 80
                hgt = math.exp(-((u - 0.62 - shift) / 0.13) ** 2)
                pts.append((x0 + (x1 - x0) * u, yb - hmax * hgt))
            if len(pts) > 1:
                f.line(pts, col, g, 7)
            la = g * ease(seg(t, 52.0, 52.3))
            xl = x0 + (x1 - x0) * (0.62 + shift)
            f.text(lab, xl - 20 if shift else xl + 20, yb - hmax - 30, 36, col, la, DISPLAY, True,
                   align='right' if shift else 'left')
        ka = g * ease(seg(t, 52.8, 53.1))
        xa, xb = x0 + (x1 - x0) * 0.46, x0 + (x1 - x0) * 0.62
        f.line([(xb, yb - hmax * 0.5), (xa + 10, yb - hmax * 0.5)], INK, ka, 5)
        f.line([(xa + 30, yb - hmax * 0.5 - 16), (xa + 10, yb - hmax * 0.5), (xa + 30, yb - hmax * 0.5 + 16)], INK, ka, 5)
        big_center(f, '≈ 2 semaines plus tôt', 1450, 62, SPARK, ka, bump(t, 52.8, 0.12), DISPLAY)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        net(f, a * 0.85, dy=-250, s=0.62, show_deg=0.0, glow='Sue',
            glow_a=0.5 + 0.5 * math.sin((t - 56) * 3), names=0.0)
        words(f, 'Tu n’es pas moins aimé.', 1120, 66, 56.3, INK)
        words(f, 'Tu vois les plus entourés.', 1205, 62, 57.8, SPARK)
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
    ev += [(26.6, clink())]
    ev += [(31.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
