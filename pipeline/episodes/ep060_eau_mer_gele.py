"""Pourquoi l'eau de mer gèle à environ -1,9 °C (et pas à 0 °C). Même structure que le pilote.

Sources :
- Eau douce 0 °C, eau de mer « about 28.4 degrees Fahrenheit (-1.9 degrees Celsius), because of the salt in it » ;
  la glace de mer « contains very little salt because only the water part freezes » : NOAA Ocean Service,
  « Can the ocean freeze? » (oceanservice.noaa.gov/facts/oceanfreeze.html).
- Point de congélation qui baisse avec la salinité (-0,28 °C par 5 PSU, -1,8 °C à 32 PSU), sel expulsé par les
  cristaux, glace pluriannuelle « much fresher », eau salée plus dense qui coule : NSIDC « Science of sea ice ».
  OMM « Sea ice » (environ -1,8 °C ; « brine rejection » qui forme de l'eau dense et froide, Atlantique Nord et
  Antarctique, « supports global ocean circulation »). À l'écran : « vers -1,9 °C » pour 35 g/kg (NOAA),
  cohérent avec -1,8 °C à 32 g/kg (NSIDC).
- 35 g de sel par kg d'eau de mer (35 ‰ = g/kg) : NOAA Ocean Service « Please pass the salt » ; salinité moyenne
  34,7 ‰ : meereisportal.de (AWI).
- Seuls les molécules d'eau forment le cristal, le sel reste dans l'eau liquide : NOAA « Please pass the salt » ;
  LibreTexts (Segar, Introduction to Ocean Sciences, 5.9) ; Britannica « Seawater ».
- Salinités de la glace : 10-15 ‰ glace neuve, 5-8 ‰ glace de première année, 0,1-3 ‰ glace pluriannuelle :
  NASA MODIS Snow and Ice (d'après Weeks 1981) ; NSIDC (glace pluriannuelle « containing very little salt »).
- Eau froide et salée très dense qui coule jusqu'aux grands fonds (eau antarctique de fond), circulation
  thermohaline : Britannica « Density of seawater and pressure » ; NSIDC (polynies, « bottom waters ») ; OMM.
"""
import math, random
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep059 précédent).
COVER = dict(tag='Mer', l1='Pourquoi la\u00a0mer', l2='ne gèle pas à\u00a00\u00a0°C')

ICE = '#cfe6f2'
WATER = '#1d4a66'

rng = random.Random(60)
SALT = [(rng.random(), rng.random(), rng.random() * 6.28) for _ in range(46)]
MOL = [(rng.random(), rng.random(), rng.random() * 6.28) for _ in range(60)]


def fmt_t(v):
    s = f'{v:+.1f}'.replace('.', ',').replace('+0,0', '0').replace('-0,0', '0')
    return s.replace('+', '+') + ' °C'


def thermo(f, a, temp, x, top, bot, lo=-3.0, hi=5.0, label=True, size=1.0):
    """Thermomètre vertical. temp en °C."""
    if a <= 0: return
    w = 46 * size
    f.rect(x - w / 2, top, w, bot - top, LINE, a, w / 2)
    yv = lambda v: lerp(bot, top, (v - lo) / (hi - lo))
    col = SPARK if temp < 0 else INK
    f.rect(x - w / 2 + 9, yv(temp), w - 18, bot - yv(temp), col, a, (w - 18) / 2)
    f.circle(x, bot + 20 * size, 42 * size, col, a)
    y0 = yv(0)
    f.line([(x - w / 2 - 22, y0), (x + w / 2 + 22, y0)], MUTED, a, 4)
    f.text('0', x - w / 2 - 34, y0 + 12, 34 * size, MUTED, a, MONO, True, align='right')
    if label:
        f.text(fmt_t(temp), x + w / 2 + 36, yv(temp) + 16, 52 * size, col, a, MONO, True, align='left')


def waves(f, a, t, x0, y0, w, h, col=WATER, ice=0.0):
    """Bassin d'eau avec vagues qui bougent ; ice = épaisseur relative de glace en surface."""
    if a <= 0: return
    f.rect(x0, y0, w, h, col, a * 0.9, 20)
    for k in range(3):
        pts = []
        for i in range(41):
            xx = x0 + 20 + (w - 40) * i / 40
            yy = y0 + 40 + k * 60 + 10 * math.sin(i * 0.6 + t * 3 + k)
            pts.append((xx, yy))
        f.line(pts, INK, a * 0.35 * (1 - ice), 4)
    if ice > 0:
        f.rect(x0, y0, w, h * 0.28 * ice, ICE, a * 0.95, 20)


def beaker(f, a, t, t0, n_salt, x0=290, y0=720, w=500, h=520):
    if a <= 0: return
    f.rect(x0, y0 + 60, w, h - 60, WATER, a * 0.9, 18)
    f.line([(x0, y0), (x0, y0 + h), (x0 + w, y0 + h), (x0 + w, y0)], INK, a * 0.7, 6)
    for i in range(n_salt):
        sx, sy, ph = SALT[i]
        ts = t0 + 0.07 * i
        p = ease(seg(t, ts, ts + 0.6))
        if p <= 0: continue
        x = x0 + 30 + sx * (w - 60) + 6 * math.sin(t * 2 + ph)
        y = lerp(y0 - 60, y0 + 100 + sy * (h - 140), p)
        f.circle(x, y, 9, SPARK, a * p)


def molecules(f, a, t, order, salt, x0=190, y0=700, w=700, h=520, cols=10, rows=6):
    """Molécules d'eau qui se rangent en cristal (order 0→1). salt : 0→1, le sel s'intercale et casse l'ordre."""
    if a <= 0: return
    f.rect(x0 - 20, y0 - 20, w + 40, h + 40, OCEAN, a * 0.9, 24)
    cw, ch = w / (cols - 1), h / (rows - 1)
    blocked = []
    nsalt = int(round(10 * salt))
    for k in range(nsalt):
        sx, sy, ph = SALT[k]
        blocked.append((x0 + (0.5 + int(sx * (cols - 1))) * cw - cw / 2 + cw * 0.5,
                        y0 + (0.5 + int(sy * (rows - 1))) * ch - ch / 2 + ch * 0.5))
    for i in range(cols * rows):
        gx, gy = i % cols, i // cols
        lx, ly = x0 + gx * cw + (cw / 2 if gy % 2 else 0) * 0.0, y0 + gy * ch
        mx, my, ph = MOL[i % len(MOL)]
        rx = x0 + mx * w + 18 * math.sin(t * 2.3 + ph)
        ry = y0 + my * h + 18 * math.cos(t * 1.9 + ph)
        o = order
        for bx, by in blocked:
            if abs(bx - lx) < cw * 1.6 and abs(by - ly) < ch * 1.6:
                o = order * 0.15
        x = lerp(rx, lx, o) + (1 - o) * 0
        y = lerp(ry, ly, o)
        f.circle(x, y, 17, ICE, a * 0.9)
    for k, (bx, by) in enumerate(blocked):
        f.circle(bx + 8 * math.sin(t * 3 + k), by, 14, SPARK, a)


def ice_column(f, a, t, t0, x0=240, y0=640, w=600, h=640, dur=3.2):
    """Colonne d'eau : la glace pousse en haut et chasse les grains de sel vers le bas."""
    if a <= 0: return
    p = ease_io(seg(t, t0, t0 + dur))
    f.rect(x0, y0, w, h, WATER, a * 0.9, 20)
    front = y0 + h * 0.45 * p
    if p > 0:
        f.rect(x0, y0, w, front - y0, ICE, a * 0.95, 20)
    for i, (sx, sy, ph) in enumerate(SALT[:40]):
        x = x0 + 25 + sx * (w - 50)
        y = y0 + 25 + sy * (h - 50)
        if y < front + 18:
            # poussé sous le front de glace, en se tassant
            y = front + 18 + (y - y0) / (h) * 60
        f.circle(x + 5 * math.sin(t * 2 + ph), y, 9, SPARK, a)
    return front


def stamp_bar(f, a, label, val_txt, frac, y, col, t, ts):
    p = ease(seg(t, ts, ts + 0.6))
    ra = a * ease(seg(t, ts, ts + 0.25))
    if ra <= 0: return
    f.text(label, 140, y - 18, 42, INK, ra, DISPLAY, True, align='left')
    f.rect(140, y, 800, 70, LINE, ra * 0.8, 14)
    f.rect(140, y, max(800 * frac * p, 16), 70, col, ra, 14)
    f.text(val_txt, 940, y - 18, 40, INK if col == CAPITAL else col, ra, MONO, True, align='right')


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('À combien de degrés gèle la mer ?', W/2, 296, 40, SPARK, ha)

    # S1 — accroche (0–4) : le thermomètre descend dès la première image, la mer reste liquide
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'La mer ne gèle pas', 430, 88, 0.05, INK, t_out=o)
        words(f, 'à 0 °C.', 545, 100, 0.5, SPARK, t_out=o)
        temp = lerp(3.0, -1.0, ease_io(seg(t, 0.0, 3.2)))
        thermo(f, fo, temp, 230, 700, 1180, label=False)
        f.text(fmt_t(temp), 230, 1330, 56, SPARK if temp < 0 else INK, fo, MONO, True)
        waves(f, fo, t, 380, 760, 560, 440)
        f.text('Toujours liquide.', 660, 1330, 50, RED, fo * ease(seg(t, 2.4, 2.7)), DISPLAY, True)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Un lac, lui,', 430, 88, 4.2, INK, t_out=o1)
            words(f, 'gèle à 0 °C.', 540, 88, 4.6, SPARK, t_out=o1)
            temp = lerp(2.0, 0.0, ease_io(seg(t, 4.6, 5.8)))
            thermo(f, g1, temp, 230, 700, 1180, label=False)
            waves(f, g1, t, 380, 760, 560, 440, ice=ease(seg(t, 5.8, 6.8)))
            f.text('Glace.', 660, 1330, 56, ICE, g1 * ease(seg(t, 6.4, 6.7)), DISPLAY, True)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'La mer à -1 °C ?', 430, 88, 7.9, INK, t_out=o2)
            words(f, 'Pas un glaçon.', 540, 88, 8.3, RED, t_out=o2)
            thermo(f, g2, -1.0, 230, 700, 1180, label=False)
            waves(f, g2, t, 380, 760, 560, 440)
            f.text('-1 °C', 230, 1330, 56, SPARK, g2, MONO, True)
            f.text('L’eau bouge encore.', 660, 1330, 48, INK, g2 * ease(seg(t, 9.0, 9.3)), DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'À combien de degrés', 820, 96, 11.0, INK, t_out=12.5)
        words(f, 'gèle la mer ?', 950, 104, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : 35 g de sel par kilo (13.6–20.8)
        oa = 20.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Dans 1 kg d’eau de mer,', 430, 76, 13.6, INK, t_out=oa)
            words(f, 'il y a du sel.', 540, 80, 14.0, SPARK, t_out=oa)
            beaker(f, ga, t, 14.6, 40)
            n = int(35 * ease_io(seg(t, 14.6, 17.6)))
            f.text(f'{n} g', W/2, 1400, 110, SPARK, ga * ease(seg(t, 14.6, 14.9)), MONO, True)
            f.text('de sel par kilo', W/2, 1500, 46, MUTED, ga * ease(seg(t, 17.8, 18.1)), DISPLAY, True)
        # B : le sel gêne le cristal (21.0–29.6)
        ob = 29.4
        gb = ease(seg(t, 20.9, 21.3)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Pour geler, l’eau', 430, 80, 21.0, INK, t_out=25.4)
            words(f, 'doit se ranger en cristal.', 540, 70, 21.4, SPARK, t_out=25.4)
            words(f, 'Mais le sel', 430, 80, 25.6, INK, t_out=ob)
            words(f, 'se met en travers.', 540, 80, 26.0, RED, t_out=ob)
            order = ease_io(seg(t, 22.2, 24.4))
            salt = ease(seg(t, 25.8, 27.0))
            molecules(f, gb, t, order, salt)
            f.text('Eau pure : tout s’aligne.', W/2, 1400, 48, INK,
                   gb * ease(seg(t, 23.6, 23.9)) * (1 - seg(t, 25.3, 25.6)), DISPLAY, True)
            f.text('Il faut plus de froid.', W/2, 1400, 52, SPARK, gb * ease(seg(t, 27.4, 27.7)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'La mer gèle vers', 560, 80, 30.0, INK, t_out=o)
        big_center(f, '-1,9°C', 900, 190, SPARK, a, bump(t, 31.0, 0.18), font=MONO)
        f.text('pour 35 g de sel par kilo', W/2, 1040, 44, MUTED, a * ease(seg(t, 31.8, 32.1)), DISPLAY, True)
        f.rect(240, 1200, 600, 120, OCEAN, a * ease(seg(t, 33.0, 33.3)) * 0.9, 28)
        f.text('Eau douce : 0 °C', W/2, 1278, 50, INK, a * ease(seg(t, 33.2, 33.5)), MONO, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 120, 36.1, SPARK, t_out=37.9)
        # A : la glace chasse le sel (38.1–42.4)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'En se formant,', 430, 80, 38.2, INK, t_out=oa)
            words(f, 'la glace chasse le sel.', 540, 72, 38.6, SPARK, t_out=oa)
            ice_column(f, ga, t, 39.0, y0=660, h=620)
            f.text('glace', 540, 760, 48, DEEP, ga * ease(seg(t, 40.2, 40.5)), DISPLAY, True)
            f.text('L’eau dessous devient plus salée.', W/2, 1400, 46, INK,
                   ga * ease(seg(t, 40.6, 40.9)), DISPLAY, True)
        # B : la banquise presque douce (42.6–47.9)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Résultat : la banquise', 430, 76, 42.7, INK, t_out=ob)
            words(f, 'est presque douce.', 540, 80, 43.1, SPARK, t_out=ob)
            f.text('sel, en grammes par kilo', W/2, 680, 38, MUTED, gb * ease(seg(t, 43.5, 43.8)), DISPLAY, True)
            stamp_bar(f, gb, 'Eau de mer', '35', 1.0, 820, CAPITAL, t, 43.8)
            stamp_bar(f, gb, 'Glace neuve', '10 à 15', 12.5 / 35, 1020, ICE, t, 44.6)
            stamp_bar(f, gb, 'Vieille banquise', 'moins de 3', 2.0 / 35, 1220, SPARK, t, 45.4)

    # S7 — l'escalade (48–56.4)
    if 48.0 <= t < 56.4:
        o1 = 52.4
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Ce sel chassé', 430, 84, 48.1, INK, t_out=o1)
            words(f, 'alourdit l’eau.', 540, 84, 48.5, SPARK, t_out=o1)
            x0, y0, w, h = 190, 660, 700, 680
            f.rect(x0, y0, w, h, WATER, g1 * 0.9, 20)
            f.rect(x0, y0, w, 90, ICE, g1 * 0.95, 20)
            # panache d'eau salée et froide qui descend
            p = ease_io(seg(t, 49.0, 51.6))
            for k in range(16):
                ts = 49.0 + 0.12 * k
                q = ease(seg(t, ts, ts + 1.6))
                if q <= 0: continue
                xx = W/2 + 110 * math.sin(k * 1.7) * (0.3 + 0.7 * q)
                yy = lerp(y0 + 110, y0 + h - 40, q)
                f.circle(xx, yy, 12, SPARK, g1 * (0.4 + 0.6 * q))
            f.line([(W/2 + 230, y0 + 140), (W/2 + 230, y0 + 140 + (h - 220) * p)], SPARK, g1, 6)
            if p > 0.95:
                f.line([(W/2 + 210, y0 + h - 100), (W/2 + 230, y0 + h - 75), (W/2 + 250, y0 + h - 100)],
                       SPARK, g1, 6)
            f.text('Elle coule jusqu’au fond.', W/2, 1450, 50, INK, g1 * ease(seg(t, 50.6, 50.9)), DISPLAY, True)
        o2 = 55.9
        g2 = ease(seg(t, 52.6, 52.9)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Près des pôles,', 430, 84, 52.7, INK, t_out=o2)
            words(f, 'ça fait tourner les océans.', 540, 66, 53.1, SPARK, t_out=o2)
            # boucle de circulation : surface → fond → retour
            cx, cy, rx, ry = W/2, 1010, 360, 230
            f.rect(cx - rx - 40, cy - ry - 40, 2 * rx + 80, 2 * ry + 80, OCEAN, g2 * 0.9, 30)
            f.text('surface', cx, cy - ry + 10, 36, MUTED, g2, DISPLAY, True)
            f.text('fond', cx, cy + ry + 2, 36, MUTED, g2, DISPLAY, True)
            pts = [(cx + rx * math.cos(u / 60 * 6.283), cy + ry * 0.8 * math.sin(u / 60 * 6.283)) for u in range(61)]
            f.line(pts, LINE, g2, 8)
            for k in range(10):
                u = (k / 10 + (t - 52.6) * 0.18) % 1.0
                ang = u * 6.283
                px, py = cx + rx * math.cos(ang), cy + ry * 0.8 * math.sin(ang)
                hot = math.sin(ang) > 0
                f.circle(px, py, 16, SPARK if hot else INK, g2 * ease(seg(t, 53.2, 53.6)))
            f.text('Un tapis roulant géant.', W/2, 1450, 50, INK, g2 * ease(seg(t, 54.4, 54.7)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        thermo(f, a, lerp(1.0, -1.9, ease_io(seg(t, 56.1, 57.6))), W/2 - 20, 520, 860, label=False, size=0.8)
        words(f, 'La mer gèle plus tard', 1030, 70, 56.3, INK)
        words(f, 'car le sel refuse la glace.', 1120, 62, 57.8, SPARK)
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
    ev += [(31.0, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(39.0, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
