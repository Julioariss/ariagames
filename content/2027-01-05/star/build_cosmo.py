"""Reel Cosmo presentador (STAR Ace). Uso: build_cosmo.py musica.mp3 bpm inicio_musica salida.mp4 [cuadros a revisar: 10,60,...]"""
import subprocess, sys, os, glob, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
MUS, BPM, M0, OUT = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; CHK = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else None
B = 60 / BPM
def vid(f, ss, dur, w=W, h=H):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss), '-i', f, '-t', str(dur + .15), '-vf', f'fps={FPS},scale={w}:{h}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, h, w, 3)
def png(d): return [f for f in sorted(glob.glob(d + '/*.png'))]
def font(sz, wt=900):
    f = ImageFont.truetype('/System/Library/Fonts/SFNSRounded.ttf', sz)
    try: f.set_variation_by_axes([wt] if len(f.get_variation_axes()) == 1 else [wt] + [a['default'] for a in f.get_variation_axes()[1:]])
    except Exception: pass
    return f
def label(lines, sz, col=(255, 255, 255), wt=900):
    f = font(sz, wt); ws = [f.getlength(l) for l in lines]; lh = int(sz * 1.04); w = int(max(ws)) + 120; h = lh * len(lines) + 120
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    for i, l in enumerate(lines): d.text((w / 2, 60 + lh * i + lh / 2 + 6), l, font=f, fill=(0, 0, 0, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(9)); o = Image.alpha_composite(sh, sh); d = ImageDraw.Draw(o)
    for i, l in enumerate(lines): d.text((w / 2, 60 + lh * i + lh / 2), l, font=f, fill=col if not isinstance(col, list) else col[i], anchor='mm')
    return np.array(o)
def put(fr, ov, cx, cy, s=1., a=1.):
    if s != 1: ov = cv2.resize(ov, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR)
    h, w = ov.shape[:2]; x, y = int(cx - w / 2), int(cy - h / 2); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    c = ov[y0 - y:y1 - y, x0 - x:x1 - x]; al = c[..., 3:4].astype(np.float32) / 255 * a; fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - al) + c[..., :3] * al).astype(np.uint8)
pop = lambda k: 1. if k > 7 else [.55, .85, 1.08, 1.13, 1.07, 1.0, .985, 1.0][k]
def zoom(im, z, dx=0, dy=0):
    M = np.float32([[z, 0, W / 2 * (1 - z) + dx], [0, z, H / 2 * (1 - z) + dy]]); return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def game(f, ss, dur):
    g = vid(f, ss, dur, 1080, 1288); m = Image.new('L', (1080, 1288), 0); ImageDraw.Draw(m).rounded_rectangle((14, 14, 1066, 1274), 210, fill=255); m = np.asarray(m.filter(ImageFilter.GaussianBlur(1.5)), np.float32)[..., None] / 255
    out = []
    for x in g:
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(x, (135, 240)), (0, 0), 9), (W, H)); b = (b * .55).astype(np.uint8); b[316:1604] = (b[316:1604] * (1 - m) + x * m).astype(np.uint8); out.append(b)
    return out
YE, OR, CY = (255, 214, 64), (255, 150, 60), (120, 215, 255)
c1, c2 = 'c1.mp4', 'c2.mp4'
seq = [('hook', 3, lambda d: game('smooth_e29_b14.mp4', 19.4, d)), ('pop', 3, lambda d: vid(c1, .34, d)), ('one', 2, lambda d: vid(c1, 2.0, d)), ('boss', 6, lambda d: game('smooth_e29_b14.mp4', 13.4, d)), ('two', 2, lambda d: vid(c1, 4.0, d)),
       ('A', 3, None), ('miss', 6, lambda d: game('smooth_e29_s16.mp4', 3.4, d)), ('three', 2, lambda d: vid(c2, 3.0, d)), ('comb', 5, lambda d: game('smooth_e29_s16.mp4', 0.0, d)), ('end', 8, lambda d: vid(c2, 6.35, d))]
T = {'hook': label(['3 MORE THINGS', 'ON YOUR WRIST'], 104, [(255, 255, 255), YE]), 'pop': label(['PART 2'], 150, YE), 'n1': label(['1'], 420, YE), 'n2': label(['2'], 420, YE), 'n3': label(['3'], 420, YE), 'boss': label(['SPECIAL ATTACK'], 118), 'miss': label(['LAVA GEYSERS'], 124), 'comb': label(['COMBO x5!'], 140, YE), 'e1': label(['STAR ACE'], 176, YE), 'e2': label(['on the App Store'], 78, wt=750)}
def pill(t, bg, fg):
    f = font(104); w = int(f.getlength(t)) + 150; o = Image.new('RGBA', (w + 60, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((30, 40, w + 30, 216), 88, fill=(0, 0, 0, 170)); o = o.filter(ImageFilter.GaussianBlur(12)); d = ImageDraw.Draw(o)
    d.rounded_rectangle((30, 28, w + 30, 204), 88, fill=bg); d.text((w / 2 + 30, 115), t, font=f, fill=fg, anchor='mm'); return np.array(o)
T['fol'] = pill('+ FOLLOW', (255, 214, 64, 255), (20, 24, 60)); T['fol2'] = pill('FOLLOWING', (255, 255, 255, 255), (20, 24, 60)); T['p2'] = label(['for more'], 88); T["p3"] = label(["new every week"], 80)
frames, t0, plan = [], 0, []
for n, b, fn in seq: s = round(t0 * B * FPS); t0 += b; plan.append((n, s, round(t0 * B * FPS), fn))
N = plan[-1][2]; print('cuadros', N, 'dur', N / FPS, [(p[0], p[1]) for p in plan])
enc = None if CHK else subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '_v.mp4'], stdin=subprocess.PIPE)
rng = np.random.default_rng(2); grain = [cv2.resize(rng.normal(0, 3.2, (H // 2, W // 2)).astype(np.float32), (W, H)).astype(np.int8) for _ in range(4)]; got = []
for n, s, e, fn in plan:
    L = e - s
    if CHK and not any(s <= c < e for c in CHK): continue
    P = png('r/' + n) if fn is None else None; V = None if P else fn(L / FPS)
    for k in range(L):
        if CHK and s + k not in CHK: continue
        if P: fr = cv2.resize(cv2.cvtColor(cv2.imread(P[min(len(P) - 1, round(k * (len(P) - 1) / max(1, L - 1)))]), cv2.COLOR_BGR2RGB), (W, H), interpolation=cv2.INTER_CUBIC)
        else: fr = np.array(V[min(k, len(V) - 1)])
        q = k / max(1, L - 1); sh = 14 * math.exp(-k / 4) if n in ('boss', 'miss', 'flash', 'pop', 'hook', 'comb') else 0
        z = {'pop': 1.02 + .05 * q, 'one': 1.03 + .04 * q, 'two': 1.03 + .04 * q, 'three': 1.03 + .04 * q, 'flash': 1.12 - .06 * q, 'end': 1.02 + .03 * q}.get(n, 1. + (.05 * math.exp(-k / 5)) + .02)
        fr = zoom(fr, z, sh * math.sin(k * 2.7), sh * math.cos(k * 3.3)).copy()
        if n == 'hook': put(fr, T['hook'], W / 2, 1165, pop(k))
        if n == 'pop' and k > 2: put(fr, T['pop'], W / 2, 1165, pop(k - 3))
        if n == 'comb': put(fr, T['comb'], W / 2, 268, pop(k))
        if n in ('one', 'two', 'three'): put(fr, T['n' + '123'[('one', 'two', 'three').index(n)]], 190 if n != 'three' else 890, 1120, pop(k))
        if n == 'boss': put(fr, T['boss'], W / 2, 268, pop(k))
        if n == 'miss': put(fr, T['miss'], W / 2, 268, pop(k))
        if n == 'end':
            if k > 5: put(fr, T['e1'], W / 2, 300, pop(k - 6))
            if k > 10: put(fr, T['e2'], W / 2, 415, pop(k - 11))
            if k > 20:
                p = k - 21; pr = 27 <= p <= 31; put(fr, T['fol2'] if p > 29 else T['fol'], W / 2, 1085, pop(p) * (.92 if pr else 1 + .025 * math.sin(p * .5)))
                if p > 7: put(fr, T["p3"] if p > 29 else T["p2"], W / 2, 1225, pop(p - 8))
        if False: fr = np.clip(fr.astype(np.int16) + grain[k % 4][..., None], 0, 255).astype(np.uint8)
        if CHK: got.append(cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA))
        else: enc.stdin.write(fr.tobytes())
if CHK: Image.fromarray(np.concatenate(got, 1)).save('chk.jpg', quality=88); sys.exit()
enc.stdin.close(); enc.wait(); st = {n: s / FPS for n, s, e, _ in plan}; D = N / FPS
sf = [(c1, .34, st['pop'], 3 * B, .9), (c1, 2.0, st['one'], 2 * B, .5), (c1, 4.0, st['two'], 2 * B, .5), (c2, 3.0, st['three'], 2 * B, .6), (c2, 6.35, st['end'], 8 * B, .5)]
cmd = ['ffmpeg', '-y', '-v', 'error', '-i', '_v.mp4', '-ss', str(M0), '-t', str(D), '-i', MUS]; fl = ''
for i, (f, ss, at, d, g) in enumerate(sf): cmd += ['-ss', str(ss), '-t', str(d), '-i', f]; fl += f'[{i + 2}:a]aresample=44100,volume={g},afade=t=out:st={d - .12}:d=0.12,adelay={int(at * 1000)}|{int(at * 1000)}[s{i}];'
fl += '[1:a]aresample=44100,volume=0.8[m];[m]' + ''.join(f'[s{i}]' for i in range(len(sf))) + f'amix=inputs={len(sf) + 1}:duration=first:normalize=0,afade=t=out:st={D - .25}:d=0.25,loudnorm=I=-14:TP=-1.2:LRA=9[a]'
subprocess.run(cmd + ['-filter_complex', fl, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-movflags', '+faststart', OUT], check=True); os.remove('_v.mp4'); print('OK', OUT)
