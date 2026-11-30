import subprocess, os, json
from PIL import Image, ImageDraw, ImageFont
P = '/Users/julioarisserey/Documents/Claude/Projects/ariagames/'
os.chdir(P + 'content/aria')
os.makedirs('ep0v2', exist_ok=True)
F = lambda s: ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', s)
W, H = 1080, 1920

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print('ERR', ' '.join(cmd[:6]), r.stderr[-600:])
    return r

def dur(f):
    return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout.strip())

def cap_png(text, path, y=1380):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(62)
    words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > 940: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    yy = y
    for l in lines:
        w = d.textlength(l, font=f)
        x = (W - w) / 2
        for dx, dy in [(-3,0),(3,0),(0,-3),(0,3),(-3,-3),(3,3),(-3,3),(3,-3)]:
            d.text((x+dx, yy+dy), l, font=f, fill=(0,0,0,255))
        d.text((x, yy), l, font=f, fill=(255,255,255,255))
        yy += 76
    im.save(path)

def chunks_by_words(lines, t0, t1):
    # lines: list of sentences; distribute time by word count
    tot = sum(len(l.split()) for l in lines); t = t0; out = []
    for l in lines:
        n = len(l.split()); d = (t1 - t0) * n / tot
        out.append((l, t, t + d)); t += d
    return out

def seg_with_caps(inputs_filter, base_inputs, caps, out, extra_maps, tag):
    pngs = []
    for i, (txt, a, b) in enumerate(caps):
        p = f'ep0v2/{tag}_c{i}.png'; cap_png(txt, p); pngs.append((p, a, b))
    cmd = ['ffmpeg', '-v', 'error', '-y'] + base_inputs
    for p, a, b in pngs: cmd += ['-i', p]
    fc = inputs_filter
    n0 = len([x for x in base_inputs if x == '-i'])
    last = 'vb'
    for i, (p, a, b) in enumerate(pngs):
        fc += f";[{last}][{n0+i}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{i}]"; last = f'o{i}'
    cmd += ['-filter_complex', fc, '-map', f'[{last}]'] + extra_maps + ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', out]
    run(cmd)

segs = []
# A: intro (already has subtitle overlay) -> reuse duo_ep0_v1 first 3.97s
run(['ffmpeg','-v','error','-y','-i','duo_ep0_v1.mp4','-t','3.97','-c:v','libx264','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-ac','2','ep0v2/A.mp4'])
segs.append('ep0v2/A.mp4')

# B: clip1 with name tags + captions
nm = Image.open('ep_names.png'); lt = Image.open('ep_lt.png')
c1 = [("Welcome to ARIAgames Tech! I'm Aria.", .5, 3.0), ("And I'm Max. Today: can an Apple Watch run a full space shooter?", 3.1, 7.6), ("Spoiler: yes.", 7.7, 9.4)]
c2 = [("A full space shooter on a watch? Come on. Show me.", .5, 3.6), ("Okay. Watch this.", 3.9, 5.3), ("Boss fights, quick runs, built just for your wrist.", 5.5, 9.5)]
c3 = [("Wait, that's actually smooth. And it's free to download?", .5, 4.2), ("Yep. Just your Apple Watch.", 4.5, 6.7), ("Okay, now I want to try it.", 7.0, 9.3)]
c4 = [("I bet I can beat the sector twelve boss before you.", .5, 4.2), ("Bet you can't.", 4.5, 6.0), ("Challenge accepted. Loser buys coffee.", 6.3, 9.3)]
c5 = [("That was our first episode of ARIAgames Tech!", .5, 3.4), ("Comment STAR or POPPY and we'll send you the link.", 3.6, 6.8), ("Next time: Poppy Pop. Max versus Aria.", 7.0, 9.3)]
import os as _os
duo = [('B', 'duo_intro_raw.mp4', c1), ('C', 'duo_clip2_raw.mp4', c2), ('K3', 'duo_clip3_fix.mp4', c3), ('K4', 'duo_clip4_raw.mp4', c4), ('K5', 'duo_clip5_raw.mp4', c5)]
for tag, src, caps in [d for d in duo if _os.path.exists(d[1])]:
    seg_with_caps("[0:v]fps=60,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v0];[v0][1:v]overlay=0:0[v1];[v1][2:v]overlay=0:0:enable='between(t,0.3,5)'[vb]",
                  ['-i', src, '-i', 'ep_lt.png', '-i', 'ep_names.png'], caps, f'ep0v2/{tag}.mp4',
                  ['-map', '0:a', '-t', '9.7'], tag)
    segs.append(f'ep0v2/{tag}.mp4')

# voiceovers
def tts(text, mp3, voice='en-US-AvaNeural'):
    run(['python3', '-m', 'edge_tts', '--voice', voice, '--rate=+4%', '--text', text, '--write-media', mp3])
vos = {
 'D': "This is STAR Ace. Fly through sectors, lock on, dodge, and take down giant bosses. Real gameplay, straight from the watch. Quick runs, big boss fights, all on your wrist.",
 'E': "Want something cozy? Poppy Pop. Match, pop, and chain flowers, right on your wrist.",
 'F': "Follow ARIAgames Tech for the next episode.",
}
for k, t in vos.items(): tts(t, f'ep0v2/vo_{k}.mp3')

def gameplay_seg(tag, mov, ss, label, sub):
    d = dur(f'ep0v2/vo_{tag}.mp3') + 0.6
    # lower third label
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((40, 60, 40 + 40 + dr.textlength(label, font=F(48)), 150), 20, fill=(0, 0, 0, 160))
    dr.text((60, 72), label, font=F(48), fill='white')
    dr.text((50, 160), sub, font=F(30), fill=(255, 255, 255, 230))
    im.save(f'ep0v2/{tag}_lab.png')
    sents = [s.strip() + '.' for s in vos[tag].replace('?', '?.').split('.') if s.strip()]
    sents = [s.replace('?.', '?') for s in sents]
    caps = chunks_by_words(sents, 0.2, d - 0.4)
    fc = (f"[0:v]fps=60,split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:8,eq=brightness=-0.15[bg];"
          f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2-80[v0];[v0][2:v]overlay=0:0[vb]")
    seg_with_caps(fc, ['-ss', str(ss), '-t', f'{d:.2f}', '-i', mov, '-i', f'ep0v2/vo_{tag}.mp3', '-i', f'ep0v2/{tag}_lab.png'],
                  caps, f'ep0v2/{tag}.mp4', ['-map', '1:a', '-af', 'apad', '-t', f'{d:.2f}'], tag)
    segs.append(f'ep0v2/{tag}.mp4')


W_='../2026-11-29/work/'
def crop_part(src, ss, t, out):
    run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(t),'-i',W_+src,'-vf','crop=416:392:0:104,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=832:784:flags=lanczos,setsar=1','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',out])
crop_part('b_st9.mov',4.5,3.3,'ep0v2/g1.mp4'); crop_part('b_st5.mov',5.5,3.3,'ep0v2/g2.mp4'); crop_part('b_bo2.mov',0.3,6.8,'ep0v2/g3.mp4')
open('ep0v2/glist.txt','w').write("file 'g1.mp4'\nfile 'g2.mp4'\nfile 'g3.mp4'\n")
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','ep0v2/glist.txt','-c','copy','ep0v2/star_cut.mp4'])
gameplay_seg('D', 'ep0v2/star_cut.mp4', 0, 'STAR Ace', 'Space shooter · real gameplay')
crop_part('b_bo2.mov',6.5,6.8,'ep0v2/boss_cut.mp4')
vos['G']="Sector twelve boss. Let's see who wins."
tts(vos['G'],'ep0v2/vo_G.mp3')
gameplay_seg('G','ep0v2/boss_cut.mp4',0,'STAR Ace','Boss fight · real gameplay')
gameplay_seg('E', '../2026-11-29/work/pp_s5_en.mov', 0, 'Poppy Pop', 'Cozy puzzle · real gameplay')

# F end card
dF = dur('ep0v2/vo_F.mp3') + 0.8
bgc = Image.open('bgs.png').convert('RGB').getpixel((540, 1250))
im = Image.new('RGB', (W, H), bgc); dr = ImageDraw.Draw(im)
def ctext(t, y, s, fill):
    f = F(s); w = dr.textlength(t, font=f); dr.text(((W - w) / 2, y), t, font=f, fill=fill)
ctext('ARIAgames Tech', 560, 80, (20, 20, 20)); ctext('Comment STAR or POPPY', 780, 66, (200, 30, 40)); ctext('and we send you the link', 870, 50, (20, 20, 20))
ctext('Free to download · Apple Watch', 1010, 42, (60, 60, 60)); ctext('NEXT: MAX vs ARIA', 1180, 56, (20, 20, 20)); ctext('Follow for the next episode', 1270, 38, (60, 60, 60))
im.save('ep0v2/F_card.png')
run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{dF:.2f}', '-framerate', '60', '-i', 'ep0v2/F_card2.png', '-i', 'ep0v2/vo_F.mp3', '-af', 'apad', '-t', f'{dF:.2f}',
     '-c:v', 'libx264', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', 'ep0v2/F.mp4'])
segs.append('ep0v2/F.mp4')


names=['A','B','C','D','K3','E','K4','G','K5','F']
segs=[f'ep0v2/{n}.mp4' for n in names if _os.path.exists(f'ep0v2/{n}.mp4')]
def vdur(f): return float(run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',f]).stdout.strip())
durs=[vdur(s) for s in segs]; X=0.3
fc=''; 
for i in range(len(segs)): fc+=f"[{i}:v]fps=60,setsar=1[v{i}];[{i}:a]aresample=44100,aformat=channel_layouts=stereo[a{i}];"
lv,la='v0','a0'; acc=durs[0]
for i in range(1,len(segs)):
    off=acc-X
    fc+=f"[{lv}][v{i}]xfade=transition=fade:duration={X}:offset={off:.3f}[xv{i}];[{la}][a{i}]acrossfade=d={X}[xa{i}];"
    lv,la=f'xv{i}',f'xa{i}'; acc+=durs[i]-X
fc+=f"[{la}]asplit[vo][vo2];[{len(segs)}:a]aloop=loop=-1:size=2e9,volume=0.34,afade=t=in:st=0:d=1.5[mus];[mus][vo2]sidechaincompress=threshold=0.02:ratio=10:attack=20:release=400[duck];[vo][duck]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={acc-1.2:.2f}:d=1.2[aout]"
cmd=['ffmpeg','-v','error','-y']
for s in segs: cmd+=['-i',s]
cmd+=['-i','../../music/novastrike-bgm3.m4a','-filter_complex',fc,'-map',f'[{lv}]','-map','[aout]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','60','-c:a','aac','-ar','44100','-ac','2','-t',f'{acc:.2f}','ARIAgamesTech_ep0_v6.mp4']
r=run(cmd); print('total',acc)
