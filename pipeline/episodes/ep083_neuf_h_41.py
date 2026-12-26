"""Pourquoi il est toujours 9 h 41 sur les écrans des pubs Apple. Même structure que le pilote.

Sources :
- MacRumors, 5 janv. 2007 « Macworld San Francisco 2007 'Spoiler Free' Keynote Stream » : « The keynote takes
  places on January 9th, 2007 at 9AM Pacific time » ; MacRumors, 9 janv. 2007 « Live Macworld 2007 Keynote
  Coverage » : « Keynote Speech which starts at 9am Pacific ».
- History.com « Steve Jobs debuts the iPhone » : « On January 9, 2007 [...] Steve Jobs unveils the iPhone »,
  Macworld, San Francisco.
- Engadget, M. Grothaus, 12 avr. 2010 « 9:41, 9:42: the secret of Apple's reoccurring numbers » : récit de
  Scott Forstall (responsable du logiciel iPhone) : « the big reveal of the product happens around 40 minutes
  into the presentation » ; « we want the time shown to be close to the actual time on the audience's watches » ;
  « for the iPhone, we made it 42 minutes » ; « for the iPad, we made it 41 minutes ». Pubs iPhone à 9:42, pubs
  iPad à 9:41 depuis 2010.
- BGR, B. Reed, 5 nov. 2014 (d'après The Atlantic) et Entrepreneur, G. Weiss, 5 nov. 2014 : 9:42 jusqu'en 2010,
  puis 9:41 avec l'iPad ; SlashGear, 26 nov. 2023 : règle tacite toujours suivie, même si la révélation ne tombe
  plus à 40 minutes.
Appareils dessinés de façon générique (pas de logo).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro.
COVER = dict(tag='Tech', l1='Pourquoi il est toujours', l2='9 h 41 dans les pubs Apple')

SCREEN = '#13324a'
BODY = '#2a3f52'


def phone(f, cx, cy, h, al, clock='9:41', big=True, glow=0.0):
    """Téléphone générique : coque, écran, barre d'état, horloge."""
    if al <= 0: return
    w = h * 0.49
    x, y = cx - w / 2, cy - h / 2
    f.rect(x - 8, y - 8, w + 16, h + 16, BODY, al, w * 0.17)
    f.rect(x, y, w, h, SCREEN, al, w * 0.14)
    if glow > 0: f.rect(x, y, w, h, SPARK, al * 0.18 * glow, w * 0.14)
    f.rect(cx - w * 0.16, y + h * 0.025, w * 0.32, h * 0.03, DEEP, al, h * 0.015)
    s = h * 0.028
    f.text(clock, x + w * 0.2, y + h * 0.05, s, INK, al, DISPLAY, True)
    for k in range(3):
        f.rect(x + w * 0.70 + k * s * 0.42, y + h * 0.05 - s * (0.3 + 0.2 * k), s * 0.28, s * (0.3 + 0.2 * k), INK, al, 2)
    f.rect(x + w * 0.85, y + h * 0.05 - s * 0.62, s * 1.1, s * 0.62, INK, al, 3)
    if big:
        f.text(clock, cx, y + h * 0.30, h * 0.17, INK, al, DISPLAY, False)


def tablet(f, cx, cy, h, al, clock='9:41'):
    if al <= 0: return
    w = h * 0.75
    x, y = cx - w / 2, cy - h / 2
    f.rect(x - 8, y - 8, w + 16, h + 16, BODY, al, 26)
    f.rect(x, y, w, h, SCREEN, al, 20)
    f.text(clock, x + w * 0.1, y + h * 0.04, h * 0.028, INK, al, DISPLAY, True)
    f.text(clock, cx, y + h * 0.32, h * 0.15, INK, al, DISPLAY, False)


def laptop(f, cx, cy, w, al, clock='9:41'):
    if al <= 0: return
    h = w * 0.62
    x, y = cx - w / 2, cy - h / 2
    f.rect(x, y, w, h, BODY, al, 16)
    f.rect(x + 12, y + 12, w - 24, h - 24, SCREEN, al, 8)
    f.text(clock, x + w - 70, y + 40, w * 0.04, INK, al, DISPLAY, True)
    f.rect(cx - w * 0.6, y + h, w * 1.2, 22, CAPITAL, al, 10)


def stage(f, cx, cy, al, show_phone):
    """Scène de keynote : grand écran, silhouette du présentateur."""
    if al <= 0: return
    f.rect(cx - 420, cy - 300, 840, 470, '#0b1c2a', al, 14)
    f.rect(cx - 420, cy - 300, 840, 470, LINE, al * 0.6, 14)
    if show_phone > 0:
        phone(f, cx, cy - 65, 380 * (0.85 + 0.15 * show_phone), al * show_phone, '9:42', big=False, glow=1.0)
    # présentateur
    sw = 12 * math.sin(f.t * 1.3)
    f.circle(cx + 300 + sw, cy + 245, 26, MUTED, al)
    f.rect(cx + 270 + sw, cy + 275, 60, 110, MUTED, al, 18)
    f.rect(cx - 460, cy + 380, 920, 14, CAPITAL, al, 7)


def clock_label(f, mins, x, y, size, col, al):
    f.text(f'9 h {mins:02d}', x, y, size, col, al, MONO, True)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 250, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi 9 h 41 ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : un téléphone surgit, l'heure se fige sur 9:41
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Dans les pubs Apple,', 400, 80, 0.05, INK, t_out=o)
        words(f, 'il est 9 h 41.', 510, 96, 0.5, SPARK, t_out=o)
        p = ease(seg(t, 0.0, 0.6))
        spin = int(seg(t, 0.0, 1.6) * 41)
        clk = f'9:{spin:02d}'
        phone(f, W/2, 1040 + 120 * (1 - p), 760, fo * p, clk, glow=float(spin == 41) * (0.5 + 0.5 * math.sin(t * 6)))

    # S2 — enjeu (4–11.2) : partout la même minute
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Presque toujours', 430, 80, 4.2, INK, t_out=o1)
            words(f, 'la même minute.', 540, 80, 4.6, SPARK, t_out=o1)
            phone(f, 230, 1020, 520, g1 * ease(seg(t, 4.8, 5.2)), big=True)
            tablet(f, 640, 960, 420, g1 * ease(seg(t, 5.3, 5.7)))
            laptop(f, 640, 1330, 420, g1 * ease(seg(t, 5.8, 6.2)))
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Pas 9 h.', 600, 96, 7.9, MUTED, t_out=o2)
            words(f, 'Pas midi.', 740, 96, 8.4, MUTED, t_out=o2)
            f.text('Un hasard ?', W/2, 1050, 80, INK, g2 * ease(seg(t, 9.2, 9.5)), DISPLAY, True)
            big_center(f, '9:41', 1300, 200, SPARK, g2 * ease(seg(t, 9.6, 9.9)), bump(t, 9.6, 0.15), DISPLAY)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Pourquoi', 820, 110, 11.1, INK, t_out=12.7)
        words(f, '9 h 41 ?', 960, 120, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : la keynote du 9 janvier 2007, l'horloge tourne
    if 13.5 <= t < 30.0:
        o = 29.4
        g = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, o, o + 0.3))
        f.text('9 janvier 2007', W/2, 450, 64, INK, g, DISPLAY, True)
        f.text('San Francisco', W/2, 515, 40, MUTED, g, DISPLAY, False)
        p = seg(t, 17.0, 25.5)
        mins = int(round(42 * ease_io(p)))
        reveal = ease(seg(t, 25.6, 26.3))
        stage(f, W/2, 940, g, reveal)
        # frise des minutes
        x0, x1, yb = 130, 950, 1450
        f.rect(x0, yb - 6, x1 - x0, 12, LINE, g, 6)
        f.rect(x0, yb - 6, (x1 - x0) * mins / 42, 12, SPARK, g, 6)
        f.circle(x0 + (x1 - x0) * mins / 42, yb, 16, SPARK, g)
        clock_label(f, mins, W/2, 1548, 80, SPARK if mins == 42 else INK, g)
        lab = ''
        if t < 17.0: lab = 'La présentation commence à 9 h.'
        elif t < 25.6: lab = 'Steve Jobs parle…'
        else: lab = 'L’iPhone apparaît à l’écran.'
        f.text(lab, W/2, 1400, 50, SPARK if t >= 25.6 else INK, g * ease(seg(t, 14.2, 14.5)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Sur l’écran géant, il est', 560, 66, 30.0, INK, t_out=o)
        big_center(f, '9 h 42', 900, 220, SPARK, a, bump(t, 30.6, 0.15))
        f.text('L’heure exacte dans la salle.', W/2, 1140, 54, INK, a * ease(seg(t, 31.6, 31.9)), DISPLAY, True)
        f.text('Les premières pubs l’ont gardée.', W/2, 1240, 48, MUTED, a * ease(seg(t, 32.6, 32.9)), DISPLAY, False)

    # S6 — le retournement (36–48.4) : la révélation est calculée
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Apple place la révélation', 440, 70, 38.2, INK, t_out=oa)
            words(f, 'vers 40 minutes.', 540, 80, 38.6, SPARK, t_out=oa)
            # cadran : aiguille qui balaie jusqu'à 40 min
            cx, cy, r = W/2, 1010, 250
            f.circle(cx, cy, r, LINE, ga, 6)
            sweep = ease_io(seg(t, 39.2, 41.0)) * (40 / 60)
            c = f.c
            if sweep > 0:
                c.move_to(cx, cy); c.arc(cx, cy, r - 14, -math.pi / 2, -math.pi / 2 + 2 * math.pi * sweep)
                c.close_path(); f.color(SPARK, ga * 0.28); c.fill()
            ang = -math.pi / 2 + 2 * math.pi * sweep
            f.line([(cx, cy), (cx + (r - 30) * math.cos(ang), cy + (r - 30) * math.sin(ang))], SPARK, ga, 10)
            f.circle(cx, cy, 14, SPARK, ga)
            f.text(f'{int(round(sweep * 60))} min', cx, cy + r + 110, 64, INK, ga, MONO, True)
        ob = 47.9
        gb = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Pour que l’écran affiche', 440, 70, 43.3, INK, t_out=ob)
            words(f, 'l’heure des montres du public.', 540, 64, 43.7, SPARK, t_out=ob)
            # montre du public et écran qui concordent
            wa = gb * ease(seg(t, 44.4, 44.8))
            f.circle(330, 1000, 150, BODY, wa); f.circle(330, 1000, 128, SCREEN, wa)
            f.text('9:42', 330, 1025, 70, INK, wa, MONO, True)
            f.rect(290, 820, 80, 40, BODY, wa, 10); f.rect(290, 1140, 80, 40, BODY, wa, 10)
            f.text('=', W/2, 1030, 120, SPARK, gb * ease(seg(t, 45.2, 45.5)), DISPLAY, True)
            phone(f, 760, 1000, 440, gb * ease(seg(t, 45.4, 45.8)), '9:42', big=True)
            f.text('Récit de Scott Forstall, ex-chef du logiciel iPhone', W/2, 1400, 34, MUTED,
                   gb * ease(seg(t, 46.0, 46.3)), DISPLAY, False)

    # S7 — l'escalade (48–56.4) : l'iPad en 2010, puis 9:41 partout
    if 48.0 <= t < 56.4:
        o = 55.9
        g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o, o + 0.3))
        words(f, '2010 : l’iPad apparaît', 400, 74, 48.1, INK, t_out=o)
        words(f, 'une minute plus tôt.', 500, 74, 48.6, SPARK, t_out=o)
        flip = seg(t, 50.0, 50.6)
        tn = '9:42' if flip < 0.5 else '9:41'
        big_center(f, tn.replace(':', ' h '), 760, 150, SPARK if flip >= 0.5 else MUTED,
                   g * abs(1 - 2 * flip) if flip < 1 else g, bump(t, 50.6, 0.15))
        da = g * ease(seg(t, 51.6, 52.0))
        phone(f, 200, 1150, 420, da, big=True)
        tablet(f, 535, 1120, 360, g * ease(seg(t, 52.0, 52.4)))
        laptop(f, 840, 1170, 250, g * ease(seg(t, 52.4, 52.8)))
        f.text('Depuis, c’est la règle.', W/2, 1480, 56, INK, g * ease(seg(t, 53.4, 53.7)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        phone(f, W/2, 720, 520, a, glow=0.5 + 0.5 * math.sin((t - 56) * 2))
        words(f, 'Ce n’est pas une heure.', 1120, 66, 56.3, INK)
        words(f, 'C’est une mise en scène.', 1210, 70, 57.8, SPARK)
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
    ev += [(9.6, pop(520))]
    ev += [(25.6, clink())]
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(50.3, pop(440))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
