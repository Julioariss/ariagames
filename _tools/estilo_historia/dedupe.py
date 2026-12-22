"""Reconstruye 60 fps reales desde una grabacion con paso fijo (SF_DBG_FIXDT): descarta los cuadros repetidos y
pone cada cuadro unico a 1/60 s. Uso: dedupe.py raw.mov salida.mp4"""
import sys, subprocess, numpy as np
src, out = sys.argv[1:3]; w, h = 208, 248
r = subprocess.run(['ffmpeg','-nostdin','-v','error','-i',src,'-fps_mode','passthrough','-vf',f'scale={w}:{h},format=gray','-f','rawvideo','-'],capture_output=True).stdout
a = np.frombuffer(r, np.uint8).reshape(-1, h, w).astype(np.int16)
d = np.array([255.0]+[np.abs(a[i]-a[i-1]).mean() for i in range(1, len(a))])
s = np.sort(d[1:]); lg = np.log10(np.maximum(s, 1e-4)); hist, e = np.histogram(lg, 40)
print('cuadros', len(a), 'percentiles', [round(float(np.percentile(s, p)), 3) for p in (10, 30, 50, 70, 80, 90, 97)])
thr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
keep = np.where(d >= thr)[0]; print('unicos', len(keep), 'umbral', thr, 'dur', round(len(keep)/60, 1))
sel = '+'.join(f'eq(n,{i})' for i in keep)
full = subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',src,'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
W, H = map(int, subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().strip(',').split(','))
enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
ks = set(keep.tolist()); i = 0
while True:
    b = full.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    if i in ks: enc.stdin.write(b)
    i += 1
enc.stdin.close(); enc.wait()
