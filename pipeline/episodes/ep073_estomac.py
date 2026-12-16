"""Pourquoi ton estomac ne se digère pas lui-même. Même structure que le pilote.

Sources :
- StatPearls « Physiology, Digestion » (NCBI NBK544242, maj 12 sept. 2022) : estomac « a pH of 0.8 to 3.5 » ;
  « Mucous cells secrete a bicarbonate-rich mucous onto the surface of the gastric mucosa ».
- StatPearls « Physiology, Pepsin » (NCBI NBK537005, maj 1er mai 2023) : pepsine libérée « in an inactive form,
  or zymogen form, called pepsinogen » ; « the stomach prevents the auto-digestion of protective proteins in the
  lining » ; mucus chargé de bicarbonate, pH presque neutre qui désactive la pepsine ; pepsine active vers pH 1,5-2.
- Wikipedia « Pepsin » : pepsinogène activé au contact de l'acide gastrique ; « inactive at pH 6.5 and above ».
- Wikipedia « Gastric chief cell » : « Pepsinogen is activated ... when it comes in contact with hydrochloric acid » ;
  « Gastric pit cells are replaced every 2–4 days ».
- Wikipedia « Gastric mucosal barrier » : couche de mucus en gel qui retient un film riche en bicarbonate,
  « microclimate » à pH ~7 ; mucus en renouvellement permanent.
- IVIS, Burrows, « The Gastric Mucosal Barrier: Why the Stomach does not Digest Itself » : cellules de surface
  « lifespan of about 3 days, after which time they are sloughed into the lumen » ; mucus de 5 à 200 µm.
- Nobel, communiqué du 3 oct. 2005 : H. pylori découverte en 1982 par Marshall et Warren, alors que « stress and
  lifestyle were considered the major causes of peptic ulcer disease » ; prix 2005.
- MJA 183(11), 2005 (Van Der Weyden et al.) : Marshall avale une culture pure de H. pylori ; biopsie au 10e jour :
  « severe acute gastritis and many H. pylori » ; dogme « no acid — no ulcer ».
La coupe de paroi, les particules d'acide et l'enzyme sont des schémas.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep072 précédent).
COVER = dict(tag='Science', l1='Pourquoi ton estomac', l2='ne se digère pas lui-même')

ACID = RED
GEL = '#9fc6d6'


def poly(f, pts, col, a):
    if a <= 0: return
    c = f.c
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); f.color(col, a); c.fill()


def stomach_pts(cx, cy, s, wob=0.0):
    """Contour d'un estomac stylisé (haricot incliné)."""
    pts = []
    for i in range(72):
        th = 2 * math.pi * i / 72
        r = 1.0 + 0.18 * math.cos(2 * th + 0.6) - 0.22 * max(0, math.sin(th - 0.4)) ** 3 + wob * math.sin(5 * th)
        pts.append((cx + s * 1.15 * r * math.cos(th), cy + s * 0.8 * r * math.sin(th)))
    return pts


def stomach(f, cx, cy, s, a, t, fill=0.6):
    if a <= 0: return
    wob = 0.015 * math.sin(t * 3)
    pts = stomach_pts(cx, cy, s, wob)
    poly(f, pts, OCEAN, a)
    # liquide acide : la partie basse de la poche
    lvl = cy + s * 0.8 - 2 * s * 0.8 * fill
    liq = [p for p in pts if p[1] >= lvl]
    if len(liq) > 2:
        liq = sorted(liq, key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
        poly(f, [(min(p[0] for p in liq), lvl)] + liq + [(max(p[0] for p in liq), lvl)], ACID, a * 0.55)
    # bulles qui montent
    for i in range(14):
        ph = (t * 0.6 + i * 0.37) % 1.0
        bx = cx + (((i * 97) % 23) / 23 - 0.5) * s * 1.3
        by = lerp(cy + s * 0.55, lvl + 10, ph)
        if by > lvl:
            f.circle(bx, by, 6 + (i % 3) * 3, SPARK, a * 0.7 * (1 - ph))
    f.line(pts + [pts[0]], INK, a * 0.9, 8)


def section(f, a, t, top=700, mucus=1010, wall=1130, acid_t0=None, gel=1.0):
    """Coupe de la paroi : cavité acide en haut, gel de mucus, cellules de la paroi en bas."""
    if a <= 0: return
    f.rect(60, top, W - 120, mucus - top, ACID, a * 0.14, 16)
    f.text('cavité : acide', 100, top + 50, 30, ACID, a, MONO, True, align='left')
    if gel > 0:
        g = a * gel
        f.rect(60, mucus, W - 120, wall - mucus, GEL, g * 0.35)
        f.line([(60 + i * 12, mucus + 6 * math.sin(i * 0.5 + t * 2)) for i in range(81)], GEL, g, 5)
    # cellules
    cw = (W - 120) / 8
    for i in range(8):
        f.rect(60 + i * cw + 4, wall + 4, cw - 8, 150, EARTH, a * 0.85, 12)
        f.circle(60 + i * cw + cw / 2, wall + 80, 16, DEEP, a * 0.6)
    f.text('paroi', 100, wall + 210, 30, EARTH, a, MONO, True, align='left')


def acid_rain(f, a, t, t0, top=760, stop=1030, wall=1130, n=16, blocked=True):
    """Particules d'acide qui descendent ; dans le gel, elles sont neutralisées (vert) et s'effacent."""
    if a <= 0 or t < t0: return
    for i in range(n):
        x = 110 + ((i * 131) % 860)
        ph = ((t - t0) * 0.45 + i / n) % 1.0
        y = lerp(top, wall + 20, ph)
        if blocked and y > stop:
            k = seg(y, stop, stop + 50)
            f.circle(x, min(y, stop + 50), 11, EARTH, a * (1 - k))
        else:
            f.circle(x, y, 11, ACID, a * 0.95)


def enzyme(f, x, y, r, a, open_=0.0, col=SPARK, t=0.0):
    """Enzyme en « pac-man » : bouche fermée = inactive, ouverte = active."""
    if a <= 0: return
    c = f.c
    mouth = 0.05 + 0.5 * open_ * (0.6 + 0.4 * abs(math.sin(t * 8)))
    c.move_to(x, y)
    c.arc(x, y, r, mouth, 2 * math.pi - mouth)
    c.close_path(); f.color(col, a); c.fill()
    f.circle(x - r * 0.1, y - r * 0.45, r * 0.12, DEEP, a)


def bacterium(f, x, y, a, t, s=1.0):
    """H. pylori stylisée : bâtonnet spiralé avec flagelles."""
    if a <= 0: return
    pts = [(x + (i - 10) * 7 * s, y + 14 * s * math.sin(i * 0.7 + t * 6)) for i in range(21)]
    f.line(pts, SPARK, a, 18 * s)
    tail = pts[0]
    for k in (-1, 0, 1):
        f.line([(tail[0] - j * 9 * s, tail[1] + k * j * 4 * s + 6 * s * math.sin(j + t * 9)) for j in range(9)],
               SPARK, a * 0.7, 3)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(110, 250, 860, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi il ne se digère pas ?', W/2, 310, 42, SPARK, ha)

    # S1 — accroche (0–4) : la poche d'acide bouillonne dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Ton estomac digère la viande.', 440, 66, 0.05, INK, t_out=o)
        words(f, 'Mais pas lui-même.', 560, 92, 0.6, SPARK, t_out=o)
        stomach(f, W/2, 1030, 300, fo * ease(seg(t, 0, 0.25)), t, fill=0.3 + 0.25 * ease(seg(t, 0, 2.0)))

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Dedans : un acide', 440, 96, 4.2, INK, t_out=o1)
            words(f, 'très fort.', 560, 96, 4.7, SPARK, t_out=o1)
            # échelle de pH qui se remplit
            x0, x1, y = 110, 970, 860
            cols = [ACID] * 4 + [SPARK] * 3 + [EARTH] * 2 + [CAPITAL] * 5
            p = ease(seg(t, 5.0, 5.9))
            for i in range(14):
                if i / 14 <= p:
                    f.rect(lerp(x0, x1, i / 14) + 2, y, (x1 - x0) / 14 - 4, 70, cols[i], g1, 6)
            for v in (0, 7, 14):
                f.text(str(v), lerp(x0, x1, v / 14), y + 120, 36, INK, g1, MONO, True)
            f.text('neutre', lerp(x0, x1, 7 / 14), y - 30, 30, MUTED, g1 * p, MONO, False)
            za = g1 * ease(seg(t, 6.0, 6.3))
            zx0, zx1 = lerp(x0, x1, 0.8 / 14), lerp(x0, x1, 3.5 / 14)
            f.line([(zx0, y + 160), (zx0, y + 180), (zx1, y + 180), (zx1, y + 160)], ACID, za, 6)
            f.text('estomac', (zx0 + zx1) / 2 + 30, y + 240, 40, ACID, za, DISPLAY, True)
            f.text('pH 0,8 à 3,5', (zx0 + zx1) / 2 + 60, y + 300, 40, INK, za, MONO, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Et une enzyme', 440, 96, 7.9, INK, t_out=o2)
            words(f, 'qui coupe les protéines.', 560, 74, 8.4, SPARK, t_out=o2)
            # une chaîne de protéine grignotée de gauche à droite
            p = seg(t, 8.8, 10.2)
            ex = lerp(150, 930, p)
            for i in range(14):
                bx = 150 + i * 60
                if bx > ex - 10:
                    f.circle(bx, 960, 22, EARTH, g2)
                    if i < 13: f.line([(bx, 960), (bx + 60, 960)], EARTH, g2, 6)
            enzyme(f, ex - 40, 960, 55, g2, 1.0, SPARK, t)
            f.text('Ta paroi en contient aussi.', W/2, 1240, 56, MUTED, g2 * ease(seg(t, 9.6, 9.9)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Pourquoi ton estomac', 820, 84, 11.1, INK, t_out=12.7)
        words(f, 'ne se digère pas ?', 940, 92, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : trois défenses
    if 13.5 <= t < 30.0:
        oa = 19.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Défense n° 1', 440, 70, 13.7, MUTED, t_out=oa)
            words(f, 'Une couche de gel.', 540, 84, 14.1, SPARK, t_out=oa)
            gel = ease(seg(t, 14.6, 15.4))
            section(f, ga, t, gel=gel)
            acid_rain(f, ga, t, 14.4, blocked=t > 15.4)
            f.text('mucus + bicarbonate', W/2, 1080, 34, DEEP, ga * gel, MONO, True)
            f.text('Contre la paroi :', W/2, 1440, 52, INK, ga * ease(seg(t, 16.6, 16.9)), DISPLAY, True)
            f.text('presque neutre.', W/2, 1510, 52, SPARK, ga * ease(seg(t, 16.9, 17.2)), DISPLAY, True)
        ob = 24.6
        gb = ease(seg(t, 19.6, 20.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Défense n° 2', 440, 70, 19.7, MUTED, t_out=ob)
            words(f, 'L’enzyme sort éteinte.', 540, 78, 20.1, SPARK, t_out=ob)
            section(f, gb, t)
            # l'enzyme sort de la cellule, bouche fermée, et ne s'ouvre que dans l'acide
            m = ease_io(seg(t, 20.8, 22.6))
            ey = lerp(1210, 820, m)
            act = ease(1 - clamp((ey - 880) / 120))
            enzyme(f, W/2, ey, 52, gb, act, SPARK if act > 0.5 else MUTED, t)
            f.text('éteinte', W/2 + 200, 1220, 34, MUTED, gb * (1 - act), MONO, True)
            f.text('active', W/2 + 200, 830, 34, SPARK, gb * act, MONO, True)
            f.text('Elle ne s’allume', W/2, 1440, 52, INK, gb * ease(seg(t, 22.4, 22.7)), DISPLAY, True)
            f.text('que dans l’acide.', W/2, 1510, 52, SPARK, gb * ease(seg(t, 22.7, 23.0)), DISPLAY, True)
        oc = 29.4
        gc = ease(seg(t, 24.8, 25.2)) * (1 - seg(t, oc, oc + 0.3))
        if gc > 0:
            words(f, 'Défense n° 3', 440, 70, 24.9, MUTED, t_out=oc)
            words(f, 'La surface se remplace.', 540, 76, 25.3, SPARK, t_out=oc)
            # rangée de cellules : les vieilles partent vers le haut, les neuves glissent à leur place
            cw = (W - 120) / 8
            for i in range(8):
                ph = seg(t, 25.8 + i * 0.35, 26.8 + i * 0.35)
                x = 60 + i * cw + 4
                f.rect(x, 1000 - 120 * ease(ph), cw - 8, 150, CAPITAL, gc * (1 - ph), 12)
                f.rect(x, lerp(1060, 1000, ease(ph)), cw - 8, 150, EARTH, gc * ph, 12)
            day = 1 + int(2.99 * seg(t, 25.8, 28.6))
            f.text(f'jour {day}', W/2, 1300, 60, INK, gc * ease(seg(t, 25.8, 26.1)), MONO, True)
            f.text('Les vieilles cellules partent.', W/2, 1440, 48, MUTED, gc * ease(seg(t, 27.0, 27.3)), DISPLAY, True)
            f.text('Des neuves prennent la place.', W/2, 1510, 48, SPARK, gc * ease(seg(t, 27.6, 27.9)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Une cellule de surface vit', 470, 70, 30.0, INK, t_out=o)
        big_center(f, '3', 880, 260, SPARK, a, bump(t, 30.6, 0.15))
        f.text('jours environ', W/2, 1050, 90, INK, a * ease(seg(t, 31.2, 31.5)), DISPLAY, True)
        f.text('L’acide n’a pas le temps', W/2, 1250, 52, MUTED, a * ease(seg(t, 32.2, 32.5)), DISPLAY, True)
        f.text('de percer la paroi.', W/2, 1320, 52, MUTED, a * ease(seg(t, 32.6, 32.9)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : et les ulcères ?
    if 36.0 <= t < 48.4:
        words(f, 'Et les ulcères ?', 900, 120, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Longtemps, on a accusé', 440, 74, 38.2, INK, t_out=oa)
            words(f, 'le stress et l’acide.', 545, 80, 38.7, SPARK, t_out=oa)
            for lab, x, t0 in (('STRESS', 320, 39.4), ('ACIDE', 760, 39.8)):
                k = ease(seg(t, t0, t0 + 0.3))
                f.rect(x - 190, 800, 380, 140, OCEAN, ga * k, 20)
                f.text(lab, x, 895, 70, INK, ga * k, MONO, True)
            f.text('« Pas d’acide, pas d’ulcère. »', W/2, 1150, 52, MUTED, ga * ease(seg(t, 40.4, 40.7)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, '1982 : le vrai coupable', 440, 74, 42.7, INK, t_out=ob)
            words(f, 'est une bactérie.', 545, 84, 43.2, SPARK, t_out=ob)
            section(f, gb, t, top=700, mucus=1010, wall=1130)
            bx = lerp(-120, W/2, ease_io(seg(t, 43.6, 45.2)))
            by = lerp(820, 1060, ease_io(seg(t, 44.6, 45.6)))
            bacterium(f, bx, by, gb, t, 1.2)
            f.text('Helicobacter pylori', W/2, 1420, 44, SPARK, gb * ease(seg(t, 45.0, 45.3)), MONO, True)
            f.text('Elle enflamme la paroi.', W/2, 1500, 52, INK, gb * ease(seg(t, 45.8, 46.1)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : la preuve par soi-même, puis le Nobel
    if 48.0 <= t < 56.4:
        oa = 52.2
        ga = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Personne n’y croit.', 440, 84, 48.1, INK, t_out=oa)
            words(f, 'Le Dr Marshall en avale.', 550, 74, 48.6, SPARK, t_out=oa)
            # un verre qui se vide, des bactéries dedans
            lv = 1 - 0.85 * ease(seg(t, 49.2, 51.4))
            f.rect(420, 760, 240, 300, OCEAN, ga, 18)
            f.line([(420, 740), (440, 1060), (640, 1060), (660, 740)], INK, ga * 0.9, 6)
            f.rect(430, 770 + 280 * (1 - lv), 220, 280 * lv, EARTH, ga * 0.6, 12)
            for i in range(3):
                bacterium(f, 540 + (i - 1) * 55, 1040 - 220 * lv * (i + 1) / 4, ga, t + i, 0.35)
            f.text('10 jours plus tard :', W/2, 1240, 52, INK, ga * ease(seg(t, 50.6, 50.9)), DISPLAY, True)
            f.text('gastrite.', W/2, 1320, 64, SPARK, ga * ease(seg(t, 51.0, 51.3)), DISPLAY, True)
        ob = 55.9
        gb = ease(seg(t, 52.4, 52.8)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Prix Nobel', 440, 110, 52.5, INK, t_out=ob)
            big_center(f, '2005', 760, 190, SPARK, gb * ease(seg(t, 53.0, 53.3)), bump(t, 53.0, 0.15))
            f.text('Aujourd’hui, les ulcères', W/2, 1100, 56, INK, gb * ease(seg(t, 53.9, 54.2)), DISPLAY, True)
            f.text('se soignent aux antibiotiques.', W/2, 1175, 56, SPARK, gb * ease(seg(t, 54.3, 54.6)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        stomach(f, W/2, 800, 210, a, t, fill=0.45)
        words(f, 'Ton estomac ne résiste pas à l’acide.', 1140, 52, 56.3, INK)
        words(f, 'Il s’en cache, et se répare.', 1225, 62, 57.8, SPARK)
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
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(43.2, clink()), (53.0, pop(260, 0.2))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
