"""Pourquoi la charge de ton téléphone ralentit à 80 %. Même structure que le pilote.

Sources :
- Notebookcheck, 8 nov. 2025 (test ChargerLAB, iPhone 17, adaptateur Apple 40 W, 25 °C) : 50 % en 19 min, 80 % en
  44 min, charge complète en 1 h 42. Donc 102 - 44 = 58 min pour les 20 derniers % (calcul). Courbe moyenne des
  adaptateurs 40, 70 et 140 W : 70 % en 30 min (sert seulement à la forme de la courbe).
- GSMArena, test du Galaxy S25 Ultra (45 W) : 72 % en 30 min, 100 % en 59 min : même allure sur un autre téléphone,
  mais moins marquée, d'où la mention « variable selon le modèle ».
- Apple, « Why Lithium-ion? » : charge rapide jusqu'à 80 %, puis charge lente.
- Engadget, 9 nov. 2026 : courant constant jusqu'à la limite de tension, puis courant qui baisse ; ions comparés à des
  passagers qui montent dans un bus ; dépôt de lithium métallique (« lithium plating ») si on force. SlashGear, 22 mars
  2026 : même mécanisme, dépôt permanent. Battery University BU-409 : deux étapes, jusqu'à 4,20 V par cellule.
- EPA, présentation du 30 mai 2024 : beaucoup de voitures électriques chargent très lentement après environ 80 % ;
  le temps de 10 à 80 % sert de repère. Kelley Blue Book, 5 janv. 2024 : même constat.
- Université du Michigan (SEAS) : recharger à 80 % plutôt qu'à 100 % pour ménager la batterie.
Bus, électrode et courbe de la voiture : schémas.
"""
import math
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
COVER = dict(tag='Tech', l1='Pourquoi la charge de ton téléphone', l2='ralentit à 80\u00a0%')

# ---------- courbe de charge (points mesurés, interpolation monotone) ----------
PX = [0, 19, 30, 44, 102]; PY = [0, 50, 70, 80, 100]
_h = [PX[i+1] - PX[i] for i in range(4)]; _d = [(PY[i+1] - PY[i]) / _h[i] for i in range(4)]
_m = [_d[0]] + [2 * _d[i-1] * _d[i] / (_d[i-1] + _d[i]) for i in range(1, 4)] + [0.12]


def level(m):
    """Niveau de batterie (%) après m minutes."""
    m = clamp(m, 0, 102)
    i = max(k for k in range(4) if m >= PX[k])
    h = _h[i]; s = (m - PX[i]) / h
    return ((2*s**3 - 3*s**2 + 1) * PY[i] + (s**3 - 2*s**2 + s) * h * _m[i]
            + (-2*s**3 + 3*s**2) * PY[i+1] + (s**3 - s**2) * h * _m[i+1])


def phone(f, x, y, s, pct, a, t, label=True, col=None):
    """Téléphone centré en (x, y), rempli à pct %."""
    if a <= 0: return
    w, h = 340*s, 660*s
    f.rect(x - w/2 - 12*s, y - h/2 - 12*s, w + 24*s, h + 24*s, CAPITAL, a, 60*s)
    f.rect(x - w/2, y - h/2, w, h, DEEP, a, 50*s)
    col = col or (EARTH if pct < 80 else SPARK)
    c = f.c; c.save(); c.new_path()
    r = 50*s
    c.arc(x+w/2-r, y-h/2+r, r, -math.pi/2, 0); c.arc(x+w/2-r, y+h/2-r, r, 0, math.pi/2)
    c.arc(x-w/2+r, y+h/2-r, r, math.pi/2, math.pi); c.arc(x-w/2+r, y-h/2+r, r, math.pi, 1.5*math.pi)
    c.close_path(); c.clip()
    top = y + h/2 - h * pct / 100
    f.color(col, a * 0.9); c.move_to(x - w/2, y + h/2)
    for i in range(21):
        c.line_to(x - w/2 + w*i/20, top + 7*s*math.sin(i*0.6 + t*5))
    c.line_to(x + w/2, y + h/2); c.close_path(); c.fill(); c.restore()
    f.rect(x - 50*s, y - h/2 + 22*s, 100*s, 22*s, CAPITAL, a, 11*s)
    if label: f.text(f'{int(pct + 1e-6)} %', x, y, 92*s, INK, a, MONO, True, 'center', 'middle')


def car(f, x, y, s, a):
    """Voiture de profil (roues posées en y)."""
    if a <= 0: return
    c = f.c; f.color(CAPITAL, a); c.new_path()
    c.move_to(x - 230*s, y - 40*s); c.line_to(x - 225*s, y - 110*s); c.line_to(x - 130*s, y - 130*s)
    c.curve_to(x - 80*s, y - 215*s, x + 60*s, y - 215*s, x + 115*s, y - 130*s)
    c.line_to(x + 215*s, y - 105*s); c.line_to(x + 230*s, y - 40*s); c.close_path(); c.fill()
    f.color(DEEP, a); c.move_to(x - 95*s, y - 132*s)
    c.curve_to(x - 60*s, y - 190*s, x + 40*s, y - 190*s, x + 80*s, y - 132*s); c.close_path(); c.fill()
    for dx in (-135, 135):
        f.circle(x + dx*s, y - 38*s, 42*s, DEEP, a); f.circle(x + dx*s, y - 38*s, 30*s, MUTED, a)


def hm(m):
    m = int(m + 1e-6)
    return f'{m} min' if m < 60 else f'1 h {m - 60:02d}'


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 13.0, 13.5)) * (1 - seg(t, 29.8, 30.2))
    f.rect(110, 250, 860, 92, OCEAN, ha * 0.9, 46)
    f.text('Combien de temps pour finir ?', W/2, 311, 46, SPARK, ha)

    # S1 — accroche (0–4) : le téléphone se remplit dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Chargé à 80 %.', 420, 112, 0.05, INK, t_out=o)
        words(f, 'Mais pas à mi-chemin.', 550, 88, 1.7, SPARK, t_out=o)
        phone(f, W/2, 1030, 1.1 * bump(t, 1.5, 0.06), 8 + 72 * ease_io(seg(t, 0, 1.5)), fo, t)

    # S2 — enjeu (4–11) : ce que dirait l'intuition
    if 4.0 <= t < 11.2:
        o = 7.4; g = ease(seg(t, 4.1, 4.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'De 0 à 80 % :', 480, 92, 4.2, INK, t_out=o)
        f.rect(130, 640, 820, 150, LINE, g, 30)
        f.rect(130, 640, max(40, 820 * 0.8 * ease_io(seg(t, 4.5, 6.0))), 150, EARTH, g, 30)
        big_center(f, f'{round(44 * ease_io(seg(t, 4.5, 6.0)))} min', 1010, 190, INK, g, bump(t, 6.0, 0.1))
        f.text('iPhone 17, chargeur 40 W', W/2, 1110, 38, MUTED, g * ease(seg(t, 5.2, 5.5)), MONO, False)
        o = 10.8; g = ease(seg(t, 7.7, 8.0)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Il reste 20 %.', 480, 92, 7.8, INK, t_out=o)
        f.rect(130, 640, 820, 150, LINE, g, 30); f.rect(130, 640, 656, 150, EARTH, g, 30)
        f.rect(796, 640, 154, 150, SPARK, g * (0.45 + 0.35 * math.sin(t * 5)), 30)
        words(f, 'L’intuition dit :', 920, 70, 8.5, MUTED, t_out=o)
        big_center(f, '11 min', 1110, 190, RED, g * ease(seg(t, 9.0, 9.3)), bump(t, 9.0, 0.14))
        f.text('quatre fois moins que 44', W/2, 1210, 44, MUTED, g * ease(seg(t, 9.4, 9.7)), DISPLAY, False)

    # S3 — la question (11–13.4)
    if 11.0 <= t < 13.6:
        words(f, 'Combien de temps', 840, 104, 11.1, INK, t_out=12.9)
        words(f, 'pour finir ?', 980, 124, 11.6, SPARK, t_out=12.9)

    # S4 — la preuve (13.5–29.8) : chrono, téléphone et courbe mesurée
    if 13.4 <= t < 30.0:
        o = 29.4; g = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, o, o + 0.3))
        m = 44 * seg(t, 14.3, 18.6) + 58 * seg(t, 19.9, 27.6)
        p = level(m)
        phone(f, 285, 640, 0.66, p, g, t)
        f.text('temps écoulé', 715, 530, 42, MUTED, g, DISPLAY, False)
        f.text(hm(m), 715, 655, 116, INK, g, MONO)
        st = ease(seg(t, 18.6, 18.9))
        f.text('vite' if t < 18.7 else 'lentement', 715, 775, 64, EARTH if t < 18.7 else SPARK,
               g * (ease(seg(t, 14.5, 14.8)) if t < 18.7 else st))
        # courbe
        x0, x1, y0, y1 = 150, 930, 1400, 950
        X = lambda mm: x0 + (x1 - x0) * mm / 102; Y = lambda pp: y0 - (y0 - y1) * pp / 100
        f.line([(x0, y1), (x0, y0), (x1, y0)], LINE, g, 5)
        f.line([(x0, Y(80)), (x1, Y(80))], MUTED, g * 0.6 * st, 3, [10, 12])
        f.text('80 %', x1, Y(80) + 52, 40, MUTED, g * st, MONO, True, 'right')
        a1 = min(m, 44)
        if m > 0:
            f.line([(X(a1*i/40), Y(level(a1*i/40))) for i in range(41)], EARTH, g, 12)
        if m > 44:
            f.line([(X(44 + (m-44)*i/40), Y(level(44 + (m-44)*i/40))) for i in range(41)], SPARK, g, 12)
        f.circle(X(m), Y(p), 16 + 3*math.sin(t*7), INK, g)
        for mm, pp in ((19, 50), (44, 80), (102, 100)):
            if m >= mm: f.circle(X(mm), Y(pp), 12, INK, g)
        f.text('44 min', X(44), y0 + 56, 42, EARTH, g * st, MONO)
        f.text('1 h 42', x1, y0 + 56, 42, SPARK, g * ease(seg(t, 27.6, 27.9)), MONO, True, 'right')
        f.text('test ChargerLAB, 2025', W/2, 1530, 34, MUTED, g, MONO, False)

    # S5 — la réponse (30–35.6)
    if 29.9 <= t < 35.8:
        o = 35.2; a = ease(seg(t, 30.5, 30.8)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Les 20 derniers % :', 560, 92, 30.0, INK, t_out=o)
        big_center(f, '58', 900, 380, SPARK, a, bump(t, 30.6, 0.16) * (1 + 0.012 * math.sin(t * 4)))
        f.text('minutes', W/2, 1010, 84, SPARK, a)
        words(f, 'Plus que les 80 premiers.', 1180, 74, 31.9, INK, t_out=o)
        f.text('variable selon le modèle', W/2, 1280, 36, MUTED, a * ease(seg(t, 32.9, 33.2)), MONO, False)

    # S6 — le retournement (35.6–48.2)
    if 35.6 <= t < 48.4:
        words(f, 'Pourquoi ?', 900, 150, 35.7, SPARK, t_out=37.4)
        # a) le bus qui se remplit
        oa = 42.9; g = ease(seg(t, 37.6, 38.0)) * (1 - seg(t, oa, oa + 0.3))
        if g > 0:
            words(f, 'Ta batterie se remplit', 450, 78, 37.7, INK, t_out=oa)
            words(f, 'comme un bus.', 550, 78, 38.2, SPARK, t_out=oa)
            f.rect(230, 660, 620, 640, CAPITAL, g, 60); f.rect(254, 684, 572, 592, DEEP, g, 44)
            seats = [(325 + k * 125 + (55 if k >= 2 else 0), 740 + (4 - r) * 115) for r in range(5) for k in range(4)]
            for sx, sy in seats: f.rect(sx - 42, sy - 42, 84, 84, LINE, g, 18)
            for i, (sx, sy) in enumerate(seats):
                t0 = 38.5 + i * 0.09 if i < 16 else 40.1 + (i - 16) * 0.65
                d = 0.35 if i < 16 else 0.75
                q = seg(t, t0, t0 + d)
                if q > 0:
                    e = ease_io(q); ax = 540   # allée centrale ; entrée par le bas
                    wob = 0 if i < 16 else 30 * math.sin(q * 9) * (1 - q)
                    if e < 0.65: px, py = ax, lerp(1290, sy, e / 0.65) + wob
                    else: px, py = lerp(ax, sx, (e - 0.65) / 0.35), sy
                    f.circle(px, py, 30, EARTH if i < 16 else SPARK, g * min(1, q * 5))
            f.text('Au début : place libre partout.', W/2, 1440, 58, EARTH, g * ease(seg(t, 38.8, 39.1)) * (1 - seg(t, 40.1, 40.3)))
            f.text('À la fin : chacun cherche sa place.', W/2, 1440, 58, SPARK, g * ease(seg(t, 40.3, 40.6)))
        # b) si on force : dépôt de lithium
        ob = 47.8; g = ease(seg(t, 43.1, 43.5)) * (1 - seg(t, ob, ob + 0.3))
        if g > 0:
            words(f, 'Forcer ? Le lithium', 450, 80, 43.2, INK, t_out=ob)
            words(f, 'se dépose en métal.', 550, 80, 43.6, RED, t_out=ob)
            ex = 640
            for k in range(6): f.rect(ex, 690 + k * 88, 270, 60, CAPITAL, g, 12)
            f.text('électrode', ex + 135, 1270, 42, MUTED, g, DISPLAY, False)
            for i in range(33):
                q = ease_io(seg(t, 43.6 + i * 0.045, 44.4 + i * 0.045))
                row, colm = i % 11, i // 11
                tx = ex - 26 - colm * 40; ty = 706 + row * 47 + (colm % 2) * 12
                sx = 130 + (i * 67) % 130; sy = 700 + (i * 137) % 500
                if q < 1: f.circle(lerp(sx, tx, q), lerp(sy, ty, q), 17, SPARK, g)
                else: f.circle(tx, ty, 22, RED, g * 0.9)
            words(f, 'Alors le courant baisse,', 1390, 66, 45.4, INK, t_out=ob)
            words(f, 'pour protéger la batterie.', 1480, 66, 45.9, SPARK, t_out=ob)

    # S7 — l'escalade (48–56.2) : la voiture électrique
    if 48.0 <= t < 56.4:
        o = 55.9; g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Pareil en voiture électrique.', 440, 70, 48.1, INK, t_out=o)
        car(f, W/2 + 8 * math.sin(t * 1.5), 820, 1.35, g)
        q = seg(t, 49.0, 50.8) * 0.8 + seg(t, 50.8, 55.6) * 0.14
        f.rect(130, 920, 820, 110, LINE, g, 26)
        f.rect(130, 920, max(50, 820 * q), 110, EARTH, g, 26)
        if q > 0.8: f.rect(786, 920, 820 * (q - 0.8), 110, SPARK, g, 8)
        mk = g * ease(seg(t, 50.8, 51.1))
        f.line([(786, 895), (786, 1055)], INK, mk, 5); f.text('80 %', 786, 1110, 48, INK, mk, MONO)
        words(f, 'Après 80 %, ça se traîne.', 1240, 72, 51.0, SPARK, t_out=o)
        words(f, 'D’où les temps annoncés', 1380, 62, 52.9, INK, t_out=o)
        words(f, '« de 10 à 80 % ».', 1465, 66, 53.4, INK, t_out=o)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        words(f, 'Les 80 premiers % : la vitesse.', 760, 60, 56.3, INK)
        words(f, 'Les 20 derniers : la patience.', 860, 62, 57.8, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1040, 600, 150, OCEAN, a, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1040, 600, 150, SPARK, a * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1135, 62, INK, a)


def sfx_events():
    from sound import pop, whoosh, ding, clink, rise
    ev = [(0.1, rise(1.3, 300, 900, 0.07)), (1.5, clink(1900))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.9, 29.6, 47.9, 55.9)]
    ev += [(9.0, pop(300, 0.12)), (11.1, pop(520)), (18.6, clink(1700)), (27.6, ding(880, amp=0.2))]
    ev += [(30.6, ding(1046, amp=0.28)), (35.7, pop(300, 0.15)), (44.8, pop(260, 0.14)), (50.8, clink(1800))]
    ev += [(57.8, pop(550)), (60.0, ding(784, amp=0.22))]
    return ev
