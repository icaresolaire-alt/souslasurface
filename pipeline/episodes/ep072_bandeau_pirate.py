"""Pourquoi les pirates portaient un bandeau sur l'œil. Même structure que le pilote.

Sources :
- Scientific American, « Experts: Eyes Adjust to Darkness » (R. Caruso, National Eye Institute) : l'adaptation
  à l'obscurité « typically takes between 20 and 30 minutes to reach its maximum ».
- Wikipedia « Adaptation (eye) » : « approximately 20–30 minutes to fully adapt from bright sunlight to
  complete darkness » ; cônes au maximum en 9-10 min, bâtonnets plus lents ; « If only one eye is open, the
  closed eye must adapt separately upon reopening » ; lumière rouge utilisée par aviateurs et sous-marins.
- Mental Floss (E. McCarthy, 4 sept. 2013, maj 30 janv. 2024) : jusqu'à 25 min (J. Sheedy, Pacific University,
  via le WSJ) ; MythBusters, spécial pirates 2007 : « plausible » ; « no first-person sources from history » ;
  FAA : « a pilot should close one eye when using a light to preserve some degree of night vision ».
- IFLScience (J. Felton, 21 août 2023) : MythBusters 2007 « plausible » (œil bandé plus vite efficace dans le
  noir) ; l'historienne Rebecca Simon : « There is no evidence that pirates wore eyepatches », « no images,
  woodcuts, or any mentions of them in any primary sources from the 17th and 18th centuries ».
- Wikipedia « Eyepatch » : pirates à bandeau sans preuve avant des romans populaires du XIXe siècle ;
  MythBusters épisode 71 (2007) : plausible, « never been documented in any historical naval manual ».
- Children's Museum of Indianapolis (janv. 2020) : environ 25 min, pas de précédent historique enregistré.
La courbe d'adaptation est un schéma (forme qualitative : palier des cônes vers 10 min, puis bâtonnets).
Verdict affiché : PAS PROUVÉ (l'astuce marche, son usage par les pirates n'est pas documenté).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep071 précédent).
COVER = dict(tag='Histoire', l1='Pourquoi les pirates', l2='portaient un bandeau')

NIGHT = '#03080d'


def stamp(f, text, col, x, y, t, t0, size=88):
    p = seg(t, t0, t0 + 0.35)
    if p <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(-0.12)
    s = lerp(1.6, 1.0, ease(p)); c.scale(s, s)
    w = f.width(text, size) + 70
    f.rect(-w / 2, -size * 0.78, w, size * 1.3, DEEP, 0.92 * ease(p), 8)
    c.set_line_width(10); f.color(col, ease(p)); c.rectangle(-w / 2, -size * 0.78, w, size * 1.3); c.stroke()
    f.text(text, 0, size * 0.32, size, col, ease(p))
    c.restore()


def eye(f, x, y, r, a, patched=0.0, look=0.0, night=0.0):
    """Un œil stylisé. patched : 0 = visible, 1 = couvert par le bandeau. night : jauge de vision de nuit."""
    if a <= 0: return
    c = f.c
    # amande de l'œil
    c.save(); c.translate(x, y); c.scale(1.0, 0.62)
    f.circle(0, 0, r, INK, a * 0.95)
    c.restore()
    f.circle(x + look * r * 0.3, y, r * 0.42, EARTH, a)
    f.circle(x + look * r * 0.3, y, r * 0.2, DEEP, a)
    f.circle(x + look * r * 0.3 - r * 0.12, y - r * 0.12, r * 0.07, INK, a * 0.9)
    if patched > 0:
        # bandeau qui descend, avec sa lanière
        py = lerp(y - r * 1.8, y, ease_io(patched))
        f.line([(x - r * 1.6, py - r * 0.9), (x + r * 1.6, py - r * 0.5)], DEEP if False else NIGHT, a * clamp(patched * 3), 10)
        f.line([(x - r * 1.6, py - r * 0.9), (x + r * 1.6, py - r * 0.5)], LINE, a * clamp(patched * 3), 4)
        f.circle(x, py, r * 1.02, NIGHT, a * clamp(patched * 3))
        f.circle(x, py, r * 1.02, LINE, a * clamp(patched * 3), stroke=5)


def gauge(f, x, y, w, v, a, label=True):
    """Jauge « vision de nuit » sous un œil (schéma)."""
    if a <= 0: return
    f.rect(x - w / 2, y, w, 22, LINE, a, 11)
    f.rect(x - w / 2, y, w * clamp(v), 22, SPARK, a, 11)
    if label:
        f.text('vision de nuit', x, y + 60, 28, MUTED, a, MONO, False)


def ship(f, a, split=880, deck_light=1.0):
    """Coupe de navire : pont au soleil en haut, cale sombre en bas."""
    if a <= 0: return
    f.rect(60, 620, W - 120, split - 620, SPARK, a * 0.16 * deck_light, 18)
    f.circle(860, 700, 50, SPARK, a * 0.8 * deck_light)
    f.text('PONT', 110, 860, 30, SPARK, a, MONO, True, align='left')
    f.rect(60, split, W - 120, 470, NIGHT, a, 18)
    f.line([(60, split), (W - 60, split)], CAPITAL, a, 8)
    f.text('CALE', 110, split + 60, 30, MUTED, a, MONO, True, align='left')


def adapt(m):
    """Sensibilité relative après m minutes dans le noir (schéma : palier des cônes, puis bâtonnets)."""
    cones = 0.28 * (1 - math.exp(-m / 2.5))
    rods = 0.72 * clamp((m - 7) / 23) ** 0.7 if m > 7 else 0
    return cones + rods


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 250, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi un bandeau ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : le bandeau tombe sur l'œil dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Le bandeau du pirate', 440, 88, 0.05, INK, t_out=o)
        words(f, 'cachait un secret.', 560, 92, 0.5, SPARK, t_out=o)
        g = fo * ease(seg(t, 0, 0.25))
        eye(f, 380, 1000, 130, g, look=math.sin(t * 2) * 0.6)
        eye(f, 700, 1000, 130, g, patched=seg(t, 0.2, 1.4), look=math.sin(t * 2) * 0.6)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'On pense :', 440, 100, 4.2, INK, t_out=o1)
            words(f, 'un œil perdu', 570, 100, 4.8, SPARK, t_out=o1)
            words(f, 'au combat.', 690, 100, 5.3, SPARK, t_out=o1)
            # une balafre qui se dessine
            p = ease(seg(t, 5.6, 6.4))
            eye(f, W/2, 1080, 150, g1 * 0.5)
            f.line([(W/2 - 170, 900), (lerp(W/2 - 170, W/2 + 170, p), lerp(900, 1260, p))], RED, g1, 14)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Une autre idée :', 440, 90, 7.9, INK, t_out=o2)
            words(f, 'voir dans le noir.', 560, 90, 8.5, SPARK, t_out=o2)
            # une lanterne qui s'éteint
            la = g2 * (1 - 0.85 * seg(t, 9.4, 10.2))
            f.circle(W/2, 1000, 170, SPARK, la * 0.18)
            f.circle(W/2, 1000, 70, SPARK, la)
            f.rect(W/2 - 60, 1090, 120, 30, CAPITAL, g2, 8)
            f.text('Bizarre, non ?', W/2, 1330, 56, MUTED, g2 * ease(seg(t, 9.8, 10.1)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Comment cacher un œil', 820, 84, 11.1, INK, t_out=12.7)
        words(f, 'aide à mieux voir ?', 940, 92, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30)
    if 13.5 <= t < 30.0:
        oa = 21.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Plein soleil sur le pont.', 440, 76, 13.7, INK, t_out=oa)
            words(f, 'Puis tu descends à la cale.', 530, 64, 14.4, SPARK, t_out=oa)
            ship(f, ga)
            # le marin descend : un point-personnage passe du pont à la cale
            d = ease_io(seg(t, 15.6, 17.2))
            px, py = lerp(300, 540, d), lerp(800, 1080, d)
            f.circle(px, py - 50, 26, INK, ga)
            f.rect(px - 22, py - 20, 44, 80, INK, ga, 10)
            # dans la cale : tout est noir, quelques caisses apparaissent lentement
            vis = ga * 0.6 * seg(t, 18.0, 21.0)
            for i, (cx, cy) in enumerate([(700, 1150), (820, 1150), (760, 1060), (230, 1180)]):
                f.rect(cx - 50, cy - 45, 100, 90, CAPITAL, vis, 6)
            f.text('Tu ne vois plus rien.', W/2, 1470, 54, INK, ga * ease(seg(t, 17.6, 17.9)), DISPLAY, True)
        ob = 29.4
        gb = ease(seg(t, 21.6, 22.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'L’œil s’habitue au noir…', 440, 70, 21.7, INK, t_out=ob)
            words(f, 'très lentement.', 530, 70, 22.3, SPARK, t_out=ob)
            # courbe d'adaptation (schéma) tracée au fil d'un chrono
            x0, x1, base, top = 150, 930, 1250, 720
            f.line([(x0, top - 20), (x0, base), (x1 + 20, base)], MUTED, gb, 4)
            for mm in (0, 10, 20, 30):
                f.text(str(mm), lerp(x0, x1, mm / 30), base + 50, 34, INK, gb, MONO, True)
            f.text('minutes dans le noir', W/2, base + 105, 30, MUTED, gb, MONO, False)
            f.text('ce que tu vois', x0 + 10, top - 40, 28, MUTED, gb, MONO, False, align='left')
            p = ease_io(seg(t, 23.0, 27.5))
            n = max(2, int(60 * p))
            pts = [(lerp(x0, x1, i / 60 * p), base - (base - top) * adapt(30 * i / 60 * p)) for i in range(n + 1)]
            f.line(pts, SPARK, gb, 8)
            mins = int(30 * p)
            f.text(f'{mins:02d} min', 840, 700, 48, SPARK, gb, MONO, True)
            f.text('schéma', x1, base - 20, 24, MUTED, gb * 0.8, MONO, False, align='right')
            f.text('Le plein effet arrive tard.', W/2, 1530, 50, INK, gb * ease(seg(t, 27.6, 27.9)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Pour voir dans le noir :', 470, 76, 30.0, INK, t_out=o)
        big_center(f, '20 à 30', 860, 180, SPARK, a, bump(t, 30.6, 0.15))
        f.text('minutes', W/2, 1040, 90, INK, a * ease(seg(t, 31.2, 31.5)), DISPLAY, True)
        f.text('Pas question d’attendre', W/2, 1240, 50, MUTED, a * ease(seg(t, 32.2, 32.5)), DISPLAY, True)
        f.text('en plein abordage.', W/2, 1310, 50, MUTED, a * ease(seg(t, 32.6, 32.9)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : chaque œil s'adapte seul
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Chaque œil', 440, 100, 38.2, INK, t_out=oa)
            words(f, 's’habitue seul.', 555, 100, 38.7, SPARK, t_out=oa)
            # deux yeux sur le pont : l'œil bandé reste dans le noir et sa jauge monte
            f.rect(60, 660, W - 120, 660, SPARK, ga * 0.12, 18)
            f.circle(880, 740, 45, SPARK, ga * 0.7)
            eye(f, 340, 950, 120, ga)
            eye(f, 740, 950, 120, ga, patched=1.0)
            gauge(f, 340, 1120, 220, 0.08, ga)
            gauge(f, 740, 1120, 220, 0.15 + 0.85 * ease(seg(t, 39.4, 41.4)), ga)
            f.text('au soleil', 340, 1260, 34, MUTED, ga, MONO, True)
            f.text('sous le bandeau', 740, 1260, 34, SPARK, ga, MONO, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Dans la cale,', 440, 96, 42.7, INK, t_out=ob)
            words(f, 'on change de côté.', 555, 86, 43.2, SPARK, t_out=ob)
            f.rect(60, 650, W - 120, 700, NIGHT, gb, 18)
            sw = seg(t, 44.0, 45.0)   # le bandeau passe à l'autre œil
            eye(f, 340, 950, 120, gb, patched=sw)
            eye(f, 740, 950, 120, gb, patched=1.0 - sw)
            gauge(f, 740, 1120, 220, 1.0, gb * ease(seg(t, 45.0, 45.3)))
            # les caisses de la cale apparaissent d'un coup
            vis = gb * ease(seg(t, 45.0, 45.4))
            for cx in (200, 470, 880):
                f.rect(cx - 50, 1230, 100, 90, CAPITAL, vis, 6)
            f.text('Il voit tout de suite.', W/2, 1480, 54, INK, gb * ease(seg(t, 45.6, 45.9)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : l'astuce existe vraiment… mais les pirates ?
    if 48.0 <= t < 56.4:
        oa = 52.2
        ga = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'L’astuce marche :', 440, 90, 48.1, INK, t_out=oa)
            f.text('MythBusters, 2007 :', W/2, 700, 56, MUTED, ga * ease(seg(t, 48.8, 49.1)), DISPLAY, True)
            stamp(f, 'PLAUSIBLE', EARTH, W/2, 860, t, 49.4, 100)
            f.text('Les pilotes de nuit', W/2, 1130, 56, INK, ga * ease(seg(t, 50.2, 50.5)), DISPLAY, True)
            f.text('ferment un œil devant', W/2, 1200, 56, INK, ga * ease(seg(t, 50.5, 50.8)), DISPLAY, True)
            f.text('une lumière.', W/2, 1270, 56, SPARK, ga * ease(seg(t, 50.8, 51.1)), DISPLAY, True)
        ob = 55.9
        gb = ease(seg(t, 52.4, 52.8)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Mais les pirates ?', 440, 96, 52.5, INK, t_out=ob)
            f.text('Aucun texte, aucune image', W/2, 680, 52, INK, gb * ease(seg(t, 53.0, 53.3)), DISPLAY, True)
            f.text('de l’époque ne le dit.', W/2, 750, 52, INK, gb * ease(seg(t, 53.3, 53.6)), DISPLAY, True)
            stamp(f, 'PAS PROUVÉ', MUTED, W/2, 1000, t, 54.0, 100)
            f.text('Le pirate à bandeau', W/2, 1260, 44, MUTED, gb * ease(seg(t, 54.6, 54.9)), DISPLAY, True)
            f.text('vient surtout des romans.', W/2, 1320, 44, MUTED, gb * ease(seg(t, 54.9, 55.2)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        eye(f, 380, 820, 120, a, look=math.sin(t * 1.5) * 0.5)
        eye(f, 700, 820, 120, a, patched=1.0)
        words(f, 'L’astuce tient debout.', 1110, 66, 56.3, INK)
        words(f, 'Les pirates, on n’en sait rien.', 1195, 58, 57.8, SPARK)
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
    ev += [(45.0, clink()), (54.0, pop(260, 0.2))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
