#!/usr/bin/env python3
"""POV de muñeca v2: el gameplay sigue la pantalla verde del reloj (rotación + perspectiva) y queda
recortado por la forma real de la pantalla (esquinas redondeadas del reloj). Arregla el v1, que ponía
un rectángulo recto sobre un reloj ladeado.
Uso: python3 _tools/pov_composite2.py pov_verde.(mp4|jpg) gameplay.mp4 salida.mp4 [inicio_gameplay_s] [duracion_s]
Para foto fija (jpg/png) usa duracion_s (por defecto 9)."""
import sys, subprocess, os, cv2, numpy as np
pov, gp, out = sys.argv[1:4]
ss = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
dur_arg = float(sys.argv[5]) if len(sys.argv) > 5 else 9.0
W, H, FPS = 1080, 1920, 30
still = pov.lower().endswith(('.jpg', '.jpeg', '.png'))
def fit(img):
    h, w = img.shape[:2]; s = max(W / w, H / h)
    img = cv2.resize(img, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_AREA)
    y, x = (img.shape[0] - H) // 2, (img.shape[1] - W) // 2
    return img[y:y + H, x:x + W]
cap = None if still else cv2.VideoCapture(pov)
if still: base = fit(cv2.imread(pov)); N = int(dur_arg * FPS)
else: N = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
g = cv2.VideoCapture(gp); g.set(cv2.CAP_PROP_POS_MSEC, ss * 1000)
tmp = out + '.tmp.mp4'
vw = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*'mp4v'), FPS, (W, H))
quad = None; k5 = np.ones((5, 5), np.uint8)
def order(p):
    p = p[np.argsort(p[:, 1])]; t = p[:2][np.argsort(p[:2, 0])]; b = p[2:][np.argsort(p[2:, 0])]
    return np.float32([t[0], t[1], b[1], b[0]])  # TL TR BR BL
for i in range(N):
    if still: f = base.copy()
    else:
        ok, f = cap.read()
        if not ok: break
        f = fit(f)
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (35, 80, 60), (90, 255, 255))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k5)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:
        j = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        if st[j, cv2.CC_STAT_AREA] > 800:
            m = (lab == j).astype(np.uint8) * 255
            cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            c = max(cnts, key=cv2.contourArea)
            q = order(cv2.boxPoints(cv2.minAreaRect(c)))
            quad = q if quad is None else (0.6 * q + 0.4 * quad)
        else: m = np.zeros_like(m)
    else: m = np.zeros_like(m)
    if quad is not None and m.any():
        ok, gf = g.read()
        if not ok:
            g.set(cv2.CAP_PROP_POS_MSEC, ss * 1000); ok, gf = g.read()
        qw = (np.linalg.norm(quad[1] - quad[0]) + np.linalg.norm(quad[2] - quad[3])) / 2
        qh = (np.linalg.norm(quad[3] - quad[0]) + np.linalg.norm(quad[2] - quad[1])) / 2
        gh, gw = gf.shape[:2]; ar = qw / max(qh, 1); s = max(ar * gh / gw, 1.0)
        cw = int(min(gw, gh * ar)); ch = int(min(gh, gw / ar))
        gx, gy = (gw - cw) // 2, (gh - ch) // 2
        gf = gf[gy:gy + ch, gx:gx + cw]
        sh, sw = gf.shape[:2]
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]]), quad)
        wg = cv2.warpPerspective(gf, M, (W, H), flags=cv2.INTER_LINEAR)
        a = cv2.dilate(m, k5, iterations=1)
        a = cv2.GaussianBlur(a, (5, 5), 0).astype(np.float32)[:, :, None] / 255.0
        f = (wg * a + f * (1 - a)).astype(np.uint8)
    vw.write(f)
vw.release()
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmp] + (['-i', pov, '-map', '0:v', '-map', '1:a?'] if not still else []) + \
      ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', out]
subprocess.check_call(cmd); os.remove(tmp); print('ok', out)
