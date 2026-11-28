#!/usr/bin/env python3
"""POV de muñeca: incrusta gameplay real en la pantalla verde de un clip (Gemini o grabado).
Uso: python3 _tools/pov_composite.py pov_verde.mp4 gameplay.mp4 salida.mp4 [inicio_gameplay_s]
Detecta el área verde (unión de todos los cuadros muestreados), pone el gameplay detrás y recorta el verde."""
import sys, subprocess, json
pov, gp, out = sys.argv[1:4]; ss = sys.argv[4] if len(sys.argv) > 4 else '0'
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode().strip())
D = dur(pov)
import numpy as np
W, H = 1080, 1920
x0, y0, x1, y1 = W, H, 0, 0
for k in range(8):
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(D*(k+.5)/8),'-i',pov,'-frames:v','1',
        '-vf',f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'])
    a = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(int)
    m = (a[:,:,1] > 120) & (a[:,:,1] > a[:,:,0] + 50) & (a[:,:,1] > a[:,:,2] + 50)
    if m.sum() < 500: continue
    ys, xs = np.where(m)
    x0, y0 = min(x0, np.percentile(xs, 1)), min(y0, np.percentile(ys, 1))
    x1, y1 = max(x1, np.percentile(xs, 99)), max(y1, np.percentile(ys, 99))
if x1 <= x0: sys.exit('No encontré pantalla verde en ' + pov)
pad = 12; x0, y0 = max(0, int(x0) - pad), max(0, int(y0) - pad); x1, y1 = min(W, int(x1) + pad), min(H, int(y1) + pad)
bw, bh = (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
print('pantalla', x0, y0, bw, bh)
fc = (f'color=black:s={W}x{H}:d={D}[bg];'
      f'[1:v]scale={bw}:{bh}:force_original_aspect_ratio=increase,crop={bw}:{bh},setsar=1[g];'
      f'[bg][g]overlay={x0}:{y0}:shortest=1[base];'
      f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,'
      f'colorkey=0x00FF00:0.30:0.08,despill=type=green[fg];'
      f'[base][fg]overlay=0:0,format=yuv420p[v]')
subprocess.check_call(['ffmpeg','-v','error','-y','-i',pov,'-ss',ss,'-i',gp,'-filter_complex',fc,'-map','[v]','-map','0:a?',
    '-t',str(D),'-r','30','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac',out])
print('ok', out)
