"""Pourquoi les chats retombent sur leurs pattes. Même structure que le pilote.

Sources (vérifiées le 28 déc. 2026) :
- Chronophotographie d'un chat qui tombe par Étienne-Jules Marey, 1894, 12 images par seconde ; le chat ne
  tourne pas au départ et ne prend pas appui sur la main qui le lâche : Public Domain Review « Photographs of
  a Falling Cat (1894) » (2015 ; Comptes rendus 1894, résumé dans Nature : « it is the inertia of its own mass
  that the cat uses to right itself ») ; Science Museum Group, objet 1952-75/4 « Chat chute » (« captured at
  12 frames per second », réfute l'idée de l'appui sur la main).
- Mécanisme : le chat se plie au milieu, avant et arrière tournent autour d'axes différents ; pattes avant
  repliées et arrière tendues : l'avant tourne d'environ 90°, l'arrière d'environ 10° en sens inverse ; puis
  il inverse ; conservation du moment cinétique ; colonne très souple : Wikipedia « Cat righting reflex » ;
  Live Science « How do cats land on their feet? » (« bend and twist », « tuck and turn » comparé à une
  patineuse, moment cinétique).
- Étude de 1987 : 132 chats tombés d'immeubles admis à l'Animal Medical Center de New York, « Ninety percent
  of the treated cats survived » : Whitney et Mehlhaff, JAVMA 191(11), 1399-1403 (PubMed 3692980) ;
  Wikipedia « High-rise syndrome » (90 % des chats soignés, chutes de 2 à 32 étages ; biais : les chats morts
  sont rarement amenés chez le vétérinaire).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
COVER = dict(tag='Science', l1='Comment un chat se retourne', l2='en plein vide')

FUR = '#c98a4b'
BELLY = '#e9c99a'
GREEN = '#5fbf8a'


def half(f, a, r, tuck, front, s):
    """Une moitié du chat vue de côté. r = roulis (0 pattes en bas, pi pattes en haut)."""
    c = f.c
    cr = math.cos(r)
    sx = 1 if front else -1
    # pattes (deux par moitié, décalées en profondeur)
    L = 70 * s * (0.45 + 0.55 * tuck)
    for k, dx in enumerate((-14, 14)):
        px = sx * 55 * s + dx * s
        depth = math.sin(r) * (8 if k else -8) * s
        f.line([(px, 0), (px + depth, (28 * s + L) * cr)], FUR, a, 20 * s)
        f.circle(px + depth, (28 * s + L) * cr, 12 * s, BELLY, a)
    # demi-corps
    c.save(); c.translate(sx * 45 * s, 0); c.scale(1, 0.55)
    f.circle(0, 0, 70 * s, FUR, a); c.restore()
    c.save(); c.translate(sx * 45 * s, 18 * s * cr); c.scale(1, 0.25)
    f.circle(0, 0, 55 * s, BELLY, a * 0.9); c.restore()
    if front:
        hx, hy = 125 * s, -22 * s * cr
        up = -1 if cr >= 0 else 1
        for ex in (-20, 20):
            f.color(FUR, a)
            c.move_to(hx + ex * s - 14 * s, hy + up * 22 * s)
            c.line_to(hx + ex * s * 1.3, hy + up * 62 * s)
            c.line_to(hx + ex * s + 14 * s, hy + up * 22 * s)
            c.close_path(); c.fill()
        f.circle(hx, hy, 42 * s, FUR, a)
        f.circle(hx + 16 * s, hy + up * 8 * s, 6 * s, DEEP, a)
        f.circle(hx + 32 * s, hy + up * 8 * s, 6 * s, DEEP, a)
    else:
        tx = -110 * s
        ty = -10 * s * cr
        f.line([(tx, ty), (tx - 50 * s, ty - 40 * s * cr), (tx - 40 * s, ty - 95 * s * cr)], FUR, a, 16 * s)


def cat(f, x, y, s, a, rf, rr, tf=1.0, tr=1.0, bend=0.0, rot=0.0):
    if a <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(rot)
    c.save(); c.rotate(bend); half(f, a, rr, tr, False, s); c.restore()
    c.save(); c.rotate(-bend); half(f, a, rf, tf, True, s); c.restore()
    c.restore()


def rot_arrow(f, x, y, rad, col, a, a0, a1, w=10):
    if a <= 0 or abs(a1 - a0) < 0.05: return
    c = f.c; f.color(col, a); c.set_line_width(w); c.set_line_cap(1)
    c.new_sub_path()
    if a1 > a0: c.arc(x, y, rad, a0, a1)
    else: c.arc_negative(x, y, rad, a0, a1)
    c.stroke()
    ex, ey = x + rad * math.cos(a1), y + rad * math.sin(a1)
    d = 1 if a1 > a0 else -1
    tx, ty = -math.sin(a1) * d, math.cos(a1) * d
    nx, ny = math.cos(a1), math.sin(a1)
    f.line([(ex - tx * 30 + nx * 20, ey - ty * 30 + ny * 20), (ex, ey),
            (ex - tx * 30 - nx * 20, ey - ty * 30 - ny * 20)], col, a, w)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Comment il se retourne ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : un chat tombe sur le dos et se retourne
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Lâche un chat à l’envers.', 430, 80, 0.05, INK, t_out=o)
        words(f, 'Il retombe debout.', 545, 92, 0.6, SPARK, t_out=o)
        p = ease_io(seg(t, 0.3, 2.6))
        yy = lerp(720, 1240, seg(t, 0.0, 3.0) ** 1.6)
        rf = math.pi * (1 - ease_io(seg(t, 0.4, 1.8)))
        rr = math.pi * (1 - ease_io(seg(t, 1.2, 2.6)))
        cat(f, W/2, yy, 1.3, fo, rf, rr, tf=0.4 + 0.6 * seg(t, 1.6, 2.4), bend=0.25 * math.sin(math.pi * p))
        f.line([(200, 1400), (880, 1400)], MUTED, fo * 0.8, 6)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Rien pour s’appuyer.', 430, 92, 4.2, INK, t_out=o1)
            words(f, 'Juste du vide.', 545, 92, 4.6, SPARK, t_out=o1)
            yy = 1000 + 30 * math.sin(t * 2)
            cat(f, W/2, yy, 1.2, g1, math.pi, math.pi)
            for k in range(5):
                xx = 220 + k * 160
                y0 = 1500 - ((t * 260 + k * 170) % 700)
                f.line([(xx, y0), (xx, y0 + 90)], MUTED, g1 * 0.5, 4)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Longtemps, on a cru', 430, 88, 7.9, INK, t_out=o2)
            words(f, 'qu’il poussait sur la main.', 545, 72, 8.3, SPARK, t_out=o2)
            f.rect(W/2 - 110, 720, 220, 80, BELLY, g2, 40)
            sp = ease_io(seg(t, 8.6, 9.6))
            cat(f, W/2, 960 + 40 * sp, 1.1, g2, math.pi * (1 - 0.3 * sp), math.pi)
            rot_arrow(f, W/2, 960, 260, CAPITAL, g2 * ease(seg(t, 8.8, 9.1)), -2.2, -2.2 + 1.4 * sp, 14)
            f.text('un petit élan au départ ?', W/2, 1360, 44, MUTED, g2 * ease(seg(t, 9.6, 9.9)), DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Alors comment', 800, 92, 11.0, INK, t_out=12.5)
        words(f, 'il se retourne ?', 930, 92, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30) : le film de Marey
    if 13.4 <= t < 30.0:
        oa = 21.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '1894 : Marey filme', 430, 92, 13.6, INK, t_out=17.6)
            words(f, 'un chat qui tombe.', 545, 92, 14.0, SPARK, t_out=17.6)
            words(f, 'Image par image,', 430, 92, 17.8, INK, t_out=oa)
            words(f, 'pour voir le geste.', 545, 92, 18.2, SPARK, t_out=oa)
            # pellicule : 2 rangées de 4 images qui s'allument une à une
            n_on = int(clamp((t - 14.4) / 0.55, 0, 8))
            for k in range(8):
                col_, row = k % 4, k // 4
                x = 115 + col_ * 215; y = 700 + row * 330
                f.rect(x, y, 200, 300, '#1a1a1a', ga, 8)
                for hx in range(4):
                    f.rect(x + 14 + hx * 48, y + 8, 26, 14, DEEP, ga, 3)
                    f.rect(x + 14 + hx * 48, y + 278, 26, 14, DEEP, ga, 3)
                if k < n_on:
                    q = ga * ease(seg(t, 14.4 + 0.55 * k, 14.7 + 0.55 * k))
                    f.rect(x + 10, y + 30, 180, 240, '#d8d2c2', q, 4)
                    pr = k / 7
                    rf = math.pi * (1 - ease_io(clamp(pr * 1.6)))
                    rr = math.pi * (1 - ease_io(clamp(pr * 1.6 - 0.5)))
                    cat(f, x + 100, y + 110 + 110 * pr, 0.42, q, rf, rr,
                        tf=0.4 if pr < 0.5 else 1.0, bend=0.3 * math.sin(math.pi * pr))
            q = ga * ease(seg(t, 15.0, 15.3))
            n = min(12, int(clamp((t - 15.0) / 1.6) * 12))
            f.text(f'{n} images', W/2 - 20, 1440, 80, SPARK, q, MONO, True, 'right')
            f.text('par seconde', W/2 + 10, 1440, 48, INK, q, DISPLAY, True, 'left')
        ob = 29.5
        gb = ease(seg(t, 22.1, 22.5)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Le film le montre :', 430, 92, 22.2, INK, t_out=25.6)
            words(f, 'il ne pousse sur rien.', 545, 88, 22.6, SPARK, t_out=25.6)
            words(f, 'Il part sans tourner', 430, 88, 25.8, INK, t_out=ob)
            words(f, 'et arrive debout.', 545, 92, 26.2, SPARK, t_out=ob)
            # main qui lâche, chat qui tombe sans rotation au départ
            hq = gb * (1 - seg(t, 23.4, 23.9))
            f.rect(W/2 - 90, 690, 180, 70, BELLY, hq, 35)
            p = seg(t, 23.0, 28.6)
            yy = lerp(860, 1320, p ** 1.4)
            rf = math.pi * (1 - ease_io(seg(t, 24.4, 26.2)))
            rr = math.pi * (1 - ease_io(seg(t, 25.4, 27.2)))
            cat(f, W/2, yy, 1.0, gb, rf, rr, tf=0.4 if t < 25.8 else 1.0, tr=1.0 if t < 25.8 else 0.4,
                bend=0.28 * math.sin(math.pi * seg(t, 24.2, 27.4)))
            f.text('aucune poussée sur la main', W/2, 1520, 38, MUTED, gb * ease(seg(t, 23.6, 23.9)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.1, 30.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Le secret :', 430, 92, 30.0, INK, t_out=o)
        big_center(f, 'il se plie', 680, 120, SPARK, a, bump(t, 30.6, 0.14), font=DISPLAY)
        big_center(f, 'en deux.', 820, 120, SPARK, a, bump(t, 31.0, 0.14), font=DISPLAY)
        b = 0.42 * ease_io(seg(t, 31.4, 32.4))
        cat(f, W/2, 1150, 1.4, a * ease(seg(t, 30.8, 31.2)), math.pi, math.pi, bend=b)
        q = a * ease(seg(t, 32.6, 32.9))
        f.text('avant', W/2 + 240, 1390, 48, INK, q, DISPLAY, True)
        f.text('arrière', W/2 - 240, 1390, 48, INK, q, DISPLAY, True)
        f.text('deux moitiés qui tournent chacune', W/2, 1490, 38, MUTED, a * ease(seg(t, 33.2, 33.5)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : le jeu des pattes
    if 36.0 <= t < 48.4:
        words(f, 'Pourquoi ça marche ?', 900, 104, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Pattes avant repliées :', 430, 80, 38.2, INK, t_out=oa)
            words(f, 'l’avant tourne vite.', 545, 88, 38.6, SPARK, t_out=oa)
            p = ease_io(seg(t, 39.2, 41.2))
            cat(f, W/2, 1050, 1.35, ga, math.pi * (1 - p), math.pi + 0.25 * p, tf=0.3, tr=1.0, bend=0.35)
            rot_arrow(f, W/2 + 200, 1050, 170, SPARK, ga * ease(seg(t, 39.2, 39.5)), -2.4, -2.4 + 2.6 * p, 12)
            rot_arrow(f, W/2 - 200, 1050, 170, MUTED, ga * ease(seg(t, 39.2, 39.5)), -0.8, -0.8 - 0.5 * p, 8)
            f.text('l’arrière bouge à peine', W/2, 1400, 44, MUTED, ga * ease(seg(t, 40.4, 40.7)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Puis il inverse.', 430, 92, 43.3, INK, t_out=ob)
            words(f, 'L’arrière rattrape.', 545, 92, 43.7, SPARK, t_out=ob)
            p = ease_io(seg(t, 44.2, 45.8))
            cat(f, W/2, 1050, 1.35, gb, 0.0, (math.pi + 0.25) * (1 - p), tf=1.0, tr=0.3, bend=0.35 * (1 - p))
            rot_arrow(f, W/2 - 200, 1050, 170, SPARK, gb * ease(seg(t, 44.2, 44.5)), -0.8, -0.8 - 2.6 * p, 12)
            q = gb * ease(seg(t, 46.0, 46.3))
            f.text('comme une patineuse', W/2, 1380, 50, INK, q, DISPLAY, True)
            f.text('qui ramène les bras', W/2, 1450, 50, INK, q, DISPLAY, True)

    # S7 — l'escalade (48–56.4) : New York, 1987
    if 48.0 <= t < 56.4:
        o1 = 56.0
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'New York, 1987 :', 430, 92, 48.1, INK, t_out=52.2)
            words(f, '132 chats tombés.', 545, 92, 48.5, SPARK, t_out=52.2)
            words(f, 'Des chats soignés,', 430, 92, 52.4, INK, t_out=o1)
            words(f, '90 % ont survécu.', 545, 92, 52.8, SPARK, t_out=o1)
            # 132 points : 12 x 11
            n = int(clamp((t - 48.8) / 2.0) * 132)
            for k in range(132):
                if k >= n: break
                cx = 190 + (k % 12) * 64; cy = 720 + (k // 12) * 58
                f.circle(cx, cy, 20, FUR, g1)
            # immeuble à gauche, en léger
            q = g1 * ease(seg(t, 53.2, 53.5))
            f.text('90 %', W/2, 1450, 110, SPARK, q, MONO, True)
            f.text('de ceux amenés vivants chez le vétérinaire', W/2, 1525, 32, MUTED,
                   g1 * ease(seg(t, 54.0, 54.3)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        cat(f, W/2, 820, 1.0, a, 0.0, 0.0)
        words(f, 'Il ne défie pas la physique.', 1040, 68, 56.3, INK)
        words(f, 'Il s’en sert.', 1130, 92, 57.8, SPARK)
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
    ev += [(15.0, tick())]
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(44.2, pop(260, 0.15))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
