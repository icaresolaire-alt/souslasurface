"""Pourquoi ta voix sonne bizarre en enregistrement. Même structure que le pilote.

Sources :
- Scientific American, T. E. Hullar (ORL, Washington University in St. Louis), « Why does my voice sound so
  different when it is recorded and played back? » : deux chemins jusqu'à l'oreille interne, par l'air
  (conduit auditif, tympan, oreille moyenne) et par les tissus de la tête ; « the mechanical properties of
  your head enhance its deeper, lower-frequency vibrations » ; sur un enregistrement, le chemin osseux
  disparaît et on n'entend que la part transmise par l'air.
- The Conversation / Popular Science, N. Bhatt (ORL, University of Washington), « Why do we hate the sound
  of our own voices? » : la conduction osseuse « appears to boost the lower frequencies » ; voix perçue plus
  grave en parlant, enregistrement « thinner and higher pitched ».
- Medical Xpress, janv. 2021, sur Toya et al. (JAIST, JSLHR 2020) : en parlant on entend les deux voies,
  sur un enregistrement seulement celle de l'air.
- ScienceDaily, 12 sept. 2013 (Albright College), S. Hughes et M. Harrison, « I Like My Voice Better:
  Self-Enhancement Bias in Perceptions of Voice Attractiveness », Perception, 2013 : 80 participants notent
  des enregistrements de voix ; trois échantillons de leur propre voix glissés à leur insu ; la plupart ne
  les reconnaissent pas et notent leur voix mieux que les autres voix, et mieux que les autres participants
  ne la notent ; effet d'exposition (familiarité) évoqué.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep055 précédent).
COVER = dict(tag='Science', l1='Pourquoi ta voix', l2='sonne bizarre enregistrée')


def wave(f, x0, x1, y, amp, a, t, col=SPARK, low=1.0, high=1.0, width=6):
    """Onde vocale animée : low = poids des graves, high = poids des aigus."""
    if a <= 0: return
    pts = []
    n = 120
    for i in range(n + 1):
        x = lerp(x0, x1, i / n); u = i / n
        env = math.sin(math.pi * u) ** 0.7
        v = (low * math.sin(u * 9 - t * 5) + 0.55 * high * math.sin(u * 47 + t * 9)
             + 0.3 * high * math.sin(u * 83 - t * 13))
        pts.append((x, y + amp * env * v / 1.6))
    f.line(pts, col, a, width)


def head(f, cx, cy, r, a):
    """Tête de profil tournée vers la gauche : crâne, bouche, oreille."""
    if a <= 0: return
    f.circle(cx, cy, r, OCEAN, a)
    f.circle(cx, cy, r, INK, a, stroke=8)
    # nez et bouche à gauche
    f.line([(cx - r * 0.98, cy - r * 0.05), (cx - r * 1.12, cy + r * 0.14), (cx - r * 0.96, cy + r * 0.2)], INK, a, 8)
    f.line([(cx - r * 0.92, cy + r * 0.42), (cx - r * 0.72, cy + r * 0.42)], INK, a, 8)
    # oreille
    ex, ey = ear(cx, cy, r)
    f.c.new_sub_path(); f.color(SPARK, a); f.c.set_line_width(8)
    f.c.arc(ex, ey, r * 0.16, -math.pi * 0.6, math.pi * 0.6); f.c.stroke()


def mouth(cx, cy, r): return (cx - r * 0.95, cy + r * 0.42)
def ear(cx, cy, r): return (cx + r * 0.22, cy + r * 0.05)


def air_path(f, cx, cy, r, a, t, t0):
    """Arcs qui sortent de la bouche, font le tour dans l'air et reviennent à l'oreille."""
    if a <= 0: return
    mx, my = mouth(cx, cy, r); ex, ey = ear(cx, cy, r)
    pts = []
    for i in range(41):
        u = i / 40
        x = lerp(mx - r * 0.2, ex, u) - r * 0.55 * math.sin(math.pi * u)
        y = lerp(my, ey, u) + r * 0.95 * math.sin(math.pi * u)
        pts.append((x, y))
    k = int(40 * ease_io(seg(t, t0, t0 + 1.6)))
    if k >= 1: f.line(pts[:k + 1], INK, a * 0.8, 6, dash=[16, 14])
    for j in range(3):
        ph = ((t - t0) * 0.6 + j / 3) % 1
        if t > t0 + 1.0:
            px, py = pts[int(ph * 40)]
            f.circle(px, py, 14, INK, a * 0.9)
    for j in range(3):
        rr = 30 + 40 * (((t - t0) * 1.2 + j / 3) % 1)
        f.c.new_sub_path(); f.color(INK, a * 0.6); f.c.set_line_width(5)
        f.c.arc(mx - 10, my, rr, math.pi * 0.7, math.pi * 1.3); f.c.stroke()


def bone_path(f, cx, cy, r, a, t):
    """Vibrations internes : ondes concentriques de la gorge vers l'oreille, dans le crâne."""
    if a <= 0: return
    ex, ey = ear(cx, cy, r)
    sx, sy = cx - r * 0.35, cy + r * 0.62
    for j in range(4):
        ph = (t * 0.8 + j / 4) % 1
        f.c.save(); f.c.new_sub_path()
        f.c.arc(cx, cy, r - 6, 0, 2 * math.pi); f.c.clip()
        f.circle(sx, sy, 40 + ph * r * 1.1, SPARK, a * (1 - ph) * 0.9, stroke=7)
        f.c.restore()
    f.line([(sx, sy), (ex, ey)], SPARK, a * 0.5, 5, dash=[10, 12])
    f.circle(sx, sy, 16, SPARK, a)


def mic(f, cx, cy, a):
    if a <= 0: return
    f.rect(cx - 55, cy - 120, 110, 170, INK, a, 55)
    for k in range(4):
        f.line([(cx - 40, cy - 85 + k * 28), (cx + 40, cy - 85 + k * 28)], DEEP, a, 4)
    f.line([(cx, cy + 50), (cx, cy + 130)], INK, a, 10)
    f.line([(cx - 60, cy + 130), (cx + 60, cy + 130)], INK, a, 10)


def bars(f, x0, y, w, h, a, levels, cols=None, labels=True):
    """Égaliseur : 8 bandes des graves (gauche) aux aigus (droite)."""
    if a <= 0: return
    n = len(levels); bw = w / n
    for i, lv in enumerate(levels):
        hh = max(8, h * lv)
        col = cols[i] if cols else SPARK
        f.rect(x0 + i * bw + 10, y - hh, bw - 20, hh, col, a, 10)
    f.rect(x0, y + 6, w, 4, LINE, a)
    if labels:
        f.text('graves', x0, y + 60, 34, MUTED, a, MONO, True, align='left')
        f.text('aigus', x0 + w, y + 60, 34, MUTED, a, MONO, True, align='right')


def voice_card(f, x, y, a, t, hi=0.0, seed=0):
    if a <= 0: return
    f.rect(x - 120, y - 60, 240, 120, OCEAN, a, 22)
    f.rect(x - 120, y - 60, 240, 120, SPARK if hi > 0 else LINE, a * (0.35 + 0.65 * hi) if hi > 0 else a * 0.7, 22)
    f.rect(x - 112, y - 52, 224, 104, OCEAN, a, 18)
    for k in range(9):
        hh = 14 + 30 * abs(math.sin(k * 1.7 + seed + t * 3))
        f.rect(x - 90 + k * 21, y - hh / 2, 10, hh, SPARK if hi > 0 else MUTED, a, 5)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Pourquoi ta voix change ?', W/2, 296, 46, SPARK, ha)

    # S1 — accroche (0–4) : l'onde bouge dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Ta voix sur', 440, 90, 0.05, INK, t_out=o)
        words(f, 'un enregistrement ?', 550, 84, 0.4, INK, t_out=o)
        words(f, 'C’est ta vraie voix.', 700, 84, 1.3, SPARK, t_out=o)
        wave(f, 120, 960, 1050, 180, fo, t + 0.6, SPARK, low=0.5, high=1.3)
        mic(f, W/2, 1330, fo * ease(seg(t, 0.6, 1.0)))

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Pourtant, elle te paraît', 440, 72, 4.2, INK, t_out=o1)
            words(f, 'plus aiguë, plus fine.', 550, 76, 4.9, SPARK, t_out=o1)
            p = ease(seg(t, 5.2, 6.6))
            wave(f, 120, 960, 960, 200, g1, t, MUTED, low=lerp(1.2, 0.25, p), high=lerp(0.6, 1.4, p))
            f.text('dans ta tête', W/2, 1240, 40, MUTED, g1 * (1 - p), MONO, True)
            f.text('sur l’enregistrement', W/2, 1240, 40, SPARK, g1 * p, MONO, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Comme si', 440, 84, 7.9, INK, t_out=o2)
            words(f, 'ce n’était pas toi.', 550, 84, 8.3, SPARK, t_out=o2)
            p = ease(seg(t, 8.6, 9.2))
            head(f, W/2 + 60, 1000, 210 * (0.8 + 0.2 * p), g2 * p)
            f.text('?', W/2 + 330, 820, 150, SPARK, g2 * ease(seg(t, 9.3, 9.6)) * bump(t, 9.3), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'D’où vient', 820, 120, 11.1, INK, t_out=12.7)
        words(f, 'ce décalage ?', 950, 120, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : les deux chemins
    if 13.5 <= t < 30.0:
        hx, hy, hr = W/2 + 90, 1000, 250
        gh = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, 29.4, 29.7))
        head(f, hx, hy, hr, gh)
        # A : par l'air (13.7–21.6)
        oa = 21.6
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Quand tu parles,', 430, 76, 13.7, INK, t_out=oa)
            words(f, 'le son sort de ta bouche…', 530, 64, 14.4, INK, t_out=oa)
            air_path(f, hx, hy, hr, ga, t, 15.2)
            f.text('…et revient par l’air.', W/2, 1440, 60, SPARK, ga * ease(seg(t, 17.4, 17.7)), DISPLAY, True)
        # B : par les os (21.8–29.6)
        ob = 29.4
        gb = ease(seg(t, 21.7, 22.1)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Mais il voyage aussi', 430, 72, 21.8, INK, t_out=ob)
            words(f, 'dans ton crâne.', 530, 76, 22.5, SPARK, t_out=ob)
            air_path(f, hx, hy, hr, gb * 0.35, t, 15.2)
            bone_path(f, hx, hy, hr, gb * ease(seg(t, 23.0, 23.5)), t)
            f.text('Tes os vibrent', W/2, 1400, 56, INK, gb * ease(seg(t, 25.0, 25.3)), DISPLAY, True)
            f.text('jusqu’à ton oreille.', W/2, 1475, 56, SPARK, gb * ease(seg(t, 25.8, 26.1)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Toi, tu entends', 470, 76, 30.0, INK, t_out=o)
        big_center(f, '2', 820, 300, SPARK, a, bump(t, 30.8, 0.18), font=DISPLAY)
        words(f, 'chemins.', 950, 80, 30.6, SPARK, t_out=o)
        f.rect(150, 1040, 780, 230, OCEAN, a * ease(seg(t, 32.2, 32.5)) * 0.9, 28)
        words(f, 'Le micro,', 1130, 60, 32.4, INK, t_out=o)
        words(f, 'un seul : l’air.', 1210, 60, 32.9, SPARK, t_out=o)
        f.text('T. Hullar, ORL · Scientific American', W/2, 1360, 30, MUTED,
               a * ease(seg(t, 33.6, 33.9)), MONO, False)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 130, 36.1, SPARK, t_out=37.9)
        oa = 43.2
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        base = [0.35, 0.45, 0.5, 0.55, 0.5, 0.45, 0.4, 0.35]
        boost = [1.0, 0.95, 0.8, 0.62, 0.5, 0.45, 0.4, 0.35]
        if ga > 0:
            words(f, 'Ton crâne renforce', 430, 76, 38.2, INK, t_out=oa)
            words(f, 'les graves.', 530, 84, 38.8, SPARK, t_out=oa)
            p = ease_io(seg(t, 39.4, 40.8))
            lv = [lerp(b, k, p) * (1 + 0.05 * math.sin(t * 6 + i)) for i, (b, k) in enumerate(zip(base, boost))]
            bars(f, 140, 1180, 800, 480, ga, lv)
            f.text('ta voix, dans ta tête : plus grave', W/2, 1380, 40, INK, ga * ease(seg(t, 41.0, 41.3)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 43.4, 43.8)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Le micro, lui,', 430, 80, 43.5, INK, t_out=ob)
            words(f, 'n’a pas ton crâne.', 530, 76, 44.1, SPARK, t_out=ob)
            p = ease_io(seg(t, 44.6, 45.8))
            lv = [lerp(k, b, p) * (1 + 0.05 * math.sin(t * 6 + i)) for i, (b, k) in enumerate(zip(base, boost))]
            bars(f, 140, 1180, 800, 480, gb, lv, cols=[MUTED] * 8)
            f.text('les graves en moins : voix plus fine', W/2, 1380, 40, SPARK, gb * ease(seg(t, 46.0, 46.3)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : l'étude de 2013
    if 48.0 <= t < 56.4:
        o1 = 52.2
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, '2013 : 80 personnes', 430, 72, 48.1, INK, t_out=o1)
            words(f, 'notent des voix.', 530, 72, 48.6, INK, t_out=o1)
            words(f, 'La leur est cachée dedans.', 640, 60, 49.6, SPARK, t_out=o1)
        g2 = ease(seg(t, 52.3, 52.6)) * (1 - seg(t, 55.9, 56.2))
        if g2 > 0:
            words(f, 'Sans la reconnaître,', 430, 72, 52.4, INK, t_out=55.9)
            words(f, 'ils la notent mieux.', 530, 76, 53.0, SPARK, t_out=55.9)
        gg = ease(seg(t, 48.2, 48.6)) * (1 - seg(t, 55.9, 56.2))
        for k in range(9):
            r, c = divmod(k, 3)
            p = ease(seg(t, 48.6 + 0.1 * k, 48.9 + 0.1 * k))
            hi = ease(seg(t, 50.2, 50.6)) if k == 4 else 0.0
            sc = 1.0
            voice_card(f, 220 + c * 320, 840 + r * 170, gg * p, t, hi=hi, seed=k)
        sa = gg * ease(seg(t, 53.4, 53.8))
        if sa > 0:
            for i in range(5):
                pp = ease(seg(t, 53.4 + 0.12 * i, 53.7 + 0.12 * i))
                f.circle(W/2 - 120 + 60 * i, 1380, 18, SPARK, gg * pp)
        f.text('Hughes et Harrison, Perception, 2013', W/2, 1470, 30, MUTED,
               gg * ease(seg(t, 50.8, 51.1)), MONO, False)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        wave(f, 160, 920, 860, 130, a, t, SPARK, low=0.5, high=1.2)
        words(f, 'Ta vraie voix, c’est celle', 1060, 60, 56.3, INK)
        words(f, 'que tout le monde entend.', 1150, 60, 57.8, SPARK)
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
    ev += [(50.2, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
