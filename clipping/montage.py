"""Clips verticaux à partir d'images de jeu ou de bande-annonce (pas de voix à sous-titrer).

python3 montage.py SOURCE.mp4 plan.json OUTDIR
plan.json : [{"slug": "...", "start": 0, "end": 22, "text": ["LIGNE 1", "LIGNE 2"], "ass": "sous-titres.ass" (facultatif)}]

Mise en page 1080x1920 : la vidéo recadrée au centre (hauteur 1216) sur un fond flou de la même image,
texte d'accroche en haut. Le son d'origine est gardé tel quel (exigé par la plupart des briefs).
"""
import json, os, subprocess, sys

W, H, FH = 1080, 1920, 1216
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'


def esc(s):
    return s.replace('\\', '\\\\').replace(':', '\\:').replace("'", '’').replace('%', '\\%')


def render(src, plan, outdir):
    os.makedirs(outdir, exist_ok=True)
    for m in plan:
        out = os.path.join(outdir, m['slug'] + '.mp4')
        y0 = (H - FH) // 2
        draw = ''
        lines = m.get('text', [])
        for i, line in enumerate(lines):
            y = y0 - 60 - (len(lines) - 1 - i) * 92
            draw += (f",drawtext=fontfile={FONT}:text='{esc(line)}':fontsize=76:fontcolor=white:"
                     f"borderw=6:bordercolor=black@0.85:x=(w-text_w)/2:y={y}-text_h")
        if m.get('ass'):   # sous-titres déjà préparés (fichier .ass calé sur le début du clip)
            draw += f",ass={m['ass']}"
        dur = m['end'] - m['start']
        if m.get('cta'):   # appel à l'action affiché sur les dernières secondes (exigé par certains briefs)
            t0 = dur - m.get('cta_dur', 3.0)
            draw += (f",drawbox=x=60:y=1330:w={W - 120}:h=150:color=black@0.75:t=fill:enable='gte(t,{t0})'"
                     f",drawtext=fontfile={FONT}:text='{esc(m['cta'])}':fontsize=54:fontcolor=white:"
                     f"x=(w-text_w)/2:y=1405-text_h/2:enable='gte(t,{t0})'")
        if m.get('layout') == 'full':   # source déjà verticale : plein écran, texte d'accroche posé dessus
            draw_full = draw.replace(f"y={y0 - 60}", "y=330").replace(f"y={y0 - 60 - 92}", "y=238")
            fc = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}{draw_full},fps=30,format=yuv420p[v]")
        else:
            fc = (f"[0:v]split=2[a][b];"
                  f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:4,eq=brightness=-0.12[bg];"
                  f"[b]scale=-2:{FH},crop={W}:{FH}[fg];"
                  f"[bg][fg]overlay=0:{y0}{draw},fps=30,format=yuv420p[v]")
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(m['start']), '-to', str(m['end']), '-i', src,
                        '-filter_complex', fc, '-map', '[v]', '-map', '0:a',
                        '-af', f"afade=t=in:d=0.15,afade=t=out:st={m['end'] - m['start'] - 0.3}:d=0.3",
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(m.get('crf', 19)), '-maxrate', m.get('maxrate', '20M'), '-bufsize', '20M', '-c:a', 'aac', '-b:a', '192k', out], check=True)
        print('ok', out)


if __name__ == '__main__':
    render(sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3])
