"""Pipeline de clipping : vidéo longue -> clips verticaux 9:16 sous-titrés.

Étapes :
  1. python3 clip.py transcribe SOURCE.mp4            -> SOURCE.words.json (mots horodatés, Whisper)
  2. choisir les moments (Claude lit SOURCE.txt et écrit moments.json : [{"start":..,"end":..,"slug":..}])
  3. python3 clip.py render SOURCE.mp4 moments.json OUTDIR
     -> un MP4 1080x1920 par moment : recadrage qui suit le visage, sous-titres mot par mot incrustés.

Dépendances : faster-whisper (modèle téléchargé depuis Hugging Face), OpenCV, ffmpeg avec libass.
"""
import json, math, os, subprocess, sys
import cv2
import numpy as np

W, H = 1080, 1920
FONT = 'Inter Display'
MODEL = os.environ.get('WHISPER_MODEL', 'small')


# ---------- 1. transcription ----------
def transcribe(src):
    from faster_whisper import WhisperModel
    model = WhisperModel(MODEL, device='cpu', compute_type='int8')
    # son décodé par ffmpeg (16 kHz mono) : évite les soucis de version de PyAV
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    segs, info = model.transcribe(audio, word_timestamps=True, vad_filter=True)
    words, lines = [], []
    for s in segs:
        lines.append(f'[{s.start:7.1f} - {s.end:7.1f}] {s.text.strip()}')
        for w in s.words:
            words.append(dict(w=w.word.strip(), s=round(w.start, 2), e=round(w.end, 2)))
    base = os.path.splitext(src)[0]
    json.dump(dict(language=info.language, words=words), open(base + '.words.json', 'w'), ensure_ascii=False)
    open(base + '.txt', 'w').write('\n'.join(lines))
    print(f'langue {info.language}, {len(words)} mots -> {base}.words.json / {base}.txt')


# ---------- 2. recadrage qui suit le visage ----------
_det = None


def detect_faces(fr):
    """Visages trouvés par YuNet (OpenCV), modèle téléchargé une fois depuis Hugging Face."""
    global _det
    if _det is None:
        from huggingface_hub import hf_hub_download
        p = hf_hub_download('opencv/face_detection_yunet', 'face_detection_yunet_2023mar.onnx')
        _det = cv2.FaceDetectorYN.create(p, '', (320, 320), 0.7)
    h, w = fr.shape[:2]
    _det.setInputSize((w, h))
    _, faces = _det.detect(fr)
    return [] if faces is None else [f[:4] for f in faces]


def face_track(src, start, end, step=0.25):
    """Centre horizontal du visage principal, échantillonné toutes les `step` s, lissé."""
    cap = cv2.VideoCapture(src)
    vw = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    ts, xs = [], []
    t = start
    last = vw / 2
    while t < end:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, fr = cap.read()
        if not ok: break
        faces = detect_faces(cv2.resize(fr, None, fx=0.5, fy=0.5))
        if len(faces):
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            last = (x + w / 2) * 2
        ts.append(t - start); xs.append(last)
        t += step
    cap.release()
    if not xs: return lambda tt: vw / 2
    # lissage : moyenne glissante puis zone morte, pour éviter que le cadre tremble
    k = 5
    sm = np.convolve(np.pad(xs, (k // 2, k // 2), mode='edge'), np.ones(k) / k, mode='valid')
    held, cur = [], sm[0]
    for v in sm:
        if abs(v - cur) > vw * 0.06: cur = v
        held.append(cur)
    return lambda tt: float(np.interp(tt, ts, held))


# ---------- 3. sous-titres ----------
def ass_time(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'


def make_ass(words, start, end, path, per=3):
    """Groupes de `per` mots, le mot prononcé en jaune doré, gros, centré vers le bas du tiers central."""
    ws = []
    for w in words:
        if not (w['s'] >= start - 0.05 and w['e'] <= end + 0.05): continue
        # Whisper coupe parfois « C » / « 'est » : on recolle les morceaux qui commencent par une apostrophe
        if ws and w['w'][:1] in "'’-":
            ws[-1] = dict(w=ws[-1]['w'] + w['w'], s=ws[-1]['s'], e=w['e'])
        else:
            ws.append(dict(w))
    # groupes de `per` mots au plus, coupés à la fin de chaque phrase
    groups, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) == per or w['w'][-1:] in '.!?,':
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{FONT},84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,80,80,620,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for gi, grp in enumerate(groups):
        g_end = groups[gi + 1][0]['s'] if gi + 1 < len(groups) else grp[-1]['e'] + 0.3
        for j, w in enumerate(grp):
            a = w['s'] - start
            b = (grp[j + 1]['s'] if j + 1 < len(grp) else g_end) - start
            txt = ' '.join(('{\\c&H44B5F2&}' + x['w'].upper() + '{\\c&HFFFFFF&}') if k == j else x['w'].upper()
                           for k, x in enumerate(grp))
            ev.append(f'Dialogue: 0,{ass_time(a)},{ass_time(b)},Cap,,0,0,0,,{txt}')
    open(path, 'w').write(head + '\n'.join(ev) + '\n')


# ---------- 4. rendu ----------
def render(src, moments_path, outdir):
    os.makedirs(outdir, exist_ok=True)
    words = json.load(open(os.path.splitext(src)[0] + '.words.json'))['words']
    moments = json.load(open(moments_path))
    cap = cv2.VideoCapture(src)
    vw, vh = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    cap.release()
    for m in moments:
        s, e, slug = m['start'], m['end'], m['slug']
        out = os.path.join(outdir, f'{slug}.mp4')
        ass = os.path.join(outdir, f'{slug}.ass')
        make_ass(words, s, e, ass)
        if vw / vh <= W / H + 0.01:
            # déjà vertical : simple mise à l'échelle
            vf = f'scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2'
            frames_src = None
        else:
            fx = face_track(src, s, e)
            cw = int(vh * W / H) // 2 * 2
            frames_src = (fx, cw)
        if frames_src is None:
            cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(s), '-to', str(e), '-i', src,
                   '-vf', f'{vf},ass={ass}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                   '-c:a', 'aac', '-b:a', '192k', out]
            subprocess.run(cmd, check=True)
        else:
            fx, cw = frames_src
            # images recadrées envoyées à ffmpeg par un tube, le son est repris de la source
            enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error',
                                    '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{cw}x{vh}', '-r', str(fps), '-i', '-',
                                    '-ss', str(s), '-to', str(e), '-i', src,
                                    '-map', '0:v', '-map', '1:a?', '-vf', f'scale={W}:{H},ass={ass}',
                                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                                    '-c:a', 'aac', '-b:a', '192k', '-shortest', out], stdin=subprocess.PIPE)
            cap = cv2.VideoCapture(src)
            cap.set(cv2.CAP_PROP_POS_MSEC, s * 1000)
            n = int((e - s) * fps)
            for i in range(n):
                ok, fr = cap.read()
                if not ok: break
                cx = fx(i / fps)
                x0 = int(min(max(cx - cw / 2, 0), vw - cw))
                enc.stdin.write(np.ascontiguousarray(fr[:, x0:x0 + cw]).tobytes())
            cap.release(); enc.stdin.close(); enc.wait()
        print('ok', out)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'transcribe': transcribe(sys.argv[2])
    elif cmd == 'render': render(sys.argv[2], sys.argv[3], sys.argv[4])
    else: print(__doc__)
