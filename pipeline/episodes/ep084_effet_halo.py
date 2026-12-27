"""L'effet de halo : beau ou sympa, donc doué ? Même structure que le pilote.

Sources (vérifiées le 27 déc. 2026) :
- E. L. Thorndike, « A constant error in psychological ratings », Journal of Applied Psychology 4, 25-29, 1920
  (texte intégral, copie gwern.net) : militaires notés par leurs supérieurs (plan de notation de W. D. Scott) ;
  qualités physiques, intelligence, leadership, qualités personnelles (caractère) ; corrélations « higher than
  reality » ; « a halo of general merit is extended to influence the rating for the special ability » ;
  « the constant error of the 'halo,' as we may call it ». Concordant : Wikipedia « Halo effect » (miroir,
  « The correlations are too high and too even » ; physique-intelligence 0,31, physique-leadership 0,39,
  physique-caractère 0,28), Simply Psychology « Halo Effect », EBSCO Research Starters « Halo effect ».
- R. E. Nisbett et T. D. Wilson, « The halo effect: evidence for unconscious alteration of judgments »,
  JPSP 35(4), 250-256, 1977 (texte intégral, deepblue.lib.umich.edu) : 118 étudiants de l'université du Michigan ;
  un enseignant belge francophone à l'accent prononcé, deux entretiens filmés (chaleureux / froid) ; accent jugé
  agréable par « about half » des étudiants (version chaleureuse), irritant pour « the overwhelming majority »
  (version froide) ; la majorité nie que l'impression ait influencé ses notes ; le groupe « froid » dit que
  l'accent a fait baisser sa sympathie : « the subjects appear to have gotten matters precisely backwards ».
  Concordant : skepdic.com « halo effect », spring.org.uk, IFLScience (14 déc. 2023).
- D. Landy et H. Sigall, « Beauty is talent », JPSP 29(3), 299-304, 1974 : 60 étudiants notent une dissertation
  attribuée à une étudiante ; note de la version mal écrite (sur 9) : 5,2 avec une photo jugée attirante,
  2,7 avec une photo jugée peu attirante (Wikipedia « Halo effect ») ; écart le plus grand pour la copie faible
  (Simply Psychology) ; copies mieux notées quand l'auteure est attirante (Nisbett et Wilson 1977, p. 251).
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
COVER = dict(tag='Psychologie', l1='Pourquoi les gens beaux', l2='te semblent plus doués')

GREEN = '#5fbf8a'
QUAL = ['Physique', 'Intelligence', 'Caractère', 'Leadership']


def halo(f, x, y, rx, a, width=10):
    if a <= 0: return
    c = f.c; c.save(); c.translate(x, y); c.scale(1, 0.28)
    c.new_sub_path(); c.arc(0, 0, rx, 0, 2 * math.pi); c.restore()
    f.color(SPARK, a); c.set_line_width(width); c.stroke()


def face(f, x, y, r, col, a, mood=1.0):
    """Visage simple : tête, yeux, bouche (mood 1 = sourire, -1 = moue)."""
    if a <= 0: return
    f.circle(x, y, r, col, a)
    f.circle(x - r * 0.35, y - r * 0.15, r * 0.09, DEEP, a)
    f.circle(x + r * 0.35, y - r * 0.15, r * 0.09, DEEP, a)
    c = f.c; f.color(DEEP, a); c.set_line_width(max(4, r * 0.08)); c.set_line_cap(1)
    c.new_sub_path()
    if mood >= 0:
        c.arc(x, y + r * 0.05, r * 0.45, 0.22 * math.pi, 0.78 * math.pi)
    else:
        c.arc(x, y + r * 0.75, r * 0.45, 1.22 * math.pi, 1.78 * math.pi)
    c.stroke()


def bars(f, x, y, w, vals, col, a, labels=True, h=34, gap=96):
    for k, v in enumerate(vals):
        yy = y + k * gap
        if labels:
            f.text(QUAL[k], x, yy - 12, 36, MUTED, a, DISPLAY, True, 'left')
        f.rect(x, yy, w, h, LINE, a, h / 2)
        f.rect(x, yy, max(h, w * v), h, col, a, h / 2)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Une qualité colore tout ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : un visage dont l'auréole s'allume dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Beau, donc doué ?', 430, 92, 0.05, INK, t_out=o)
        words(f, 'Ton cerveau triche.', 545, 88, 0.6, SPARK, t_out=o)
        s = 1 + 0.03 * math.sin(t * 4)
        face(f, W/2, 1000, 190 * s, CAPITAL, fo, 1)
        g = ease(seg(t, 0.0, 1.2))
        f.circle(W/2, 1000, 260 + 30 * math.sin(t * 3), SPARK, fo * g * 0.12)
        halo(f, W/2, 760, 170 * (0.6 + 0.4 * g), fo * g, 14)

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Tu crois juger', 430, 92, 4.2, INK, t_out=o1)
            words(f, 'chaque qualité à part.', 545, 80, 4.6, SPARK, t_out=o1)
            base = [0.8, 0.35, 0.6, 0.25]
            vals = [b + 0.08 * math.sin(t * 2 + k) for k, b in enumerate(base)]
            vals = [v * ease_io(seg(t, 4.8 + 0.2 * k, 5.6 + 0.2 * k)) for k, v in enumerate(vals)]
            bars(f, 170, 800, 740, vals, CAPITAL, g1, gap=150, h=46)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'En vrai, une impression', 430, 76, 7.9, INK, t_out=o2)
            words(f, 'déteint sur tout.', 545, 92, 8.3, SPARK, t_out=o2)
            base = [0.8, 0.35, 0.6, 0.25]
            p = ease_io(seg(t, 8.6, 9.8))
            vals = [lerp(b, 0.82, p) for b in base]
            bars(f, 170, 800, 740, vals, SPARK if p > 0.5 else CAPITAL, g2, gap=150, h=46)
            halo(f, W/2, 665, 260, g2 * p * 0.9, 10)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Une seule qualité', 800, 92, 11.0, INK, t_out=12.5)
        words(f, 'peut tout colorer ?', 930, 92, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : l'armée américaine note ses officiers (13.6–21.8)
        oa = 21.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Des militaires', 430, 92, 13.6, INK, t_out=17.6)
            words(f, 'notés par leurs chefs.', 545, 76, 14.0, SPARK, t_out=17.6)
            words(f, 'Quatre notes', 430, 92, 17.8, INK, t_out=oa)
            words(f, 'censées être séparées.', 545, 76, 18.2, SPARK, t_out=oa)
            # trois militaires, chacun avec ses quatre barres
            levels = [0.85, 0.55, 0.25]
            for j, lv in enumerate(levels):
                x = 120 + j * 290
                q = ease(seg(t, 14.4 + 0.3 * j, 14.8 + 0.3 * j))
                face(f, x + 120, 790, 70, CAPITAL, ga * q, 1 if j < 2 else -1)
                f.rect(x + 70, 860, 100, 40, CAPITAL, ga * q, 12)
                for k in range(4):
                    v = lv + 0.05 * math.sin(k * 2.1 + j)
                    p = ease_io(seg(t, 15.6 + 0.25 * j + 0.1 * k, 16.8 + 0.25 * j + 0.1 * k))
                    hh = 360 * v * p
                    bx = x + 20 + k * 55
                    f.rect(bx, 1360 - hh, 42, hh, SPARK if k == 0 else CAPITAL, ga * q, 10)
                f.line([(x + 10, 1362), (x + 240, 1362)], MUTED, ga * q, 3)
            lab = ga * ease(seg(t, 18.6, 18.9))
            f.text('physique, intelligence, caractère, leadership', W/2, 1450, 34, MUTED, lab, DISPLAY, True)
            # les barres montent et descendent ensemble
            if t > 19.4:
                f.text('tout monte et descend ensemble', W/2, 1520, 36, SPARK, ga * ease(seg(t, 19.4, 19.7)), DISPLAY, True)
        # B : Thorndike nomme l'effet (22.0–29.6)
        ob = 29.5
        gb = ease(seg(t, 22.1, 22.5)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, "Thorndike, 1920 :", 430, 92, 22.2, INK, t_out=25.6)
            words(f, "des notes trop liées.", 545, 92, 22.6, SPARK, t_out=25.6)
            words(f, 'Il appelle ça', 430, 92, 25.8, INK, t_out=ob)
            words(f, 'l’effet de halo.', 545, 96, 26.2, SPARK, t_out=ob)
            face(f, W/2, 1040, 170, CAPITAL, gb, 1)
            g = ease(seg(t, 26.4, 27.2))
            f.circle(W/2, 1040, 240 + 20 * math.sin(t * 3), SPARK, gb * g * 0.12)
            halo(f, W/2, 800, 160, gb * max(0.25, g), 14)
            f.text('halo = auréole', W/2, 1400, 44, MUTED, gb * ease(seg(t, 27.4, 27.7)), DISPLAY, True)

    # S5 — la réponse (30–36) : même prof, même accent
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, '1977 : un même prof,', 430, 80, 30.0, INK, t_out=o)
        words(f, 'sympa ou froid.', 545, 88, 30.4, SPARK, t_out=o)
        big_center(f, 'Son accent ?', 760, 110, INK, a, bump(t, 31.2, 0.14), font=DISPLAY)
        for k, (mood, col, l1, l2) in enumerate([(1, GREEN, 'sympa :', 'agréable 1 fois sur 2'),
                                                  (-1, RED, 'froid :', 'irritant presque pour tous')]):
            y = 900 + k * 300
            q = a * ease(seg(t, 31.8 + 0.9 * k, 32.2 + 0.9 * k))
            f.rect(110, y, 860, 250, OCEAN, q * 0.95, 30)
            face(f, 230, y + 125, 80, col, q, mood)
            f.text(l1, 350, y + 105, 50, col, q, DISPLAY, True, 'left')
            f.text(l2, 350, y + 175, 42, INK, q, DISPLAY, True, 'left')
        f.text('Nisbett et Wilson, 1977', W/2, 1520, 34, MUTED, a * ease(seg(t, 33.4, 33.7)), MONO, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le pire ?', 900, 130, 36.1, SPARK, t_out=37.9)
        # A : ils jurent que non (38.1–43.0)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'La plupart jurent', 430, 92, 38.2, INK, t_out=oa)
            words(f, 'que ça n’a rien changé.', 545, 74, 38.6, SPARK, t_out=oa)
            shake = 18 * math.sin(t * 14) * seg(t, 39.4, 40.2) * (1 - seg(t, 40.6, 41.0))
            face(f, W/2 - 150 + shake, 1050, 150, CAPITAL, ga, 0.2)
            q = ga * ease(seg(t, 39.6, 40.0))
            f.rect(W/2 + 40, 780, 320, 150, INK, q, 40)
            f.color(INK, q); f.c.move_to(W/2 + 80, 920); f.c.line_to(W/2 + 40, 990); f.c.line_to(W/2 + 150, 925)
            f.c.close_path(); f.c.fill()
            f.text('Non !', W/2 + 200, 880, 72, DEEP, q, DISPLAY, True)
            f.text('pas influencés, disent-ils', W/2, 1330, 44, MUTED, ga * ease(seg(t, 40.6, 40.9)), DISPLAY, True)
        # B : ils inversent la cause (43.2–47.9)
        ob = 47.9
        gb = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Certains accusent', 430, 92, 43.3, INK, t_out=ob)
            words(f, 'l’accent de les agacer.', 545, 76, 43.7, SPARK, t_out=ob)
            q = gb * ease(seg(t, 44.0, 44.4))
            f.rect(110, 850, 360, 160, OCEAN, q, 30); f.text('impression', 290, 945, 46, INK, q)
            f.rect(610, 850, 360, 160, OCEAN, q, 30); f.text('accent', 790, 945, 46, INK, q)
            flip = ease_io(seg(t, 45.2, 45.9))
            # flèche : vraie cause (impression -> accent) puis inversée par les étudiants
            y = 1110
            col = GREEN if flip < 0.5 else RED
            x0, x1 = (lerp(300, 780, flip), lerp(780, 300, flip))
            f.line([(x0, y), (x1, y)], col, q, 12)
            d = 1 if x1 > x0 else -1
            f.line([(x1 - d * 45, y - 40), (x1, y), (x1 - d * 45, y + 40)], col, q, 12)
            f.text('la vraie cause', W/2, 1230, 40, GREEN, q * (1 - flip), DISPLAY, True)
            f.text('ce qu’ils croient', W/2, 1230, 40, RED, q * flip, DISPLAY, True)
            b = gb * ease(seg(t, 46.2, 46.5))
            f.text('Ils ont tout inversé.', W/2, 1400, 60, SPARK, b, DISPLAY, True)

    # S7 — l'escalade (48–56.4) : même copie, autre photo
    if 48.0 <= t < 56.4:
        o1 = 56.0
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Même copie ratée,', 430, 92, 48.1, INK, t_out=52.2)
            words(f, 'deux photos d’auteure.', 545, 80, 48.5, SPARK, t_out=52.2)
            words(f, 'Note sur 9 :', 430, 96, 52.4, INK, t_out=o1)
            words(f, 'la beauté rapporte.', 545, 88, 52.8, SPARK, t_out=o1)
            for k, (mood, col, sc, txt, lab) in enumerate([(1, SPARK, 5.2, '5,2', 'photo jugée belle'),
                                                           (-1, CAPITAL, 2.7, '2,7', 'jugée peu attirante')]):
                x = 140 + k * 430
                q = g1 * ease(seg(t, 49.0 + 0.4 * k, 49.4 + 0.4 * k))
                # copie
                f.rect(x, 700, 370, 420, INK, q * 0.92, 18)
                for li in range(6):
                    f.rect(x + 40, 860 + li * 38, 290 - 40 * (li % 2), 12, MUTED, q, 6)
                f.rect(x + 40, 730, 110, 110, DEEP, q, 12)
                face(f, x + 95, 785, 40, col, q, mood)
                if t > 52.6:
                    p = ease_io(seg(t, 52.8 + 0.5 * k, 53.8 + 0.5 * k))
                    hh = 300 * (sc / 9) * p
                    f.rect(x + 110, 1460 - hh, 150, hh, col, g1, 14)
                    f.text(txt, x + 185, 1440 - hh, 64, INK, g1 * ease(seg(t, 53.6 + 0.5 * k, 53.9 + 0.5 * k)), MONO, True)
                f.text(lab, x + 185, 1170, 34, MUTED, q, DISPLAY, True)
            f.line([(120, 1462), (960, 1462)], MUTED, g1 * ease(seg(t, 52.6, 52.9)), 4)
            f.text('Landy et Sigall, 1974', W/2, 1530, 32, MUTED, g1 * ease(seg(t, 54.4, 54.7)), MONO, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        face(f, W/2, 820, 110, CAPITAL, a, 1)
        halo(f, W/2, 680, 110, a * (0.6 + 0.4 * math.sin(t * 3)), 10)
        words(f, 'Une bonne impression', 1040, 72, 56.3, INK)
        words(f, 'ne prouve rien.', 1130, 80, 57.8, SPARK)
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
    ev += [(26.4, ding(880, amp=0.18))]
    ev += [(31.2, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(45.2, pop(260, 0.15))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
