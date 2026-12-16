#!/usr/bin/env python3
# Reel F STAR Ace: nave pequena vs 5 jefes (gameplay real simulador watchOS, autopiloto debug SF_DBG_BOSS/AUTO, EN)
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.expanduser('~/Documents/Claude/Projects/ariagames'); D=f'{R}/content/2026-12-16'; W=f'{D}/work'
OUT=f'{D}/daily_20261216_staracce_5bosses_en.mp4'
MUS=f'{R}/content/2026-11-29/gem/Starfighter_Last_Stand.mp3'
segs=[(f'{W}/r_st9.mp4',0.4,1.5),
 (f'{W}/r_bo2.mp4',2.5,1.3),(f'{W}/r_bo4.mp4',1.9,1.3),(f'{W}/r_bo6.mp4',2.7,1.3),
 (f'{W}/r_bo8.mp4',2.0,1.3),
 (f'{W}/r_bo8.mp4',0.0,1.9)]
T=sum(s[2] for s in segs); END=1.8; TT=T+END
def font(s):
    for f in ['/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf','/System/Library/Fonts/Supplemental/Arial Black.ttf']:
        if os.path.exists(f): return ImageFont.truetype(f,s)
def card(name,lines,size,y,pill=(255,255,255,235),fg=(20,30,70)):
    c=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(c); f=font(size); yy=y
    for ln in lines:
        tw=d.textlength(ln,font=f); pad=34
        d.rounded_rectangle([540-tw/2-pad,yy-14,540+tw/2+pad,yy+size+22],radius=34,fill=pill)
        d.text((540-tw/2,yy),ln,font=f,fill=fg); yy+=size+46
    c.save(f'{W}/{name}.png'); return f'{W}/{name}.png'
def endcard():
    c=Image.new('RGB',(1080,1920),(8,10,24)); d=ImageDraw.Draw(c)
    for t,s,y,col in [('STAR Ace',130,640,(255,255,255)),('Now on the App Store',58,860,(255,190,80)),('Apple Watch',58,940,(255,190,80)),('Follow @ariagames.app',64,1180,(255,255,255))]:
        f=font(s); tw=d.textlength(t,font=f); d.text((540-tw/2,y),t,font=f,fill=col)
    c.save(f'{W}/end5.png'); return f'{W}/end5.png'
t1=card('b5_t1',['One tiny ship.','Four giant bosses.'],84,230,pill=(255,120,30,240),fg=(255,255,255))
t2=card('b5_t2',['Which would you','fight first?'],78,230)
t3=card('b5_t3',['Comment STAR for the link'],56,1640,pill=(60,30,80,225),fg=(255,255,255))
end=endcard()
ins=[]; fc=[]
for i,(f,ss,du) in enumerate(segs):
    ins+=['-i',f]
    fc.append(f"[{i}:v]trim={ss}:{ss+du},setpts=PTS-STARTPTS,fps=60,split[a{i}][c{i}];"
              f"[a{i}]scale=1000:-2:flags=lanczos[g{i}];"
              f"[c{i}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:5,eq=brightness=-0.25[b{i}];"
              f"[b{i}][g{i}]overlay=(W-w)/2:(H-h)/2+60,format=yuv420p,setsar=1[s{i}]")
n=len(segs)
fc.append(''.join(f'[s{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0,trim=0:{T},setpts=PTS-STARTPTS[cv]")
k=n
ins+=['-loop','1','-t',str(TT),'-i',t1,'-loop','1','-t',str(TT),'-i',t2,'-loop','1','-t',str(TT),'-i',t3,'-loop','1','-t',str(END),'-i',end,'-i',MUS]
fc.append(f"[cv][{k}:v]overlay=0:0:enable='lt(t,1.9)'[v1];[v1][{k+1}:v]overlay=0:0:enable='between(t,{T-1.9},{T})'[v2];[v2][{k+2}:v]overlay=0:0:enable='between(t,{T-1.9},{T})',format=yuv420p,trim=0:{T},setpts=PTS-STARTPTS[v3];"
          f"[{k+3}:v]format=yuv420p,setsar=1,fps=60[ec];[v3][ec]concat=n=2:v=1:a=0[v]")
cmd=['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[v]','-map',f'{k+4}:a','-t',f'{TT:.2f}',
 '-af',f'afade=t=in:d=0.3,afade=t=out:st={TT-0.8:.2f}:d=0.8','-c:v','libx264','-preset','veryfast','-crf','26','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',OUT]
subprocess.check_call(cmd); print('ok',OUT,TT)
