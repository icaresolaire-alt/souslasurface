"""Pourquoi février n'a que 28 jours (mois de 28, 30 et 31 jours). Même structure que le pilote.

Sources :
- Premier calendrier romain (attribué à Romulus, légende) : 10 mois, 304 jours, année qui commence en mars,
  hiver sans mois : Mental Floss « Why Are There Only 28 Days in February? » (« kicked the year off in March »,
  « 304 days long », hiver « nameless, monthless ») ; Britannica « The early Roman calendar » (« supposedly drawn
  up by Romulus », 10 mois, 304 jours, « uncounted winter gap ») ; Tøndering, « The Roman calendar »
  (tondering.dk) ; Live Science « Keeping Time: Months and the Modern Calendar ».
- Numa ajoute janvier et février, l'année passe à 355 jours : Mental Floss (713 av. J.-C., 355 jours), Live Science
  (vers 713 av. J.-C., 355 jours), Britannica, Observatoire royal de Belgique « The Roman and Julian calendars »
  (355 jours ; règne daté 715-673 av. J.-C., historicité discutée, d'où « le roi Numa » sans date à l'écran).
- Nombres pairs jugés malchanceux, mois impairs, février seul mois pair, il en fallait un pour atteindre 355 :
  Mental Floss (« one month had to be even ») ; Britannica (« superstitious dread of even numbers », février
  « given over to the infernal gods ») ; Live Science (nombre impair de jours jugé chanceux, fête de purification
  Februa). Longueurs de Numa (4 mois de 31, 7 de 29, février 28) : déduites des ajouts de César (Live Science),
  total 355 vérifié. 12 nombres impairs font un total pair : calcul.
- 46 av. J.-C. de 445 jours, année de 365 jours, jour bissextile tous les 4 ans, février laissé à 28 :
  Mental Floss, Live Science (+2 janvier, août, décembre ; +1 avril, juin, septembre, novembre ; rien à février),
  Tøndering (« last year of confusion », 445 jours), Observatoire royal de Belgique (365 jours, 445 jours).
- Auguste qui aurait volé un jour à février : faux, histoire apparue au XIIIe siècle (Sacrobosco) : Live Science
  (« demonstrably false ») et Tøndering (« no basis in actual fact », « possibly invented » par Sacrobosco) ;
  Mental Floss (« that's a myth »).
- Septembre à décembre = 7e à 10e mois à l'origine : Live Science et Observatoire royal de Belgique.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep058 précédent).
COVER = dict(tag='Histoire', l1='Pourquoi février n’a que 28 jours', l2='la faute à une superstition')

ABBR = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']
NUMA = [29, 28, 31, 29, 31, 29, 31, 29, 29, 31, 29, 29]
JUL = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
ROMULUS = ['Mars', 'Avril', 'Mai', 'Juin', 'Quintilis', 'Sextilis',
           'Septembre', 'Octobre', 'Novembre', 'Décembre']


def bars(f, a, vals, base=1300, scale=13.5, hl=None, show=None, labels=True, nums=True, col=INK):
    """12 barres de mois (J à D). vals : jours (peut être fractionnaire pour l'animation)."""
    if a <= 0: return
    x0, slot = 150, 65
    for i, v in enumerate(vals):
        if show is not None and show[i] <= 0: continue
        sa = a * (1 if show is None else show[i])
        x = x0 + i * slot + slot / 2
        h = v * scale
        cc = col
        if hl is not None and hl(i): cc = SPARK
        if i == 1: cc = RED if hl is None or not hl(i) else SPARK
        f.rect(x - 24, base - h, 48, h, cc, sa * 0.95, 8)
        if nums:
            f.text(str(int(round(v))), x, base - h - 16, 30, cc, sa, MONO, True)
        if labels:
            f.text(ABBR[i], x, base + 50, 34, MUTED, sa, MONO, True)


def tile(f, x, y, w, h, s, a, col=OCEAN, tcol=INK, size=30):
    if a <= 0: return
    f.rect(x, y, w, h, col, a * 0.95, 14)
    f.text(s, x + w / 2, y + h / 2 + size * 0.36, size, tcol, a, DISPLAY, True)


def stamp(f, text, col, x, y, t, t0, size=96):
    p = seg(t, t0, t0 + 0.35)
    if p <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(-0.12)
    s = lerp(1.6, 1.0, ease(p)); c.scale(s, s)
    w = f.width(text, size) + 70
    f.rect(-w / 2, -size * 0.78, w, size * 1.3, DEEP, 0.92 * ease(p), 8)
    c.set_line_width(10); f.color(col, ease(p)); c.rectangle(-w / 2, -size * 0.78, w, size * 1.3); c.stroke()
    f.text(text, 0, size * 0.32, size, col, ease(p))
    c.restore()


def month_grid(f, a, n, t, t0, x0=190, y0=760, cell=100, cols=7, col=SPARK):
    """Grille de calendrier qui se remplit jusqu'à n cases."""
    for i in range(n):
        gx, gy = i % cols, i // cols
        ts = t0 + 0.06 * i
        ca = a * ease(seg(t, ts, ts + 0.18))
        if ca <= 0: continue
        x = x0 + gx * cell; y = y0 + gy * cell
        f.rect(x + 6, y + 6, cell - 12, cell - 12, OCEAN, ca, 12)
        f.text(str(i + 1), x + cell / 2, y + cell / 2 + 13, 36, col if i == n - 1 else INK, ca, MONO, True)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi février est si court ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : la grille de février se remplit dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Février :', 430, 96, 0.05, INK, t_out=o)
        words(f, '28 jours.', 545, 100, 0.45, SPARK, t_out=o)
        month_grid(f, fo, 28, t, 0.0)
        f.text('Les autres : 30 ou 31.', W/2, 1300, 58, RED, fo * ease(seg(t, 2.2, 2.5)), DISPLAY, True)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Ton calendrier', 430, 88, 4.2, INK, t_out=o1)
            words(f, 'semble tiré au sort.', 540, 80, 4.6, SPARK, t_out=o1)
            grow = [ease(seg(t, 5.0 + 0.12 * i, 5.4 + 0.12 * i)) for i in range(12)]
            bars(f, g1, [JUL[i] * grow[i] for i in range(12)], base=1340)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Juillet : 31.', 470, 90, 7.9, INK, t_out=o2)
            words(f, 'Août : 31 aussi.', 590, 90, 8.3, INK, t_out=o2)
            tile(f, 190, 790, 330, 300, '', g2 * ease(seg(t, 8.0, 8.3)))
            tile(f, 560, 790, 330, 300, '', g2 * ease(seg(t, 8.4, 8.7)))
            f.text('31', 355, 990, 150, SPARK, g2 * ease(seg(t, 8.0, 8.3)), MONO, True)
            f.text('31', 725, 990, 150, SPARK, g2 * ease(seg(t, 8.4, 8.7)), MONO, True)
            words(f, 'Aucune logique ?', 1300, 76, 9.2, RED, t_out=o2)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Pourquoi février', 820, 104, 11.0, INK, t_out=12.5)
        words(f, 'est si court ?', 950, 104, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : Rome n'a que 10 mois (13.6–20.8)
        oa = 20.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Au début,', 430, 84, 13.6, INK, t_out=oa)
            words(f, 'Rome n’a que 10 mois.', 540, 80, 14.0, SPARK, t_out=oa)
            for i, m in enumerate(ROMULUS):
                gx, gy = i % 2, i // 2
                ts = 14.8 + 0.22 * i
                tile(f, 160 + gx * 390, 640 + gy * 110, 370, 90, m,
                     ga * ease(seg(t, ts, ts + 0.25)), size=40)
            # l'hiver : pas de mois du tout
            wa = ga * ease(seg(t, 17.4, 17.8))
            f.rect(160, 1200, 760, 100, LINE, wa * 0.9, 14)
            f.text('Hiver : aucun mois', W/2, 1265, 44, MUTED, wa, DISPLAY, True)
            na = ga * ease(seg(t, 18.4, 18.7))
            n = int(304 * clamp((t - 18.4) / 1.4))
            f.text(f'{n} jours par an', W/2, 1440, 66, SPARK, na, MONO, True)
        # B : Numa ajoute janvier et février, et la superstition (21.0–29.6)
        ob = 29.4
        gb = ease(seg(t, 20.9, 21.3)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Puis le roi Numa', 430, 80, 21.0, INK, t_out=25.4)
            words(f, 'ajoute 2 mois.', 540, 80, 21.4, SPARK, t_out=25.4)
            words(f, 'Mais à Rome,', 430, 80, 25.6, INK, t_out=ob)
            words(f, 'le pair porte malheur.', 540, 76, 26.0, RED, t_out=ob)
            show = [1.0] * 12
            show[0] = ease(seg(t, 22.2, 22.5)); show[1] = ease(seg(t, 22.6, 22.9))
            grow = [ease(seg(t, 21.4 + 0.05 * i, 21.8 + 0.05 * i)) for i in range(12)]
            bars(f, gb, [NUMA[i] * grow[i] for i in range(12)], base=1260, show=show,
                 hl=(lambda i: i in (0, 1)) if t < 25.5 else None)
            f.text('355 jours', W/2, 1440, 62, SPARK, gb * ease(seg(t, 23.4, 23.7)) * (1 - seg(t, 25.3, 25.6)),
                   MONO, True)
            f.text('Donc des mois de 29 ou 31.', W/2, 1440, 50, INK, gb * ease(seg(t, 27.0, 27.3)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Mais pour faire 355,', 520, 72, 30.0, MUTED, t_out=o)
        words(f, 'il faut un mois pair.', 615, 72, 30.4, INK, t_out=o)
        big_center(f, '28', 960, 330, RED, a, bump(t, 31.0, 0.18), font=MONO)
        words(f, 'Le mois sacrifié : février.', 1140, 64, 31.8, SPARK, t_out=o)
        f.rect(190, 1250, 700, 120, OCEAN, a * ease(seg(t, 33.0, 33.3)) * 0.9, 28)
        f.text('11 impairs + 1 pair = 355', W/2, 1328, 44, INK, a * ease(seg(t, 33.2, 33.5)), MONO, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Et les 30 jours ?', 900, 112, 36.1, SPARK, t_out=37.9)
        # A : Jules César, 46 av. J.-C. (38.1–42.4)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '46 av. J.-C. :', 430, 84, 38.2, MUTED, t_out=oa)
            words(f, 'Jules César remet tout à plat.', 540, 66, 38.6, INK, t_out=oa)
            n = int(445 * clamp((t - 39.2) / 1.6))
            big_center(f, str(max(n, 0)), 900, 240, SPARK, ga * ease(seg(t, 39.2, 39.4)),
                       bump(t, 40.8, 0.15), font=MONO)
            f.text('jours cette année-là', W/2, 1040, 56, INK, ga * ease(seg(t, 39.6, 39.9)), DISPLAY, True)
            f.text('pour recaler le calendrier sur le soleil', W/2, 1140, 40, MUTED,
                   ga * ease(seg(t, 40.6, 40.9)), DISPLAY, True)
        # B : il ajoute 10 jours, mais pas à février (42.6–47.9)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, '+10 jours,', 430, 90, 42.7, SPARK, t_out=ob)
            words(f, 'répartis… sauf à février.', 545, 72, 43.1, INK, t_out=ob)
            p = ease_io(seg(t, 43.8, 45.6))
            vals = [NUMA[i] + (JUL[i] - NUMA[i]) * p for i in range(12)]
            bars(f, gb, vals, base=1260, hl=lambda i: JUL[i] != NUMA[i] and p > 0.05)
            n = int(355 + 10 * p)
            f.text(f'{n} jours', W/2, 1420, 66, SPARK, gb * ease(seg(t, 43.8, 44.0)), MONO, True)
            f.text('+1 jour tous les 4 ans', W/2, 1500, 44, INK, gb * ease(seg(t, 46.0, 46.3)), DISPLAY, True)

    # S7 — l'escalade (48–56.4)
    if 48.0 <= t < 56.4:
        o1 = 52.4
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Auguste aurait volé', 430, 78, 48.1, INK, t_out=o1)
            words(f, 'un jour à février ?', 540, 78, 48.5, SPARK, t_out=o1)
            tile(f, 190, 700, 330, 300, '', g1 * ease(seg(t, 48.9, 49.2)))
            tile(f, 560, 700, 330, 300, '', g1 * ease(seg(t, 48.9, 49.2)))
            f.text('Février', 355, 780, 44, MUTED, g1 * ease(seg(t, 48.9, 49.2)), DISPLAY, True)
            f.text('Août', 725, 780, 44, MUTED, g1 * ease(seg(t, 48.9, 49.2)), DISPLAY, True)
            f.text('28', 355, 940, 130, RED, g1 * ease(seg(t, 48.9, 49.2)), MONO, True)
            f.text('31', 725, 940, 130, SPARK, g1 * ease(seg(t, 48.9, 49.2)), MONO, True)
            stamp(f, 'FAUX', RED, W/2, 1180, t, 50.0, 110)
            f.text('Une légende du XIIIe siècle.', W/2, 1420, 50, INK, g1 * ease(seg(t, 50.7, 51.0)), DISPLAY, True)
        o2 = 55.9
        g2 = ease(seg(t, 52.6, 52.9)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Et la trace reste :', 430, 80, 52.7, INK, t_out=o2)
            rows = [('Septembre', 'sept = 7'), ('Octobre', 'octo = 8'),
                    ('Novembre', 'novem = 9'), ('Décembre', 'decem = 10')]
            for i, (m, r) in enumerate(rows):
                ts = 53.2 + 0.35 * i
                ra = g2 * ease(seg(t, ts, ts + 0.25))
                y = 640 + i * 160
                f.rect(140, y, 800, 130, OCEAN, ra * 0.9, 24)
                f.text(m, 180, y + 82, 50, INK, ra, DISPLAY, True, align='left')
                f.text(r, 900, y + 82, 46, SPARK, ra * (0.6 + 0.4 * bump(t, ts, 1.0)), MONO, True, align='right')
            f.text('Des mois comptés depuis mars.', W/2, 1400, 48, MUTED,
                   g2 * ease(seg(t, 54.8, 55.1)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        month_grid(f, a, 28, t, 56.0, x0=365, y0=560, cell=50, col=RED)
        words(f, 'Février est court', 1030, 70, 56.3, INK)
        words(f, 'à cause d’une superstition.', 1120, 62, 57.8, SPARK)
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
    ev += [(50.0, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
