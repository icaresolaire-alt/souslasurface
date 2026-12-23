"""Pourquoi ta mine de crayon ne contient aucun plomb. Même structure que le pilote.

Sources :
- British Library, « The history of the pencil » : graphite très pur trouvé à Borrowdale, près de Keswick (Lake
  District), en 1564 ; terme « lead » « erroneous » ; crayon moderne inventé en 1795 par Nicolas-Jacques Conté ;
  dureté réglée par « the relative fractions of clay and graphite ».
- University of Waterloo, Earth Sciences Museum, « Graphite » : découvert en Cumbria au XVIe siècle (d'où
  « au XVIe siècle » à l'écran, les dates varient selon les sources) ; ressemble au plomb, appelé « black lead or
  plumbago » ; nommé en 1789 par A. G. Werner, du grec « graphein », écrire ; en 1752, vol et commerce de
  graphite volé deviennent un délit puni de travaux forcés ou de déportation ; garde armée devant la mine ;
  graphite et diamant, deux formes du carbone ; approvisionnement anglais coupé pour la France.
- Otley's Guide to the Lakes (1823, 5e éd. 1834), p. 179 : loi 25 Geo. II c. 10 (1751-1752) faisant un crime
  (felony) de voler le « wad » de Borrowdale ; préambule : utile « in the casting of bomb-shells, round shot,
  and cannon balls » ; garde parfois nécessaire.
- NPR, « Why Is It Called Pencil Lead? » (11 oct. 2016) : « not lead at all but a mineral called graphite » ;
  « plumbago » d'après le latin du plomb ; 1779 : « made entirely of carbon » ; Conté, coupé du graphite
  anglais, mélange graphite moulu et argile, en bâtonnets cuits au four.
- INPI, « L'histoire du crayon Conté » : brevet du 7 janvier 1795, graphite et argile cuits à haute température.
- historyofinformation.com (n° 1288) et RSC Education (4 août, Conté) : blocus britannique, graphite en poudre
  et argile cuits au four, dosage qui règle la dureté.
- Cult Pens, « Lead hardness » : « More graphite makes for a softer lead, and more clay makes for harder
  lead » ; « The softer the lead, the darker the marks ». Dick Blick, « Drawing Pencils 101 » : H = hard,
  B = black.
- Nobelprize.org, prix de physique 2010, « Popular information » : graphène, carbone d'un atome d'épaisseur,
  obtenu « from ordinary graphite such as is found in pencils » avec du ruban adhésif, par Andre Geim et
  Konstantin Novoselov.
Crayons, blocs, mines et feuillets d'atomes sont des schémas.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep079 précédent : cinema).
COVER = dict(tag='Histoire', l1='Pourquoi ta mine de crayon', l2='ne contient aucun plomb')

GRAPH = '#2b2f33'
LEADC = '#9aa3a8'
WOOD = '#d9a86c'
CLAY = '#b9764f'
PAPER = '#eef0ea'


def pencil(f, x, y, ang, L, a, core=GRAPH):
    """Crayon : (x, y) = pointe, ang = direction du corps depuis la pointe."""
    if a <= 0: return
    c = f.c
    c.save(); c.translate(x, y); c.rotate(ang)
    w = L * 0.09
    # bois taillé
    c.move_to(0, 0); c.line_to(L * 0.16, -w); c.line_to(L * 0.16, w); c.close_path()
    f.color(WOOD, a); c.fill()
    c.move_to(0, 0); c.line_to(L * 0.06, -w * 0.38); c.line_to(L * 0.06, w * 0.38); c.close_path()
    f.color(core, a); c.fill()
    # corps
    f.rect(L * 0.16, -w, L * 0.7, w * 2, SPARK, a, 4)
    f.rect(L * 0.16, -w * 0.25, L * 0.7, w * 0.5, '#d99a2b', a * 0.6)
    f.rect(L * 0.86, -w, L * 0.06, w * 2, LEADC, a)
    f.rect(L * 0.92, -w, L * 0.08, w * 2, RED, a, 6)
    c.restore()


def block(f, x, y, s, col, a, label=None, lab_col=INK):
    """Bloc de minerai (hexagone irrégulier)."""
    if a <= 0: return
    c = f.c
    pts = [(-1.0, -0.2), (-0.55, -0.85), (0.4, -0.95), (1.0, -0.3), (0.8, 0.7), (-0.3, 0.9), (-0.95, 0.5)]
    c.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]:
        c.line_to(x + px * s, y + py * s)
    c.close_path(); f.color(col, a); c.fill_preserve(); f.color(DEEP, a * 0.6); c.set_line_width(4); c.stroke()
    c.move_to(x - 0.55 * s, y - 0.85 * s); c.line_to(x - 0.1 * s, y - 0.1 * s); c.line_to(x + 1.0 * s, y - 0.3 * s)
    f.color('#ffffff', a * 0.12); c.set_line_width(3); c.stroke()
    if label:
        f.text(label, x, y + s * 1.35, 44, lab_col, a, MONO, True)


def scribble(f, x0, y0, wdt, p, a, col=GRAPH, width=8, amp=40, n=5):
    """Trait de crayon en zigzag tracé jusqu'à p (0-1). Renvoie la position de la pointe."""
    m = 60
    k = max(1, int(m * p))
    pts = [(x0 + wdt * j / m, y0 + amp * math.sin(j / m * n * 2 * math.pi)) for j in range(k + 1)]
    if a > 0 and p > 0:
        f.line(pts, col, a, width)
    return pts[-1]


def lattice(f, cx, cy, a, layers=4, sep=70, t=0.0, peel=0.0):
    """Feuillets d'atomes de carbone (graphite) ; peel soulève la couche du haut."""
    if a <= 0: return
    for L in range(layers):
        dy = -peel * 160 if L == 0 else 0
        y = cy - (layers - 1) * sep / 2 + L * sep + dy
        col = SPARK if (L == 0 and peel > 0) else MUTED
        xs = [cx - 330 + i * 60 + (30 if L % 2 else 0) for i in range(11)]
        f.line([(xs[0], y), (xs[-1], y)], col, a * 0.6, 4)
        for x in xs:
            f.circle(x, y, 13, col, a)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(110, 250, 860, 92, OCEAN, ha * 0.9, 46)
    f.text('Qu’y a-t-il dans ta mine ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : un crayon écrit dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Ta mine de plomb', 440, 84, 0.05, INK, t_out=o)
        words(f, 'ne contient aucun plomb.', 560, 70, 0.6, SPARK, t_out=o)
        f.rect(110, 820, 860, 420, PAPER, fo * 0.95, 20)
        p = ease_io(seg(t, 0.0, 3.6))
        tx, ty = scribble(f, 180, 1030, 720, p, fo, GRAPH, 9, 90, 3)
        pencil(f, tx, ty, -0.75, 420, fo)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Pourtant, on dit', 440, 84, 4.2, INK, t_out=o1)
            words(f, '« mine de plomb ».', 560, 90, 4.7, SPARK, t_out=o1)
            f.text('En anglais : « lead »,', W/2, 900, 60, INK, g1 * ease(seg(t, 5.4, 5.7)), DISPLAY, True)
            f.text('le plomb.', W/2, 980, 60, SPARK, g1 * ease(seg(t, 5.8, 6.1)), DISPLAY, True)
            pencil(f, lerp(W + 300, 260, ease(seg(t, 4.4, 5.4))), 1240, 0.0, 600, g1)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Et le plomb,', 440, 84, 7.9, INK, t_out=o2)
            words(f, 'c’est toxique.', 560, 96, 8.4, RED, t_out=o2)
            block(f, W/2, 940, 170, LEADC, g2 * ease(seg(t, 8.6, 9.0)), 'Pb : le plomb', MUTED)
            f.text('Alors, on mâchouille quoi ?', W/2, 1330, 56, MUTED, g2 * ease(seg(t, 9.5, 9.8)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Alors, qu’y a-t-il', 820, 92, 11.1, INK, t_out=12.7)
        words(f, 'dans ta mine ?', 940, 104, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : trois étapes
    if 13.5 <= t < 30.0:
        oa = 19.4
        ga = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'XVIe siècle, Angleterre', 440, 70, 13.7, MUTED, t_out=oa)
            words(f, 'On trouve une pierre noire', 540, 68, 14.1, INK, t_out=oa)
            words(f, 'qui écrit.', 630, 84, 14.6, SPARK, t_out=oa)
            f.text('Borrowdale, Cumbria', W/2, 760, 44, MUTED, ga * ease(seg(t, 15.0, 15.3)), MONO, True)
            f.rect(110, 1180, 860, 240, PAPER, ga * 0.95, 20)
            p = ease_io(seg(t, 16.0, 18.6))
            tx, ty = scribble(f, 200, 1300, 680, p, ga, GRAPH, 12, 50, 4)
            wob = 8 * math.sin(t * 3)
            block(f, tx + 60, ty - 120 + wob if p > 0 else 980 + wob, 95, GRAPH, ga)
        ob = 24.6
        gb = ease(seg(t, 19.6, 20.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Elle ressemble au plomb.', 440, 74, 19.7, INK, t_out=ob)
            words(f, 'On l’appelle « plombagine ».', 545, 66, 20.2, SPARK, t_out=ob)
            sh = ease(seg(t, 20.8, 21.6))
            block(f, lerp(W/2, 300, sh), 950, 140, LEADC, gb * sh, 'plomb', MUTED)
            block(f, lerp(W/2, 780, sh), 950 + 6 * math.sin(t * 3), 140, GRAPH, gb, 'pierre noire', MUTED)
            f.text('≈', W/2, 980, 120, SPARK, gb * ease(seg(t, 21.8, 22.1)), DISPLAY, True)
            f.text('Même éclat gris, même trace.', W/2, 1330, 52, INK, gb * ease(seg(t, 22.4, 22.7)), DISPLAY, True)
            f.text('Du latin « plumbum » : plomb.', W/2, 1410, 46, MUTED, gb * ease(seg(t, 23.0, 23.3)), DISPLAY, True)
        oc = 29.4
        gc = ease(seg(t, 24.8, 25.2)) * (1 - seg(t, oc, oc + 0.3))
        if gc > 0:
            words(f, '1779 : les chimistes tranchent.', 440, 64, 24.9, MUTED, t_out=oc)
            words(f, 'C’est du carbone.', 545, 84, 25.4, SPARK, t_out=oc)
            lattice(f, W/2, 900, gc * ease(seg(t, 25.8, 26.4)), 4, 70, t)
            f.text('1789 : on la baptise', W/2, 1230, 56, INK, gc * ease(seg(t, 26.8, 27.1)), DISPLAY, True)
            big_center(f, 'graphite', 1350, 110, SPARK, gc * ease(seg(t, 27.2, 27.5)), bump(t, 27.2, 0.12), DISPLAY)
            f.text('du grec graphein : écrire', W/2, 1450, 44, MUTED, gc * ease(seg(t, 27.9, 28.2)), MONO, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Plomb dans ta mine :', 470, 74, 30.0, INK, t_out=o)
        big_center(f, '0', 900, 360, SPARK, a, bump(t, 30.6, 0.15))
        f.text('Il n’y en a jamais eu.', W/2, 1080, 66, INK, a * ease(seg(t, 31.2, 31.5)), DISPLAY, True)
        f.text('Le nom est resté,', W/2, 1300, 54, MUTED, a * ease(seg(t, 32.2, 32.5)), DISPLAY, True)
        f.text('l’erreur avec.', W/2, 1375, 54, MUTED, a * ease(seg(t, 32.6, 32.9)), DISPLAY, True)

    # S6 — le retournement (36–48.4) : Conté et l'argile
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 130, 36.1, SPARK, t_out=37.9)
        oa = 42.4
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, '1795, France en guerre.', 440, 72, 38.2, INK, t_out=oa)
            words(f, 'Plus de graphite anglais.', 545, 70, 38.7, SPARK, t_out=oa)
            f.text('Nicolas-Jacques Conté mélange', W/2, 760, 48, MUTED, ga * ease(seg(t, 39.2, 39.5)), DISPLAY, True)
            mix = ease_io(seg(t, 39.6, 41.2))
            # deux tas qui se rejoignent dans un bâtonnet
            for i in range(14):
                ph = i * 0.9
                gx = lerp(300 + 40 * math.cos(ph), W/2 - 20 + (i % 7) * 8, mix)
                gy = lerp(980 + 40 * math.sin(ph), 1050, mix)
                cx2 = lerp(780 + 40 * math.cos(ph + 1), W/2 + 20 - (i % 7) * 8, mix)
                f.circle(gx, gy, 18, GRAPH, ga * (1 - mix * 0.7))
                f.circle(cx2, gy, 18, CLAY, ga * (1 - mix * 0.7))
            f.text('graphite', 300, 1140, 40, MUTED, ga * (1 - mix), MONO, True)
            f.text('argile', 780, 1140, 40, MUTED, ga * (1 - mix), MONO, True)
            f.rect(W/2 - 260, 1030, 520 * mix, 44, '#4a3b33', ga * mix, 22)
            heat = ease(seg(t, 41.2, 41.8))
            f.rect(W/2 - 260, 1030, 520 * mix, 44, RED, ga * heat * 0.35 * (0.7 + 0.3 * math.sin(t * 8)), 22)
            f.text('puis cuit au four.', W/2, 1300, 56, SPARK, ga * heat, DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 42.6, 43.0)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Le dosage règle', 440, 84, 42.7, INK, t_out=ob)
            words(f, 'la dureté.', 550, 96, 43.2, SPARK, t_out=ob)
            grades = ['4H', '2H', 'HB', '2B', '4B']
            for i, gname in enumerate(grades):
                k = ease(seg(t, 43.6 + i * 0.25, 43.9 + i * 0.25))
                x = 170 + i * 185
                dark = 0.25 + 0.75 * i / 4
                f.rect(x - 70, 760, 140, 360, PAPER, gb * k * 0.95, 14)
                f.line([(x - 40, 820 + j * 55) if j % 2 == 0 else (x + 40, 820 + j * 55) for j in range(5)],
                       GRAPH, gb * k * dark, 6 + 6 * i / 4)
                f.text(gname, x, 1180, 46, SPARK if gname == 'HB' else INK, gb * k, MONO, True)
            f.text('Plus d’argile : plus dur (H).', W/2, 1330, 50, INK, gb * ease(seg(t, 45.2, 45.5)), DISPLAY, True)
            f.text('Plus de graphite : plus noir (B).', W/2, 1405, 50, SPARK, gb * ease(seg(t, 45.8, 46.1)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : mine gardée, puis prix Nobel
    if 48.0 <= t < 56.4:
        oa = 52.2
        ga = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Ce graphite était si précieux', 440, 64, 48.1, INK, t_out=oa)
            words(f, 'que le voler devient un crime.', 540, 62, 48.6, SPARK, t_out=oa)
            big_center(f, '1752', 840, 170, SPARK, ga * ease(seg(t, 49.2, 49.5)), bump(t, 49.2, 0.12))
            # boulet de canon qui roule
            bx = lerp(-80, W/2, ease(seg(t, 49.8, 50.8)))
            f.circle(bx, 1080, 70, GRAPH, ga)
            f.circle(bx - 20, 1060, 18, '#ffffff', ga * 0.15)
            f.text('Il servait aussi à mouler', W/2, 1300, 50, INK, ga * ease(seg(t, 50.4, 50.7)), DISPLAY, True)
            f.text('les boulets de canon.', W/2, 1375, 50, MUTED, ga * ease(seg(t, 50.9, 51.2)), DISPLAY, True)
        ob = 55.9
        gb = ease(seg(t, 52.4, 52.8)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, '2010 : prix Nobel.', 440, 84, 52.5, INK, t_out=ob)
            words(f, 'Avec du graphite… et du scotch.', 545, 60, 52.9, SPARK, t_out=ob)
            peel = ease_io(seg(t, 53.6, 54.6))
            lattice(f, W/2, 960, gb, 4, 60, t, peel)
            f.rect(W/2 - 360, 960 - 90 - peel * 160 - 28, 720, 34, '#e8dcb0', gb * 0.55, 6)
            f.text('Une couche d’un seul atome :', W/2, 1300, 50, INK, gb * ease(seg(t, 54.2, 54.5)), DISPLAY, True)
            f.text('le graphène.', W/2, 1375, 58, SPARK, gb * ease(seg(t, 54.6, 54.9)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        pencil(f, W/2 - 300, 860, 0.0, 600, a)
        words(f, 'Ta mine de plomb, c’est du carbone', 1140, 54, 56.3, INK)
        words(f, 'mélangé à de l’argile.', 1225, 62, 57.8, SPARK)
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
    ev += [(41.2, clink()), (49.2, pop(260, 0.2))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
