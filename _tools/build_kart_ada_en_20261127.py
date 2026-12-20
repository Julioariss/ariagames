import os, sys
src = open(os.path.expanduser('~/Documents/Claude/Projects/ariagames/_tools/build_daily_gem_20261024.py')).read()
exec(src[:src.index("which = sys.argv[1]")])
O = f'{R}/content/2026-11-27/work/b'; os.makedirs(O, exist_ok=True)
A = f'{R}/content/2026-11-27/gem/ada_a.mp4'
GP = f'{R}/content/2026-11-27/work/../../2026-11-21/work/pip_gameplay.mp4'
MUSIC = os.path.expanduser('~/Downloads/Canyon_Sprint_at_Dusk.mp3')
def game_seg(out, mov, ss, dur, overlay):
    fc = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:6,eq=brightness=-0.2[bg];"
          "[b]scale=860:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-80[c];[c][1:v]overlay=0:0[o]")
    sh(f'ffmpeg -v error -y -ss {ss} -t {dur} -i "{mov}" -i {overlay} -filter_complex "{fc}" -map "[o]" -r 30 -pix_fmt yuv420p -an "{out}"')
segs = [intro('ka_h', ['POV: your wrist','is a racetrack.'])]
T = ['Meet Ada','Drift. Boost.','No brakes needed']
for i,(ss,t) in enumerate([(0.4,2.6),(3.6,2.6),(6.8,2.6)]):
    segs.append(f'{O}/ka_a{i}.mp4'); clip_seg(segs[-1], A, ss, t, txt(f'ka_t{i}', [T[i]], 1330, 76))
G = [(6.0,'Real gameplay'),(10.0,'Drift and charge'),(16.0,'Win the cup')]
for i,(ss,t) in enumerate(G):
    segs.append(f'{O}/ka_g{i}.mp4'); game_seg(segs[-1], GP, ss, 2.2, txt(f'ka_gt{i}', [t], 1620, 84))
e = endcard('ka_end','Kart Watch GP','kart.png','Series 8+',(200,50,40))
segs.append(f'{O}/ka_e.mp4'); still_seg(segs[-1], e, 3.0, framed=False)
finish(segs, MUSIC, 0, f'{R}/content/2026-11-27/daily_20261127_kartwatchgp_ada_en.mp4')
