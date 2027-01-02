"""Pourquoi une photo repartagée en boucle finit floue (compression JPEG avec perte). Même structure que le pilote.

Sources (vérifiées le 2 janv. 2027) :
- Copier un fichier ne change rien ; le réenregistrer en JPEG donne un nouveau fichier, et chaque nouvel encodage
  ajoute une perte (« copy of a copy of a copy », effet photocopieuse) : Cloudinary, Jon Sneyers, « Why JPEG is
  like a photocopier » (4 mai 2016) ; Uploadcare, « JPEG quality loss: Why and how to manage it » (2021, maj
  2022 : « Re-saving an already compressed image leads to the so-called 'photocopier effect' »).
- Blocs de 8 × 8 pixels, transformée en cosinus discrète, quantification des détails fins (« high frequency »),
  compression avec perte, « throw away details we weren't likely to see » : web.dev « Learn Images : JPEG » ;
  Lewis et Kuhn, Université de Cambridge, « Towards copy-evident JPEG images » (DCT de blocs 8 × 8, information
  « intentionally discarded » à la quantification, « perceptually less important higher frequencies »).
- Exemple : qualité 60 => fichier réduit de 79 % (exemple Squoosh) : web.dev « Learn Images : JPEG ».
- Réenregistrer à une qualité plus haute : fichier plus gros et plus de perte ; exemple qualité 70 puis 80 :
  erreur maximale 45, contre 30 pour un seul encodage en qualité 70 : Cloudinary (2016).
- Redimensionner puis réenregistrer : tous les pixels changent, la perte repart : Cloudinary ; Uploadcare
  (déconseille de recompresser des images redimensionnées).
- Applis de messagerie qui compressent par défaut (WhatsApp, option « qualité d'origine » à activer soi-même,
  envoi comme document) : Engadget, « WhatsApp now lets you share photos and videos in their original quality »
  (4 déc. 2023). À l'écran : « beaucoup d'applis », sans chiffre.
- Démonstration à l'écran : vraie compression JPEG (Pillow, qualité 20 à 29, réduction puis agrandissement à chaque
  génération), calculée au lancement ; aucun chiffre tiré de cette simulation n'est affiché.
"""
import math, io
import numpy as np
import cairo
from PIL import Image
from lib import *
from kinetic import words, bump, big_center

TOTAL = 66.0
COVER = dict(tag='Tech', l1='Pourquoi ta photo devient floue', l2='à force d’être partagée')

N = 256           # taille de la photo simulée (pixels)
BLUE2 = '#5a8fb0'


def _photo():
    """Coucher de soleil sur la mer, avec un voilier et beaucoup de détails fins."""
    y, x = np.mgrid[0:N, 0:N].astype(float)
    img = np.zeros((N, N, 3))
    hz = 150
    sky = (y < hz)
    u = y / hz
    img[..., 0] = np.where(sky, 250 - 40 * u, 0)
    img[..., 1] = np.where(sky, 170 - 90 * u + 40 * (1 - u), 0)
    img[..., 2] = np.where(sky, 90 + 60 * u, 0)
    # soleil
    d = np.hypot(x - 180, y - 112)
    sun = d < 30
    img[sun] = [255, 225, 120]
    # mer : bandes fines (détails haute fréquence)
    v = (y - hz) / (N - hz)
    sea = ~sky
    ripple = 0.5 + 0.5 * np.sin(y * 1.9 + np.sin(x * 0.21) * 2.0)
    glint = np.exp(-((x - 180) / (18 + 40 * v)) ** 2) * (ripple > 0.75)
    img[..., 0] = np.where(sea, 20 + 30 * ripple * (1 - v) + 220 * glint, img[..., 0])
    img[..., 1] = np.where(sea, 50 + 40 * ripple * (1 - v) + 180 * glint, img[..., 1])
    img[..., 2] = np.where(sea, 90 + 50 * ripple + 60 * glint, img[..., 2])
    # voilier
    hull = (y > 160) & (y < 172) & (x > 52 + (y - 160) * 0.8) & (x < 120 - (y - 160) * 0.8)
    img[hull] = [40, 30, 35]
    sail = (y > 90) & (y < 158) & (x > 86) & (x < 86 + (y - 90) * 0.42)
    img[sail] = [245, 240, 230]
    sail2 = (y > 108) & (y < 158) & (x < 84) & (x > 84 - (y - 108) * 0.55)
    img[sail2] = [225, 220, 215]
    mast = (np.abs(x - 85) < 1) & (y > 84) & (y < 162)
    img[mast] = [30, 25, 25]
    # oiseaux et grain
    for bx, by in ((40, 50), (60, 38), (210, 60), (120, 30)):
        m = (np.abs(y - by - 0.15 * np.abs(x - bx)) < 0.9) & (np.abs(x - bx) < 6)
        img[m] = [40, 30, 50]
    rng = np.random.default_rng(7)
    img += rng.normal(0, 7, img.shape)
    return np.clip(img, 0, 255).astype(np.uint8)


def _step(a, k):
    """Une génération : réduction (taille variable, comme une appli), agrandissement, JPEG qualité 20 à 29."""
    sc = 0.62 + 0.05 * (k % 4)
    q = 20 + 3 * (k % 4)
    d = 0.5 if k % 2 == 0 else -0.5
    im = Image.fromarray(a)
    im = im.resize((int(N * sc), int(N * sc)), Image.BILINEAR)
    im = im.transform(im.size, Image.AFFINE, (1, 0, d, 0, 1, d), Image.BILINEAR)
    im = np.array(im); im[-1] = im[-2]; im[:, -1] = im[:, -2]; im[0] = im[1]; im[:, 0] = im[:, 1]
    im = Image.fromarray(im).resize((N, N), Image.BILINEAR)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q); b.seek(0)
    return np.array(Image.open(b).convert('RGB'))


GENS = [_photo()]
for _k in range(12):
    GENS.append(_step(GENS[-1], _k))


_KEEP = []


def _surf(a):
    h, w, _ = a.shape
    buf = np.zeros((h, w, 4), np.uint8)
    buf[..., 0] = a[..., 2]; buf[..., 1] = a[..., 1]; buf[..., 2] = a[..., 0]; buf[..., 3] = 255
    data = bytearray(buf.tobytes())
    s = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, w, h, w * 4)
    _KEEP.append(data)
    return s


SURF = [_surf(g) for g in GENS]

# bloc 8 × 8 le plus détaillé (pour le zoom)
_best, BX, BY = -1, 0, 0
for _by in range(0, N, 8):
    for _bx in range(0, N, 8):
        _v = GENS[0][_by:_by + 8, _bx:_bx + 8].astype(float).std()
        if _v > _best and 60 < _bx < 200 and 150 < _by < 220:
            _best, BX, BY = _v, _bx, _by
BLOCK = GENS[0][BY:BY + 8, BX:BX + 8].astype(float)

_C = np.array([[math.sqrt((1 if k == 0 else 2) / 8) * math.cos((2 * n + 1) * k * math.pi / 16)
                for n in range(8)] for k in range(8)])


def simplified(keep):
    """Bloc reconstruit en ne gardant que les coefficients u + v < keep (les grandes formes)."""
    out = np.zeros_like(BLOCK)
    mask = np.add.outer(np.arange(8), np.arange(8)) < keep
    for ch in range(3):
        co = _C @ BLOCK[..., ch] @ _C.T
        out[..., ch] = _C.T @ (co * mask) @ _C
    return np.clip(out, 0, 255)


SIMPLE = simplified(4)


def photo(f, x, y, size, a, gen=0.0, smooth=False):
    """Photo centrée en (x, y), génération gen (fondu entre deux générations)."""
    if a <= 0: return
    g0 = int(clamp(math.floor(gen), 0, len(SURF) - 1)); g1 = min(g0 + 1, len(SURF) - 1)
    fr = gen - g0
    c = f.c
    for g, al in ((g0, 1.0), (g1, fr)):
        if al <= 0: continue
        c.save(); c.translate(x - size / 2, y - size / 2); c.scale(size / N, size / N)
        c.set_source_surface(SURF[g], 0, 0)
        c.get_source().set_filter(cairo.FILTER_GOOD if smooth else cairo.FILTER_NEAREST)
        c.paint_with_alpha(a * al); c.restore()


def frame_box(f, x, y, size, a, col=LINE):
    c = f.c; f.color(col, a); c.set_line_width(6)
    c.rectangle(x - size / 2, y - size / 2, size, size); c.stroke()


def block(f, x, y, cell, arr, a):
    """Bloc 8 × 8 dessiné case par case."""
    if a <= 0: return
    c = f.c
    for j in range(8):
        for i in range(8):
            r, g, b = arr[j, i] / 255
            c.set_source_rgba(r, g, b, a)
            c.rectangle(x + i * cell, y + j * cell, cell - 2, cell - 2); c.fill()


def coef_grid(f, x, y, cell, a, t0, t):
    """Grille des 64 « ingrédients » : les grandes formes (doré) gardées, les détails fins s'éteignent."""
    for j in range(8):
        for i in range(8):
            kept = i + j < 4
            fade = 1.0 if kept else 1 - 0.85 * ease(seg(t, t0 + 0.03 * (i + j), t0 + 0.3 + 0.03 * (i + j)))
            col = SPARK if kept else MUTED
            f.rect(x + i * cell, y + j * cell, cell - 4, cell - 4, col, a * fade * (1 if kept else 0.7), 4)


def phone(f, x, y, a, s=1.0):
    f.rect(x - 90 * s, y - 170 * s, 180 * s, 340 * s, CAPITAL, a, 26 * s)
    f.rect(x - 78 * s, y - 150 * s, 156 * s, 290 * s, DEEP, a, 14 * s)


def draw(f, t):
    f.t = t
    f.chrome(t, TOTAL, 'SOUS LA SURFACE', '')

    # question persistante
    ha = ease(seg(t, 12.6, 13.1)) * (1 - seg(t, 29.8, 30.2))
    f.rect(140, 236, 800, 92, OCEAN, ha * 0.9, 46)
    f.text('Qui abîme ta photo ?', W/2, 296, 42, SPARK, ha)

    # S1 — accroche (0–4) : la photo se dégrade sous nos yeux
    if t < 4.3:
        o = 3.9; fo = 1 - seg(t, o, o + 0.3)
        words(f, 'Une photo repartagée', 430, 84, 0.05, INK, t_out=o)
        words(f, 'finit floue.', 545, 100, 0.5, SPARK, t_out=o)
        g = ease(seg(t, 0.0, 0.3)) * fo
        gen = 10 * ease_io(seg(t, 0.3, 3.2))
        photo(f, W/2, 1030, 640, g, gen)
        frame_box(f, W/2, 1030, 640, g)
        f.text(f'{int(gen)}', W/2 - 20, 1460, 70, SPARK, g, MONO, True, align='right')
        f.text('recompressions', W/2, 1460, 44, MUTED, g, DISPLAY, True, align='left')

    # S2 — enjeu (4–11)
    if 4.0 <= t < 11.0:
        o1 = 7.6
        g1 = ease(seg(t, 4.1, 4.5)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Pourtant, un fichier', 430, 84, 4.2, INK, t_out=o1)
            words(f, 'se copie à l’identique.', 545, 80, 4.6, SPARK, t_out=o1)
            sl = ease_io(seg(t, 5.0, 6.2))
            photo(f, W/2 - 230 * sl, 1000, 380, g1, 0)
            photo(f, W/2 + 230 * sl, 1000, 380, g1 * ease(seg(t, 5.0, 5.3)), 0)
            f.text('=', W/2, 1030, 90, SPARK, g1 * ease(seg(t, 6.2, 6.5)), MONO, True)
            f.text('copie = original, pixel pour pixel', W/2, 1330, 42, MUTED,
                   g1 * ease(seg(t, 6.4, 6.7)), DISPLAY, True)
        o2 = 10.7
        g2 = ease(seg(t, 7.8, 8.2)) * (1 - seg(t, o2, o2 + 0.3))
        if g2 > 0:
            words(f, 'Alors, pourquoi', 430, 92, 7.9, INK, t_out=o2)
            words(f, 'elle se dégrade ?', 545, 92, 8.3, SPARK, t_out=o2)
            wob = 8 * math.sin(t * 9) * (1 - seg(t, 9.4, 9.8))
            photo(f, W/2 + wob, 1020, 560, g2, lerp(0, 8, ease(seg(t, 8.4, 10.2))))
            frame_box(f, W/2 + wob, 1020, 560, g2)

    # S3 — la question (10.9–13.6)
    if 10.9 <= t < 13.6:
        words(f, 'Qui abîme', 800, 110, 11.0, INK, t_out=12.5)
        words(f, 'ta photo ?', 930, 110, 11.3, SPARK, t_out=12.5)

    # S4 — la preuve (13.5–30)
    if 13.4 <= t < 30.0:
        oa = 21.8
        ga = ease(seg(t, 13.5, 13.9)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Le format JPEG', 430, 92, 13.6, INK, t_out=17.6)
            words(f, 'la découpe en carrés.', 545, 80, 14.0, SPARK, t_out=17.6)
            words(f, 'Chaque carré :', 430, 92, 17.8, INK, t_out=oa)
            words(f, '8 × 8 = 64 pixels.', 545, 88, 18.2, SPARK, t_out=oa)
            # photo + grille qui se dessine, puis zoom sur un carré
            zx = ease_io(seg(t, 17.6, 19.0))
            S0 = 640
            px, py = W/2, 1020
            pa = ga * (1 - zx)
            photo(f, px, py, S0, pa, 0)
            cell = S0 / N * 8
            gp = ease(seg(t, 14.6, 16.6))
            for k in range(0, N // 8 + 1, 2):
                q = pa * 0.7 * clamp(gp * (N // 8 + 1) / 2 - k / 2)
                xx = px - S0 / 2 + k * cell; yy = py - S0 / 2 + k * cell
                f.line([(xx, py - S0 / 2), (xx, py + S0 / 2)], DEEP, q, 2)
                f.line([(px - S0 / 2, yy), (px + S0 / 2, yy)], DEEP, q, 2)
            # carré choisi mis en évidence
            bx = px - S0 / 2 + BX / N * S0; by = py - S0 / 2 + BY / N * S0
            hl = ga * ease(seg(t, 16.8, 17.2)) * (1 - zx)
            f.c.set_line_width(5); f.color(SPARK, hl); f.c.rectangle(bx, by, cell, cell); f.c.stroke()
            # zoom : le carré grossit jusqu'à 480 px
            if zx > 0:
                Z = lerp(cell, 480, zx)
                cx = lerp(bx + cell / 2, W/2, zx); cy = lerp(by + cell / 2, 1010, zx)
                block(f, cx - Z / 2, cy - Z / 2, Z / 8, BLOCK, ga * zx)
                f.text('64 pixels', W/2, 1380, 48, MUTED, ga * ease(seg(t, 19.2, 19.5)), MONO, True)
        ob = 29.5
        gb = ease(seg(t, 22.1, 22.5)) * (1 - seg(t, ob, ob + 0.3))
        if gb > 0:
            words(f, 'Il garde les grandes formes.', 430, 70, 22.2, INK, t_out=ob)
            words(f, 'Il jette les détails fins.', 545, 74, 22.9, SPARK, t_out=ob)
            # à gauche : le carré ; à droite : ses 64 ingrédients qui s'éteignent
            mix = ease(seg(t, 24.6, 26.0))
            arr = BLOCK * (1 - mix) + SIMPLE * mix
            block(f, 100, 800, 52, arr, gb)
            coef_grid(f, 580, 800, 52, gb * ease(seg(t, 23.0, 23.4)), 24.2, t)
            f.text('le carré', 100 + 208, 1290, 40, MUTED, gb, DISPLAY, True)
            f.text('ses détails', 580 + 208, 1290, 40, MUTED, gb * ease(seg(t, 23.0, 23.4)), DISPLAY, True)
            f.text('en taille réelle, ton œil ne voit presque rien', W/2, 1400, 40, INK,
                   gb * ease(seg(t, 26.2, 26.5)), DISPLAY, True)
            f.text('exemple : fichier 79 % plus léger', W/2, 1480, 40, SPARK,
                   gb * ease(seg(t, 27.4, 27.7)), DISPLAY, True)

    # S5 — la réponse (30–36)
    if 29.9 <= t < 36.0:
        o = 35.6
        a = ease(seg(t, 30.1, 30.4)) * (1 - seg(t, o, o + 0.3))
        words(f, 'Chaque réenregistrement', 430, 80, 30.0, INK, t_out=o)
        words(f, 'rejette des détails.', 545, 84, 30.5, SPARK, t_out=o)
        big_center(f, 'Encore.', 760, 130, SPARK, a * ease(seg(t, 31.0, 31.3)), bump(t, 31.0, 0.14), font=DISPLAY)
        # trois générations côte à côte
        for k, gsel in enumerate((0, 4, 12)):
            q = a * ease(seg(t, 31.6 + 0.5 * k, 31.9 + 0.5 * k))
            photo(f, W/2 + (k - 1) * 320, 1100, 290, q, gsel)
            f.text(['original', '4 fois', '12 fois'][k], W/2 + (k - 1) * 320, 1310, 40, MUTED, q, DISPLAY, True)
        f.text('et la perte s’additionne', W/2, 1440, 44, INK, a * ease(seg(t, 33.6, 33.9)), DISPLAY, True)

    # S6 — le retournement (36–48.4)
    if 36.0 <= t < 48.4:
        words(f, 'Le secret ?', 900, 110, 36.1, SPARK, t_out=37.9)
        oa = 43.0
        ga = ease(seg(t, 38.1, 38.5)) * (1 - seg(t, oa, oa + 0.3))
        if ga > 0:
            words(f, 'Une photocopie', 430, 92, 38.2, INK, t_out=oa)
            words(f, 'de photocopie.', 545, 92, 38.6, SPARK, t_out=oa)
            # pile de copies qui glissent, chacune un peu plus abîmée
            for k in range(4):
                p = ease(seg(t, 39.0 + 0.7 * k, 39.5 + 0.7 * k))
                if p <= 0: continue
                x = W/2 - 210 + 140 * k; y = 1000 + 40 * k - 60 * (1 - p)
                photo(f, x, y, 360, ga * p, 3 * k + 0.0)
                frame_box(f, x, y, 360, ga * p, DEEP)
            f.text('chaque copie part de la précédente', W/2, 1400, 42, MUTED,
                   ga * ease(seg(t, 40.4, 40.7)), DISPLAY, True)
        gb_ = ease(seg(t, 43.2, 43.6)) * (1 - seg(t, 47.9, 48.2))
        if gb_ > 0:
            words(f, 'Beaucoup d’applis', 430, 88, 43.3, INK, t_out=47.9)
            words(f, 'la réduisent,', 545, 88, 43.7, SPARK, t_out=47.9)
            words(f, 'puis la recompressent.', 650, 80, 44.1, SPARK, t_out=47.9)
            # deux téléphones, la photo passe de l'un à l'autre en rétrécissant
            phone(f, W/2 - 250, 1060, gb_)
            phone(f, W/2 + 250, 1060, gb_)
            p = ease_io(seg(t, 44.6, 46.4))
            sz = lerp(140, 90, p)
            photo(f, lerp(W/2 - 250, W/2 + 250, p), 1040 - 120 * math.sin(math.pi * p), sz, gb_, lerp(0, 3, p))
            f.text('à chaque envoi, un nouveau fichier', W/2, 1400, 42, MUTED,
                   gb_ * ease(seg(t, 46.4, 46.7)), DISPLAY, True)

    # S7 — l'escalade (48–56.4) : remonter la qualité ne répare rien
    if 48.0 <= t < 56.4:
        o1 = 56.0
        g1 = ease(seg(t, 48.1, 48.4)) * (1 - seg(t, o1, o1 + 0.3))
        if g1 > 0:
            words(f, 'Réenregistrer', 430, 92, 48.1, INK, t_out=52.2)
            words(f, 'en meilleure qualité ?', 545, 80, 48.5, SPARK, t_out=52.2)
            words(f, 'Plus lourd,', 430, 96, 52.4, INK, t_out=o1)
            words(f, 'et encore plus abîmé.', 545, 80, 52.8, SPARK, t_out=o1)
            # barres d'erreur maximale (exemple Cloudinary)
            x0, yb, wmax = 160, 900, 760
            f.text('erreur maximale, exemple :', W/2, 820, 40, MUTED, g1 * ease(seg(t, 49.2, 49.5)), DISPLAY, True)
            b1 = ease(seg(t, 49.6, 50.8)); b2 = ease(seg(t, 51.0, 52.6))
            f.text('qualité 70', x0, yb + 20, 40, INK, g1 * ease(seg(t, 49.6, 49.9)), DISPLAY, True, align='left')
            f.rect(x0, yb + 50, wmax, 60, LINE, g1, 30)
            f.rect(x0, yb + 50, wmax * 30 / 45 * b1, 60, EARTH, g1, 30)
            f.text(f'{int(round(30 * b1))}', x0 + wmax * 30 / 45 * b1 - 20, yb + 96, 40, DEEP, g1 * b1,
                   MONO, True, align='right')
            f.text('70, puis 80', x0, yb + 220, 40, INK, g1 * ease(seg(t, 51.0, 51.3)), DISPLAY, True, align='left')
            f.rect(x0, yb + 250, wmax, 60, LINE, g1, 30)
            f.rect(x0, yb + 250, wmax * b2, 60, RED, g1, 30)
            f.text(f'{int(round(45 * b2))}', x0 + wmax * b2 - 20, yb + 296, 40, DEEP, g1 * b2,
                   MONO, True, align='right')
            f.text('une qualité plus haute ne ramène rien', W/2, 1450, 40, MUTED,
                   g1 * ease(seg(t, 53.4, 53.7)), DISPLAY, True)

    # S8 — chute + abonnement (56–66)
    if t >= 56.0:
        a = ease(seg(t, 56.1, 56.4))
        photo(f, W/2, 720, 420, a, lerp(0, 12, ease_io(seg(t, 56.4, 59.0))))
        frame_box(f, W/2, 720, 420, a)
        words(f, 'Un détail jeté', 1060, 84, 56.3, INK)
        words(f, 'ne revient jamais.', 1150, 84, 57.8, SPARK)
        a = ease(seg(t, 60.0, 60.4))
        f.rect(240, 1240, 600, 150, OCEAN, a, 28)
        pa = 0.5 + 0.5 * math.sin((t - 60) * 3)
        f.rect(240, 1240, 600, 150, SPARK, a * 0.25 * pa, 28)
        f.text('Abonne-toi.', W/2, 1335, 62, INK, a)


def sfx_events():
    from sound import pop, tick, whoosh, ding, clink, rise
    ev = []
    ev += [(0.15, rise(1.2, 300, 900, 0.07))]
    ev += [(x, whoosh(0.5, 0.18)) for x in (12.5, 29.6, 47.9, 55.9)]
    ev += [(11.0, pop(520))]
    ev += [(17.2, clink())]
    ev += [(31.0, ding(1046, amp=0.28)), (36.1, pop(300, 0.15))]
    ev += [(51.0, pop(200, 0.2))]
    ev += [(56.3, pop(440)), (60.0, ding(784, amp=0.22))]
    return ev
