"""Deux Parisiens ont exactement le même nombre de cheveux (principe des tiroirs). Même structure que le pilote.

Sources (vérifiées le 30 déc. 2026) :
- Cheveux sur une tête : 90 000 à 150 000 selon la couleur : BioNumbers (Harvard) n° 101509 « Number of hairs
  on human head » (90 000-150 000, d'après Flindt, Amazing Numbers in Biology, Springer 2006) ; Scientific
  American « The World's Simplest Theorem Shows That 8,000 People Globally Have the Same Number of Hairs on
  Their Head » ; Slate.fr « Deux personnes peuvent-elles avoir le même nombre de cheveux sur la tête ? ».
- Personne n'a un million de cheveux (borne prudente) : Scientific American (« safe to say that no one has
  more than a million hairs »), Slate.fr (« Personne n'a plus d'un million de cheveux »), Wikipedia
  « Pigeonhole principle » (« reasonable to assume (as an upper bound) that no one has more than 1,000,000 »).
- Paris : 2 113 705 habitants au 1er janvier 2022 (population municipale Insee, relayée par paris.fr « Le boom
  des logements vacants accroît la baisse de la population à Paris ») ; à l'écran « plus de 2 millions ».
  Calcul : 2 113 705 personnes dans 1 000 000 de tiroirs (0 à 999 999) => un tiroir en contient au moins 3.
- Leurechon 1622, Selectæ Propositiones, jésuite français : « It is necessary that two men have the same
  number of hairs... » : Wikipedia « Pigeonhole principle », Rittaud et Heeffer « The pigeonhole principle,
  two centuries before Dirichlet » (latin « Necesse est, duos hominum, habere totidem numero pilos... »),
  Scientific American (« first mentioned by French scholar Jean Leurechon in a book in 1622 »).
- Planète : plus de 8 milliards d'humains, 1 million de tiroirs => au moins 8 000 avec le même nombre :
  Scientific American, Slate.fr (calcul vérifié : 8 000 000 000 / 1 000 000 = 8 000).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
COVER = dict(tag='Maths', l1='Pourquoi deux Parisiens ont', l2='le même nombre de cheveux')

HAIR = '#c9a46a'
SKIN = '#d9b48f'
WOOD = '#2c4a5e'


def head(f, x, y, s, a, n_hair, col=HAIR):
    """Tête de profil simplifiée avec n_hair mèches sur le crâne."""
    if a <= 0: return
    f.circle(x, y + 150 * s, 70 * s, SKIN, a * 0.35)          # cou / épaules discrètes
    f.rect(x - 160 * s, y + 190 * s, 320 * s, 160 * s, CAPITAL, a, 80 * s)
    f.circle(x, y, 120 * s, SKIN, a)
    n = int(n_hair)
    for k in range(n):
        u = (k + 0.5) / max(n, 1)
        ang = math.pi + math.pi * u                              # demi-cercle du haut
        bx = x + 118 * s * math.cos(ang); by = y + 118 * s * math.sin(ang)
        wob = 6 * s * math.sin(k * 1.7 + f.t * 2)
        tx = x + 150 * s * math.cos(ang) + wob; ty = y + 150 * s * math.sin(ang)
        f.line([(bx, by), (tx, ty)], col, a, 5 * s)


def drawer(f, x, y, w, h, a, label, hi=0.0, n_in=0):
    if a <= 0: return
    f.rect(x, y, w, h, WOOD, a, 10)
    f.rect(x + 8, y + 8, w - 16, h - 16, LINE, a, 8)
    if hi > 0: f.rect(x, y, w, h, SPARK, a * 0.35 * hi, 10)
    f.rect(x + w / 2 - 30, y + h - 34, 60, 12, MUTED, a * 0.8, 6)
    f.text(label, x + w / 2, y + 40, 26, INK, a, MONO, True)
    for k in range(n_in):
        f.circle(x + w / 2 + (k - (n_in - 1) / 2) * 30, y + h / 2 + 4, 12, SPARK, a)


def grid(f, a, t, t_fill=None, full=0.0):
    """Mur de tiroirs 0, 1, 2 ... 999 999."""
    cols, rows = 4, 4
    w, h, gx, gy = 190, 120, 26, 24
    x0 = W / 2 - (cols * w + (cols - 1) * gx) / 2; y0 = 760
    labels = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '…',
              '999 996', '999 997', '999 998', '999 999']
    for i, lab in enumerate(labels):
        r, c = divmod(i, cols)
        q = a * ease(seg(t, 22.4 + 0.05 * i, 22.7 + 0.05 * i))
        n_in = 0
        if t_fill is not None and lab != '…':
            n_in = 1 if seg(t, t_fill + 0.08 * i, t_fill + 0.08 * i + 0.01) >= 1 else 0
            if full > 0 and i in (5, 13):
                n_in = 2
        drawer(f, x0 + c * (w + gx), y0 + r * (h + gy), w, h, q, lab, n_in=n_in,
               hi=1.0 if (full > 0 and i in (5, 13)) else 0.0)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Comment en être sûr ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : deux têtes, un compteur qui défile
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'À Paris, deux inconnus', 430, 84, 0.05, INK, t_out=o)
        words(f, 'ont le même', 545, 92, 0.5, SPARK, t_out=o)
        words(f, 'nombre de cheveux.', 655, 92, 0.8, SPARK, t_out=o)
        g = ease(seg(t, 0.0, 0.4)) * fo
        n = 34 * ease(seg(t, 0.1, 2.0))
        head(f, W/2 - 220, 1060, 1.0, g, n)
        head(f, W/2 + 220, 1060, 1.0, g, n)
        v = int(lerp(0, 112437, ease(seg(t, 0.1, 2.4))))
        f.text(fmt_int(v), W/2 - 220, 1480, 54, SPARK, g, MONO, True)
        f.text(fmt_int(v), W/2 + 220, 1480, 54, SPARK, g, MONO, True)
        f.text('=', W/2, 1480, 60, INK, g * ease(seg(t, 2.4, 2.7)), MONO, True)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Personne ne les', 430, 92, 4.2, INK, t_out=o1)
            words(f, 'a jamais comptés.', 545, 92, 4.6, SPARK, t_out=o1)
            # loupe qui balaie une tête, compteur qui hésite
            head(f, W/2, 1060, 1.25, g1, 34)
            lx = W/2 + 200 * math.sin((t - 4.5) * 1.6); ly = 880 + 40 * math.cos((t - 4.5) * 2.1)
            f.circle(lx, ly, 80, INK, g1 * 0.9, stroke=10)
            f.line([(lx + 56, ly + 56), (lx + 130, ly + 130)], INK, g1 * 0.9, 16)
            f.text('?', W/2, 1520, 70, MUTED, g1 * ease(seg(t, 5.4, 5.7)), MONO, True)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Et pourtant,', 430, 92, 7.9, INK, t_out=o2)
            words(f, 'c’est certain.', 545, 92, 8.3, SPARK, t_out=o2)
            big_center(f, 'pas probable :', 860, 72, MUTED, g2 * ease(seg(t, 8.9, 9.2)), font=DISPLAY)
            big_center(f, '100 %', 1060, 170, SPARK, g2 * ease(seg(t, 9.3, 9.6)), bump(t, 9.3, 0.16))
            f.text('sans compter un seul cheveu', W/2, 1300, 44, MUTED, g2 * ease(seg(t, 9.8, 10.1)), DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Comment', 800, 100, 11.0, INK, t_out=12.5)
        words(f, 'en être sûr ?', 930, 100, 11.3, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        oa = 21.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Une tête :', 430, 92, 13.6, INK, t_out=17.6)
            words(f, '90 000 à 150 000 cheveux.', 545, 70, 14.0, SPARK, t_out=17.6)
            words(f, 'Personne n’en a', 430, 92, 17.8, INK, t_out=oa)
            words(f, 'un million.', 545, 100, 18.2, SPARK, t_out=oa)
            # jauge 0 → 1 000 000
            x0, x1, yb = 120, W - 120, 1150
            f.rect(x0, yb, x1 - x0, 46, LINE, ga, 23)
            p = 0.15 * ease(seg(t, 14.4, 16.4))
            f.rect(x0, yb, (x1 - x0) * p, 46, SPARK, ga, 23)
            # zone 90 000–150 000
            za = ga * ease(seg(t, 15.4, 15.8))
            f.rect(x0 + (x1 - x0) * 0.09, yb - 18, (x1 - x0) * 0.06, 82, INK, za * 0.25, 8)
            f.text(fmt_int(150000 * p / 0.15), x0 + (x1 - x0) * max(p, 0.08), yb - 40, 46, SPARK, ga, MONO, True)
            f.text('0', x0, yb + 110, 40, MUTED, ga, MONO, True, align='left')
            ma = ga * ease(seg(t, 18.4, 18.8))
            f.text('1 000 000', x1, yb + 110, 40, INK, ma, MONO, True, align='right')
            f.line([(x1 - 4, yb - 30), (x1 - 4, yb + 76)], RED, ma, 8)
            f.text('jamais atteint', x1, yb + 170, 40, RED, ga * ease(seg(t, 19.2, 19.5)), DISPLAY, True, align='right')
            head(f, W/2, 860, 0.55, ga * (1 - seg(t, 17.4, 17.8)), 30)
        ob = 29.5
        gb = ease(seg(t, 22.1, 22.5)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Un tiroir', 430, 92, 22.2, INK, t_out=25.6)
            words(f, 'par nombre de cheveux.', 545, 80, 22.6, SPARK, t_out=25.6)
            words(f, 'Plus de 2 millions', 430, 88, 25.8, INK, t_out=ob)
            words(f, 'de Parisiens à ranger.', 545, 80, 26.2, SPARK, t_out=ob)
            grid(f, gb, t, t_fill=26.6 if t >= 26.6 else None, full=seg(t, 28.2, 28.3))
            f.text('1 million de tiroirs : de 0 à 999 999', W/2, 1400, 40, MUTED,
                   gb * ease(seg(t, 23.4, 23.7)) * (1 - seg(t, 25.6, 25.9)), DISPLAY, True)
            if t >= 25.8:
                n = int(lerp(0, 2113705, ease_io(seg(t, 26.4, 28.6))))
                f.text(fmt_int(n) + ' rangés', W/2, 1440, 52, SPARK, gb, MONO, True)
                f.text('tous les tiroirs sont pleins', W/2, 1510, 40, MUTED,
                       gb * ease(seg(t, 27.6, 27.9)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.1, 30.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Un tiroir en reçoit', 430, 88, 30.0, INK, t_out=o)
        big_center(f, 'au moins 3', 700, 150, SPARK, a, bump(t, 30.6, 0.14), font=DISPLAY)
        words(f, 'Parisiens.', 830, 92, 30.9, INK, t_out=o)
        drawer(f, W/2 - 190, 1000, 380, 220, a * ease(seg(t, 31.2, 31.5)), 'même nombre',
               hi=0.6, n_in=0)
        for k in range(3):
            q = a * ease(seg(t, 31.6 + 0.35 * k, 31.9 + 0.35 * k))
            yy = lerp(880, 1120, ease(seg(t, 31.6 + 0.35 * k, 31.9 + 0.35 * k)))
            f.circle(W/2 + (k - 1) * 80, yy, 26, SPARK, q)
        f.text('2,1 millions de gens, 1 million de cases', W/2, 1420, 40, MUTED, a * ease(seg(t, 32.8, 33.1)), DISPLAY, True)
        f.text('impossible de tous les séparer', W/2, 1490, 40, MUTED, a * ease(seg(t, 33.4, 33.7)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : le principe des tiroirs
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 110, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Le principe', 430, 92, 38.2, INK, t_out=oa)
            words(f, 'des tiroirs.', 545, 92, 38.6, SPARK, t_out=oa)
            xs = [W/2 - 300, W/2, W/2 + 300]
            for k, x in enumerate(xs):
                drawer(f, x - 130, 1050, 260, 170, ga * ease(seg(t, 38.9 + 0.15 * k, 39.2 + 0.15 * k)), '',
                       hi=1.0 if (k == 0 and t > 41.8) else 0.0)
            # 4 chaussettes qui tombent, la 4e rejoint le 1er tiroir
            dest = [0, 1, 2, 0]
            for k in range(4):
                p = ease(seg(t, 39.6 + 0.55 * k, 40.0 + 0.55 * k))
                if p <= 0: continue
                x = xs[dest[k]] + (36 if k == 3 else (-36 if dest[k] == 0 else 0))
                y = lerp(760, 1135, p)
                f.rect(x - 22, y - 44, 44, 70, INK, ga * p, 10)
                f.rect(x - 22, y + 10, 64, 34, INK, ga * p, 14)
            f.text('4 chaussettes, 3 tiroirs', W/2, 1360, 46, INK, ga * ease(seg(t, 39.6, 39.9)), DISPLAY, True)
            f.text('un tiroir en a forcément 2', W/2, 1440, 44, SPARK, ga * ease(seg(t, 41.8, 42.1)), DISPLAY, True)
        gb_ = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, 47.9, 48.2))
        if gb_ > 0:
            words(f, 'Écrit en 1622', 430, 92, 43.3, INK, t_out=47.9)
            words(f, 'par un jésuite français,', 545, 76, 43.7, SPARK, t_out=47.9)
            words(f, 'Jean Leurechon.', 650, 76, 44.1, SPARK, t_out=47.9)
            # livre ouvert
            op = ease(seg(t, 44.4, 45.2))
            bx, by = W/2, 1080
            f.rect(bx - 20 - 300 * op, by - 200, 300 * op, 400, INK, gb_ * 0.92, 10)
            f.rect(bx + 20, by - 200, 300 * op, 400, INK, gb_ * 0.92, 10)
            f.rect(bx - 20, by - 210, 40, 420, WOOD, gb_, 8)
            for r in range(7):
                q = gb_ * ease(seg(t, 45.2 + 0.12 * r, 45.4 + 0.12 * r))
                f.line([(bx - 290, by - 150 + r * 48), (bx - 50, by - 150 + r * 48)], CAPITAL, q * op, 6)
                f.line([(bx + 50, by - 150 + r * 48), (bx + 290, by - 150 + r * 48)], CAPITAL, q * op, 6)
            f.text('son exemple : les cheveux', W/2, 1400, 44, MUTED, gb_ * ease(seg(t, 45.8, 46.1)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : toute la planète
    if 48.0 <= t < 56.4:
        o1 = 56.0
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Sur Terre,', 430, 92, 48.1, INK, t_out=52.2)
            words(f, 'plus de 8 milliards d’humains.', 545, 66, 48.5, SPARK, t_out=52.2)
            words(f, 'Au moins 8 000', 430, 96, 52.4, INK, t_out=o1)
            words(f, 'ont le même nombre.', 545, 84, 52.8, SPARK, t_out=o1)
            # globe qui tourne avec des points
            gx, gy, R = W/2, 1000, 230
            f.circle(gx, gy, R, OCEAN, g1)
            f.circle(gx, gy, R, LINE, g1, stroke=6)
            for k in range(160):
                lon = k * 2.39996 + t * 0.5; lat = math.asin(1 - 2 * (k + 0.5) / 160)
                z = math.cos(lat) * math.cos(lon)
                if z < 0: continue
                px = gx + R * math.cos(lat) * math.sin(lon); py = gy - R * math.sin(lat)
                f.circle(px, py, 7, EARTH, g1 * (0.4 + 0.6 * z))
            v = int(lerp(0, 8000, ease(seg(t, 53.0, 54.6))))
            f.text(fmt_int(v), W/2, 1440, 90, SPARK, g1 * ease(seg(t, 52.9, 53.2)), MONO, True)
            f.text('8 milliards ÷ 1 million de tiroirs', W/2, 1520, 40, MUTED,
                   g1 * ease(seg(t, 49.6, 49.9)) * (1 - seg(t, 52.2, 52.5)), DISPLAY, True)
            f.text('au cheveu près', W/2, 1530, 40, MUTED, g1 * ease(seg(t, 54.8, 55.1)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        head(f, W/2 - 170, 720, 0.8, a, 30)
        head(f, W/2 + 170, 720, 0.8, a, 30)
        f.text('=', W/2, 760, 70, SPARK, a, MONO, True)
        words(f, 'On sait qu’ils existent,', 1060, 76, 56.3, INK)
        words(f, 'sans savoir qui ils sont.', 1150, 76, 57.8, SPARK)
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
    ev += [(28.2, clink())]
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(41.8, pop(200, 0.2))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
