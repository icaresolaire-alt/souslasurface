"""Pourquoi la mer monte et descend deux fois par jour. Même structure que le pilote.

Sources :
- NOAA Ocean Service, « How frequent are tides? » (oceanservice.noaa.gov/facts/tidefrequency.html) : « two low
  tides and two high tides every lunar day, or 24 hours and 50 minutes » ; bourrelet opposé à la Lune.
- NOAA Ocean Service, Tides tutorial « The Lunar Day » (tides05_lunarday) : « High tides occur 12 hours and
  25 minutes apart » ; la Terre doit tourner 50 minutes de plus pour rattraper la Lune.
- NOAA Ocean Service, Tides tutorial « What Causes Tides? » (tides02_cause) : attraction plus forte du côté
  proche de la Lune, plus faible du côté opposé ; deux bourrelets.
- timeanddate.com « What Causes Tides? » : forces de marée qui « squeeze » les océans, deux bourrelets opposés.
- DREAL Normandie, fiche « Baie du Mont-Saint-Michel » (2020) : « 15 mètres de marnage » ; CNES Géoimage
  « Baie du Mont-Saint-Michel » : « il atteint jusqu'à 15 m en périodes de vives eaux » ; office de tourisme du
  Mont-Saint-Michel : « up to 15 metres between low and high tide ».
Calculs : 24 h 50 ÷ 2 = 12 h 25. 15 m ≈ immeuble de 5 étages (environ 3 m par étage, ordre de grandeur).
Terre, bourrelets et flèches de force schématiques (déformation très exagérée).
"""
import math
from lib import *
from kinetic import words, bump, big_center
from worldmap import WorldMap

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro.
COVER = dict(tag='Mer', l1='Pourquoi la mer', l2='monte deux fois par jour')

MAP = WorldMap(lon=(-7.5, 4.5), lat=(46.6, 51.2), x=60, y=560, w=960)
MSM = (-1.511, 48.636)
LUNAR_MIN = 24 * 60 + 50


def ellipse(f, cx, cy, a, b, col, al, rot=0.0):
    if al <= 0: return
    c = f.c; c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(a, b)
    c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    f.color(col, al); c.fill()


def earth(f, cx, cy, r, al, stretch=1.0, one_side=False, obs=None):
    """Terre vue du pôle Nord, Lune à droite. stretch : 0 = pas de bourrelet, 1 = deux bourrelets."""
    if al <= 0: return
    if one_side:
        ellipse(f, cx + r * 0.22 * stretch, cy, r * (1 + 0.22 * stretch), r * 1.06, OCEAN_W, al)
    else:
        ellipse(f, cx, cy, r * (1 + 0.42 * stretch), r * 1.06, OCEAN_W, al)
    f.circle(cx, cy, r, LAND_E, al)
    f.circle(cx, cy, r, COAST_E, al * 0.9, 3)
    if obs is not None:
        x = cx + r * 0.86 * math.cos(obs); y = cy - r * 0.86 * math.sin(obs)
        f.circle(x, y, 16, SPARK, al)


OCEAN_W = '#2f6f8f'
LAND_E = '#1d3b50'
COAST_E = '#2c5068'


def moon(f, x, y, r, al):
    if al <= 0: return
    f.circle(x, y, r, '#d9dccf', al)
    f.circle(x - r * 0.3, y - r * 0.2, r * 0.22, '#b9bcb0', al)
    f.circle(x + r * 0.25, y + r * 0.3, r * 0.15, '#b9bcb0', al)


def level_bar(f, x, y, w, h, lvl, al):
    """Jauge d'eau : lvl entre -1 (basse) et 1 (haute)."""
    f.rect(x, y, w, h, LINE, al * 0.9, 14)
    hh = h * (0.5 + 0.42 * lvl)
    f.rect(x, y + h - hh, w, hh, OCEAN_W, al, 14)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 250, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi deux marées ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : le niveau monte et descend deux fois
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'La mer monte', 420, 96, 0.05, INK, t_out=o)
        words(f, 'deux fois par jour.', 540, 96, 0.5, SPARK, t_out=o)
        lvl = -math.cos(2 * math.pi * 2 * seg(t, 0.0, 3.8))
        level_bar(f, 340, 760, 400, 620, lvl, fo * ease(seg(t, 0.0, 0.3)))
        f.text('HAUTE' if lvl > 0.6 else ('BASSE' if lvl < -0.6 else ''), W/2, 1470, 52,
               SPARK if lvl > 0 else MUTED, fo, MONO, True)

    # S2 — enjeu (4–11.2) : l'intuition, une seule bosse
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Le coupable :', 430, 80, 4.2, INK, t_out=o1)
            words(f, 'la Lune.', 540, 96, 4.6, SPARK, t_out=o1)
            st = ease(seg(t, 5.4, 6.6))
            earth(f, 430, 980, 170, g1, st, one_side=True)
            moon(f, 900, 980, 52, g1 * ease(seg(t, 4.8, 5.2)))
            f.text('elle attire l’eau', W/2, 1320, 56, INK, g1 * ease(seg(t, 6.0, 6.3)), DISPLAY, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Elle passe une fois', 440, 80, 7.9, INK, t_out=o2)
            words(f, 'par jour.', 540, 80, 8.3, INK, t_out=o2)
            f.text('Logique :', W/2, 820, 64, MUTED, g2 * ease(seg(t, 8.9, 9.2)), DISPLAY, True)
            big_center(f, '1', 1080, 240, SPARK, g2 * ease(seg(t, 9.3, 9.6)), bump(t, 9.3, 0.15))
            f.text('marée par jour', W/2, 1200, 60, INK, g2 * ease(seg(t, 9.5, 9.8)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Alors pourquoi', 820, 96, 11.1, INK, t_out=12.7)
        words(f, 'deux marées ?', 950, 96, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : le port tourne avec la Terre et traverse deux bosses
    if 13.5 <= t < 30.0:
        o = 29.4
        g = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, o, o + 0.3))
        p = seg(t, 15.0, 27.4)
        theta = math.pi / 2 + 2 * math.pi * p    # départ à marée basse, un tour complet en 24 h 50
        lvl = math.cos(2 * theta)
        mins = int(LUNAR_MIN * p)
        f.text(f'{mins // 60} h {mins % 60:02d}', 300, 470, 72, INK, g, MONO, True)
        f.text('écoulées', 300, 515, 32, MUTED, g, DISPLAY, False)
        highs = (p >= 0.25) + (p >= 0.75)
        f.text(f'{highs}', 790, 470, 72, SPARK, g, MONO, True)
        f.text('marées hautes', 790, 515, 32, MUTED, g, DISPLAY, False)
        earth(f, 470, 900, 190, g, 1.0, obs=theta)
        moon(f, 930, 900, 48, g)
        # courbe du niveau d'eau
        cx0, cx1, cy, amp = 110, 970, 1340, 90
        f.line([(cx0, cy), (cx1, cy)], LINE, g, 2)
        pts = [(cx0 + (cx1 - cx0) * k / 120, cy - amp * math.cos(2 * (math.pi / 2 + 2 * math.pi * k / 120)))
               for k in range(int(120 * p) + 1)]
        if len(pts) > 1: f.line(pts, OCEAN_W, g, 6)
        if pts: f.circle(*pts[-1], 12, SPARK, g)
        lab = ''
        if t < 17.0: lab = 'Ton port tourne avec la Terre.'
        elif lvl > 0.85: lab = 'Marée haute.'
        elif lvl < -0.85: lab = 'Marée basse.'
        if lab:
            f.text(lab, W/2, 1540, 54, SPARK if lab == 'Marée haute.' else INK, g, DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Une marée haute toutes les', 520, 66, 30.0, INK, t_out=o)
        big_center(f, '12 h 25', 880, 200, SPARK, a, bump(t, 30.6, 0.15))
        f.text('24 h 50 ÷ 2', W/2, 1080, 60, MUTED, a * ease(seg(t, 31.6, 31.9)), MONO, True)
        f.text('C’est pour ça qu’elles décalent', W/2, 1260, 48, INK, a * ease(seg(t, 32.4, 32.7)), DISPLAY, False)
        f.text('chaque jour.', W/2, 1325, 48, INK, a * ease(seg(t, 32.4, 32.7)), DISPLAY, False)

    # S6 — le retournement (36–48.4) : la Lune étire la Terre
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'La Lune tire plus fort', 440, 74, 38.2, INK, t_out=oa)
            words(f, 'ce qui est proche.', 540, 74, 38.6, SPARK, t_out=oa)
            cx, cy, r = 430, 980, 180
            earth(f, cx, cy, r, ga, 0.0)
            moon(f, 930, cy, 48, ga)
            for i, (x0, ln, col) in enumerate([(cx + r, 230, SPARK), (cx, 150, INK), (cx - r, 80, MUTED)]):
                pa = ga * ease(seg(t, 39.6 + i * 0.6, 40.0 + i * 0.6))
                if pa <= 0: continue
                f.circle(x0, cy, 10, col, pa)
                yy = cy + 260 + i * 70
                f.line([(x0, cy), (x0, yy)], col, pa * 0.35, 2, [6, 8])
                f.line([(x0, yy), (x0 + ln, yy)], col, pa, 10)
                f.line([(x0 + ln - 22, yy - 16), (x0 + ln, yy), (x0 + ln - 22, yy + 16)], col, pa, 10)
        ob = 47.9
        gb = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Résultat : l’eau s’étire', 440, 74, 43.3, INK, t_out=ob)
            words(f, 'des deux côtés.', 540, 74, 43.7, SPARK, t_out=ob)
            st = ease_io(seg(t, 44.2, 45.8))
            earth(f, 470, 980, 180, gb, st)
            moon(f, 930, 980, 48, gb)
            f.text('une bosse face à la Lune,', W/2, 1340, 50, INK, gb * ease(seg(t, 45.6, 45.9)), DISPLAY, True)
            f.text('une bosse à l’opposé.', W/2, 1410, 50, INK, gb * ease(seg(t, 45.6, 45.9)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : la baie du Mont-Saint-Michel
    if 48.0 <= t < 56.4:
        o = 55.9
        g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Au Mont-Saint-Michel :', 400, 74, 48.1, INK, t_out=o)
        words(f, 'jusqu’à 15 m d’écart.', 500, 80, 48.6, SPARK, t_out=o)
        MAP.draw(f, g)
        MAP.port(f, *MSM, '', g * ease(seg(t, 49.0, 49.3)), SPARK, 14)
        x, y = MAP.xy(*MSM)
        f.circle(x, y, 14 + 30 * ((t - 49) % 1.2), SPARK, g * 0.6 * (1 - ((t - 49) % 1.2) / 1.2), 3)
        # immeuble de 5 étages et eau qui monte
        bx, by, bw, fh = 560, 1080, 220, 84
        ba = g * ease(seg(t, 50.4, 50.8))
        for k in range(5):
            f.rect(bx, by + k * fh, bw, fh - 8, CAPITAL, ba, 6)
            for j in range(3):
                f.rect(bx + 22 + j * 66, by + k * fh + 20, 42, 36, DEEP, ba * 0.8, 4)
        lv = ease_io(seg(t, 51.0, 53.4))
        wh = 5 * fh * lv
        f.rect(110, by + 5 * fh - wh, 860, wh, OCEAN_W, ba * 0.55, 0)
        f.text(f'{15 * lv:.0f} m', 330, by + 5 * fh - wh - 20 if wh > 60 else by + 5 * fh - 20, 64, INK, ba, MONO, True)
        f.text('un immeuble de 5 étages', W/2, 1545, 46, MUTED, g * ease(seg(t, 53.4, 53.7)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        earth(f, 470, 760, 120, a, 1.0, obs=math.pi + (t - 56) * 0.6)
        moon(f, 790, 760, 34, a)
        words(f, 'La Lune ne soulève pas', 1030, 66, 56.3, INK)
        words(f, 'la mer. Elle l’étire.', 1120, 70, 57.8, SPARK)
        a2 = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1300, 600, 150, OCEAN, a2, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1300, 600, 150, SPARK, a2 * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1395, 62, INK, a2)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.7, 29.6, 47.9, 55.9)]
    ev += [(9.3, pop(520))]
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(44.2, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
