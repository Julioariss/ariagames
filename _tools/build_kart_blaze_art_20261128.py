import os, sys
src = open(os.path.expanduser('~/Documents/Claude/Projects/ariagames/_tools/build_daily_gem_20261024.py')).read()
exec(src[:src.index("which = sys.argv[1]")])
O = f'{R}/content/2026-11-28/work'; os.makedirs(O, exist_ok=True)
GP = f'{R}/content/2026-11-21/work/pip_gameplay.mp4'
ART = os.path.expanduser('~/Developer/KartWatchGP2D/art')
MUSIC = os.path.expanduser('~/Downloads/Full_Throttle_Sunday.mp3')
def game_seg(out, mov, ss, dur, overlay):
    fc = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:6,eq=brightness=-0.2[bg];"
          "[b]scale=860:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-80[c];[c][1:v]overlay=0:0[o]")
    sh(f'ffmpeg -v error -y -ss {ss} -t {dur} -i "{mov}" -i {overlay} -filter_complex "{fc}" -map "[o]" -r 30 -pix_fmt yuv420p -an "{out}"')
def hero(out, sprite, ss, dur, w0, w1, overlay, bob):
    fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=45:6,eq=brightness=-0.3:saturation=1.6,hue=h=215[bg];"
          f"[1:v]scale=w='{w0}+({w1}-{w0})*min(t/{dur},1)':h=-1:eval=frame:flags=lanczos[s];"
          f"[bg][s]overlay=x=(W-w)/2:y='(H-h)/2-60+{bob}*sin(t*9)':eval=frame:shortest=1[c];[c][2:v]overlay=0:0[o]")
    sh(f'ffmpeg -v error -y -ss {ss} -t {dur} -i "{GP}" -loop 1 -t {dur} -i "{ART}/{sprite}" -i {overlay} -filter_complex "{fc}" -map "[o]" -r 30 -pix_fmt yuv420p -an "{out}"')
segs=[intro('kb_h',['POV: your wrist','is a racetrack.'])]
segs.append(f'{O}/kb_s1.mp4'); hero(segs[-1],'chispa_front.png',9,2.6,700,1000,txt('kb_t1',['Meet Blaze'],1500,84),6)
segs.append(f'{O}/kb_s2.mp4'); hero(segs[-1],'chispa_rear.png',8,2.6,900,520,txt('kb_t2',['Pure speed'],1500,84),14)
G=[(6.0,'Real gameplay'),(10.0,'Drift and charge'),(16.0,'Win the cup')]
for i,(ss,t) in enumerate(G):
    segs.append(f'{O}/kb_g{i}.mp4'); game_seg(segs[-1],GP,ss,2.2,txt(f'kb_gt{i}',[t],1620,84))
e=endcard('kb_end','Kart Watch GP','kart.png','Series 8+',(200,50,40))
segs.append(f'{O}/kb_e.mp4'); still_seg(segs[-1],e,3.0,framed=False)
finish(segs,MUSIC,0,f'{R}/content/2026-11-28/daily_20261128_kartwatchgp_blaze_en.mp4')
