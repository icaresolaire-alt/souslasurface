"""Pourquoi un prix rond te fait craquer. Même structure que le pilote (ne refait pas l'ep013 sur 9,99 €).

Sources :
- M. Wadhwa et K. Zhang, « This Number Just Feels Right », Journal of Consumer Research 41(5), 1172-1185, 2015
  (résumé IDEAS : les prix ronds sont traités plus facilement et poussent à s'appuyer sur les émotions, les prix non
  ronds sur la réflexion ; cinq études). Dawn, 23 mars 2015 : champagne, 40 $ préféré à 39,72 $ et 40,28 $ ;
  calculatrice, l'inverse ; appareil photo : vacances = prix rond, cours = prix non rond (aussi PsyPost, ScienceDaily).
- A. Snir et D. Levy, « If You Think 9-Ending Prices Are Low, Think Again », MPRA 96614, 2019 : supermarchés Dominick's
  (Chicago, 1989-1997, 98,9 millions de relevés), 63,9 % des prix finissent par 9 ; dans 22 catégories sur 29, les prix
  en 9 dépassent les autres de 18 % en moyenne (pour les prix soldés, le résultat s'inverse).
- R. Schindler et T. Kibarian, 2001 (doi 10.1080/00913367.2001.10673654) : la fin en 99 évoque une remise, et nuit à
  l'image de qualité dans les publicités des enseignes de meilleure qualité.
- Nuance : méta-analyse Troll et al., J. Consumer Psychology 2024 (69 études) : effets petits et très variables, aucun
  effet moyen sur la qualité perçue ; d'où « peut » et la mention à l'écran.
- Nuance luxe : Fraccaro, Macé, Parguel, J. Business Research 136, 2021 : des prix comme 1 495 € existent aussi dans le
  luxe. On ne dit donc pas que le luxe n'utilise que des prix ronds.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
COVER = dict(tag='Argent', l1='Pourquoi un prix rond', l2='te fait craquer')


def tag(f, x, y, w, h, s, size, a, col=INK, glow=0.0, sc=1.0):
    """Étiquette de prix centrée en (x, y)."""
    if a <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.scale(sc, sc)
    f.rect(-w/2 - 5, -h/2 - 5, w + 10, h + 10, SPARK if glow else LINE, a * (0.35 + 0.65 * glow), 30)
    f.rect(-w/2, -h/2, w, h, OCEAN, a, 26)
    f.circle(-w/2 + 28, 0, 9, DEEP, a)
    f.text(s, 14, 0, size, col, a, MONO, True, 'center', 'middle')
    c.restore()


def bottle(f, x, y, s, a):
    """Bouteille (base en y)."""
    if a <= 0: return
    f.rect(x - 50*s, y - 190*s, 100*s, 190*s, EARTH, a, 18*s)
    f.c.new_path(); f.color(EARTH, a)
    f.c.move_to(x - 50*s, y - 170*s); f.c.curve_to(x - 50*s, y - 250*s, x - 18*s, y - 240*s, x - 18*s, y - 300*s)
    f.c.line_to(x + 18*s, y - 300*s); f.c.curve_to(x + 18*s, y - 240*s, x + 50*s, y - 250*s, x + 50*s, y - 170*s)
    f.c.close_path(); f.c.fill()
    f.rect(x - 21*s, y - 350*s, 42*s, 70*s, SPARK, a, 10*s)
    f.rect(x - 38*s, y - 130*s, 76*s, 70*s, INK, a * 0.9, 6*s)


def calc(f, x, y, s, a):
    """Calculatrice (base en y)."""
    if a <= 0: return
    f.rect(x - 95*s, y - 270*s, 190*s, 270*s, CAPITAL, a, 20*s)
    f.rect(x - 75*s, y - 248*s, 150*s, 56*s, INK, a * 0.9, 8*s)
    for i in range(3):
        for j in range(3):
            f.rect(x - 75*s + i*54*s, y - 172*s + j*52*s, 42*s, 38*s, SPARK if (i, j) == (2, 2) else MUTED, a, 8*s)


def camera(f, x, y, s, a):
    """Appareil photo centré en (x, y)."""
    if a <= 0: return
    f.rect(x - 55*s, y - 105*s, 110*s, 50*s, CAPITAL, a, 12*s)
    f.rect(x - 140*s, y - 75*s, 280*s, 170*s, CAPITAL, a, 24*s)
    f.circle(x, y + 10*s, 62*s, INK, a); f.circle(x, y + 10*s, 48*s, DEEP, a); f.circle(x - 14*s, y - 4*s, 12*s, INK, a * 0.7)
    f.circle(x + 105*s, y - 45*s, 11*s, SPARK, a)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 13.0, 13.5)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 250, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Rond ou précis : qui gagne ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : l'étiquette grimpe de 39,72 à 40,00 dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Un peu plus cher.', 470, 100, 0.05, INK, t_out=o)
        words(f, 'Et plus tentant.', 610, 112, 1.7, SPARK, t_out=o)
        v = round(3972 + 28 * ease_io(seg(t, 0.1, 1.5)))
        done = v >= 4000
        tag(f, W/2, 1020, 800, 320, f'{v // 100},{v % 100:02d} $', 170, fo, SPARK if done else INK,
            float(done), bump(t, 1.5, 0.14) * (1 + 0.012 * math.sin(t * 5)))

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.2:
        o = 7.9
        g = ease(seg(t, 4.1, 4.4)) * (1 - seg(t, o, o + 0.3))
        if g > 0:
            words(f, 'Au supermarché,', 440, 88, 4.2, INK, t_out=o)
            words(f, 'le 9 est partout.', 550, 88, 4.7, SPARK, t_out=o)
            prices = ['2,99', '1,79', '3,50', '0,89', '4,29', '2,19', '1,99', '3,25', '5,49', '0,99', '2,40', '1,59', '3,79', '2,05', '1,10']
            nine = sum(p.endswith('9') for p in prices); assert nine == 10   # 10 sur 15 ≈ 2 sur 3
            for i, p in enumerate(prices):
                x = 250 + (i % 3) * 290; y = 720 + (i // 3) * 140
                a = g * ease(seg(t, 4.9 + i * 0.07, 5.15 + i * 0.07))
                hit = p.endswith('9') and t > 6.3
                tag(f, x, y, 250, 104, p, 56, a * (1 if hit or t <= 6.3 else 0.45), SPARK if hit else INK, float(hit))
            f.text('Environ 2 prix sur 3', W/2, 1450, 60, INK, g * ease(seg(t, 6.3, 6.6)))
            f.text('chaîne de Chicago, 1989-1997', W/2, 1515, 34, MUTED, g * ease(seg(t, 6.6, 6.9)), MONO, False)
        words(f, 'L’intuition dit :', 700, 80, 8.3, MUTED, t_out=10.8)
        words(f, 'un prix rond', 840, 110, 8.7, INK, t_out=10.8)
        words(f, 'fait fuir.', 980, 130, 9.2, RED, t_out=10.8)

    # S3 — la question (11–13.4)
    if 11.0 <= t < 13.6:
        words(f, 'Rond ou précis :', 840, 106, 11.1, INK, t_out=12.9)
        words(f, 'qui gagne ?', 980, 120, 11.6, SPARK, t_out=12.9)

    # S4a — la preuve : champagne puis calculatrice, mêmes prix (13.5–23)
    if 13.4 <= t < 23.2:
        for (t0, o, draw_obj, l1, l2, wins) in (
                (13.5, 18.0, bottle, 'Une bouteille', 'de champagne.', (1,)),
                (18.3, 22.7, calc, 'Une calculatrice.', 'Mêmes prix.', (0, 2))):
            g = ease(seg(t, t0, t0 + 0.35)) * (1 - seg(t, o, o + 0.3))
            if g <= 0: continue
            words(f, l1, 460, 88, t0 + 0.1, INK, t_out=o)
            words(f, l2, 565, 88, t0 + 0.5, INK if draw_obj is bottle else MUTED, t_out=o)
            draw_obj(f, W/2, 1010, 1.05, g)
            tw = t0 + 2.2
            for i, s in enumerate(('39,72 $', '40,00 $', '40,28 $')):
                a = g * ease(seg(t, t0 + 0.9 + i * 0.25, t0 + 1.15 + i * 0.25))
                win = i in wins and t >= tw
                lose = i not in wins and t >= tw
                y = 1160 - (24 * ease(seg(t, tw, tw + 0.4)) if i in wins else 0)
                tag(f, 220 + i * 320, y, 296, 130, s, 50, a * (0.4 if lose else 1), SPARK if win else INK, float(win),
                    bump(t, tw, 0.14) if i in wins else 1.0)
            ra = g * ease(seg(t, tw + 0.2, tw + 0.5))
            f.text('Le prix rond gagne.' if draw_obj is bottle else 'Le prix rond perd.', W/2, 1380, 76,
                   SPARK if draw_obj is bottle else RED, ra)

    # S4b — le même appareil photo, deux usages (23–30)
    if 22.9 <= t < 30.0:
        o = 29.4
        g = ease(seg(t, 23.1, 23.5)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Le même appareil photo.', 450, 74, 23.2, INK, t_out=o)
        camera(f, W/2, 660, 1.0, g)
        for k, (y, l, r, t0) in enumerate(((920, 'Pour les vacances', 'prix rond', 24.4), (1200, 'Pour un cours', 'prix précis', 26.6))):
            a = g * ease(seg(t, t0, t0 + 0.3))
            f.rect(130, y - 70, 820, 230, OCEAN, a, 30)
            f.text(l, W/2, y + 10, 56, INK, a)
            f.text(r, W/2, y + 110, 80, SPARK if k == 0 else EARTH, g * ease(seg(t, t0 + 0.8, t0 + 1.1)))

    # S5 — la réponse (30–35.6)
    if 29.9 <= t < 35.8:
        o = 35.2
        a = ease(seg(t, 30.5, 30.8)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Pour se faire plaisir,', 560, 80, 30.0, INK, t_out=o)
        big_center(f, '40 $', 880, 300, SPARK, a, bump(t, 30.6, 0.16) * (1 + 0.012 * math.sin(t * 4)))
        words(f, 'le prix rond attire plus.', 1080, 74, 31.6, INK, t_out=o)
        f.text('Wadhwa et Zhang, 2015', W/2, 1190, 34, MUTED, a * ease(seg(t, 32.4, 32.7)), MONO, False)

    # S6 — le retournement (35.6–48.2)
    if 35.6 <= t < 48.4:
        words(f, 'Pourquoi ?', 900, 150, 35.7, SPARK, t_out=37.5)
        oa = 43.0
        g = ease(seg(t, 37.8, 38.2)) * (1 - seg(t, oa, oa + 0.3))
        if g > 0:
            f.text('effort pour le lire', W/2, 450, 44, MUTED, g)
            for k, (y, s, ef, l, col, t0) in enumerate(((620, '40 $', 0.14, 'Tu écoutes ton envie.', SPARK, 37.9),
                                                       (1070, '39,72 $', 0.86, 'Tu te mets à calculer.', EARTH, 40.3))):
                a = g * ease(seg(t, t0, t0 + 0.3))
                f.text(s, W/2, y, 130, INK, a, MONO, True)
                f.rect(140, y + 60, 800, 44, LINE, a, 22)
                f.rect(140, y + 60, max(44, 800 * ef * ease_io(seg(t, t0 + 0.4, t0 + 1.4))), 44, col, a, 22)
                f.text(l, W/2, y + 200, 66, col, g * ease(seg(t, t0 + 1.2, t0 + 1.5)))
        ob = 47.8
        g = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if g > 0:
            words(f, 'Et le 9, lui, dit :', 480, 80, 43.3, INK, t_out=ob)
            tag(f, W/2, 740, 640, 260, '49,99', 150, g, INK, 0.0, 1 + 0.012 * math.sin(t * 4))
            c = f.c; c.save(); c.translate(800, 600); c.rotate(0.18); s = bump(t, 44.4, 0.2); c.scale(s, s)
            pa = g * ease(seg(t, 44.4, 44.6))
            f.rect(-130, -55, 260, 110, RED, pa, 20); f.text('PROMO', 0, 0, 60, INK, pa, DISPLAY, True, 'center', 'middle')
            c.restore()
            words(f, 'Sur du haut de gamme,', 1060, 66, 45.0, INK, t_out=ob)
            words(f, 'ça peut abîmer l’image.', 1150, 66, 45.5, RED, t_out=ob)
            f.text('effet petit, variable selon les études', W/2, 1250, 32, MUTED, g * ease(seg(t, 46.2, 46.5)), MONO, False)

    # S7 — l'escalade (48–56.2) : au supermarché, le 9 n'est pas moins cher
    if 48.0 <= t < 56.4:
        o = 55.9
        g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Et le 9 du supermarché ?', 440, 74, 48.1, INK, t_out=o)
        base = 1260; u = 4.2
        for k, (x, v, lab, col, t0) in enumerate(((300, 100, 'autres prix', CAPITAL, 49.0), (780, 118, 'prix en 9', SPARK, 49.6))):
            h = v * u * ease(seg(t, t0, t0 + 1.4))
            f.rect(x - 120, base - h, 240, h, col, g, 16)
            f.text(lab, x, base + 60, 48, INK, g * ease(seg(t, t0, t0 + 0.3)))
        a = g * ease(seg(t, 51.2, 51.5))
        c = f.c; c.save(); c.translate(780, 700); s = bump(t, 51.2, 0.2); c.scale(s, s)
        f.text('+18 %', 0, 0, 100, RED, a, MONO, True); c.restore()
        words(f, 'Plus chers en moyenne,', 1420, 60, 51.8, INK, t_out=o)
        words(f, 'dans 22 rayons sur 29.', 1495, 60, 52.6, SPARK, t_out=o)
        f.text('Snir et Levy, 2019', W/2, 1550, 30, MUTED, g * ease(seg(t, 53.4, 53.7)), MONO, False)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        words(f, 'Un prix précis te fait compter.', 760, 62, 56.3, INK)
        words(f, 'Un prix rond te fait craquer.', 860, 64, 57.8, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1040, 600, 150, OCEAN, a, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1040, 600, 150, SPARK, a * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1135, 62, INK, a)


def sfx_events():
    from sound import pop, whoosh, ding, clink, rise
    ev = [(0.1, rise(1.3, 300, 900, 0.07)), (1.5, clink(1900))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.9, 29.6, 47.9, 55.9)]
    ev += [(11.1, pop(520)), (15.7, ding(880, amp=0.22)), (20.5, pop(300, 0.12))]
    ev += [(30.6, ding(1046, amp=0.28)), (35.7, pop(300, 0.15)), (44.4, clink(1700)), (51.2, clink(2000))]
    ev += [(57.8, pop(550)), (60.0, ding(784, amp=0.22))]
    return ev
