"""Pourquoi l'oignon te fait pleurer. Même structure que le pilote.

Sources :
- Dans la cellule, les composés soufrés (sulfoxydes de cystéine) sont rangés à part de l'enzyme alliinase ;
  couper casse la barrière et les mélange : Live Science « Why does slicing onions make you cry? » (2022, mis à
  jour 2025) ; RSC Education / Chemistry World « Propanethial S-oxide » ; Mental Floss « Why do onions make you
  cry? » (2018).
- Processus en deux étapes : l'alliinase donne un acide sulfénique, puis une seconde enzyme, la « lachrymatory
  factor synthase », fabrique le gaz lacrymal (syn-propanethial-S-oxyde) ; découverte publiée dans Nature en 2002
  par des chercheurs japonais : Imai et al., « Plant biochemistry: an onion enzyme that makes the eyes water »,
  Nature 419, 685 (2002) ; RSC « in 2002, Japanese scientists discovered that it's actually a two-step process ».
- Le gaz irrite les nerfs de la cornée, les glandes lacrymales lavent l'irritant : Live Science ; Mental Floss.
- Couteau émoussé et coupe rapide : plus de gouttelettes, projetées plus vite ; lame affûtée et coupe douce :
  moins ; jets de 5 à 40 m/s ; oignons du frigo : plus de gouttelettes qu'à température ambiante :
  Jung et al., PNAS 2025 (doi 10.1073/pnas.2512779122), rapporté par Live Science, Discover (9 oct. 2025) et
  Cornell Chronicle (oct. 2025).
- Oignon génétiquement modifié en Nouvelle-Zélande qui éteint l'enzyme du facteur lacrymal : RSC ; Mental Floss
  (oignons « tear free » au Royaume-Uni par sélection, en Nouvelle-Zélande par « gene silencing »).
- Prix Ig Nobel de chimie 2013 pour cette découverte (équipe de House Foods, Japon) : Japan Times (13 sept. 2013),
  Scientific American blog « IgNobels 2013: The Tearless Onion ».
"""
import math, random
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep061 précédent).
COVER = dict(tag='Science', l1='Pourquoi l’oignon', l2='te fait pleurer')

SKIN = '#c9a46a'
FLESH = '#efe6cf'
GAS = '#b9d98a'
TEAR = '#8fd0f0'

rng = random.Random(62)
DOTS = [(rng.random(), rng.random(), rng.random() * 6.28) for _ in range(60)]


def onion(f, a, cx, cy, r, cut=0.0, t=0.0):
    """Oignon vu en coupe (anneaux). cut 0→1 : ouverture en deux moitiés."""
    if a <= 0: return
    gap = 60 * cut
    for side in (-1, 1) if cut > 0 else (0,):
        ox = cx + side * gap
        for k in range(6):
            rr = r * (1 - k * 0.15)
            f.circle(ox, cy, rr, SKIN if k == 0 else (FLESH if k % 2 else '#e2d4b2'), a)
        if cut > 0:
            # cache la moitié qui part de l'autre côté
            f.rect(ox - r - 4 if side > 0 else ox, cy - r - 4, r + 4, 2 * r + 8, DEEP, a * 0, 0)
    if cut == 0:
        f.line([(cx, cy - r - 30), (cx - 10, cy - r - 70)], EARTH, a, 10)


def knife(f, a, x, y, ang=0.0):
    if a <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(ang)
    f.rect(-30, -360, 60, 300, '#c8d2d8', a, 6)
    f.rect(-34, -480, 68, 130, '#5a4636', a, 12)
    c.restore()


def cell(f, a, t, mix, x0=170, y0=700, w=740, h=560, wall=True):
    """Cellule : composés soufrés (doré) à gauche, enzyme (vert) à droite, séparés par une cloison.
    mix 0→1 : la cloison saute et les deux se mélangent."""
    if a <= 0: return
    f.rect(x0, y0, w, h, OCEAN, a * 0.9, 40)
    f.line([(x0 + 20, y0 + 20), (x0 + w - 20, y0 + 20), (x0 + w - 20, y0 + h - 20), (x0 + 20, y0 + h - 20),
            (x0 + 20, y0 + 20)], LINE, a, 6)
    if wall:
        wa = a * (1 - mix)
        f.line([(x0 + w / 2, y0 + 30), (x0 + w / 2, y0 + h - 30)], INK, wa, 8, dash=[22, 14] if mix > 0 else None)
    for i, (dx, dy, ph) in enumerate(DOTS[:44]):
        left = i % 2 == 0
        hx = x0 + 50 + dx * (w / 2 - 100) + (0 if left else w / 2)
        mx = x0 + 50 + dx * (w - 100)
        x = lerp(hx, mx, mix) + 10 * math.sin(t * 2.2 + ph)
        y = y0 + 50 + dy * (h - 100) + 10 * math.cos(t * 1.8 + ph)
        if left:
            f.circle(x, y, 13, SPARK, a)
        else:
            f.rect(x - 13, y - 13, 26, 26, EARTH, a, 5)


def gas_cloud(f, a, t, t0, cx, cy, spread=1.0, n=40, rise=420):
    if a <= 0: return
    for i, (dx, dy, ph) in enumerate(DOTS[:n]):
        ts = t0 + 0.05 * i
        p = seg(t, ts, ts + 2.2)
        if p <= 0: continue
        x = cx + (dx - 0.5) * 360 * spread * (0.4 + p) + 14 * math.sin(t * 2 + ph)
        y = cy - rise * p * (0.5 + dy * 0.5)
        f.circle(x, y, 12 + 10 * p, GAS, a * (0.85 - 0.5 * p))


def eye(f, a, t, cx, cy, tears=0.0, irritate=0.0):
    if a <= 0: return
    pts_top = [(cx - 260 + 520 * i / 30, cy - 150 * math.sin(math.pi * i / 30)) for i in range(31)]
    pts_bot = [(cx - 260 + 520 * i / 30, cy + 120 * math.sin(math.pi * i / 30)) for i in range(31)]
    f.c.new_path()
    for i, (x, y) in enumerate(pts_top + pts_bot[::-1]):
        (f.c.move_to if i == 0 else f.c.line_to)(x, y)
    f.c.close_path(); f.color(INK, a * 0.95); f.c.fill()
    f.circle(cx, cy - 10, 105, '#3b6e8a', a)
    f.circle(cx, cy - 10, 48, DEEP, a)
    f.circle(cx + 30, cy - 40, 16, INK, a * 0.8)
    if irritate > 0:
        for k in range(5):
            f.line([(cx - 200 + k * 95, cy + 40), (cx - 180 + k * 95, cy + 70)], RED, a * irritate, 5)
    f.line(pts_top, MUTED, a, 6)
    f.line(pts_bot, MUTED, a, 6)
    if tears > 0:
        for k in range(3):
            ph = (t * 0.9 + k / 3) % 1.0
            y = cy + 120 + ph * 330
            x = cx + 200 + k * 8
            f.circle(x, y, 18 * (1 - 0.3 * ph), TEAR, a * tears * (1 - ph * 0.7))


def bar(f, a, label, frac, y, col, t, ts, val=''):
    p = ease(seg(t, ts, ts + 0.6))
    ra = a * ease(seg(t, ts, ts + 0.25))
    if ra <= 0: return
    f.text(label, 140, y - 18, 42, INK, ra, DISPLAY, True, align='left')
    f.rect(140, y, 800, 70, LINE, ra * 0.8, 14)
    f.rect(140, y, max(800 * frac * p, 16), 70, col, ra, 14)
    if val:
        f.text(val, 940, y - 18, 40, col, ra, MONO, True, align='right')


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('D’où viennent les larmes ?', W/2, 296, 40, SPARK, ha)

    # S1 — accroche (0–4) : le couteau descend dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Un oignon entier', 430, 92, 0.05, INK, t_out=o)
        words(f, 'ne fait pleurer personne.', 545, 72, 0.5, SPARK, t_out=o)
        onion(f, fo, W/2, 1060, 230)
        ky = lerp(640, 760, 0.5 + 0.5 * math.sin(t * 2.2))
        knife(f, fo, W/2 + 320, ky + 560, 0.25)
        f.text('Aucune odeur. Aucune larme.', W/2, 1440, 48, MUTED, fo * ease(seg(t, 2.0, 2.3)), DISPLAY, True)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Tu le coupes.', 430, 92, 4.2, INK, t_out=o1)
            words(f, 'Les larmes arrivent.', 545, 84, 4.7, RED, t_out=o1)
            cut = ease_io(seg(t, 5.2, 5.8))
            kp = ease_io(seg(t, 4.5, 5.3))
            for side in (-1, 1):
                onion(f, g1, W/2 + side * 130 * cut, 1060, 210 if cut else 230)
            knife(f, g1 * (1 - seg(t, 5.8, 6.2)), W/2, lerp(650, 1220, kp), 0)
            gas_cloud(f, g1, t, 5.9, W/2, 960)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Pourtant, rien', 430, 88, 7.9, INK, t_out=o2)
            words(f, 'ne t’a touché les yeux.', 540, 76, 8.3, SPARK, t_out=o2)
            eye(f, g2, t, W/2, 1000, tears=ease(seg(t, 8.8, 9.4)))

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'D’où viennent', 820, 104, 11.0, INK, t_out=12.5)
        words(f, 'ces larmes ?', 950, 104, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : deux ingrédients rangés à part (13.6–19.8)
        oa = 19.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Dans chaque cellule,', 430, 80, 13.6, INK, t_out=oa)
            words(f, 'deux ingrédients à part.', 540, 72, 14.0, SPARK, t_out=oa)
            cell(f, ga, t, 0.0)
            f.text('soufre', 355, 1340, 46, SPARK, ga * ease(seg(t, 15.0, 15.3)), DISPLAY, True)
            f.text('enzyme', 725, 1340, 46, EARTH, ga * ease(seg(t, 15.6, 15.9)), DISPLAY, True)
            f.text('Une cloison les sépare.', W/2, 1450, 48, INK, ga * ease(seg(t, 16.6, 16.9)), DISPLAY, True)
        # B : le couteau casse la cloison (20.0–24.8)
        ob = 24.8
        gb = ease(seg(t, 19.9, 20.3)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Le couteau casse', 430, 84, 20.0, INK, t_out=ob)
            words(f, 'la cloison.', 540, 84, 20.4, RED, t_out=ob)
            mix = ease_io(seg(t, 21.4, 23.0))
            cell(f, gb, t, mix)
            knife(f, gb * (1 - seg(t, 21.6, 22.0)), W/2, lerp(560, 1100, ease_io(seg(t, 20.6, 21.5))), 0)
            f.text('Ils se mélangent.', W/2, 1450, 52, SPARK, gb * ease(seg(t, 22.6, 22.9)), DISPLAY, True)
        # C : un gaz qui s'envole (25.0–29.6)
        oc = 29.4
        gc = ease(seg(t, 24.9, 25.3)) * (1 - seg(t, oc, oc + 0.3))
        if gc > 0:
            words(f, 'Ce mélange fabrique', 430, 80, 25.0, INK, t_out=oc)
            words(f, 'un gaz soufré.', 540, 84, 25.4, GAS, t_out=oc)
            onion(f, gc, W/2 - 120, 1180, 170)
            onion(f, gc, W/2 + 120, 1180, 170)
            gas_cloud(f, gc, t, 25.6, W/2, 1060, spread=1.4, n=50, rise=380)
            f.text('Il monte vers ton visage.', W/2, 1450, 48, INK, gc * ease(seg(t, 27.0, 27.3)), DISPLAY, True)

    # S5 — la réponse (30–36) : deux enzymes, découvert en 2002
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Il faut en fait', 560, 80, 30.0, INK, t_out=o)
        big_center(f, '2 enzymes', 860, 140, SPARK, a, bump(t, 31.0, 0.18), font=MONO)
        f.text('la 2e fabrique le gaz qui pique', W/2, 1000, 44, MUTED, a * ease(seg(t, 31.8, 32.1)), DISPLAY, True)
        f.rect(240, 1160, 600, 130, OCEAN, a * ease(seg(t, 33.0, 33.3)) * 0.9, 28)
        f.text('Découverte en 2002', W/2, 1243, 50, INK, a * ease(seg(t, 33.2, 33.5)), MONO, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Pourquoi des larmes ?', 900, 100, 36.1, SPARK, t_out=37.9)
        # A : réflexe de lavage (38.1–42.4)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Le gaz irrite', 430, 84, 38.2, INK, t_out=oa)
            words(f, 'les nerfs de l’œil.', 540, 80, 38.6, RED, t_out=oa)
            gas_cloud(f, ga, t, 38.4, W/2, 1350, spread=1.6, n=30, rise=300)
            eye(f, ga, t, W/2, 960, tears=ease(seg(t, 40.2, 40.8)), irritate=ease(seg(t, 39.2, 39.6)))
            f.text('Tes larmes le lavent.', W/2, 1450, 52, TEAR, ga * ease(seg(t, 40.6, 40.9)), DISPLAY, True)
        # B : couteau émoussé, coupe rapide (42.6–47.9)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Et chaque coup', 430, 84, 42.7, INK, t_out=ob)
            words(f, 'projette une brume.', 540, 80, 43.1, SPARK, t_out=ob)
            f.text('Jusqu’à 40 m/s', W/2, 720, 60, GAS, gb * ease(seg(t, 43.5, 43.8)), MONO, True)
            f.text('gouttelettes projetées', W/2, 840, 38, MUTED, gb * ease(seg(t, 43.8, 44.1)), DISPLAY, True)
            bar(f, gb, 'Lame émoussée, coupe rapide', 1.0, 990, RED, t, 44.2, 'plus')
            bar(f, gb, 'Lame affûtée, coupe douce', 0.35, 1190, EARTH, t, 45.0, 'moins')
            f.text('Étude PNAS, 2025', W/2, 1420, 38, MUTED, gb * ease(seg(t, 45.8, 46.1)), MONO, True)

    # S7 — l'escalade (48–56.4)
    if 48.0 <= t < 56.4:
        o1 = 52.4
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'L’oignon du frigo ?', 430, 84, 48.1, INK, t_out=o1)
            words(f, 'Plus de gouttelettes.', 540, 80, 48.5, RED, t_out=o1)
            bar(f, g1, 'Température ambiante', 0.55, 860, CAPITAL, t, 49.2)
            bar(f, g1, 'Sorti du frigo', 0.85, 1060, TEAR, t, 49.8)
            f.text('L’astuce du froid', W/2, 1330, 50, INK, g1 * ease(seg(t, 50.6, 50.9)), DISPLAY, True)
            f.text('ne tient pas.', W/2, 1400, 50, SPARK, g1 * ease(seg(t, 50.8, 51.1)), DISPLAY, True)
        o2 = 55.9
        g2 = ease(seg(t, 52.6, 52.9)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Éteins la 2e enzyme,', 430, 80, 52.7, INK, t_out=o2)
            words(f, 'les larmes disparaissent.', 540, 68, 53.1, SPARK, t_out=o2)
            onion(f, g2, W/2, 980, 200)
            p = ease(seg(t, 53.6, 54.0))
            f.line([(W/2 - 260, 1220), (W/2 + 260, 740)], RED, g2 * p * 0.0, 10)
            f.text('Un oignon sans larmes existe.', W/2, 1330, 46, INK, g2 * ease(seg(t, 53.8, 54.1)), DISPLAY, True)
            f.text('La découverte : Ig Nobel 2013', W/2, 1420, 46, SPARK, g2 * ease(seg(t, 54.4, 54.7)), MONO, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        onion(f, a, W/2 - 100, 720, 150)
        onion(f, a, W/2 + 100, 720, 150)
        gas_cloud(f, a, t, 56.4, W/2, 640, spread=1.0, n=24, rise=240)
        words(f, 'Pas un jus qui pique :', 1020, 70, 56.3, INK)
        words(f, 'un gaz né sous ta lame.', 1110, 70, 57.8, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1220, 600, 150, OCEAN, a, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1220, 600, 150, SPARK, a * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1315, 62, INK, a)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(5.2, clink())]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.5, 29.6, 47.9, 55.9)]
    ev += [(11.0, pop(520))]
    ev += [(31.0, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
