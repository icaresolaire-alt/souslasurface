"""Comment un phare te dit son nom la nuit. Même structure que le pilote.

Sources :
- Rythmes et portées : DIRM Nord Atlantique - Manche Ouest, « Livret phares 2025 » (Créac'h : deux éclats blancs
  groupés toutes les 10 s, 31 milles ; Le Stiff : 2 éclats rouges, 20 s ; Ar-Men : 3 éclats blancs, 20 s ; Pierres
  Noires : rouge, 5 s ; Saint-Mathieu : 1 éclat blanc, 15 s ; Sein : 4 éclats blancs, 25 s), concordant avec
  ibiblio « Lighthouses of France: Western Finistère ». La Jument et Kéréon écartés (périodes divergentes).
  31 milles x 1,852 = 57,4 km.
- Code d'éclats par unité de temps pour identifier chaque phare : cordouan.culture.gouv.fr « Rotating lights » ;
  parks.ca.gov « Light Characteristics » ; NPS Cape Hatteras « The Fresnel Lens ».
- Lentille tournante, un faisceau par panneau, éclat quand le faisceau passe : US Lighthouse Society (T. Tag, « Lens
  Rotation ») ; parks.ca.gov « The Lens » (faisceaux comme des rayons de roue).
- Première lentille de Fresnel à Cordouan en juillet 1823 : cordouan.culture.gouv.fr, Guinness World Records (25 juillet) ;
  environ 80 % de la lumière utilisée : Guinness, The Pursuit of History, France Today.
- Rythmes sur les cartes marines et livres des feux : fiche 09a « Signalisation maritime » (mer.gouv.fr).
Écarts entre éclats d'un même groupe, lentilles et côte : schématiques. Les périodes sont en temps réel (PACE 1,3).
"""
import math
from lib import *
from kinetic import words, bump, big_center
from worldmap import WorldMap

TOTAL = 66.0
RT = 1.3         # la vidéo est ralentie de 30 % : RT s réelles par seconde de script
COVER = dict(tag='Mer', l1='Comment un phare', l2='te dit son nom la nuit')

SEA = '#0b1c2a'
WARM = '#fff3c9'
CREACH = ((0.0, 1.7), 10)
LIGHTS = [  # nom, lon, lat, écarts des éclats, période, couleur, position du nom (dx, dy, align), rythme
    ('Créac’h', -5.129, 48.459, (0, 1.7), 10, WARM, (-10, -44, 'center'), '2 éclats, 10 s'),
    ('Le Stiff', -5.057, 48.475, (0, 1.7), 20, RED, (34, 14, 'left'), '2 rouges, 20 s'),
    ('Saint-Mathieu', -4.771, 48.330, (0,), 15, WARM, (26, 68, 'center'), '1 éclat, 15 s'),
    ('Pierres Noires', -4.914, 48.311, (0,), 5, RED, (-30, 10, 'right'), '1 rouge, 5 s'),
    ('Sein', -4.867, 48.044, (0, 3, 6, 9), 25, WARM, (34, 20, 'left'), '4 éclats, 25 s'),
    ('Ar-Men', -4.998, 48.050, (0, 3, 6), 20, WARM, (-20, 62, 'center'), '3 éclats, 20 s'),
]


def pulse(tau, offs, period, w=0.35):
    """Intensité 0-1 du feu à l'instant réel tau."""
    if tau < 0: return 0.0
    u = tau % period; b = 0.0
    for o in offs:
        for d in (u - o - w, u - o - w - period):
            b = max(b, math.exp(-(d / (w * 0.55)) ** 2))
    return b


def glow(f, x, y, r, col, a):
    if a <= 0.01: return
    c = f.c; g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *hexc(col, a)); g.add_color_stop_rgba(0.18, *hexc(col, a * 0.5)); g.add_color_stop_rgba(1, *hexc(col, 0))
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def beam(f, x, y, ang, length, spread, a, col=WARM):
    if a <= 0.01: return
    c = f.c; g = cairo.RadialGradient(x, y, 0, x, y, length)
    g.add_color_stop_rgba(0, *hexc(col, a)); g.add_color_stop_rgba(1, *hexc(col, 0))
    c.set_source(g); c.move_to(x, y)
    c.line_to(x + length * math.cos(ang - spread), y + length * math.sin(ang - spread))
    c.line_to(x + length * math.cos(ang + spread), y + length * math.sin(ang + spread))
    c.close_path(); c.fill()


def waves(f, y0, y1, t, a, n=4):
    f.rect(0, y0, W, y1 - y0, SEA, a)
    for k in range(n):
        y = y0 + 40 + k * (y1 - y0 - 60) / n
        f.line([(60 + i * 24, y + 7 * math.sin(i * 0.6 + t * 2 + k * 1.7)) for i in range(41)], CAPITAL, a * 0.45, 4)


def tower(f, x, y, s, a):
    """Phare (base en y) ; renvoie le centre de la lanterne."""
    c = f.c
    def trap(y0, y1, w0, w1, col):
        f.color(col, a); c.move_to(x - w0*s, y - y0*s); c.line_to(x + w0*s, y - y0*s)
        c.line_to(x + w1*s, y - y1*s); c.line_to(x - w1*s, y - y1*s); c.close_path(); c.fill()
    wd = lambda h: 62 - 24 * h / 440
    f.color(CAPITAL, a); c.move_to(x - 190*s, y + 40*s); c.line_to(x - 110*s, y - 24*s); c.line_to(x + 100*s, y - 30*s)
    c.line_to(x + 200*s, y + 40*s); c.close_path(); c.fill()
    for i in range(4): trap(i*110, (i+1)*110, wd(i*110), wd((i+1)*110), INK if i % 2 == 0 else MUTED)
    f.rect(x - 56*s, y - 456*s, 112*s, 18*s, CAPITAL, a, 4)
    f.rect(x - 34*s, y - 526*s, 68*s, 70*s, OCEAN, a, 4)
    trap(526, 570, 44, 6, CAPITAL)
    return x, y - 491*s


def stopwatch(f, x, y, r, sec, a):
    f.rect(x - 14, y - r - 34, 28, 30, MUTED, a, 6)
    f.circle(x, y, r, OCEAN, a); f.circle(x, y, r, MUTED, a, 7)
    for k in range(10):
        q = -math.pi/2 + k * math.pi / 5
        f.line([(x + (r-24)*math.cos(q), y + (r-24)*math.sin(q)), (x + (r-10)*math.cos(q), y + (r-10)*math.sin(q))], MUTED, a, 5)
    q = -math.pi/2 + 2 * math.pi * min(sec, 10) / 10
    f.line([(x, y), (x + (r-34)*math.cos(q), y + (r-34)*math.sin(q))], SPARK, a, 9); f.circle(x, y, 12, SPARK, a)


def strip(f, y, offs, period, col, now, span, a, x0=130, w=820):
    """Frise du rythme : une barre par éclat, révélée jusqu'à now (s)."""
    f.rect(x0, y - 3, w, 6, LINE, a, 3)
    k = 0
    while k * period < span:
        for o in offs:
            u = k * period + o + 0.35
            if u <= min(now, span): f.rect(x0 + w * u / span - 8, y - 42, 16, 84, col, a, 8)
        k += 1
    if 0 < now < span: f.rect(x0 + w * now / span - 2, y - 56, 4, 112, INK, a * 0.6)


class Map(WorldMap):
    """Petite zone : la latitude est étirée pour garder les vraies proportions."""
    def xy(self, lon, lat):
        return self.x + (lon - self.lon0) * self.k, self.y + (self.lat1 - lat) * self.k / self.cos
MAP = Map(lon=(-5.42, -4.22), lat=(47.86, 48.68), x=60, y=600, w=960)
MAP.h = (MAP.lat1 - MAP.lat0) * MAP.k / MAP.cos * 0.9


def lens_top(f, x, y, rot, a, n=4):
    """Lentille vue de dessus : n panneaux, n faisceaux."""
    for i in range(n):
        beam(f, x, y, rot + i * 2 * math.pi / n, 620, 0.07, a * 0.9)
    f.circle(x, y, 92, OCEAN, a)
    for i in range(n):
        q = rot + i * 2 * math.pi / n; c = f.c
        f.color(INK, a); c.set_line_width(16); c.new_sub_path(); c.arc(x, y, 92, q - 0.6, q + 0.6); c.stroke()
    glow(f, x, y, 80, WARM, a); f.circle(x, y, 20, SPARK, a)


def fresnel(f, x, y, s, a, p):
    """Lentille à échelons, de face : œil central et anneaux."""
    for i in range(6, 0, -1):
        q = ease(seg(p, (i - 1) / 7, i / 7))
        f.circle(x, y, (40 + i * 34) * s, INK, a * q * (0.10 + 0.05 * (i % 2))); f.circle(x, y, (40 + i * 34) * s, INK, a * q * 0.75, 4)
    glow(f, x, y, 130 * s, WARM, a); f.circle(x, y, 40 * s, WARM, a)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    ha = ease(seg(t, 13.0, 13.5)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Comment le reconnaître ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4)
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        waves(f, 1330, 1640, t, fo)
        lx, ly = W/2, 1340 - 491
        for k in (0, 1):
            ang = t * 1.5 + 0.5 + k * math.pi
            beam(f, lx, ly, math.pi if math.cos(ang) < 0 else 0.0, 180 + 620 * abs(math.cos(ang)), 0.11, fo * 0.75)
        tower(f, W/2, 1340, 1.0, fo)
        glow(f, lx, ly, 150 + 170 * abs(math.sin(t * 1.5 + 0.5)), WARM, fo)
        words(f, 'La nuit, ce phare', 430, 92, 0.05, INK, t_out=o)
        words(f, 'te dit son nom.', 545, 108, 1.2, SPARK, t_out=o)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.2:
        o = 10.6
        g = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o, o + 0.3))
        waves(f, 1000, 1500, t, g, 5)
        words(f, 'Depuis la mer,', 470, 92, 4.2, INK, t_out=7.3)
        words(f, 'tu ne vois qu’un point.', 580, 80, 4.7, INK, t_out=7.3)
        words(f, 'Et il y en a d’autres.', 470, 84, 7.6, INK, t_out=o)
        words(f, 'Lequel est lequel ?', 580, 92, 8.8, RED, t_out=o)
        for i, (x, t0) in enumerate(((540, 4.6), (210, 7.6), (800, 7.9), (370, 8.2), (930, 8.5))):
            b = g * ease(seg(t, t0, t0 + 0.3)) * (0.7 + 0.3 * math.sin(t * 3 + i * 2))
            glow(f, x, 985, 95, WARM, b); f.circle(x, 985, 8, WARM, b)
            f.rect(x - 4, 1010, 8, 150, WARM, b * 0.18, 4)

    # S3 — la question (11–13.4)
    if 11.0 <= t < 13.6:
        words(f, 'Comment reconnaître', 840, 92, 11.1, INK, t_out=12.9)
        words(f, 'un phare la nuit ?', 970, 106, 11.6, SPARK, t_out=12.9)

    # S4a — la preuve : compter et chronométrer, en temps réel (13.5–23.4)
    if 13.4 <= t < 23.6:
        o = 23.1; t0 = 14.6
        g = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, o, o + 0.3))
        tau = (t - t0) * RT; sec = clamp(tau, 0, 10)
        words(f, 'Compte les éclats.', 450, 92, 13.6, INK, t_out=17.4)
        words(f, 'Puis le temps', 440, 84, 17.7, INK, t_out=o)
        words(f, 'avant qu’ils reviennent.', 545, 78, 18.1, INK, t_out=o)
        f.rect(60, 620, 960, 430, SEA, g, 30)
        b = pulse(tau, *CREACH)
        f.circle(W/2, 830, 7, MUTED, g * 0.7); glow(f, W/2, 830, 200, WARM, g * b); f.circle(W/2, 830, 7 + 14 * b, WARM, g * b)
        n = sum(tau >= x + 0.3 for x in CREACH[0])
        f.text(f'{n} éclat' + ('s' if n > 1 else ''), W/2, 1010, 60, SPARK, g * ease(seg(tau, 0.3, 0.6)), DISPLAY, True)
        stopwatch(f, 300, 1300, 130, sec, g)
        c = f.c; c.save(); c.translate(715, 1300); s = bump(t, t0 + 10/RT, 0.14); c.scale(s, s)
        f.text(f'{int(sec)} s', 0, 0, 150, SPARK if tau >= 10 else INK, g, MONO, True, 'center', 'middle'); c.restore()
        f.text('en temps réel', 715, 1440, 36, MUTED, g, MONO, False)

    # S4b — trois phares voisins, trois rythmes (23.4–30)
    if 23.3 <= t < 30.0:
        o = 29.4; g = ease(seg(t, 23.5, 23.9)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Trois phares voisins.', 450, 80, 23.5, INK, t_out=o)
        words(f, 'Trois rythmes.', 555, 92, 24.1, SPARK, t_out=o)
        now = 20.5 * ease_io(seg(t, 24.4, 27.4))
        for i, (l1, offs, per, col) in enumerate((('Phare A', (0, 1.7), 10, WARM), ('Phare B', (0, 3, 6), 20, WARM), ('Phare C', (0,), 5, RED))):
            y = 800 + i * 240
            f.text(l1, 130, y - 70, 44, MUTED, g, DISPLAY, True, 'left')
            strip(f, y, offs, per, col, now, 20, g)
        f.text('20 secondes', W/2, 1420, 40, MUTED, g, MONO, False)

    # S5 — la réponse (30–35.6)
    if 29.9 <= t < 35.8:
        o = 35.2; a = ease(seg(t, 30.9, 31.2)) * (1 - seg(t, o, o + 0.3))
        g5 = ease(seg(t, 30.0, 30.3)) * (1 - seg(t, o, o + 0.3))
        glow(f, W/2, 860, 520, WARM, g5 * 0.30 * pulse((t - 31.0) * RT, (0, 1.7), 10))
        words(f, '2 éclats, 10 secondes :', 560, 80, 30.0, INK, t_out=o)
        big_center(f, 'Créac’h', 880, 220, SPARK, a, bump(t, 31.0, 0.16) * (1 + 0.01 * math.sin(t * 4)), DISPLAY)
        words(f, 'Île d’Ouessant, Bretagne.', 1040, 66, 31.9, INK, t_out=o)
        f.text('portée : 31 milles, environ 57 km', W/2, 1170, 44, MUTED, a * ease(seg(t, 32.8, 33.1)))

    # S6 — le retournement (35.6–48.2)
    if 35.6 <= t < 48.4:
        words(f, 'Le secret ?', 900, 130, 35.7, SPARK, t_out=37.5)
        oa = 43.2; g = ease(seg(t, 37.8, 38.2)) * (1 - seg(t, oa, oa + 0.3))
        if g > 0:
            words(f, 'La lampe ne clignote pas.', 430, 74, 37.9, INK, t_out=oa)
            words(f, 'C’est la lentille qui tourne.', 530, 70, 39.4, SPARK, t_out=oa)
            rot = (t - 37.8) * 1.15; y = 920
            c = f.c; c.save(); c.rectangle(40, 580, 1000, 960); c.clip()
            lens_top(f, W/2, y, rot, g)
            c.restore()
            # ce que voit le bateau, en bas
            d = min(abs((rot + i * math.pi/2 - math.pi/2 + math.pi) % (2*math.pi) - math.pi) for i in range(4))
            hit = math.exp(-(d / 0.13) ** 2)
            bx, by = W/2, 1400
            glow(f, bx, by - 20, 210, WARM, g * hit)
            f.color(INK, g); c.move_to(bx - 80, by); c.line_to(bx + 80, by); c.line_to(bx + 52, by + 46); c.line_to(bx - 52, by + 46); c.close_path(); c.fill()
            f.rect(bx - 22, by - 42, 50, 42, MUTED, g, 6)
            f.text('un faisceau passe = un éclat', W/2, 1520, 44, INK, g * ease(seg(t, 40.4, 40.7)))
        ob = 47.8; g = ease(seg(t, 43.4, 43.8)) * (1 - seg(t, ob, ob + 0.3))
        if g > 0:
            words(f, 'La lentille de Fresnel.', 450, 82, 43.5, INK, t_out=ob)
            words(f, 'Cordouan, 1823.', 555, 82, 44.1, SPARK, t_out=ob)
            fresnel(f, W/2, 930, 1.05 + 0.02 * math.sin(t * 3), g, seg(t, 43.6, 45.2))
            f.text('environ 80 %', W/2, 1350, 100, SPARK, g * ease(seg(t, 45.2, 45.5)), MONO, True)
            f.text('de la lumière utilisée', W/2, 1435, 50, INK, g * ease(seg(t, 45.5, 45.8)))

    # S7 — l'escalade (48–56.2) : la carte
    if 48.0 <= t < 56.4:
        o = 55.9; g = ease(seg(t, 48.1, 48.5)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Pointe de la Bretagne :', 400, 78, 48.1, INK, t_out=o)
        words(f, '6 phares, 6 rythmes.', 505, 88, 48.8, SPARK, t_out=o)
        f.rect(MAP.x, MAP.y, MAP.w, MAP.h, SEA, g, 0)
        MAP.draw(f, g)
        c = f.c                       # îles absentes du tracé 1:50m : Ouessant et Sein, schématiques
        for lo, la, rx, ry in ((-5.095, 48.458, 50, 22), (-4.852, 48.037, 16, 7)):
            x, y = MAP.xy(lo, la); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
            f.color('#1d3b50', g); c.fill()
        f.color('#1d3b50', g)          # pointe Saint-Mathieu, rabotée par le tracé simplifié
        for k, q in enumerate(((-4.775, 48.326), (-4.70, 48.326), (-4.70, 48.37), (-4.75, 48.40))):
            (c.move_to if k == 0 else c.line_to)(*MAP.xy(*q))
        c.close_path(); c.fill()
        f.text('Ouessant', *MAP.xy(-5.15, 48.405), 30, MUTED, g); f.text('Brest', *MAP.xy(-4.40, 48.40), 34, MUTED, g)
        for i, (nm, lo, la, offs, per, col, (dx, dy, al), ry) in enumerate(LIGHTS):
            a = g * ease(seg(t, 49.0 + i * 0.25, 49.3 + i * 0.25)); x, y = MAP.xy(lo, la)
            b = pulse((t - 49.2 - i * 0.25) * RT, offs, per)
            glow(f, x, y, 110, col, a * b); f.circle(x, y, 10 + 5 * b, col, a * (0.6 + 0.4 * b))
            up = dy < -30
            f.text(nm, x + dx, y + dy - (30 if up else 0), 36, INK, a, DISPLAY, True, al)
            f.text(ry, x + dx, y + dy + (6 if up else 38), 30, col, a, DISPLAY, True, al)
        words(f, 'Le code est noté sur la carte marine.', 1540, 48, 52.2, INK, t_out=o)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.5))
        b = pulse((t - 56.6) * RT, (0, 1.7), 10)
        glow(f, W/2, 540, 60 + 240 * b, WARM, a * (0.35 + 0.65 * b)); f.circle(W/2, 540, 12 + 10 * b, WARM, a)
        words(f, 'Un phare ne fait pas qu’éclairer.', 800, 60, 56.3, INK)
        words(f, 'Il dit son nom.', 920, 96, 57.8, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1080, 600, 150, OCEAN, a, 28)
        f.rect(240, 1080, 600, 150, SPARK, a * 0.25 * (0.5 + 0.5 * math.sin((t - 60) * 3)), 28)
        f.text('Abonne-toi.', W/2, 1175, 62, INK, a)


def sfx_events():
    from sound import pop, whoosh, ding, clink, rise
    ev = [(0.1, rise(1.3, 300, 900, 0.07))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.9, 29.6, 47.9, 55.9)]
    ev += [(11.1, pop(520)), (14.85, ding(880, amp=0.18)), (16.15, ding(880, amp=0.18)), (22.3, clink(1900))]
    ev += [(31.0, ding(1046, amp=0.28)), (35.7, pop(300, 0.15)), (45.2, clink(1700))]
    ev += [(57.8, pop(550)), (60.0, ding(784, amp=0.22))]
    return ev
