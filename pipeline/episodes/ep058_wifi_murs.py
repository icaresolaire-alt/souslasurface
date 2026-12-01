"""Pourquoi le Wi-Fi traverse les murs, mais pas la 5G millimétrique. Même structure que le pilote.

Sources :
- Longueurs d'onde : lambda = c / f avec c ≈ 299 792 km/s (calcul). 2,4 GHz → 12,5 cm ; 3,5 GHz → 8,6 cm ;
  5 GHz → 6 cm ; 26 GHz → 1,15 cm ; 3 à 30 kHz → 100 à 10 km.
- Parpaing de 19,5 cm à 28 GHz : 20,08 dB d'atténuation (1,03 dB/cm), soit ≈ 1 % de la puissance qui ressort :
  Hosseini et al., « Attenuation of Several Common Building Materials in Millimeter-Wave Frequency Bands: 28, 73
  and 91 GHz », 2020, arXiv 2004.12568, tableau III. Même article : « larger partition loss at higher
  frequencies than in lower bands ». NYU Wireless TR 2014-001 (Samimi, Rappaport) : brique extérieure à 28 GHz
  -28,3 dB, verre teinté -40,1 dB (non affichés).
- 26 GHz : « la portée des ondes dans les 26 GHz est très courte », « ne permet pas d'atteindre l'intérieur des
  bâtiments » (SFR) : DegroupTest, 11 févr. 2026. Arcep, dossier « La 5G » : 3,4–3,8 GHz = bande cœur,
  « compromis entre couverture et débit ».
- VLF 3–30 kHz : « can penetrate seawater to a few tens of metres », « at least 10–40 meters » : Wikipedia
  « Communication with submarines » et « Very low frequency ».
- Mécanisme (pertes dans le matériau qui augmentent avec la fréquence) : simplifié ; courbes = schéma.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep057 précédent).
COVER = dict(tag='Tech', l1='Pourquoi ton Wi-Fi passe les murs', l2='et pas la 5G millimétrique')

CM = 56  # pixels par centimètre pour les règles


def wave(f, x0, x1, y, lam, amp, a, t, col=SPARK, width=5, speed=1.0, decay=None):
    """Onde sinusoïdale de x0 à x1. decay(x) -> facteur d'amplitude (optionnel)."""
    if a <= 0 or x1 <= x0: return
    pts = []
    n = max(30, int((x1 - x0) / 3))
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        k = decay(x) if decay else 1.0
        pts.append((x, y - amp * k * math.sin(2 * math.pi * (x - x0) / lam - t * 6 * speed)))
    f.line(pts, col, a, width)


def ruler(f, x0, y, cm, a, label=True):
    if a <= 0: return
    w = cm * CM
    f.line([(x0, y), (x0 + w, y)], MUTED, a, 3)
    for k in range(int(cm) + 1):
        h = 22 if k % 5 == 0 else 12
        f.line([(x0 + k * CM, y), (x0 + k * CM, y + h)], MUTED, a, 2)


def router(f, x, y, a):
    if a <= 0: return
    f.rect(x - 60, y - 24, 120, 48, INK, a, 12)
    f.circle(x - 30, y, 6, SPARK, a)
    f.circle(x - 10, y, 6, SPARK, a)
    f.line([(x - 40, y - 24), (x - 50, y - 80)], INK, a, 6)
    f.line([(x + 40, y - 24), (x + 50, y - 80)], INK, a, 6)


def wall(f, x, y, w, h, a):
    if a <= 0: return
    f.rect(x, y, w, h, CAPITAL, a, 6)
    rows = int(h / 60)
    for r in range(rows):
        yy = y + r * 60
        f.line([(x, yy), (x + w, yy)], LINE, a, 3)
        off = 0 if r % 2 else w / 2
        f.line([(x + off, yy), (x + off, yy + 60)], LINE, a, 3)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi le mur trie les ondes ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : les ondes partent dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Ton Wi-Fi traverse', 430, 84, 0.05, INK, t_out=o)
        words(f, 'les murs.', 540, 96, 0.5, SPARK, t_out=o)
        words(f, 'La 5G millimétrique, non.', 1420, 62, 1.8, RED, t_out=o)
        router(f, 190, 960, fo)
        wall(f, 500, 720, 90, 480, fo)
        # onde longue qui traverse
        wave(f, 260, 980, 880, 12.5 * CM * 0.6, 60, fo, t, SPARK, 6,
             decay=lambda x: 1.0 if x < 500 else 0.75)
        # onde courte arrêtée net
        wave(f, 260, 500, 1060, 1.15 * CM, 40, fo * ease(seg(t, 1.6, 1.9)), t, RED, 4, speed=2.5)
        wave(f, 590, 980, 1060, 1.15 * CM, 2, fo * ease(seg(t, 1.6, 1.9)) * 0.5, t, RED, 3, speed=2.5)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.4
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Pourtant, ce sont', 450, 80, 4.2, INK, t_out=o1)
            words(f, 'les mêmes ondes radio.', 560, 76, 4.6, SPARK, t_out=o1)
            wave(f, 120, 960, 860, 12.5 * CM * 0.6, 70, g1, t, SPARK, 6)
            f.text('Wi-Fi', W/2, 980, 44, SPARK, g1 * ease(seg(t, 5.0, 5.3)), MONO, True)
            wave(f, 120, 960, 1180, 1.15 * CM, 40, g1 * ease(seg(t, 5.4, 5.7)), t, RED, 4, speed=2.5)
            f.text('5G millimétrique', W/2, 1300, 44, RED, g1 * ease(seg(t, 5.6, 5.9)), MONO, True)
        o2 = 10.7
        g2 = ease(seg(t, 7.6, 8.0)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Même vitesse :', 450, 84, 7.7, INK, t_out=o2)
            words(f, 'celle de la lumière.', 565, 84, 8.1, SPARK, t_out=o2)
            n = 300000 * ease(seg(t, 8.4, 9.6))
            f.text(f'{fmt_int(n)}', W/2, 950, 130, SPARK, g2 * ease(seg(t, 8.4, 8.6)), MONO, True)
            f.text('km par seconde', W/2, 1060, 54, INK, g2 * ease(seg(t, 8.6, 8.9)), DISPLAY, True)
            # deux flèches qui filent à la même vitesse
            px = lerp(140, 900, seg(t, 8.6, 10.4))
            f.circle(px, 1250, 16, SPARK, g2)
            f.circle(px, 1340, 16, RED, g2)
            f.line([(140, 1250), (px, 1250)], SPARK, g2 * 0.5, 4)
            f.line([(140, 1340), (px, 1340)], RED, g2 * 0.5, 4)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Alors pourquoi', 820, 100, 11.0, INK, t_out=12.5)
        words(f, 'le mur trie ?', 945, 112, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : la longueur d'onde (13.6–21.6)
        oa = 21.6
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Tout se joue sur', 430, 80, 13.6, INK, t_out=oa)
            words(f, 'la taille de la vague.', 540, 76, 14.0, SPARK, t_out=oa)
            x0 = W/2 - 12.5 * CM / 2
            a1 = ga * ease(seg(t, 14.8, 15.2))
            f.text('Wi-Fi 2,4 GHz', W/2, 700, 48, INK, a1, MONO, True)
            p1 = ease_io(seg(t, 15.0, 16.6))
            wave(f, x0, x0 + 12.5 * CM * p1, 820, 12.5 * CM, 70, a1, 0, SPARK, 6)
            ruler(f, x0, 920, 12.5, a1)
            f.text('12,5 cm', W/2, 1010, 70, SPARK, ga * ease(seg(t, 16.6, 16.9)), MONO, True)
            a2 = ga * ease(seg(t, 17.4, 17.8))
            f.text('5G millimétrique 26 GHz', W/2, 1150, 46, INK, a2, MONO, True)
            x2 = W/2 - 1.15 * CM / 2
            wave(f, x2, x2 + 1.15 * CM, 1240, 1.15 * CM, 30, a2, 0, RED, 5)
            ruler(f, x2 - 0.0, 1300, 1, a2)
            f.text('≈ 1 cm', W/2, 1390, 70, RED, ga * ease(seg(t, 18.2, 18.5)), MONO, True)
            f.text('Plus de 10 fois plus courte.', W/2, 1490, 50, INK, ga * ease(seg(t, 19.0, 19.3)), DISPLAY, True)
        # B : le parpaing (21.8–29.6)
        gb = ease(seg(t, 21.7, 22.1)) * (1 - seg(t, 29.4, 29.8))
        if gb > 0:
            words(f, 'Test : un parpaing', 430, 80, 21.8, INK, t_out=29.3)
            words(f, 'de 20 cm.', 540, 88, 22.3, SPARK, t_out=29.3)
            wx, ww = 470, 140
            wall(f, wx, 700, ww, 420, gb)
            p = ease_io(seg(t, 23.2, 27.6))
            keep = 10 ** (-20 * p / 20)  # amplitude ; puissance = keep²
            def dec(x):
                if x < wx: return 1.0
                if x > wx + ww: return keep
                return 1.0 - (1.0 - keep) * (x - wx) / ww
            wave(f, 110, 980, 910, 1.15 * CM * 1.6, 90, gb * ease(seg(t, 22.8, 23.1)), t, RED, 5,
                 speed=2.5, decay=dec)
            f.text('28 GHz', 240, 1060, 40, RED, gb * ease(seg(t, 22.8, 23.1)), MONO, True)
            pct = 100 * keep * keep
            f.text('signal qui ressort', W/2, 1260, 46, MUTED, gb * ease(seg(t, 23.2, 23.5)), MONO, True)
            s = f'{pct:.0f} %' if pct >= 1.5 else '1 %'
            f.text(s, W/2, 1420, 130, SPARK, gb * ease(seg(t, 23.2, 23.5)), MONO, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Il n’en passe que', 520, 80, 30.0, MUTED, t_out=o)
        big_center(f, '1 %', 860, 300, SPARK, a, bump(t, 30.3, 0.18), font=DISPLAY)
        words(f, 'à travers le mur.', 1000, 84, 31.0, INK, t_out=o)
        # 100 points, un seul passe
        pa = a * ease(seg(t, 32.0, 32.4))
        for i in range(100):
            x = 230 + (i % 20) * 32; y = 1120 + (i // 20) * 32
            on = (i == 99) or t < 32.6 + 0.012 * i
            f.circle(x, y, 10, SPARK if i == 99 else (INK if on else CAPITAL), pa * (1 if on else 0.6))
        f.text('mesure en labo, 2020', W/2, 1360, 36, MUTED, a * ease(seg(t, 33.8, 34.1)), MONO, False)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Pourquoi ?', 900, 116, 36.1, SPARK, t_out=37.9)
        # A : la matière qui boit l'onde (38.1–43.6)
        oa = 43.6
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Une onde courte', 430, 80, 38.2, INK, t_out=oa)
            words(f, 'secoue le mur plus vite.', 540, 72, 38.6, SPARK, t_out=oa)
            bx, bw = 140, 800
            f.rect(bx, 700, bw, 520, CAPITAL, ga * 0.45, 16)
            f.text('mur', bx + 40, 750, 36, MUTED, ga, MONO, False, align='left')
            ap = ease(seg(t, 39.2, 39.6))
            wave(f, bx, bx + bw * ease_io(seg(t, 39.2, 41.0)), 860, 210, 70, ga * ap, t, SPARK, 6,
                 decay=lambda x: math.exp(-(x - bx) / 2500))
            wave(f, bx, bx + bw * ease_io(seg(t, 39.6, 41.4)), 1090, 32, 70, ga * ap, t, RED, 4, speed=2.5,
                 decay=lambda x: math.exp(-(x - bx) / 110))
            f.text('À chaque secousse,', W/2, 1340, 54, INK, ga * ease(seg(t, 41.6, 41.9)), DISPLAY, True)
            f.text('le mur garde un peu d’énergie.', W/2, 1420, 54, SPARK, ga * ease(seg(t, 42.0, 42.3)), DISPLAY, True)
            f.text('(schéma)', W/2, 1490, 32, MUTED, ga * ease(seg(t, 39.4, 39.7)) * 0.8, MONO, False)
        # B : ta 5G à toi (43.9–47.9)
        ob = 47.9
        gb = ease(seg(t, 43.8, 44.2)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Ta 5G en France ?', 430, 80, 43.9, INK, t_out=ob)
            words(f, 'Surtout en 3,5 GHz.', 540, 80, 44.3, SPARK, t_out=ob)
            rows = [('Wi-Fi 2,4 GHz', 12.5, '12,5 cm', INK), ('5G 3,5 GHz', 8.6, '8,6 cm', SPARK),
                    ('Wi-Fi 5 GHz', 6.0, '6 cm', INK)]
            for k, (lab, cm, val, col) in enumerate(rows):
                ra = gb * ease(seg(t, 44.8 + 0.4 * k, 45.1 + 0.4 * k))
                y = 720 + k * 190
                f.text(lab, 140, y, 40, MUTED, ra, MONO, False, align='left')
                f.text(val, 940, y, 40, col, ra, MONO, True, align='right')
                f.rect(140, y + 30, cm * CM * ease(seg(t, 44.8 + 0.4 * k, 45.6 + 0.4 * k)), 50, col, ra, 10)
            f.text('Entre les deux Wi-Fi de ta box.', W/2, 1340, 52, INK, gb * ease(seg(t, 46.2, 46.5)), DISPLAY, True)
            f.text('Elle passe les murs.', W/2, 1420, 56, SPARK, gb * ease(seg(t, 46.6, 46.9)), DISPLAY, True)

    # S7 — l'escalade (48–56.4)
    if 48.0 <= t < 56.4:
        o1 = 52.1
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'À l’extrême :', 430, 84, 48.1, INK, t_out=o1)
            words(f, 'des vagues de 10 à 100 km.', 540, 68, 48.6, SPARK, t_out=o1)
            wave(f, 60, 1020, 900, 1600, 110, g1 * ease(seg(t, 49.0, 49.4)), t * 0.3, SPARK, 7)
            f.text('3 à 30 kHz', W/2, 1130, 70, SPARK, g1 * ease(seg(t, 49.6, 49.9)), MONO, True)
            f.text('Rien à voir avec ton Wi-Fi.', W/2, 1260, 52, INK, g1 * ease(seg(t, 50.3, 50.6)), DISPLAY, True)
        o2 = 55.9
        g2 = ease(seg(t, 52.3, 52.6)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Elles plongent', 430, 84, 52.4, INK, t_out=o2)
            words(f, 'sous la mer.', 540, 92, 52.9, SPARK, t_out=o2)
            f.rect(60, 760, 960, 620, OCEAN, g2, 20)
            wave(f, 60, 1020, 760, 120, 8, g2, t * 0.4, INK, 3)
            # l'onde descend dans l'eau
            d = ease_io(seg(t, 53.2, 54.6))
            for k in range(3):
                yy = 780 + d * (120 + k * 150)
                f.line([(380, yy), (700, yy)], SPARK, g2 * (1 - 0.25 * k) * d, 6)
            # sous-marin
            sx = 540; sy = 1220
            f.rect(sx - 170, sy - 40, 340, 80, CAPITAL, g2 * ease(seg(t, 53.0, 53.3)), 40)
            f.rect(sx - 40, sy - 90, 80, 60, CAPITAL, g2 * ease(seg(t, 53.0, 53.3)), 14)
            f.text('jusqu’à 10 à 40 m d’eau', W/2, 1460, 48, INK, g2 * ease(seg(t, 54.2, 54.5)), DISPLAY, True)
            f.text('pour parler aux sous-marins', W/2, 1530, 44, SPARK, g2 * ease(seg(t, 54.7, 55.0)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        wave(f, 140, 940, 760, 500, 80, a, t * 0.5, SPARK, 6)
        words(f, 'Pour traverser un mur,', 1010, 64, 56.3, INK)
        words(f, 'il faut une grande vague.', 1110, 66, 57.8, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1200, 600, 150, OCEAN, a, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1200, 600, 150, SPARK, a * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1295, 62, INK, a)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, ding(1318, amp=0.18))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.5, 29.6, 47.9, 55.9)]
    ev += [(11.0, pop(520))]
    ev += [(30.3, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(46.6, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
