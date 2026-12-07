"""Le bouton « fermer la porte » de l'ascenseur sert-il à quelque chose ? Même structure que le pilote.

Sources :
- U.S. Access Board, guide des règles ADA, chapitre 4 « Elevators and platform lifts » : §407.3.5 « Doors must
  remain fully open 3 seconds minimum in response to a call » ; §407.3.4 « D / 1.5 ft/s (no less than 5 sec.) » ;
  « User activation of door close (or automatic operation) cannot reduce the initial opening time of doors
  (3 seconds minimum) or the minimum door signal timing ».
- ADA Standards 1991, §4.10.7 et §4.10.8 (cités par J. B. Crawford, « The door close button », Computers Are Bad,
  13 mars 2023) : « The minimum time for elevator doors to remain fully open in response to a car call shall be
  3 seconds ».
- New York Times, 27-28 oct. 2016, « Pushing That Crosswalk Button May Make You Feel Better, but... », repris par
  CBS Boston (31 oct. 2016) et AOL (2 nov. 2016) : Karen Penafiel (National Elevator Industry) : les boutons
  « fermer » fonctionnels ont disparu après l'ADA de 1990 ; boutons « ouvrir » actifs ; boutons utilisables par
  les pompiers et techniciens avec clé ou code ; la plupart des boutons de passage piéton de New York désactivés ;
  thermostats factices au bureau, moins de plaintes ; Ellen Langer (Harvard) : « Perceived control is very
  important. It diminishes stress and promotes well being. »
- ABC7 San Francisco, 8 mars 2018 : K. Penafiel, « Once that waiting time is over, the close button will have
  full functionality » (le bouton n'est pas toujours mort : il est bloqué pendant le délai légal).
Portes, minuterie et jauge sont schématiques (seuls 1990, 3 s, 5 s, 2016 sont des chiffres sourcés).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep063 précédent).
COVER = dict(tag='Tech', l1='Le bouton «\u00a0fermer\u00a0» de', l2='l’ascenseur ne fait souvent rien')

METAL = '#9fb3bd'


def tri(f, pts, col, a):
    if a <= 0: return
    c = f.c; f.color(col, a)
    for i, (x, y) in enumerate(pts):
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.close_path(); c.fill()


def button(f, x, y, r, kind, a, lit=0.0, press=0.0):
    """Bouton rond : kind 'close' = ▶◀, 'open' = ◀▶. lit = halo doré, press = enfoncement."""
    if a <= 0: return
    rr = r * (1 - 0.08 * press)
    if lit > 0: f.circle(x, y, r * 1.35, SPARK, a * 0.25 * lit)
    f.circle(x, y, rr, CAPITAL, a)
    f.circle(x, y, rr, SPARK if lit > 0.5 else METAL, a, 5)
    s = rr * 0.42; g = rr * 0.08
    col = SPARK if lit > 0.5 else INK
    if kind == 'close':
        tri(f, [(x - g - s, y - s * 0.8), (x - g, y), (x - g - s, y + s * 0.8)], col, a)
        tri(f, [(x + g + s, y - s * 0.8), (x + g, y), (x + g + s, y + s * 0.8)], col, a)
    else:
        tri(f, [(x - g, y - s * 0.8), (x - g - s, y), (x - g, y + s * 0.8)], col, a)
        tri(f, [(x + g, y - s * 0.8), (x + g + s, y), (x + g, y + s * 0.8)], col, a)


def doors(f, cx, top, w, h, op, a):
    """Cabine vue de face : op = 0 fermé, 1 ouvert."""
    if a <= 0: return
    f.rect(cx - w / 2 - 22, top - 22, w + 44, h + 44, LINE, a, 10)
    f.rect(cx - w / 2, top, w, h, DEEP, a)
    # lumière de cabine
    f.rect(cx - w / 2 + 20, top + 20, w - 40, h - 40, OCEAN, a * 0.7 * op)
    half = w / 2 * (1 - 0.92 * op)
    f.rect(cx - w / 2, top, half, h, METAL, a * 0.85)
    f.rect(cx + w / 2 - half, top, half, h, METAL, a * 0.85)
    f.line([(cx - w / 2 + half, top), (cx - w / 2 + half, top + h)], DEEP, a, 3)
    f.line([(cx + w / 2 - half, top), (cx + w / 2 - half, top + h)], DEEP, a, 3)


def finger(f, x, y, a, press):
    """Doigt schématique qui appuie (press 0 → 1)."""
    if a <= 0: return
    dy = 30 * press
    f.rect(x - 26, y + 40 - dy, 52, 200, '#d9b48c', a, 26)


def taps(t, t0, period=0.7):
    """Appuis répétés : renvoie 0..1 (pic à chaque appui) à partir de t0."""
    if t < t0: return 0.0
    p = ((t - t0) % period) / period
    return max(0.0, 1 - p * 4)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(110, 236, 860, 92, OCEAN, ha * 0.9, 46)
    f.text('Ce bouton sert-il à quelque chose ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : on tape sur le bouton dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Tu appuies', 470, 110, 0.05, INK, t_out=o)
        words(f, 'sur « fermer ».', 600, 100, 0.4, INK, t_out=o)
        words(f, 'Rien ne se passe.', 760, 90, 1.6, SPARK, t_out=o)
        pr = taps(t, 0.0, 0.5)
        button(f, W/2, 1130, 120, 'close', fo, pr, pr)
        finger(f, W/2 + 30, 1180, fo, pr)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Tu appuies encore.', 470, 92, 4.2, INK, t_out=o1)
            words(f, 'Les portes finissent', 590, 76, 5.0, INK, t_out=o1)
            words(f, 'par se fermer.', 680, 76, 5.4, INK, t_out=o1)
            op = 1 - ease(seg(t, 5.8, 7.2))
            doors(f, W/2, 820, 520, 620, op, g1)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Alors tu crois', 470, 100, 7.9, INK, t_out=o2)
            words(f, 'que c’est grâce à toi.', 600, 84, 8.4, SPARK, t_out=o2)
            button(f, W/2, 1050, 110, 'close', g2, ease(seg(t, 9.0, 9.3)))
            f.text('Et si ce n’était pas le cas ?', W/2, 1330, 54, MUTED,
                   g2 * ease(seg(t, 9.4, 9.7)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Ce bouton sert-il', 820, 100, 11.1, INK, t_out=12.7)
        words(f, 'à quelque chose ?', 950, 100, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : la loi et la minuterie
    if 13.5 <= t < 30.0:
        oa = 21.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '1990, États-Unis.', 440, 84, 13.7, SPARK, t_out=oa)
            words(f, 'Une loi protège', 560, 72, 14.6, INK, t_out=oa)
            words(f, 'les personnes handicapées.', 650, 66, 15.2, INK, t_out=oa)
            # silhouette fauteuil roulant schématique qui avance vers les portes
            pa = ease(seg(t, 16.2, 16.6))
            x = 260 + 300 * ease(seg(t, 16.6, 19.6))
            doors(f, 760, 860, 300, 520, 1.0, ga * pa)
            f.circle(x, 1270, 70, MUTED, ga * pa, 12)
            f.circle(x + 20, 1080, 30, MUTED, ga * pa)
            f.line([(x + 15, 1115), (x + 5, 1220), (x + 75, 1220), (x + 95, 1300)], MUTED, ga * pa, 14)
            f.text('le temps d’entrer', W/2, 1520, 52, INK, ga * ease(seg(t, 18.6, 18.9)), DISPLAY, True)
        ob = 29.4
        gb = ease(seg(t, 21.6, 22.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Portes grandes ouvertes :', 440, 70, 21.7, INK, t_out=ob)
            words(f, 'un délai minimum.', 540, 80, 22.3, SPARK, t_out=ob)
            # minuterie qui monte, appuis ignorés
            sec = 3.0 * seg(t, 23.4, 27.4)
            big_center(f, f'{sec:0.1f} s'.replace('.', ','), 790, 140, SPARK if sec >= 3 else INK,
                       gb * ease(seg(t, 23.2, 23.5)), bump(t, 27.4, 0.15))
            f.rect(150, 860, 780, 30, OCEAN, gb, 15)
            f.rect(150, 860, max(30, 780 * sec / 3), 30, SPARK, gb * ease(seg(t, 23.4, 23.6)), 15)
            pr = taps(t, 23.6, 0.6) if sec < 3 else 0.0
            button(f, 340, 1140, 100, 'close', gb, 0.0, pr)
            finger(f, 370, 1190, gb * (1 if sec < 3 else 1 - seg(t, 27.4, 27.8)), pr)
            f.text('ignoré', 340, 1310, 40, RED, gb * (pr > 0.2) * (sec < 3), MONO, True)
            doors(f, 760, 1000, 260, 300, 1.0 - 0.25 * ease(seg(t, 27.6, 28.6)), gb)
            f.text('Ton bouton ne peut pas raccourcir ce temps.', W/2, 1480, 40, MUTED,
                   gb * ease(seg(t, 25.4, 25.7)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Au moins', 470, 80, 30.0, INK, t_out=o)
        big_center(f, '3 s', 790, 240, SPARK, a, bump(t, 30.8, 0.18), DISPLAY)
        words(f, 'portes ouvertes,', 960, 70, 31.2, INK, t_out=o)
        words(f, 'quoi que tu fasses.', 1050, 70, 31.8, SPARK, t_out=o)
        f.rect(140, 1150, 800, 150, OCEAN, a * ease(seg(t, 32.8, 33.1)) * 0.9, 28)
        words(f, 'Et 5 s pour un appel à l’étage.', 1245, 52, 33.0, INK, t_out=o)
        f.text('Règles ADA, U.S. Access Board', W/2, 1380, 30, MUTED, a * ease(seg(t, 33.6, 33.9)), MONO, False)

    # S6 — le retournement (36–48.4) : désactivé, ou réservé aux pompiers
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 130, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Souvent, il est', 440, 80, 38.2, INK, t_out=oa)
            words(f, 'désactivé.', 540, 90, 38.8, SPARK, t_out=oa)
            button(f, W/2, 900, 130, 'close', ga * ease(seg(t, 39.2, 39.5)))
            # fil coupé
            k = ease(seg(t, 39.8, 40.6))
            f.line([(W/2, 1030), (W/2, 1120)], METAL, ga * k, 10)
            f.line([(W/2 - 20, 1160), (W/2 + 20, 1200)], RED, ga * k, 10)
            f.line([(W/2, 1240), (W/2, 1330)], METAL, ga * k, 10)
            f.text('Il sert surtout aux pompiers,', W/2, 1440, 50, INK, ga * ease(seg(t, 40.6, 40.9)), DISPLAY, True)
            f.text('avec une clé.', W/2, 1510, 50, SPARK, ga * ease(seg(t, 41.0, 41.3)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Alors pourquoi le garder ?', 440, 70, 42.7, INK, t_out=ob)
            words(f, 'Parce qu’il te calme.', 540, 76, 43.3, SPARK, t_out=ob)
            # jauge de stress qui descend à chaque appui
            pr = taps(t, 44.0, 0.8)
            button(f, W/2, 820, 100, 'close', gb, pr, pr)
            lvl = 0.85 - 0.6 * ease(seg(t, 44.0, 46.5))
            f.text('stress', 150, 1014, 34, MUTED, gb, MONO, False, 'left')
            f.rect(150, 1040, 780, 46, OCEAN, gb, 23)
            f.rect(150, 1040, 780 * lvl, 46, RED if lvl > 0.5 else SPARK, gb, 23)
            f.text('« Le contrôle perçu', W/2, 1240, 52, INK, gb * ease(seg(t, 45.0, 45.3)), DISPLAY, True)
            f.text('réduit le stress. »', W/2, 1310, 52, SPARK, gb * ease(seg(t, 45.4, 45.7)), DISPLAY, True)
            f.text('Ellen Langer, Harvard', W/2, 1400, 30, MUTED, gb * ease(seg(t, 45.8, 46.1)), MONO, False)

    # S7 — l'escalade (48–56.4) : piétons et thermostats
    if 48.0 <= t < 56.4:
        o1 = 52.2
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'À New York,', 440, 90, 48.1, INK, t_out=o1)
            words(f, 'les boutons piétons aussi.', 550, 66, 48.7, SPARK, t_out=o1)
            # feu piéton : le feu change seul, au rythme de l'ordinateur
            p = ease(seg(t, 49.4, 49.8))
            f.rect(400, 700, 280, 440, LINE, g1 * p, 30)
            green = seg(t, 50.8, 50.9)
            f.circle(540, 810, 80, RED, g1 * p * (1 - green * 0.8))
            f.circle(540, 1030, 80, EARTH, g1 * p * (0.2 + 0.8 * green))
            pr = taps(t, 49.6, 0.5)
            f.circle(540, 1230, 40, CAPITAL, g1 * p); f.circle(540, 1230, 40, SPARK, g1 * p * pr, 6)
            f.text('La plupart sont désactivés.', W/2, 1400, 50, INK, g1 * ease(seg(t, 50.4, 50.7)), DISPLAY, True)
            f.text('New York Times, 2016', W/2, 1470, 30, MUTED, g1 * ease(seg(t, 50.6, 50.9)), MONO, False)
        g2 = ease(seg(t, 52.3, 52.6)) * (1 - seg(t, 55.9, 56.2))
        if g2 > 0:
            words(f, 'Au bureau, des thermostats', 440, 64, 52.4, INK, t_out=55.9)
            words(f, 'factices.', 540, 90, 53.0, SPARK, t_out=55.9)
            # molette qui tourne, aiguille de plaintes qui chute
            ang = 2.2 * math.sin((t - 52.3) * 2.5)
            f.circle(W/2, 880, 150, CAPITAL, g2); f.circle(W/2, 880, 150, METAL, g2, 6)
            f.line([(W/2, 880), (W/2 + 120 * math.sin(ang), 880 - 120 * math.cos(ang))], SPARK, g2, 12)
            f.text('21°', W/2, 1110, 60, INK, g2, MONO, True)
            for k in range(5):
                h = 260 * (1 - 0.17 * k * ease(seg(t, 53.6, 54.8)))
                f.rect(230 + 130 * k, 1460 - h * 0.5, 80, h * 0.5, MUTED, g2, 10)
            f.text('moins de plaintes', W/2, 1510, 44, SPARK, g2 * ease(seg(t, 54.6, 54.9)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        pr = taps(t, 56.4, 1.4)
        button(f, W/2, 860, 120, 'close', a * 0.9, pr * 0.6, pr)
        words(f, 'Certains boutons ne commandent rien.', 1120, 50, 56.3, INK)
        words(f, 'Ils commandent ton calme.', 1205, 62, 57.8, SPARK)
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
    ev += [(30.8, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(39.8, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
