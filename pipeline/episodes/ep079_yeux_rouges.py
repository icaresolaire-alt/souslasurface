"""Pourquoi les yeux rouges sur les photos. Même structure que le pilote.

Sources :
- American Academy of Ophthalmology, « Diagnosing children from photographs » : « A red reflex happens when the
  flash of a camera lights up the blood-rich retina » ; rouge dans les deux yeux, regard vers l'objectif,
  « usually a good sign » ; les pédiatres vérifient ce reflet rouge à l'ophtalmoscope.
- Indiana Public Media, « A Moment of Science : Why red eye? » : surtout en faible lumière avec flash ;
  choroïde « contains many blood vessels » ; « Pupils dilate in low light » ; « The pupils aren't fast enough at
  contracting ... to not allow the light to reflect off the choroid's red blood vessels ».
- Panthera, « The Spooky Science of Glowing Eyes in Cats » (24 oct. 2024) : « Humans lack the tapetum lucidum
  layer » ; le rouge des photos vient « from the blood in our capillaries » ; chez le chat, couche qui renvoie
  la lumière à travers la rétine, « like a retroreflector ».
- StatPearls « Pupillary Light Reflex » (NCBI NBK537180, maj 25 juil. 2023) : « normal pupillary response times
  are about one second for initial constriction ».
- PetaPixel, « What Is Flash Duration in Photography? » (16 avr. 2022) : durée t0.5 d'environ 1/500 s pour la
  plupart des flashs, 1/1000 s pour les plus chers (d'où « quelques millièmes de seconde »).
- Brevet US 4 285 588, J. M. Mir, Eastman Kodak (déposé le 24 juil. 1980, délivré le 25 août 1981) : yeux rouges
  dus à la lumière du flash « reflected from the retina », objectif « proximate the flash » ; pré-éclair
  « a predetermined period before » la photo, de préférence « about 0.35 to 0.60 seconds ».
- The Nature Conservancy, 14 avr. 2026, et NPR, 31 oct. 2008 : tapetum lucidum, miroir derrière la rétine qui
  renvoie la lumière à travers elle (chats, chiens, cerfs…) ; « Humans don't ».
Coupes d'œil, rayons et pupilles sont des schémas.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (079 : cinema ; ep078 précédent : guitare).
COVER = dict(tag='Science', l1='Pourquoi tes yeux deviennent', l2='rouges sur les photos')

BLOOD = '#c8402e'
WHITE = '#e9ecef'
FLASH = '#fff6d8'


def eye(f, cx, cy, r, a, pupil=0.45, red=0.0, iris=EARTH, glow_col=None):
    """Œil de face : blanc en amande, iris, pupille (taille 0-1 du rayon de l'iris), reflet rouge."""
    if a <= 0: return
    c = f.c
    c.save()
    c.move_to(cx - r * 1.6, cy)
    c.curve_to(cx - r * 0.8, cy - r * 1.15, cx + r * 0.8, cy - r * 1.15, cx + r * 1.6, cy)
    c.curve_to(cx + r * 0.8, cy + r * 1.15, cx - r * 0.8, cy + r * 1.15, cx - r * 1.6, cy)
    c.close_path(); f.color(WHITE, a); c.fill_preserve(); c.clip()
    f.circle(cx, cy, r * 0.82, iris, a)
    f.circle(cx, cy, r * 0.82, DEEP, a * 0.5, stroke=4)
    pr = r * 0.82 * pupil
    f.circle(cx, cy, pr, '#05090c', a)
    if red > 0:
        f.circle(cx, cy, pr, glow_col or BLOOD, a * red)
        f.circle(cx, cy, pr * 0.55, glow_col or '#ff6a4f', a * red * 0.6)
    f.circle(cx + r * 0.25, cy - r * 0.28, r * 0.11, WHITE, a * 0.9)
    c.restore()
    c.move_to(cx - r * 1.6, cy)
    c.curve_to(cx - r * 0.8, cy - r * 1.15, cx + r * 0.8, cy - r * 1.15, cx + r * 1.6, cy)
    c.curve_to(cx + r * 0.8, cy + r * 1.15, cx - r * 0.8, cy + r * 1.15, cx - r * 1.6, cy)
    c.close_path(); f.color(DEEP, a); c.set_line_width(6); c.stroke()


def camera(f, x, y, a, flash=0.0, s=1.0):
    """Appareil photo de profil vu de face : boîtier, objectif, flash juste à côté."""
    if a <= 0: return
    f.rect(x - 150 * s, y - 90 * s, 300 * s, 180 * s, CAPITAL, a, 22 * s)
    f.circle(x + 20 * s, y + 5 * s, 62 * s, DEEP, a)
    f.circle(x + 20 * s, y + 5 * s, 40 * s, OCEAN, a)
    f.circle(x + 20 * s, y + 5 * s, 62 * s, INK, a * 0.5, stroke=4)
    f.rect(x - 130 * s, y - 70 * s, 70 * s, 40 * s, FLASH if flash > 0.3 else MUTED, a, 8 * s)
    if flash > 0:
        f.circle(x - 95 * s, y - 50 * s, 140 * s * flash, FLASH, a * 0.5 * flash)


def section(f, cx, cy, R, a, t, pupil=0.5, vessels=1.0):
    """Coupe de l'œil vue de côté : pupille à gauche, fond de l'œil (vaisseaux) à droite."""
    if a <= 0: return
    f.circle(cx, cy, R, WHITE, a * 0.92)
    # fond de l'œil rouge (rétine + choroïde)
    c = f.c
    c.save(); c.new_sub_path(); c.arc(cx, cy, R - 6, -1.15, 1.15); c.arc_negative(cx, cy, R - 46, 1.15, -1.15)
    c.close_path(); f.color(BLOOD, a * vessels); c.fill(); c.restore()
    for k in range(7):
        th0 = -1.0 + k * 0.33
        pts = [((R - 26 - 50 * j / 8) * math.cos(th0 + 0.05 * math.sin(j + k + t * 2)) + cx,
                (R - 26 - 50 * j / 8) * math.sin(th0 + 0.04 * j) + cy) for j in range(9)]
        f.line(pts, '#7e1d14', a * vessels * 0.8, 4)
    # iris et pupille sur le bord gauche
    gap = R * 0.7 * pupil
    f.line([(cx - R, cy - R * 0.75), (cx - R, cy - gap)], EARTH, a, 22)
    f.line([(cx - R, cy + gap), (cx - R, cy + R * 0.75)], EARTH, a, 22)
    # cristallin
    c.save(); c.translate(cx - R + 60, cy); c.scale(0.45, 1.0)
    f.circle(0, 0, R * 0.42, '#c9dfe8', a * 0.55); c.restore()
    f.circle(cx, cy, R, DEEP, a, stroke=6)


def ray(f, x0, y0, x1, y1, a, col, p, width=10):
    """Rayon tracé progressivement (p de 0 à 1)."""
    if a <= 0 or p <= 0: return
    f.line([(x0, y0), (lerp(x0, x1, p), lerp(y0, y1, p))], col, a, width)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(110, 250, 860, 92, OCEAN, ha * 0.9, 46)
    f.text('D’où vient ce rouge ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : deux yeux, éclairs de flash, pupilles qui rougissent dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Une photo au flash.', 440, 76, 0.05, INK, t_out=o)
        words(f, 'Et tes yeux deviennent rouges.', 560, 64, 0.6, SPARK, t_out=o)
        fl = max(0.0, 1 - abs((t % 1.6) - 0.1) * 6) if t < 3.4 else 0.0
        red = ease(seg(t, 0.0, 0.3)) * (0.75 + 0.25 * fl)
        for x in (330, 750):
            eye(f, x, 950, 120, fo * ease(seg(t, 0, 0.2)), 0.6, red)
        if fl > 0:
            f.rect(0, 0, W, H, FLASH, 0.22 * fl * fo)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Pourtant, aucun œil', 440, 84, 4.2, INK, t_out=o1)
            words(f, 'n’est rouge.', 560, 96, 4.7, SPARK, t_out=o1)
            cols = [EARTH, '#6b4a2e', '#4f7fb0']
            for i, col in enumerate(cols):
                k = ease(seg(t, 5.0 + i * 0.35, 5.4 + i * 0.35))
                eye(f, 210 + i * 330, 900, 85, g1 * k, 0.4, 0, col)
            f.text('Vert, marron, bleu…', W/2, 1150, 56, MUTED, g1 * ease(seg(t, 6.2, 6.5)), DISPLAY, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Et en plein jour,', 440, 84, 7.9, INK, t_out=o2)
            words(f, 'presque jamais.', 560, 96, 8.4, SPARK, t_out=o2)
            # soleil qui brille au-dessus d'un œil normal
            sx, sy = W/2, 820
            for i in range(12):
                th = i * math.pi / 6 + t * 0.6
                f.line([(sx + 70 * math.cos(th), sy + 70 * math.sin(th)),
                        (sx + 105 * math.cos(th), sy + 105 * math.sin(th))], SPARK, g2, 8)
            f.circle(sx, sy, 52, SPARK, g2)
            eye(f, W/2, 1110, 110, g2 * ease(seg(t, 8.8, 9.1)), 0.3, 0)
            f.text('Le rouge a besoin du noir.', W/2, 1360, 54, MUTED, g2 * ease(seg(t, 9.6, 9.9)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Alors d’où vient', 820, 92, 11.1, INK, t_out=12.7)
        words(f, 'ce rouge ?', 940, 104, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : trois étapes
    if 13.5 <= t < 30.0:
        oa = 19.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Étape 1', 440, 70, 13.7, MUTED, t_out=oa)
            words(f, 'Dans le noir, ta pupille', 540, 72, 14.1, INK, t_out=oa)
            words(f, 's’ouvre en grand.', 630, 80, 14.6, SPARK, t_out=oa)
            dark = ease_io(seg(t, 15.2, 17.0))
            f.rect(80, 760, W - 160, 500, '#000000', ga * 0.5 * dark, 30)
            eye(f, W/2, 1010, 150, ga, lerp(0.3, 0.85, dark), 0)
            lab = 'jour' if dark < 0.5 else 'nuit'
            f.text(lab, W/2, 1330, 44, MUTED, ga, MONO, True)
            f.text('Pour capter plus de lumière.', W/2, 1470, 52, INK, ga * ease(seg(t, 17.0, 17.3)), DISPLAY, True)
        ob = 24.6
        gb = ease(seg(t, 19.6, 20.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Étape 2', 440, 70, 19.7, MUTED, t_out=ob)
            words(f, 'Le flash entre dans l’œil.', 540, 74, 20.1, SPARK, t_out=ob)
            cx, cy, R = 640, 1010, 260
            section(f, cx, cy, R, gb, t, 0.8, vessels=ease(seg(t, 21.8, 22.3)))
            fl = max(0.0, 1 - abs(t - 20.8) * 4)
            camera(f, 170, cy, gb, fl, 0.55)
            p = ease(seg(t, 20.8, 21.8))
            for dy in (-40, 0, 40):
                ray(f, 230, cy + dy * 0.3, cx + R - 40, cy + dy, gb * 0.9, FLASH, p, 8)
            f.text('Au fond : la rétine,', W/2, 1440, 52, INK, gb * ease(seg(t, 22.2, 22.5)), DISPLAY, True)
            f.text('pleine de vaisseaux sanguins.', W/2, 1510, 52, BLOOD, gb * ease(seg(t, 22.6, 22.9)), DISPLAY, True)
        oc = 29.4
        gc = ease(seg(t, 24.8, 25.2)) * (1 - seg(t, oc, oc + 0.3))
        if gc > 0:
            words(f, 'Étape 3', 440, 70, 24.9, MUTED, t_out=oc)
            words(f, 'La lumière revient rouge.', 540, 74, 25.3, SPARK, t_out=oc)
            cx, cy, R = 640, 1010, 260
            section(f, cx, cy, R, gc, t, 0.8)
            camera(f, 170, cy, gc, 0, 0.55)
            p1 = ease(seg(t, 25.6, 26.3))
            for dy in (-40, 0, 40):
                ray(f, 230, cy + dy * 0.3, cx + R - 40, cy + dy, gc * 0.5, FLASH, 1.0 if p1 > 0 else 0, 6)
            p2 = ease(seg(t, 26.0, 27.0))
            for dy in (-30, 30):
                ray(f, cx + R - 40, cy + dy, 190, cy + dy * 0.2, gc, BLOOD, p2, 10)
            f.text('Flash collé à l’objectif :', W/2, 1440, 52, INK, gc * ease(seg(t, 27.2, 27.5)), DISPLAY, True)
            f.text('le rouge revient tout droit.', W/2, 1510, 52, BLOOD, gc * ease(seg(t, 27.6, 27.9)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Ta pupille met environ', 470, 70, 30.0, INK, t_out=o)
        big_center(f, '1 s', 860, 260, SPARK, a, bump(t, 30.6, 0.15))
        f.text('pour se resserrer.', W/2, 1030, 72, INK, a * ease(seg(t, 31.2, 31.5)), DISPLAY, True)
        f.text('Le flash, lui, dure', W/2, 1250, 52, MUTED, a * ease(seg(t, 32.2, 32.5)), DISPLAY, True)
        f.text('quelques millièmes de seconde.', W/2, 1320, 52, MUTED, a * ease(seg(t, 32.6, 32.9)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : l'astuce anti-yeux rouges
    if 36.0 <= t < 48.4:
        words(f, 'L’astuce ?', 900, 130, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Un premier éclair,', 440, 80, 38.2, INK, t_out=oa)
            words(f, 'juste avant la photo.', 545, 76, 38.7, SPARK, t_out=oa)
            pre = max(0.0, 1 - abs(t - 39.4) * 4)
            shot = max(0.0, 1 - abs(t - 41.0) * 4)
            camera(f, W/2, 790, ga, max(pre, shot), 0.6)
            shrink = ease(seg(t, 39.5, 40.8))
            red = 0.8 * (1 - shrink) if t < 40.9 else 0.15
            for x in (330, 750):
                eye(f, x, 1080, 105, ga, lerp(0.85, 0.35, shrink), red if t > 39.4 else 0)
            f.text('pré-éclair', W/2 - 260, 1290, 36, MUTED, ga * ease(seg(t, 39.4, 39.6)), MONO, True)
            f.text('photo', W/2 + 260, 1290, 36, SPARK, ga * ease(seg(t, 41.0, 41.2)), MONO, True)
            f.line([(W/2 - 110, 1278), (W/2 + 150, 1278)], MUTED, ga * ease(seg(t, 39.6, 41.0)), 4)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'La pupille se ferme.', 440, 80, 42.7, INK, t_out=ob)
            words(f, 'Moins de lumière entre.', 545, 72, 43.2, SPARK, t_out=ob)
            f.text('Brevet Kodak, 1980 :', W/2, 820, 52, MUTED, gb * ease(seg(t, 43.8, 44.1)), DISPLAY, True)
            big_center(f, '0,35 à 0,6 s', 1000, 120, SPARK, gb * ease(seg(t, 44.3, 44.6)), bump(t, 44.3, 0.12))
            f.text('entre le pré-éclair et la photo', W/2, 1090, 44, INK, gb * ease(seg(t, 44.8, 45.1)), DISPLAY, True)
            f.text('Autre astuce : éloigner', W/2, 1360, 52, INK, gb * ease(seg(t, 45.9, 46.2)), DISPLAY, True)
            f.text('le flash de l’objectif.', W/2, 1430, 52, SPARK, gb * ease(seg(t, 46.3, 46.6)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : les chats, puis les médecins
    if 48.0 <= t < 56.4:
        oa = 52.2
        ga = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Et les yeux des chats ?', 440, 78, 48.1, INK, t_out=oa)
            words(f, 'Un miroir derrière la rétine.', 550, 66, 48.6, SPARK, t_out=oa)
            gl = ease(seg(t, 49.2, 49.8)) * (0.85 + 0.15 * math.sin(t * 5))
            f.rect(80, 760, W - 160, 420, '#000000', ga * 0.55, 30)
            for x in (380, 700):
                c = f.c; c.save(); c.translate(x, 960); c.scale(1.0, 1.0)
                c.move_to(-110, 0); c.curve_to(-50, -80, 50, -80, 110, 0); c.curve_to(50, 80, -50, 80, -110, 0)
                c.close_path(); f.color('#c9d94a', ga * gl); c.fill(); c.restore()
                f.rect(x - 14, 905, 28, 110, '#05090c', ga, 14)
            f.text('La lumière traverse la rétine deux fois.', W/2, 1300, 46, INK, ga * ease(seg(t, 50.2, 50.5)), DISPLAY, True)
            f.text('Nous, on n’a pas ce miroir.', W/2, 1380, 46, MUTED, ga * ease(seg(t, 50.8, 51.1)), DISPLAY, True)
        ob = 55.9
        gb = ease(seg(t, 52.4, 52.8)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Les médecins aussi', 440, 84, 52.5, INK, t_out=ob)
            words(f, 'regardent ce reflet.', 550, 84, 52.9, SPARK, t_out=ob)
            for x in (330, 750):
                eye(f, x, 900, 110, gb * ease(seg(t, 53.3, 53.6)), 0.75, 0.9)
            f.text('Rouge dans les deux yeux :', W/2, 1180, 56, INK, gb * ease(seg(t, 53.9, 54.2)), DISPLAY, True)
            f.text('en général, bon signe.', W/2, 1255, 56, SPARK, gb * ease(seg(t, 54.3, 54.6)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        for x in (380, 700):
            eye(f, x, 820, 95, a, 0.7, 0.85)
        words(f, 'Les yeux rouges, c’est ton sang', 1140, 56, 56.3, INK)
        words(f, 'vu à travers ta pupille.', 1225, 62, 57.8, SPARK)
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
    ev += [(39.4, clink()), (49.2, pop(260, 0.2))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
