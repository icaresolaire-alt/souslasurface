"""Le problème du collectionneur : pourquoi la dernière vignette coûte si cher. Même structure que le pilote.

Sources :
- Reuters, 29 avril 2026 (Al Jazeera « A 48-team World Cup is Panini sticker collectors' biggest challenge yet » ;
  version française Boursorama) : album Coupe du monde 2026 de 112 pages, « 980 unique stickers, including 68
  'special' ones » ; « packets of seven stickers » ; « even with impossibly perfect luck and no duplicates,
  140 packets would be required » ; « more than 1,000 packets may be required ».
- Cardiff University, 28 mars 2018 (P. Harper, album 2018 de 682 vignettes, paquets de 5) : 4 832 vignettes
  en moyenne ; « two people collecting and swapping can reduce the number of packets by 30%, five players by
  57% and 10 players by 68% ».
- S. Sardy et Y. Velenik, « Paninimania », Université de Genève : espérance n(1 + 1/2 + … + 1/n).
Calculs faits ici (n = 980) : 980 × H(980) = 7 316 vignettes, soit 1 045 paquets de 7 ; moitié de l'album
en 97 paquets ; 90 % en 322 paquets ; dernière vignette seule : 980 vignettes = 140 paquets en moyenne.
Simulation à 10 amis qui échangent (chacun reçoit son album) : 331 paquets chacun, soit 68 % de moins,
comme le chiffre de P. Harper. Le remplissage à l'écran est une simulation (graine fixe).
"""
import math
import random
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
# Musique : choisie automatiquement d'après le numéro.
COVER = dict(tag='Maths', l1='Pourquoi la dernière vignette', l2='coûte si cher')

N = 980
PACK = 7
_H = sum(1 / k for k in range(1, N + 1))
E_STICK = N * _H
E_PACK = E_STICK / PACK
assert round(E_STICK) == 7316 and round(E_PACK) == 1045


def _packs_for(frac):
    m = int(N * frac)
    return N * (_H - sum(1 / k for k in range(1, N - m + 1))) / PACK


HALF = round(_packs_for(0.5))     # 97
NINETY = round(_packs_for(0.9))   # 322
assert (HALF, NINETY) == (97, 322)
LAST = N // PACK                  # 140
FRIENDS = 331

# Simulation : paquet où chaque vignette arrive pour la première fois (graine choisie près de la moyenne)
def _simulate():
    for seed in range(200):
        rng = random.Random(seed)
        first = [0] * N; have = 0; p = 0
        while have < N:
            p += 1
            for x in rng.sample(range(N), PACK):
                if not first[x]:
                    first[x] = p; have += 1
        if abs(p - 1045) <= 15:
            return first, p
    raise RuntimeError
FIRST, SIM_PACKS = _simulate()
FIRST_SORTED = sorted(FIRST)

COLS, ROWS = 28, 35
CW, CH = 30, 26
GX, GY = (W - COLS * CW) / 2, 560


def grid(f, packs, a):
    if a <= 0: return
    for i in range(N):
        r, c = divmod(i, COLS)
        x = GX + c * CW; y = GY + r * CH
        if FIRST[i] <= packs:
            f.rect(x + 2, y + 2, CW - 4, CH - 4, SPARK, a * 0.95, 4)
        else:
            f.rect(x + 2, y + 2, CW - 4, CH - 4, LINE, a * 0.9, 4)


def filled(packs):
    import bisect
    return bisect.bisect_right(FIRST_SORTED, packs)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.8, 13.3)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 250, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Combien de paquets ?', W/2, 310, 44, SPARK, ha)

    # S1 — accroche (0–4) : l'album se remplit dès la première image
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Ton album te coûtera', 400, 80, 0.05, INK, t_out=o)
        words(f, '7 fois plus que prévu.', 510, 84, 0.6, RED, t_out=o)
        p = 220 * ease(seg(t, 0.0, 3.6))
        grid(f, p, fo * 0.8)

    # S2 — enjeu (4–11.2)
    if 4.0 <= t < 11.2:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Coupe du monde 2026.', 440, 84, 4.2, INK, t_out=o1)
            words(f, '980 vignettes.', 580, 110, 4.7, SPARK, t_out=o1)
            # paquets de 7 qui tombent
            for k in range(7):
                ap = g1 * ease(seg(t, 5.4 + k * 0.12, 5.7 + k * 0.12))
                x = 170 + k * 112
                f.rect(x, 860 - 40 * (1 - ap), 90, 130, SPARK, ap * 0.9, 10)
            f.text('7 par paquet', W/2, 1110, 56, INK, g1 * ease(seg(t, 6.4, 6.7)), DISPLAY, True)
        o2 = 10.9
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'L’intuition dit :', 440, 84, 7.9, INK, t_out=o2)
            f.text('980 ÷ 7', W/2, 720, 90, MUTED, g2 * ease(seg(t, 8.4, 8.7)), MONO, True)
            big_center(f, '140', 960, 220, SPARK, g2 * ease(seg(t, 9.0, 9.3)), bump(t, 9.0, 0.15))
            f.text('paquets', W/2, 1080, 60, INK, g2 * ease(seg(t, 9.2, 9.5)), DISPLAY, True)

    # S3 — la question (11–13.8)
    if 11.0 <= t < 13.8:
        words(f, 'Mais en vrai,', 820, 90, 11.1, INK, t_out=12.7)
        words(f, 'combien de paquets ?', 950, 88, 11.5, SPARK, t_out=12.7)

    # S4 — la preuve (13.6–30) : simulation du remplissage
    if 13.5 <= t < 30.0:
        o = 29.4
        g = ease(seg(t, 13.6, 14.0)) * (1 - seg(t, o, o + 0.3))
        p = SIM_PACKS * seg(t, 14.4, 27.6)
        n = filled(p)
        f.text(f'{int(p)}', 330, 470, 84, INK, g, MONO, True)
        f.text('paquets', 330, 520, 34, MUTED, g, DISPLAY, False)
        f.text(f'{n}', 750, 470, 84, SPARK, g, MONO, True)
        f.text('sur 980', 750, 520, 34, MUTED, g, DISPLAY, False)
        grid(f, p, g)
        lab = ''
        if HALF <= p < NINETY: lab = 'À moitié plein : 97 paquets.'
        elif NINETY <= p and t < 24.0: lab = '90 % : déjà 322 paquets.'
        elif 24.0 <= t and n < N: lab = 'Plus que quelques trous…'
        elif n >= N: lab = 'Enfin complet.'
        if lab:
            f.text(lab, W/2, 1545, 52, SPARK if n < N else EARTH, g, DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.3, 30.6)) * (1 - seg(t, o, o + 0.3))
        words(f, 'En moyenne :', 470, 80, 30.0, INK, t_out=o)
        big_center(f, '1 045', 880, 240, SPARK, a, bump(t, 30.6, 0.15))
        f.text('paquets', W/2, 1010, 64, INK, a * ease(seg(t, 31.0, 31.3)), DISPLAY, True)
        f.text('7 316 vignettes pour en coller 980.', W/2, 1180, 44, MUTED,
               a * ease(seg(t, 32.0, 32.3)), DISPLAY, False)

    # S6 — le retournement (36–48.4) : les doublons
    if 36.0 <= t < 48.4:
        words(f, 'Pourquoi ?', 900, 140, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Chance que la vignette', 440, 70, 38.2, INK, t_out=oa)
            words(f, 'soit nouvelle', 530, 84, 38.6, SPARK, t_out=oa)
            q = ease_io(seg(t, 39.4, 42.4))
            have = round(979 * q)
            prob = (N - have) / N
            f.text(f'tu en as {have}', W/2, 720, 52, MUTED, ga, MONO, True)
            f.rect(110, 800, 860, 130, LINE, ga * 0.9, 18)
            f.rect(110, 800, max(860 * prob, 6), 130, EARTH if prob > 0.2 else RED, ga, 18)
            txt = f'{round(prob * 100)} %' if have < 979 else '1 sur 980'
            f.text(txt, W/2, 1100, 120, EARTH if prob > 0.2 else RED, ga, MONO, True)
            f.text('Presque que des doubles.', W/2, 1260, 52, INK, ga * ease(seg(t, 41.6, 41.9)), DISPLAY, True)
        ob = 47.9
        gb = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'La dernière, à elle seule :', 440, 70, 43.3, INK, t_out=ob)
            big_center(f, '140', 800, 220, RED, gb * ease(seg(t, 44.2, 44.5)), bump(t, 44.2, 0.15))
            f.text('paquets en moyenne', W/2, 920, 56, INK, gb * ease(seg(t, 44.5, 44.8)), DISPLAY, True)
            f.text('Autant que l’album entier', W/2, 1120, 50, MUTED, gb * ease(seg(t, 45.6, 45.9)), DISPLAY, True)
            f.text('sans aucun double.', W/2, 1185, 50, MUTED, gb * ease(seg(t, 45.6, 45.9)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : échanger entre amis
    if 48.0 <= t < 56.4:
        o = 55.9
        g = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'La parade ?', 440, 96, 48.1, INK, t_out=o)
        words(f, 'Échanger.', 560, 110, 48.6, SPARK, t_out=o)
        rows = [('seul', 1045, MUTED, 49.6), ('à 10 amis', FRIENDS, EARTH, 51.0)]
        for i, (nm, v, col, t0) in enumerate(rows):
            y = 780 + i * 280
            la = g * ease(seg(t, t0, t0 + 0.3))
            pp = ease(seg(t, t0, t0 + 1.0))
            f.text(nm, 110, y - 24, 46, col, la, DISPLAY, True, align='left')
            f.rect(110, y, 860, 110, LINE, la * 0.9, 16)
            f.rect(110, y, max(860 * v / 1045 * pp, 6), 110, col, la, 16)
            f.text(fmt_int(v * pp), 970, y - 24, 52, col, la, MONO, True, align='right')
        f.text('paquets chacun', W/2, 1300, 44, MUTED, g * ease(seg(t, 51.4, 51.7)), DISPLAY, False)
        f.text('3 fois moins.', W/2, 1460, 70, SPARK, g * ease(seg(t, 52.6, 52.9)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        fill = ease(seg(t, 58.8, 59.3))
        f.rect(W/2 - 90, 760, 180, 160, LINE, a, 18)
        f.rect(W/2 - 90, 760, 180, 160, SPARK, a * fill, 18)
        f.text('980', W/2, 865, 64, DEEP, a * fill, MONO, True)
        words(f, 'Le plus dur, ce n’est pas', 1050, 62, 56.3, INK)
        words(f, 'le début. C’est la fin.', 1140, 66, 57.8, SPARK)
        a2 = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1300, 600, 150, OCEAN, a2, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1300, 600, 150, SPARK, a2 * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1395, 62, INK, a2)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.7, 29.6, 47.9, 55.9)]
    ev += [(9.0, pop(520))]
    ev += [(27.7, clink())]
    ev += [(30.6, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(44.2, clink())]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
