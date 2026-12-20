import os, sys
src = open(os.path.expanduser('~/Documents/Claude/Projects/ariagames/_tools/build_daily_gem_20261024.py')).read()
exec(src[:src.index("which = sys.argv[1]")])
O = f'{R}/content/2026-12-04/work/b'; os.makedirs(O, exist_ok=True)
GP = f'{R}/content/2026-12-04/work/kart_gameplay_en.mov'
MUSIC = os.path.expanduser('~/Developer/KartWatchGP2D/music/sp0.wav')
def game_seg(out, ss, dur, overlay):
    fc = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:6,eq=brightness=-0.25[bg];"
          "[b]scale=900:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-40[c];[c][1:v]overlay=0:0[o]")
    sh(f'ffmpeg -v error -y -ss {ss} -t {dur} -i "{GP}" -i {overlay} -filter_complex "{fc}" -map "[o]" -r 30 -pix_fmt yuv420p -an "{out}"')
CUTS = [(2.1, 2.5, ['Your Apple Watch', 'can do THIS?'], 110, 92),
        (4.6, 2.6, ['Drift. Boost. Win.'], 1640, 84),
        (9.2, 2.6, ['18 tracks. 6 cups.'], 1640, 84),
        (19.4, 2.6, ['Free to start'], 1640, 92)]
segs = []
for i, (ss, d, lines, y, size) in enumerate(CUTS):
    segs.append(f'{O}/kg_{i}.mp4'); game_seg(segs[-1], ss, d, txt(f'kg_t{i}', lines, y, size))
e = endcard('kg_end', 'Kart Watch GP', 'kart.png', 'Series 8+', (200, 50, 40))
segs.append(f'{O}/kg_e.mp4'); still_seg(segs[-1], e, 2.6, framed=False)
out = f'{R}/content/2026-12-04/daily_20261204_kartwatchgp_gameplay_en.mp4'
finish(segs, MUSIC, 0, out)
sh(f'ffmpeg -v error -y -i "{out}" -vf "fps=1/1.7,scale=216:-1,tile=8x1" -frames:v 1 "{O}/kg_sheet.jpg"')
sh(f'cp "{out}" ~/Developer/_kw_tmp/Kart_gameplay_en.mp4; cp "{O}/kg_sheet.jpg" ~/Developer/_kw_tmp/kg_sheet.jpg')
print(out)
