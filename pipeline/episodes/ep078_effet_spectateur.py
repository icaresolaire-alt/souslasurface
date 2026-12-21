"""L'effet spectateur : plus il y a de témoins, moins chacun aide. Même structure que le pilote.

Sources (vérifiées le 21 déc. 2026) :
- J. M. Darley et B. Latané, « Bystander intervention in emergencies: diffusion of responsibility »,
  Journal of Personality and Social Psychology 8(4), 377-383, 1968 (texte intégral, copie ucdenver.edu) :
  étudiants de New York University, discussion par interphone, un participant (enregistré) fait une crise ;
  tableau 1, « % responding by end of fit » : groupe de 2 (seul avec la victime) 85 %, groupe de 3 (1 autre
  témoin) 62 %, groupe de 6 (4 autres témoins) 31 % ; temps 52 s, 93 s, 166 s ; « The responsibility for
  helping was diffused among the observers ». Mêmes chiffres : arabpsychology.com « The Seizure Study ».
- R. Philpot, L. S. Liebst, M. Levine, W. Bernasco, M. R. Lindegaard, « Would I be helped? Cross-national
  CCTV footage shows that intervention is the norm in public conflicts », American Psychologist, 2020
  (doi 10.1037/amp0000469 ; résumé, dépôt de l'université d'Exeter) : 219 conflits filmés à Amsterdam,
  Lancaster et Le Cap ; « in 9 of 10 public conflicts, at least 1 bystander ... will do something to help » ;
  plus de témoins, plus de chances que quelqu'un intervienne. PsyPost (13 oct. 2021) : environ 91 %.
- Conseil de désigner une personne précise : Florida Institute of Technology, « Psychology Science Minute
  #004 - Bystander Effect » (« select a specific person to help you ») ; Popular Science, 2 mars 2021
  (« Singling out individuals is particularly helpful »). 112 : numéro d'urgence européen.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro (ep077 = chill, ici une autre ambiance).
COVER = dict(tag='Psychologie', l1='Plus il y a de témoins,', l2='moins chacun t’aide')

GREEN = '#5fbf8a'


def person(f, x, y, s, col, a):
    """Silhouette simple : tête + buste arrondi (s = hauteur totale)."""
    if a <= 0: return
    f.circle(x, y - s * 0.32, s * 0.18, col, a)
    f.rect(x - s * 0.28, y - s * 0.08, s * 0.56, s * 0.48, col, a, s * 0.22)


def crowd_pos(n, cols, x0, y0, dx, dy):
    return [(x0 + (i % cols) * dx + (dx / 2 if (i // cols) % 2 else 0), y0 + (i // cols) * dy) for i in range(n)]


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Plus nombreux, moins d’aide ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : des témoins apparaissent un à un dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Plus il y a de témoins,', 430, 80, 0.05, INK, t_out=o)
        words(f, 'moins chacun t’aide.', 545, 88, 0.6, SPARK, t_out=o)
        pts = crowd_pos(14, 5, 190, 800, 170, 190)
        for i, (x, y) in enumerate(pts):
            if x > 960: continue
            q = ease(seg(t, 0.0 + 0.16 * i, 0.25 + 0.16 * i))
            person(f, x, y + 6 * math.sin(t * 3 + i), 130, CAPITAL, fo * q)
        # la personne en difficulté, au centre, qui clignote
        pa = fo * (0.55 + 0.45 * math.sin(t * 6))
        f.circle(W/2, 1460, 70, SPARK, pa * 0.25)
        f.text('?', W/2, 1460, 90, SPARK, fo, DISPLAY, True, 'center', 'middle')

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Ton intuition :', 430, 92, 4.2, INK, t_out=o1)
            words(f, 'plus de monde, plus d’aide.', 545, 72, 4.6, SPARK, t_out=o1)
            n = 1 + int(9 * ease_io(seg(t, 4.8, 7.0)))
            for i in range(n):
                person(f, 170 + i * 82, 1000, 100, CAPITAL, g1)
            p = 0.15 + 0.75 * ease_io(seg(t, 4.8, 7.0))
            f.rect(160, 1150, 760, 60, LINE, g1, 30)
            f.rect(160, 1150, 760 * p, 60, GREEN, g1, 30)
            f.text('chances d’être aidé', W/2, 1290, 40, MUTED, g1, DISPLAY, True)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Les psychologues', 430, 92, 7.9, INK, t_out=o2)
            words(f, 'ont mesuré l’inverse.', 545, 80, 8.3, SPARK, t_out=o2)
            for i in range(10):
                person(f, 170 + i * 82, 1000, 100, CAPITAL, g2)
            p = 0.9 - 0.62 * ease_io(seg(t, 8.6, 10.0))
            f.rect(160, 1150, 760, 60, LINE, g2, 30)
            f.rect(160, 1150, 760 * p, 60, RED, g2, 30)
            f.text('aide de chacun', W/2, 1290, 40, MUTED, g2, DISPLAY, True)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Plus on est nombreux,', 800, 84, 11.0, INK, t_out=12.5)
        words(f, 'moins on aide ?', 930, 96, 11.4, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        # A : New York, 1968, discussion à l'interphone (13.6–17.8)
        oa = 17.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'New York, 1968.', 430, 96, 13.6, INK, t_out=oa)
            words(f, 'Des étudiants à l’interphone.', 545, 66, 14.0, SPARK, t_out=oa)
            for k in range(6):
                x = 150 + (k % 3) * 270; y = 780 + (k // 3) * 300
                q = ease(seg(t, 14.4 + 0.15 * k, 14.7 + 0.15 * k))
                f.rect(x, y, 240, 260, OCEAN, ga * q * 0.95, 18)
                f.c.set_line_width(4); f.color(LINE, ga * q); f.c.rectangle(x, y, 240, 260); f.c.stroke()
                person(f, x + 120, y + 165, 130, CAPITAL, ga * q)
                # micro
                f.circle(x + 190, y + 60, 16, MUTED, ga * q)
            f.text('chacun seul dans sa cabine', W/2, 1430, 40, MUTED, ga * ease(seg(t, 15.6, 15.9)), DISPLAY, True)
        # B : la crise (18.0–24.4)
        ob = 24.4
        gb = ease(seg(t, 17.9, 18.3)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Une voix fait une crise', 430, 82, 18.0, INK, t_out=21.0)
            words(f, 'au micro.', 545, 96, 18.4, SPARK, t_out=21.0)
            words(f, 'Qui va chercher', 430, 92, 21.2, INK, t_out=ob)
            words(f, 'de l’aide ?', 545, 96, 21.6, SPARK, t_out=ob)
            # haut-parleur + onde
            cx, cy = W/2, 960
            f.rect(cx - 210, cy - 60, 90, 120, CAPITAL, gb, 12)
            f.color(CAPITAL, gb); f.c.move_to(cx - 120, cy - 60); f.c.line_to(cx - 40, cy - 130)
            f.c.line_to(cx - 40, cy + 130); f.c.line_to(cx - 120, cy + 60); f.c.close_path(); f.c.fill()
            for k in range(3):
                r = 70 + k * 70 + 25 * math.sin(t * 9 - k)
                f.c.set_line_width(10); f.color(SPARK, gb * (0.9 - 0.25 * k))
                f.c.new_sub_path(); f.c.arc(cx - 40, cy, r, -0.7, 0.7); f.c.stroke()
            f.text('(un enregistrement)', W/2, 1210, 40, MUTED, gb * ease(seg(t, 19.0, 19.3)), DISPLAY, True)
            # chronomètre
            if t > 21.2:
                s = int((t - 21.2) * 20)
                f.text(f'{s // 60}:{s % 60:02d}', W/2, 1400, 80, INK, gb * ease(seg(t, 21.4, 21.7)), MONO, True)
        # C : les résultats (24.6–29.6)
        oc = 29.5
        gc = ease(seg(t, 24.5, 24.9)) * (1 - seg(t, oc, oc + 0.3))
        if gc > 0:
            words(f, 'Ont prévenu', 430, 96, 24.6, INK, t_out=oc)
            words(f, 'avant la fin de la crise', 545, 70, 25.0, SPARK, t_out=oc)
            base = 1300; hmax = 560
            data = [(0.85, 'seul', '85\u00a0%', GREEN), (0.62, '+1 témoin', '62\u00a0%', SPARK), (0.31, '+4 témoins', '31\u00a0%', RED)]
            for k, (v, lab, txt, col) in enumerate(data):
                x = 150 + k * 290
                p = ease_io(seg(t, 25.5 + 0.5 * k, 26.9 + 0.5 * k))
                h = hmax * v * p
                f.rect(x, base - h, 200, h, col, gc, 16)
                f.text(txt, x + 100, base - h - 24, 58, INK, gc * ease(seg(t, 26.6 + 0.5 * k, 26.9 + 0.5 * k)), DISPLAY, True)
                f.text(lab, x + 100, base + 70, 42, INK, gc, DISPLAY, True)
            f.line([(120, base), (960, base)], MUTED, gc, 4)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Avec 4 autres témoins :', 500, 78, 30.0, INK, t_out=o)
        big_center(f, '31\u00a0%', 820, 300, SPARK, a, bump(t, 31.0, 0.14), font=DISPLAY)
        b = a * ease(seg(t, 32.2, 32.5))
        f.rect(140, 980, 800, 300, OCEAN, b * 0.9, 30)
        f.text('contre 85 %', W/2, 1090, 60, INK, b, DISPLAY, True)
        f.text('quand on est seul', W/2, 1180, 54, MUTED, a * ease(seg(t, 32.6, 32.9)), DISPLAY, True)
        f.text('Darley et Latané, 1968', W/2, 1400, 36, MUTED, a * ease(seg(t, 33.0, 33.3)), MONO, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Pourquoi ?', 900, 130, 36.1, SPARK, t_out=37.9)
        # A : la responsabilité se dilue (38.1–43.0)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Chacun se dit :', 430, 92, 38.2, INK, t_out=oa)
            words(f, '« un autre s’en occupe ».', 545, 72, 38.6, SPARK, t_out=oa)
            cx, cy, R = W/2, 960, 230
            sp = ease_io(seg(t, 39.6, 40.8))
            n = 5
            for k in range(n):
                a0 = -math.pi / 2 + k * 2 * math.pi / n; a1 = a0 + 2 * math.pi / n
                mid = (a0 + a1) / 2; off = 70 * sp
                ox, oy = cx + off * math.cos(mid), cy + off * math.sin(mid)
                f.color(SPARK, ga * lerp(1.0, 0.45, sp))
                f.c.move_to(ox, oy); f.c.arc(ox, oy, R * lerp(1.0, 0.75, sp), a0 + 0.03 * sp, a1 - 0.03 * sp)
                f.c.close_path(); f.c.fill()
            f.text('responsabilité', W/2, 1330, 52, INK, ga * ease(seg(t, 39.2, 39.5)), DISPLAY, True)
            f.text('diluée entre tous', W/2, 1400, 46, SPARK, ga * ease(seg(t, 40.8, 41.1)), DISPLAY, True)
        # B : mais dans la vraie rue (43.2–47.9)
        ob = 47.9
        gb = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Mais dans la rue,', 430, 92, 43.3, INK, t_out=ob)
            words(f, '219 disputes filmées :', 545, 76, 43.7, SPARK, t_out=ob)
            helped = set(range(219))
            # 20 cas sans aide, répartis
            for j in range(20): helped.discard((j * 47 + 5) % 219)
            for i in range(219):
                x = 150 + (i % 20) * 40; y = 680 + (i // 20) * 40
                q = ease(seg(t, 44.0 + 0.006 * i, 44.2 + 0.006 * i))
                f.rect(x, y, 32, 32, SPARK if i in helped else LINE, gb * q, 6)
            b = gb * ease(seg(t, 45.6, 45.9))
            f.rect(140, 1180, 800, 230, OCEAN, b * 0.9, 30)
            f.text('9 fois sur 10,', W/2, 1270, 64, SPARK, b, DISPLAY, True)
            f.text('quelqu’un intervient.', W/2, 1350, 54, INK, gb * ease(seg(t, 46.0, 46.3)), DISPLAY, True)
            f.text('Philpot et al., 2020', W/2, 1480, 34, MUTED, gb * ease(seg(t, 46.3, 46.6)), MONO, True)

    # S7 — l'escalade (48–56.4) : le bon réflexe
    if 48.0 <= t < 56.4:
        o1 = 56.0
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Besoin d’aide ?', 430, 92, 48.1, INK, t_out=52.2)
            words(f, 'Désigne quelqu’un.', 545, 92, 48.5, SPARK, t_out=52.2)
            words(f, '« Toi, en rouge,', 430, 92, 52.4, INK, t_out=o1)
            words(f, 'appelle le 112. »', 545, 92, 52.8, SPARK, t_out=o1)
            pts = crowd_pos(13, 5, 190, 820, 170, 190)
            chosen = 7
            sel = ease(seg(t, 50.0, 50.5))
            for i, (x, y) in enumerate(pts):
                if x > 960: continue
                col = RED if i == chosen and sel > 0 else CAPITAL
                aa = g1 * (lerp(1.0, 0.45, sel) if i != chosen else 1.0)
                person(f, x, y, 130, col, aa)
            cx, cy = pts[chosen]
            if sel > 0:
                f.circle(cx, cy - 20, 95 + 8 * math.sin(t * 5), SPARK, g1 * sel, 6)
                # flèche qui désigne
                f.line([(cx, cy + 330), (cx, cy + 110)], SPARK, g1 * sel, 10)
                f.line([(cx - 40, cy + 150), (cx, cy + 110), (cx + 40, cy + 150)], SPARK, g1 * sel, 10)
            if t > 53.6:
                q = ease(seg(t, 53.6, 54.0))
                f.rect(W/2 - 200, 1360, 400, 120, SPARK, g1 * q, 60)
                f.text('112', W/2, 1442, 70, DEEP, g1 * q, MONO, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        for i in range(5):
            person(f, 260 + i * 140, 820, 120, SPARK if i == 2 else CAPITAL, a * (1.0 if i == 2 else 0.5))
        words(f, 'Dans une foule, chacun attend.', 1010, 64, 56.3, INK)
        words(f, 'Sois celui qui commence.', 1100, 70, 57.8, SPARK)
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
    ev += [(45.6, ding(880, amp=0.18)), (50.0, pop(260, 0.15))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
