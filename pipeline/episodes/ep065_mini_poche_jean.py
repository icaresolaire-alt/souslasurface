"""À quoi sert la mini-poche de ton jean ? Même structure que le pilote.

Sources :
- Levi Strauss & Co., T. Panek, « Pockets Full of History » (12 janv. 2017) : brevet U.S. n° 139 121 de 1873
  (Levi Strauss & Co. et Jacob Davis) ; « There were four pockets on the original pants and all of them were
  riveted—three on the front, including a small pocket above the larger right pocket » + une poche arrière droite ;
  « The small pocket on the right front side is called a watch pocket, since it was intended to store a pocket
  watch » ; poche arrière gauche « didn't appear on our jeans until 1901 » ; 1937, rivets arrière recouverts car ils
  rayaient « furniture and saddles ».
- Levi Strauss & Co., « The 80-Year Coverup » (6 juil. 2017) et « Countdown to 150, 501 Fab Facts » (12 oct. 2022) :
  1901 deuxième poche arrière ; 1937 rivets arrière cachés (« scratching furniture, cars and saddles »), slogan
  « Won't Scratch Saddles, Automobiles, Furniture » ; brevet 139 121 accordé le 20 mai 1873.
- Brevet US 139 121 (Google Patents) : « Jacob W. Davis, of Reno, Nevada », daté du 20 mai 1873, rivet métallique à
  chaque bord de l'ouverture de poche « to prevent the ripping of the seam ».
- NPR, « Durable and enduring, blue jeans turn 150 » (21 mai 2023) : Jacob Davis, tailleur à Reno, client dont le
  pantalon de travail se déchirait, rivets aux points de tension, brevet du 20 mai 1873 avec Levi Strauss.
- History.com, « Levi Strauss patents copper-riveted jeans » : Davis, tailleur à Reno, rivets de cuivre.
- Encyclopaedia Britannica, « Why Do Jeans Have That Tiny Pocket? » : petite poche prévue pour une montre, sur les
  « waist overalls » de 1873 ; acheteurs : charpentiers, cheminots, fermiers, mineurs ; inutile sur un pantalon de
  costume car la veste avait une poche intérieure pour la montre ; vestige d'une autre époque.
- Mental Floss, « What That Little Pocket on Your Jeans Was Actually Made For » (2026) : fermiers, mineurs,
  charpentiers et cheminots, « many of whom carried pocket watches daily » ; usages actuels (pièces, cartes…).
Le jean, la montre et les déchirures sont schématiques (seuls 1873, 139 121, 4 poches, 1901 et 1937 sont sourcés).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep064 précédent).
COVER = dict(tag='Histoire', l1='À quoi sert la mini-poche', l2='de ton jean ?')

DENIM = '#2f5f8f'
DENIM_D = '#244b72'
STITCH = '#e3a54a'
COPPER = '#c9824a'


def path(f, pts, col, a, fill=True, width=4, close=True, dash=None):
    if a <= 0: return
    c = f.c; f.color(col, a)
    for i, (x, y) in enumerate(pts):
        (c.move_to if i == 0 else c.line_to)(x, y)
    if close: c.close_path()
    if fill: c.fill()
    else:
        c.set_line_width(width)
        if dash: c.set_dash(dash)
        c.stroke(); c.set_dash([])


def curve(f, p0, p1, p2, col, a, width=4, dash=None):
    """Courbe quadratique pointillée (coutures)."""
    if a <= 0: return
    pts = []
    for i in range(21):
        u = i / 20
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]
        pts.append((x, y))
    f.line(pts, col, a, width, dash)


def rivet(f, x, y, a, s=1.0, pop=1.0):
    if a <= 0: return
    f.circle(x, y, 11 * s * pop, COPPER, a)
    f.circle(x - 3 * s, y - 3 * s, 4 * s * pop, '#f0c89a', a)


def jeans(f, cx, top, s, a, hl=0.0, n_rivets=1.0, watch=True, tear=0.0):
    """Haut d'un jean vu de face. hl = halo doré sur la mini-poche, n_rivets 0..1 apparition des rivets.
    La mini-poche est sur la droite du porteur, donc à gauche à l'écran."""
    if a <= 0: return
    X = lambda x: cx + x * s
    Y = lambda y: top + y * s
    body = [(-280, 50), (280, 50), (305, 760), (40, 760), (0, 470), (-40, 760), (-305, 760)]
    path(f, [(X(x), Y(y)) for x, y in body], DENIM, a)
    f.rect(X(-285), Y(0), 570 * s, 58 * s, DENIM_D, a, 8 * s)
    # passants et bouton
    for bx in (-200, -60, 60, 200):
        f.rect(X(bx) - 9 * s, Y(-6), 18 * s, 70 * s, DENIM, a, 4 * s)
    f.circle(X(0), Y(29), 15 * s, '#b9c2c8', a)
    # braguette
    path(f, [(X(0), Y(60)), (X(55), Y(60)), (X(55), Y(330)), (X(20), Y(400))], STITCH, a * 0.9, False, 3 * s,
         close=False, dash=[10 * s, 7 * s])
    # couture de ceinture
    f.line([(X(-280), Y(64)), (X(280), Y(64))], STITCH, a * 0.8, 3 * s, [10 * s, 7 * s])
    for sg in (-1, 1):
        # ouverture de poche avant
        curve(f, (X(sg * 150), Y(62)), (X(sg * 170), Y(230)), (X(sg * 288), Y(260)), STITCH, a, 4 * s,
              [12 * s, 8 * s])
        curve(f, (X(sg * 150), Y(62)), (X(sg * 170), Y(230)), (X(sg * 288), Y(260)), DENIM_D, a, 2 * s)
    # mini-poche (droite du porteur = gauche de l'écran)
    if watch:
        x0, x1, y0, y1 = -265, -165, 92, 205
        if hl > 0:
            f.rect(X(x0 - 18), Y(y0 - 18), (x1 - x0 + 36) * s, (y1 - y0 + 36) * s, SPARK, a * 0.28 * hl, 14 * s)
        f.rect(X(x0), Y(y0), (x1 - x0) * s, (y1 - y0) * s, DENIM_D, a, 6 * s)
        path(f, [(X(x0 + 6), Y(y0 + 8)), (X(x0 + 6), Y(y1 - 6)), (X(x1 - 6), Y(y1 - 6)), (X(x1 - 6), Y(y0 + 8))],
             SPARK if hl > 0.5 else STITCH, a, False, 3 * s, close=False, dash=[9 * s, 6 * s])
        f.line([(X(x0), Y(y0)), (X(x1), Y(y0))], STITCH, a, 3 * s)
        k = ease(seg(n_rivets, 0.0, 0.5))
        rivet(f, X(x0 + 4), Y(y0 + 4), a * k, s); rivet(f, X(x1 - 4), Y(y0 + 4), a * k, s)
    k = ease(seg(n_rivets, 0.3, 1.0))
    for sg in (-1, 1):
        rivet(f, X(sg * 286), Y(258), a * k, s)
    # déchirure au coin de la poche
    if tear > 0:
        pts = [(286, 258), (262, 290), (284, 322), (258, 356), (280, 390)]
        n = max(2, int(2 + 3 * tear))
        f.line([(X(-x), Y(y)) for x, y in pts[:n]], RED, a * clamp(tear * 2), 7 * s)


def watch_icon(f, x, y, r, a, ang=0.0, chain=True):
    """Montre à gousset : boîtier doré, aiguilles, anneau et chaîne."""
    if a <= 0: return
    if chain:
        pts = [(x, y - r - 22)]
        for i in range(1, 9):
            pts.append((x - 18 * i, y - r - 22 - 22 * math.sin(i / 8 * math.pi) - 6 * i))
        f.line(pts, SPARK, a * 0.8, 5, [6, 6])
    f.circle(x, y - r - 14, 14, SPARK, a, 6)
    f.circle(x, y, r, SPARK, a)
    f.circle(x, y, r * 0.84, INK, a)
    for k in range(12):
        th = k / 12 * 2 * math.pi
        f.line([(x + r * 0.7 * math.sin(th), y - r * 0.7 * math.cos(th)),
                (x + r * 0.78 * math.sin(th), y - r * 0.78 * math.cos(th))], DEEP, a, 3)
    f.line([(x, y), (x + r * 0.42 * math.sin(ang / 12), y - r * 0.42 * math.cos(ang / 12))], DEEP, a, 6)
    f.line([(x, y), (x + r * 0.62 * math.sin(ang), y - r * 0.62 * math.cos(ang))], DEEP, a, 4)
    f.circle(x, y, 6, DEEP, a)


def phone(f, x, y, a, rot=0.0):
    if a <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(rot)
    f.rect(-60, -110, 120, 220, '#1b2a36', a, 18)
    f.rect(-52, -98, 104, 196, CAPITAL, a, 12)
    c.restore()


def back_pocket(f, cx, cy, s, a, rivet_a=1.0, cover=0.0):
    """Poche arrière (pentagone) avec rivets aux coins hauts, éventuellement recouverts."""
    if a <= 0: return
    w, h = 170 * s, 190 * s
    pts = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h * 0.25),
           (cx, cy + h / 2), (cx - w / 2, cy + h * 0.25)]
    path(f, pts, DENIM_D, a)
    path(f, pts, STITCH, a, False, 3 * s, dash=[9 * s, 6 * s])
    for sx in (-1, 1):
        x, y = cx + sx * (w / 2 - 8 * s), cy - h / 2 + 8 * s
        rivet(f, x, y, a * rivet_a * (1 - cover), s)
        if cover > 0:
            f.rect(x - 14 * s, y - 14 * s, 28 * s, 28 * s, DENIM_D, a * cover, 6 * s)
            f.line([(x - 10 * s, y - 6 * s), (x + 10 * s, y - 6 * s)], STITCH, a * cover, 3 * s)
            f.line([(x - 10 * s, y + 6 * s), (x + 10 * s, y + 6 * s)], STITCH, a * cover, 3 * s)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(110, 250, 860, 92, OCEAN, ha * 0.9, 46)
    f.text('À quoi sert la mini-poche ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : le jean est là dès la première image, la mini-poche clignote
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Sur ton jean,', 440, 100, 0.05, INK, t_out=o)
        words(f, 'une poche minuscule.', 560, 84, 0.5, SPARK, t_out=o)
        hl = 0.5 + 0.5 * math.sin(t * 6)
        jeans(f, W/2 + 60, 760 - 40 * (1 - ease(seg(t, 0, 0.6))), 1.15, fo * ease(seg(t, 0, 0.4)), hl)

    # S2 — enjeu (4–11.2) : rien n'y rentre
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Trop petite', 440, 100, 4.2, INK, t_out=o1)
            words(f, 'pour ton téléphone.', 560, 80, 4.7, INK, t_out=o1)
            # zoom sur la mini-poche, le téléphone descend puis rebondit
            jeans(f, W/2 + 380, 700, 2.2, g1, 0.6)
            p = seg(t, 5.2, 6.8)
            yy = 700 + 420 * ease(seg(p, 0, 0.5)) - 260 * ease(seg(p, 0.5, 1.0))
            phone(f, W/2 - 200, yy - 300, g1, 0.5 * seg(p, 0.5, 1.0))
            f.text('ça ne rentre pas', W/2, 1450, 52, RED, g1 * ease(seg(t, 6.2, 6.5)), DISPLAY, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Tu ne t’en sers jamais.', 440, 80, 7.9, INK, t_out=o2)
            words(f, 'Alors pourquoi', 570, 96, 8.6, INK, t_out=o2)
            words(f, 'est-elle là ?', 690, 96, 9.0, SPARK, t_out=o2)
            jeans(f, W/2 + 40, 860, 0.85, g2, ease(seg(t, 9.4, 9.8)))

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'À quoi sert', 820, 110, 11.1, INK, t_out=12.7)
        words(f, 'la mini-poche ?', 950, 100, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : 1873, poches déchirées, rivets, 4 poches
    if 13.5 <= t < 30.0:
        oa = 21.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '1873, Ouest américain.', 440, 80, 13.7, SPARK, t_out=oa)
            words(f, 'Mineurs, fermiers, cheminots.', 550, 60, 14.5, INK, t_out=oa)
            tear = seg(t, 15.8, 17.2) * (1 - seg(t, 18.4, 18.6))
            jeans(f, W/2 + 40, 690, 0.95, ga * ease(seg(t, 15.2, 15.6)), 0.0,
                  n_rivets=seg(t, 18.6, 19.6), watch=False, tear=tear)
            f.text('Leurs poches se déchirent.', W/2, 1480, 50, RED,
                   ga * ease(seg(t, 16.2, 16.5)) * (1 - seg(t, 18.3, 18.5)), DISPLAY, True)
            f.text('Un tailleur pose des rivets.', W/2, 1480, 50, INK,
                   ga * ease(seg(t, 18.6, 18.9)), DISPLAY, True)
            f.text('Jacob Davis, Reno', W/2, 1540, 32, MUTED, ga * ease(seg(t, 19.2, 19.5)), MONO, False)
        ob = 29.4
        gb = ease(seg(t, 21.6, 22.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Brevet avec Levi Strauss :', 440, 64, 21.7, INK, t_out=ob)
            words(f, 'le jean est né.', 535, 84, 22.4, SPARK, t_out=ob)
            f.text('n° 139 121, 20 mai 1873', W/2, 620, 34, MUTED, gb * ease(seg(t, 23.0, 23.3)), MONO, False)
            jeans(f, W/2 + 40, 700, 0.9, gb, hl=ease(seg(t, 26.6, 27.0)))
            # compteur de poches : chaque poche s'allume
            spots = [(W/2 + 40 - 0.9 * 215, 700 + 0.9 * 320, 23.6),
                     (W/2 + 40 + 0.9 * 215, 700 + 0.9 * 320, 24.4),
                     (W/2 + 40 + 0.9 * 360, 700 + 0.9 * 420, 25.2),
                     (W/2 + 40 - 0.9 * 215, 700 + 0.9 * 150, 26.4)]
            n = sum(1 for *_, ts in spots if t >= ts)
            for i, (x, y, ts) in enumerate(spots[:3]):
                p = ease(seg(t, ts, ts + 0.25))
                if p > 0:
                    f.circle(x, y, 44, SPARK, gb * p * 0.9)
                    f.text(str(i + 1), x, y + 16, 44, DEEP, gb * p, MONO, True)
            if n >= 3:
                f.text('derrière', W/2 + 40 + 0.9 * 360, 700 + 0.9 * 420 + 84, 30, MUTED,
                       gb * ease(seg(t, 25.2, 25.5)), MONO, False)
            p4 = ease(seg(t, 26.4, 26.7))
            if p4 > 0:
                x, y, _ = spots[3]
                f.line([(x - 76, y - 40), (x - 50, y - 20)], SPARK, gb * p4, 5)
                f.circle(x - 120, y - 40, 44, SPARK, gb * p4)
                f.text('4', x - 120, y - 24, 44, DEEP, gb * p4, MONO, True)
            big_center(f, f'{n} poches' if n != 1 else '1 poche', 1480, 70, SPARK if n == 4 else INK,
                       gb * ease(seg(t, 23.6, 23.9)), bump(t, 26.4, 0.15))

    # S5 — la réponse (30–36) : une poche à montre
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'La 4e, la plus petite :', 440, 66, 30.0, INK, t_out=o)
        big_center(f, 'une poche', 600, 120, INK, a, bump(t, 30.8, 0.12), DISPLAY)
        big_center(f, 'à montre.', 740, 140, SPARK, a, bump(t, 30.8, 0.18), DISPLAY)
        # la montre descend et se glisse dans la poche
        jeans(f, W/2 + 380, 1000, 1.7, a, 0.7, watch=True)
        d = ease(seg(t, 31.4, 33.0))
        mx, my = W/2 + 380 - 1.7 * 215, 1000 + 1.7 * 150
        watch_icon(f, mx, 960 + (my - 960) * d, 70, a * (1 - 0.6 * seg(t, 32.6, 33.0)), (t - 30) * 1.5, chain=True)
        f.text('pour la montre à gousset', W/2, 850, 44, MUTED, a * ease(seg(t, 33.4, 33.7)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : pas de veste au travail
    if 36.0 <= t < 48.4:
        words(f, 'Pourquoi là ?', 900, 130, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'En costume, la montre', 440, 70, 38.2, INK, t_out=oa)
            words(f, 'allait dans la veste.', 535, 70, 38.8, INK, t_out=oa)
            # veste schématique avec poche intérieure et montre
            p = ease(seg(t, 39.2, 39.6))
            cx = W/2
            path(f, [(cx - 230, 720), (cx - 60, 680), (cx, 860), (cx + 60, 680), (cx + 230, 720),
                     (cx + 250, 1260), (cx - 250, 1260)], CAPITAL, ga * p)
            path(f, [(cx - 60, 680), (cx, 860), (cx + 60, 680)], INK, ga * p * 0.9)
            f.rect(cx + 70, 900, 120, 26, DEEP, ga * p, 6)
            watch_icon(f, cx + 130, 870, 34, ga * p * ease(seg(t, 39.8, 40.2)), t * 1.5, chain=False)
            f.text('L’ouvrier, lui,', W/2, 1420, 54, INK, ga * ease(seg(t, 40.6, 40.9)), DISPLAY, True)
            f.text('travaille sans veste.', W/2, 1495, 54, SPARK, ga * ease(seg(t, 41.0, 41.3)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Alors la montre', 440, 90, 42.7, INK, t_out=ob)
            words(f, 'descend sur le jean.', 555, 80, 43.3, SPARK, t_out=ob)
            jeans(f, W/2 + 40, 700, 0.9, gb, 0.8)
            mx, my = W/2 + 40 - 0.9 * 215, 700 + 0.9 * 150
            watch_icon(f, mx, my - 40, 34, gb * ease(seg(t, 44.0, 44.3)), t * 1.5, chain=False)
            f.text('À l’abri, et sous la main.', W/2, 1480, 50, INK, gb * ease(seg(t, 45.2, 45.5)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : le jean garde la trace de son histoire
    if 48.0 <= t < 56.4:
        o1 = 52.2
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Tout ton jean', 440, 90, 48.1, INK, t_out=o1)
            words(f, 'raconte une histoire.', 550, 76, 48.7, SPARK, t_out=o1)
            back_pocket(f, W/2 + 130, 920, 1.4, g1 * ease(seg(t, 49.2, 49.5)))
            p = ease(seg(t, 49.8, 50.3))
            back_pocket(f, W/2 - 150, 920 - 30 * (1 - p), 1.4, g1 * p)
            big_center(f, '1901', 1260, 110, SPARK, g1 * p, bump(t, 49.8, 0.15))
            f.text('la 2e poche arrière arrive', W/2, 1360, 46, INK, g1 * ease(seg(t, 50.4, 50.7)), DISPLAY, True)
        g2 = ease(seg(t, 52.3, 52.6)) * (1 - seg(t, 55.9, 56.2))
        if g2 > 0:
            words(f, '1937 : rivets arrière cachés.', 440, 62, 52.4, INK, t_out=55.9)
            words(f, 'Ils rayaient les selles', 545, 66, 53.1, SPARK, t_out=55.9)
            words(f, 'et les meubles.', 630, 66, 53.5, SPARK, t_out=55.9)
            cov = ease(seg(t, 54.2, 55.0))
            back_pocket(f, W/2 - 150, 960, 1.4, g2, cover=cov)
            back_pocket(f, W/2 + 130, 960, 1.4, g2, cover=cov)
            # rayure sur une selle schématique
            k = seg(t, 52.9, 54.0) * (1 - cov)
            f.rect(250, 1250, 580, 90, '#7a4f33', g2, 40)
            f.line([(300, 1290), (300 + 460 * k, 1300)], INK, g2 * (k > 0) * (1 - cov), 4)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        jeans(f, W/2 + 40, 520, 0.68, a * 0.9, 0.5 + 0.5 * math.sin((t - 56) * 3))
        words(f, 'La montre est partie.', 1120, 60, 56.3, INK)
        words(f, 'Sa poche est restée.', 1205, 66, 57.8, SPARK)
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
    ev += [(18.6, clink())]
    ev += [(30.8, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
