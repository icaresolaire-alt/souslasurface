"""Pourquoi tu ne peux pas te chatouiller toi-même. Même structure que le pilote.

Sources :
- S.-J. Blakemore, D. M. Wolpert, C. D. Frith, « Central cancellation of self-produced tickle sensation »,
  Nature Neuroscience 1(7), 635-640, 1998 : le toucher qu'on se fait soi-même active moins le cortex
  somatosensoriel (et le cingulaire antérieur) ; le cervelet « predicting the specific sensory consequences of
  movements, providing the signal that is used to cancel the somatosensory response ».
- S.-J. Blakemore, C. D. Frith, D. M. Wolpert, « Spatio-temporal prediction modulates the perception of
  self-produced stimuli », Journal of Cognitive Neuroscience 11(5), 551-559, 1999 : 16 volontaires ; la main
  gauche guide un robot qui frotte une mousse sur la paume droite ; retards de 100, 200 et 300 ms, rotations de
  30, 60 et 90° ; notes de 0 à 10 ; le chatouillement augmente avec le retard ; « no significant difference
  between ratings at 200- and 300-msec delay and in the externally produced tactile stimuli condition ».
- Scientific American, réponse de S.-J. Blakemore « Why can't a person tickle himself? » (2003) : le cervelet
  prédit la sensation et cette prédiction annule la réponse des autres zones ; « the longer the delay, the more
  tickly it feels ».
- Irish Times, D. Ahlstrom, 11 sept. 2000, « Tickling yourself just doesn't work » (cervelet, cortex
  somatosensoriel et cingulaire antérieur).
- S. S. Shergill, P. M. Bays, C. D. Frith, D. M. Wolpert, « Two eyes for an eye: the neuroscience of force
  escalation », Science 301, 187, 2003 : 6 paires, chacun rend la pression reçue ; « a 38% mean escalation on
  each turn » ; la force qu'on produit soi-même paraît environ deux fois plus faible ; communiqué UCL (oct. 2003,
  « Playground fights are wired in the brain ») : la force « escalated quickly ».
Mains, robot, jauges et ondes sont schématiques (seuls 200 ms, 1999, 2003 et 38 % sont des chiffres sourcés).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep062 précédent).
COVER = dict(tag='Psychologie', l1='Pourquoi tu ne peux pas', l2='te chatouiller toi-même')

SKIN = '#d9b48c'


def hand(f, x, y, a, s=1.0, wig=0.0, t=0.0, flip=False):
    """Main ouverte schématique, paume vers le haut ; wig fait bouger les doigts."""
    if a <= 0: return
    f.rect(x - 95 * s, y - 70 * s, 190 * s, 170 * s, SKIN, a, 50 * s)
    for k in range(4):
        dx = (-66 + 44 * k) * s
        h = (150 - 18 * abs(k - 1.5)) * s
        off = wig * 18 * s * math.sin(t * 14 + k * 1.3)
        f.rect(x + dx - 18 * s, y - 70 * s - h + off, 36 * s, h + 30 * s, SKIN, a, 18 * s)
    tx = x + 60 * s if not flip else x - 140 * s
    f.rect(tx, y - 20 * s, 80 * s, 44 * s, SKIN, a, 22 * s)


def feather(f, x, y, a, ang=0.0):
    """Petite plume dorée."""
    if a <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(ang)
    f.line([(0, 90), (0, -90)], SPARK, a, 6)
    for j in range(7):
        yy = -70 + 22 * j; ln = 50 - 4 * abs(j - 3)
        f.line([(0, yy), (-ln, yy - 26)], SPARK, a * 0.85, 5)
        f.line([(0, yy), (ln, yy - 26)], SPARK, a * 0.85, 5)
    c.restore()


def gauge(f, y, val, a, label='chatouille'):
    """Jauge horizontale 0 → 1."""
    if a <= 0: return
    f.text(label, 150, y - 26, 34, MUTED, a, MONO, False, 'left')
    f.rect(150, y, 780, 46, OCEAN, a, 23)
    if val > 0.01:
        f.rect(150, y, max(46, 780 * val), 46, SPARK, a, 23)


def wave(f, x0, y, w, amp, ph, col, a, width=8):
    pts = [(x0 + i * w / 60, y + amp * math.sin(i / 60 * 4 * math.pi + ph)) for i in range(61)]
    f.line(pts, col, a, width)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(110, 236, 860, 92, OCEAN, ha * 0.9, 46)
    f.text('Qui efface la chatouille ?', W/2, 296, 46, SPARK, ha)

    # S1 — accroche (0–4) : une plume s'agite dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Essaie de te', 470, 104, 0.05, INK, t_out=o)
        words(f, 'chatouiller.', 600, 110, 0.4, INK, t_out=o)
        words(f, 'Impossible.', 780, 110, 1.6, SPARK, t_out=o)
        hand(f, W/2, 1300, fo, 1.1)
        feather(f, W/2 + 40 * math.sin(t * 9), 1130 + 20 * math.sin(t * 7), fo, 0.5 + 0.3 * math.sin(t * 9))

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Même doigt.', 470, 100, 4.2, INK, t_out=o1)
            words(f, 'Même peau.', 600, 100, 4.9, INK, t_out=o1)
            # deux mains côte à côte, une seule jauge monte
            hand(f, 300, 1150, g1, 0.8)
            hand(f, 780, 1150, g1, 0.8)
            f.text('un autre', 300, 1290, 38, MUTED, g1, MONO, False)
            f.text('toi', 780, 1290, 38, MUTED, g1, MONO, False)
            p = ease(seg(t, 5.6, 6.6))
            f.rect(240, 1330, 120, 26, OCEAN, g1, 13); f.rect(240, 1330, 120 * p, 26, SPARK, g1, 13)
            f.rect(720, 1330, 120, 26, OCEAN, g1, 13); f.rect(720, 1330, 12 * p, 26, SPARK, g1, 13)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Et pourtant,', 470, 96, 7.9, INK, t_out=o2)
            words(f, 'rien ne se passe.', 600, 96, 8.4, SPARK, t_out=o2)
            hand(f, W/2, 1250, g2, 1.0)
            feather(f, W/2 + 60 * math.sin(t * 6), 1080, g2, 0.5)
            f.text('0 / 10', W/2, 1480, 56, MUTED, g2 * ease(seg(t, 9.2, 9.5)), MONO, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Qui efface', 820, 120, 11.1, INK, t_out=12.7)
        words(f, 'la chatouille ?', 950, 110, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : le robot et le retard
    if 13.5 <= t < 30.0:
        oa = 21.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '1999, Londres.', 440, 84, 13.7, SPARK, t_out=oa)
            words(f, 'Un robot frotte ta paume.', 560, 62, 14.6, INK, t_out=oa)
            words(f, 'Ta main le guide.', 650, 62, 16.4, INK, t_out=oa)
            # main gauche sur une poignée, main droite sous la mousse
            sw = math.sin(t * 6)
            pa = ease(seg(t, 15.0, 15.4))
            f.rect(160, 1000, 760, 14, LINE, ga * pa, 7)
            hand(f, 290, 1280, ga * pa, 0.75, 0.3, t)
            f.circle(290 + 40 * sw, 1110, 34, CAPITAL, ga * pa)
            f.line([(290 + 40 * sw, 1076), (290 + 40 * sw, 1014)], CAPITAL, ga * pa, 10)
            hand(f, 790, 1280, ga * pa, 0.75)
            f.line([(790 + 40 * sw, 1014), (790 + 40 * sw, 1150)], CAPITAL, ga * pa, 10)
            f.rect(790 + 40 * sw - 60, 1150, 120, 40, SPARK, ga * pa, 14)
            f.text('toi', 290, 1430, 36, MUTED, ga * pa, MONO, False)
            f.text('mousse', 790, 1430, 36, MUTED, ga * pa, MONO, False)
            gq = ga * ease(seg(t, 18.4, 18.7))
            f.text('Ça ne chatouille pas.', W/2, 1520, 52, INK, gq, DISPLAY, True)
        ob = 29.4
        gb = ease(seg(t, 21.6, 22.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Puis le robot', 440, 84, 21.7, INK, t_out=ob)
            words(f, 'réagit en retard.', 550, 84, 22.3, SPARK, t_out=ob)
            # compteur de retard 0 → 100 → 200 ms et jauge qui monte
            p = seg(t, 23.6, 27.6)
            steps = (0, 100, 200)
            idx = min(2, int(p * 3))
            ms = steps[idx]
            big_center(f, f'{ms} ms', 850, 150, SPARK if ms == 200 else INK, gb * ease(seg(t, 23.4, 23.7)),
                       bump(t, 23.6 + 4 / 3 * idx, 0.12))
            # ligne du temps : geste, puis contact décalé
            y = 1000
            f.line([(150, y), (930, y)], LINE, gb, 6)
            f.circle(300, y, 18, INK, gb)
            f.text('geste', 300, y + 60, 32, MUTED, gb, MONO, False)
            cx = 300 + 2.6 * ms
            f.circle(cx, y, 18, SPARK, gb * ease(seg(t, 23.6, 23.9)))
            f.text('contact', cx, y - 40, 32, SPARK, gb * ease(seg(t, 23.6, 23.9)) * (1 if ms else 0), MONO, False)
            target = (0.15, 0.45, 0.75)[idx]
            gauge(f, 1240, target * ease(seg(t, 23.8 + 4 / 3 * idx, 24.3 + 4 / 3 * idx)) +
                  ((0.15, 0.45)[idx - 1] if idx else 0) * (1 - ease(seg(t, 23.8 + 4 / 3 * idx, 24.3 + 4 / 3 * idx))),
                  gb * ease(seg(t, 23.6, 23.9)))
            f.text('Plus le retard grandit, plus ça chatouille.', W/2, 1440, 40, MUTED,
                   gb * ease(seg(t, 26.0, 26.3)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Avec un retard de', 470, 76, 30.0, INK, t_out=o)
        big_center(f, '200 ms', 790, 170, SPARK, a, bump(t, 30.8, 0.18))
        words(f, 'ça chatouille autant', 960, 66, 31.2, INK, t_out=o)
        words(f, 'que si ce n’était pas toi.', 1050, 66, 31.8, SPARK, t_out=o)
        f.rect(170, 1150, 740, 150, OCEAN, a * ease(seg(t, 32.8, 33.1)) * 0.9, 28)
        words(f, 'Un cinquième de seconde.', 1245, 54, 33.0, INK, t_out=o)
        f.text('Blakemore, Frith, Wolpert, 1999', W/2, 1380, 30, MUTED, a * ease(seg(t, 33.6, 33.9)), MONO, False)

    # S6 — le retournement (36–48.4) : la prédiction annule la sensation
    if 36.0 <= t < 48.4:
        words(f, 'Pourquoi ?', 900, 130, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Ton cervelet prédit', 440, 76, 38.2, INK, t_out=oa)
            words(f, 'ce que tu vas sentir.', 540, 76, 38.8, SPARK, t_out=oa)
            ph = t * 4
            m = ease(seg(t, 40.0, 41.0))
            f.text('prévu', 150, 760, 34, MUTED, ga, MONO, False, 'left')
            wave(f, 150, 840, 780, 60, ph, MUTED, ga * ease(seg(t, 39.4, 39.7)))
            f.text('senti', 150, 960, 34, MUTED, ga, MONO, False, 'left')
            wave(f, 150, 1040, 780, 60 * (1 - m), ph, SPARK, ga * ease(seg(t, 39.6, 39.9)))
            f.text('Prévu = effacé.', W/2, 1240, 70, INK, ga * ease(seg(t, 41.0, 41.3)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Avec le retard,', 440, 80, 42.7, INK, t_out=ob)
            words(f, 'la prédiction tombe à côté.', 540, 66, 43.3, SPARK, t_out=ob)
            ph = t * 4
            sh = 1.6 * ease(seg(t, 44.2, 45.0))
            f.text('prévu', 150, 760, 34, MUTED, gb, MONO, False, 'left')
            wave(f, 150, 840, 780, 60, ph, MUTED, gb)
            f.text('senti', 150, 960, 34, MUTED, gb, MONO, False, 'left')
            wave(f, 150, 1040, 780, 60 * (0.25 + 0.75 * sh / 1.6), ph + sh, SPARK, gb)
            f.text('La surprise revient.', W/2, 1240, 64, INK, gb * ease(seg(t, 45.4, 45.7)), DISPLAY, True)
            f.text('Et ça chatouille.', W/2, 1330, 64, SPARK, gb * ease(seg(t, 46.0, 46.3)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : la bagarre qui monte
    if 48.0 <= t < 56.4:
        o1 = 52.2
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Ça explique aussi', 440, 80, 48.1, INK, t_out=o1)
            words(f, 'les bagarres.', 550, 90, 48.7, SPARK, t_out=o1)
            words(f, 'Ta propre force te paraît', 700, 54, 49.6, INK, t_out=o1)
            words(f, 'deux fois plus faible.', 780, 62, 50.2, SPARK, t_out=o1)
            # deux doigts qui se poussent
            p = ease(seg(t, 49.4, 49.8)); push = 20 * math.sin(t * 5)
            f.rect(150, 1080 + push * 0, 330 + push, 70, SKIN, g1 * p, 35)
            f.rect(600 + push, 1080, 330, 70, SKIN, g1 * p, 35)
            f.text('Shergill et al., 2003', W/2, 1300, 30, MUTED, g1 * ease(seg(t, 50.6, 50.9)), MONO, False)
        g2 = ease(seg(t, 52.3, 52.6)) * (1 - seg(t, 55.9, 56.2))
        if g2 > 0:
            words(f, '« Rends la même pression. »', 440, 60, 52.4, INK, t_out=55.9)
            words(f, 'Chacun appuie plus fort.', 540, 64, 53.0, SPARK, t_out=55.9)
            for k in range(8):
                p = ease(seg(t, 53.4 + 0.2 * k, 53.6 + 0.2 * k))
                h = 40 * 1.38 ** k
                x = 190 + 100 * k
                f.rect(x - 34, 1400 - h * p, 68, h * p, SPARK if k % 2 else INK, g2, 10)
            f.text('+38 % à chaque tour', W/2, 1490, 48, SPARK, g2 * ease(seg(t, 54.4, 54.7)), MONO, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        feather(f, W/2 + 120 * math.sin((t - 56) * 1.3), 860, a * 0.9, 0.4 * math.sin((t - 56) * 2))
        words(f, 'Ton cerveau ignore ce qu’il prévoit.', 1120, 52, 56.3, INK)
        words(f, 'Il ne sent que la surprise.', 1205, 62, 57.8, SPARK)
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
    ev += [(45.4, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
