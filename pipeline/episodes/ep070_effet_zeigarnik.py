"""L'effet Zeigarnik : retient-on mieux ce qui n'est pas fini ? Même structure que le pilote.

Sources (vérifiées le 13 déc. 2026) :
- B. Zeigarnik, « Das Behalten erledigter und unerledigter Handlungen », Psychologische Forschung 9, 1927
  (traduction anglaise « On Finished and Unfinished Tasks », copie gwern.net) : 18 à 22 petites tâches par
  personne, la moitié interrompues ; premier groupe de 32 sujets : « an average memory advantage of 90 per cent
  enjoyed by interrupted tasks (i.e. IR/CR = 1.9) » ; autres séries proches de 2. Rappel testé après coup.
- C. M. MacLeod, « Zeigarnik and von Restorff: The memory effects and the stories behind them », Memory &
  Cognition 48, 2020 : expérience 1 = 32 adultes, 22 tâches, IR/CR = 1,9 ; anecdote du serveur racontée en
  plusieurs versions (Boring 1957, MacKinnon), attribuée à Kurt Lewin ; revue de Van Bergen : « less than half »
  des études destinées à montrer l'effet l'ont retrouvé. Simply Psychology « Zeigarnik effect » : anecdote
  « may be apocryphal » ; « roughly twice as many ».
- Ghibellini et Meier (Univ. de Berne), « Interruption, recall and resumption: a meta-analysis of the Zeigarnik
  and Ovsiankina effects », Humanities and Social Sciences Communications 12, 2025 : « We found no memory
  advantage for unfinished tasks but found a general tendency to resume tasks » ; Wikipedia « Zeigarnik effect ».
- M. Ovsiankina, « Die Wiederaufnahme unterbrochener Handlungen », Psychologische Forschung 11, 1928.
- Cliffhangers et effet Zeigarnik : Wikipedia « Zeigarnik effect » (formulé à l'écran sans chiffre).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep069 = cinema, ici chill).
COVER = dict(tag='Psychologie', l1='Ce que tu ne finis pas,', l2='tu le retiens mieux ?')

GREEN = '#5fbf8a'


def stamp(f, text, col, x, y, t, t0, size=88, a=1.0):
    p = seg(t, t0, t0 + 0.35)
    if p <= 0 or a <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.rotate(-0.12)
    s = lerp(1.6, 1.0, ease(p)); c.scale(s, s)
    w = f.width(text, size) + 70
    f.rect(-w / 2, -size * 0.78, w, size * 1.3, DEEP, 0.92 * ease(p) * a, 8)
    c.set_line_width(10); f.color(col, ease(p) * a); c.rectangle(-w / 2, -size * 0.78, w, size * 1.3); c.stroke()
    f.text(text, 0, size * 0.32, size, col, ease(p) * a)
    c.restore()


def checkbox(f, x, y, s, a, done=0.0, col=INK):
    if a <= 0: return
    f.rect(x, y, s, s, LINE, a, 10)
    f.c.set_line_width(5); f.color(col, a * 0.8); f.c.rectangle(x, y, s, s); f.c.stroke()
    if done > 0:
        d = clamp(done)
        p1 = (x + s * 0.2, y + s * 0.55); p2 = (x + s * 0.42, y + s * 0.78); p3 = (x + s * 0.85, y + s * 0.22)
        if d < 0.4:
            q = d / 0.4; f.line([p1, (lerp(p1[0], p2[0], q), lerp(p1[1], p2[1], q))], SPARK, a, 9)
        else:
            q = (d - 0.4) / 0.6
            f.line([p1, p2, (lerp(p2[0], p3[0], q), lerp(p2[1], p3[1], q))], SPARK, a, 9)


def bar(f, x, y, w, h, p, col, a):
    if a <= 0: return
    f.rect(x, y, w, h, LINE, a, h / 2)
    if p > 0: f.rect(x, y, max(h, w * clamp(p)), h, col, a, h / 2)


def ticket(f, x, y, a, lines, paid, t):
    """Bon de commande : les lignes s'effacent quand il est payé."""
    if a <= 0: return
    f.rect(x, y, 260, 330, '#efe6d2', a, 14)
    for k in range(5):
        f.circle(x + 26 + k * 52, y + 330, 14, DEEP, a)
    f.text('TABLE', x + 130, y + 52, 28, '#6b5a3c', a, MONO, True)
    for i, l in enumerate(lines):
        f.text(l, x + 130, y + 118 + i * 52, 34, '#2a2a2a', a * (1 - 0.85 * paid), DISPLAY, True)
    if paid > 0:
        c = f.c; c.save(); c.translate(x + 130, y + 200); c.rotate(-0.3)
        s = lerp(1.5, 1.0, ease(paid)); c.scale(s, s)
        f.c.set_line_width(7); f.color(RED, ease(paid) * a); c.rectangle(-95, -42, 190, 72); c.stroke()
        f.text('PAYÉ', 0, 14, 50, RED, ease(paid) * a)
        c.restore()


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Mieux retenu si pas fini ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : une barre bloquée à 70 % qui clignote dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Une tâche pas finie', 430, 86, 0.05, INK, t_out=o)
        words(f, 'te reste en tête.', 545, 92, 0.45, SPARK, t_out=o)
        p = 0.25 + 0.45 * ease_io(seg(t, 0.0, 1.4))
        bar(f, 160, 980, 760, 70, p, SPARK, fo)
        blink = 0.6 + 0.4 * math.sin(t * 7)
        f.text(f'{int(round(p * 100))} %', W/2, 1180, 90, INK, fo * (blink if t > 1.4 else 1), MONO, True)
        checkbox(f, W/2 - 70, 760, 140, fo * ease(seg(t, 0.3, 0.6)))

    # S2 — enjeu (4–11) : le serveur
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Un serveur retient', 430, 88, 4.2, INK, t_out=o1)
            words(f, 'les commandes en cours.', 545, 74, 4.6, SPARK, t_out=o1)
            for k, ls in enumerate([['café', 'tarte'], ['thé', 'soupe'], ['vin', 'steak']]):
                ticket(f, 110 + k * 300, 840 + 14 * math.sin(t * 2 + k), g1 * ease(seg(t, 4.8 + 0.25 * k, 5.1 + 0.25 * k)),
                       ls, 0.0, t)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Une fois payées,', 430, 92, 7.9, INK, t_out=o2)
            words(f, 'il les oublie.', 545, 96, 8.3, SPARK, t_out=o2)
            for k, ls in enumerate([['café', 'tarte'], ['thé', 'soupe'], ['vin', 'steak']]):
                ticket(f, 110 + k * 300, 840, g2, ls, ease(seg(t, 8.7 + 0.3 * k, 9.0 + 0.3 * k)), t)
            f.text('une anecdote, peut-être enjolivée', W/2, 1330, 38, MUTED, g2 * ease(seg(t, 9.0, 9.3)), DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Ce qui n’est pas fini,', 800, 88, 11.0, INK, t_out=12.5)
        words(f, 'on le retient mieux ?', 930, 92, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : Bluma Zeigarnik, Berlin, 1927 (13.6–17.8)
        oa = 17.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Berlin, 1927.', 430, 96, 13.6, INK, t_out=oa)
            words(f, 'Bluma Zeigarnik teste.', 545, 76, 14.0, SPARK, t_out=oa)
            # silhouette de chercheuse + carnet
            f.circle(W/2, 820, 85, CAPITAL, ga)
            f.rect(W/2 - 150, 920, 300, 300, CAPITAL, ga, 120)
            f.rect(W/2 + 40, 1000, 170, 210, '#efe6d2', ga * ease(seg(t, 14.6, 14.9)), 10)
            for k in range(5):
                q = seg(t, 15.0 + 0.3 * k, 15.3 + 0.3 * k)
                f.line([(W/2 + 62, 1040 + k * 34), (W/2 + 62 + 125 * q, 1040 + k * 34)], '#6b5a3c', ga, 5)
            f.text('psychologue', W/2, 1330, 40, MUTED, ga * ease(seg(t, 14.8, 15.1)), DISPLAY, True)
        # B : 22 petites tâches, la moitié interrompues (18.0–24.4)
        ob = 24.4
        gb = ease(seg(t, 17.9, 18.3)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, '22 petites tâches.', 430, 92, 18.0, INK, t_out=21.0)
            words(f, 'La moitié coupées net.', 545, 78, 18.4, SPARK, t_out=21.0)
            words(f, 'Plus tard :', 430, 92, 21.2, INK, t_out=ob)
            words(f, 'de quoi te souviens-tu ?', 545, 68, 21.6, SPARK, t_out=ob)
            for i in range(22):
                cx = 175 + (i % 6) * 146; cy = 760 + (i // 6) * 150
                a = gb * ease(seg(t, 18.2 + 0.04 * i, 18.5 + 0.04 * i))
                cut = (i % 2 == 1)
                if cut:
                    p = ease(seg(t, 19.0 + 0.05 * i, 19.4 + 0.05 * i))
                    f.rect(cx - 55, cy - 55, 110, 110, LINE, a, 14)
                    f.rect(cx - 55, cy - 55, 110 * lerp(1.0, 0.5, p), 110, SPARK, a * 0.85, 14)
                    f.line([(cx - 55 + 110 * lerp(1.0, 0.5, p), cy - 62), (cx - 55 + 110 * lerp(1.0, 0.5, p), cy + 62)],
                           RED, a * p, 6)
                else:
                    f.rect(cx - 55, cy - 55, 110, 110, EARTH, a * 0.9, 14)
                    checkbox(f, cx - 30, cy - 30, 60, a, seg(t, 19.0 + 0.05 * i, 19.5 + 0.05 * i), INK)
            la = gb * ease(seg(t, 19.6, 19.9))
            f.rect(170, 1400, 40, 40, EARTH, la, 8); f.text('finies', 230, 1432, 38, MUTED, la, DISPLAY, True, 'left')
            f.rect(580, 1400, 40, 40, SPARK, la, 8); f.text('coupées', 640, 1432, 38, MUTED, la, DISPLAY, True, 'left')
        # C : le rappel, barres (24.6–29.6)
        oc = 29.5
        gc = ease(seg(t, 24.5, 24.9)) * (1 - seg(t, oc, oc + 0.3))
        if gc > 0:
            words(f, 'Tâches citées', 430, 96, 24.6, INK, t_out=oc)
            words(f, 'de mémoire', 545, 96, 25.0, SPARK, t_out=oc)
            base = 1350; hmax = 560
            p1 = ease_io(seg(t, 25.6, 27.0)); p2 = ease_io(seg(t, 26.2, 28.4))
            f.rect(230, base - hmax / 1.9 * p1, 240, hmax / 1.9 * p1, EARTH, gc, 16)
            f.rect(610, base - hmax * p2, 240, hmax * p2, SPARK, gc, 16)
            f.line([(150, base), (930, base)], MUTED, gc, 4)
            f.text('finies', 350, base + 70, 44, INK, gc, DISPLAY, True)
            f.text('coupées', 730, base + 70, 44, INK, gc, DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Les tâches coupées :', 500, 80, 30.0, INK, t_out=o)
        big_center(f, '×1,9', 820, 300, SPARK, a, bump(t, 31.0, 0.14), font=DISPLAY)
        b = a * ease(seg(t, 32.2, 32.5))
        f.rect(140, 980, 800, 300, OCEAN, b * 0.9, 30)
        f.text('presque deux fois', W/2, 1090, 60, INK, b, DISPLAY, True)
        f.text('plus souvent retenues', W/2, 1180, 54, MUTED, a * ease(seg(t, 32.6, 32.9)), DISPLAY, True)
        f.text('Zeigarnik, 1927', W/2, 1400, 36, MUTED, a * ease(seg(t, 33.0, 33.3)), MONO, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le hic ?', 900, 130, 36.1, SPARK, t_out=37.9)
        # A : les réplications (38.1–43.0)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'D’autres refont', 430, 92, 38.2, INK, t_out=oa)
            words(f, 'l’expérience.', 545, 96, 38.6, SPARK, t_out=oa)
            for i in range(10):
                x = 180 + (i % 5) * 180; y = 800 + (i // 5) * 190
                ok = i in (1, 4, 7, 8)
                q = ease(seg(t, 39.0 + 0.15 * i, 39.3 + 0.15 * i))
                f.circle(x, y, 62, OCEAN, ga * q)
                f.circle(x, y, 62, GREEN if ok else RED, ga * q, 6)
                f.text('oui' if ok else 'non', x, y, 38, GREEN if ok else RED, ga * q, DISPLAY, True, 'center', 'middle')
            f.rect(140, 1180, 800, 130, OCEAN, ga * ease(seg(t, 40.8, 41.1)) * 0.9, 28)
            f.text('Moins d’une sur deux', W/2, 1240, 52, INK, ga * ease(seg(t, 41.0, 41.3)), DISPLAY, True)
            f.text('retrouve l’effet.', W/2, 1292, 44, MUTED, ga * ease(seg(t, 41.2, 41.5)), DISPLAY, True)
        # B : la méta-analyse de 2025 (43.2–47.9)
        ob = 47.9
        gb = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Bilan de 2025 :', 430, 92, 43.3, INK, t_out=ob)
            words(f, 'mieux retenu ?', 545, 96, 43.7, SPARK, t_out=ob)
            stamp(f, 'PAS PROUVÉ', RED, W/2, 900, t, 44.4, 100, gb)
            b = gb * ease(seg(t, 45.4, 45.7))
            f.rect(140, 1080, 800, 300, OCEAN, b * 0.9, 30)
            f.text('Mais tu as envie', W/2, 1190, 56, INK, b, DISPLAY, True)
            f.text('de la reprendre.', W/2, 1270, 56, SPARK, gb * ease(seg(t, 45.8, 46.1)), DISPLAY, True)
            stamp(f, 'VRAI', GREEN, 790, 1380, t, 46.6, 64, gb)
            f.text('effet Ovsiankina, 1928', 380, 1460, 32, MUTED, gb * ease(seg(t, 46.6, 46.9)), MONO, True)

    # S7 — l'escalade (48–56.4) : les séries
    if 48.0 <= t < 56.4:
        o1 = 56.0
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Les séries coupent', 430, 86, 48.1, INK, t_out=52.2)
            words(f, 'au moment clé.', 545, 92, 48.5, SPARK, t_out=52.2)
            words(f, 'Et tu lances', 430, 92, 52.4, INK, t_out=o1)
            words(f, 'l’épisode suivant.', 545, 88, 52.8, SPARK, t_out=o1)
            # écran
            f.rect(120, 720, 840, 500, '#05101a', g1, 24)
            f.c.set_line_width(6); f.color(CAPITAL, g1); f.c.rectangle(120, 720, 840, 500); f.c.stroke()
            p = ease_io(seg(t, 48.6, 51.2))
            bar(f, 170, 1150, 740, 18, p * 0.98, RED, g1)
            if t < 51.3:
                f.circle(W/2, 940, 70, INK, g1 * 0.25)
                f.color(INK, g1 * 0.6); f.c.move_to(W/2 - 22, 905); f.c.line_to(W/2 + 38, 940); f.c.line_to(W/2 - 22, 975); f.c.close_path(); f.c.fill()
            else:
                c = ease(seg(t, 51.3, 51.6))
                f.text('À SUIVRE…', W/2, 900, 64, INK, g1 * c, MONO, True)
                n = max(0, 5 - int((t - 52.4) / 0.6)) if t > 52.4 else 5
                bw = ease(seg(t, 52.4, 52.7))
                f.rect(W/2 - 260, 980, 520, 110, SPARK, g1 * bw, 55)
                f.text(f'Épisode suivant  {n}', W/2, 1052, 44, DEEP, g1 * bw, DISPLAY, True)
                if t > 55.2:
                    r = seg(t, 55.2, 55.8)
                    f.circle(W/2, 1035, 60 + 260 * r, SPARK, g1 * (1 - r) * 0.5, 6)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        bar(f, 200, 760, 680, 56, 0.6 + 0.05 * math.sin(t * 2.4), SPARK, a)
        words(f, 'Ce qui n’est pas fini', 1000, 76, 56.3, INK)
        words(f, 'ton cerveau veut le reprendre.', 1090, 60, 57.8, SPARK)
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
    ev += [(44.4, pop(260, 0.15)), (46.6, ding(880, amp=0.18))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
