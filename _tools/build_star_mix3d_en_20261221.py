#!/usr/bin/env python3
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.expanduser('~/Documents/Claude/Projects/ariagames'); C=f'{R}/content'; M=f'{C}/2026-12-21/mix'
OUT=f'{C}/2026-12-21/daily_20261221_staracce_mix3d_en.mp4'; T=13.4
MUS=f'{C}/2026-11-29/gem/Starfighter_Last_Stand.mp3'
def font(s):
    for f in ['/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf','/System/Library/Fonts/Supplemental/Arial Black.ttf']:
        if os.path.exists(f): return ImageFont.truetype(f,s)
def card(name,lines,size,y,pill=(255,255,255,235),fg=(20,20,40)):
    c=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(c); f=font(size); yy=y
    for ln in lines:
        tw=d.textlength(ln,font=f); pad=30
        d.rounded_rectangle([540-tw/2-pad,yy-12,540+tw/2+pad,yy+size+20],radius=32,fill=pill)
        d.text((540-tw/2,yy),ln,font=f,fg=None,fill=fg) if False else d.text((540-tw/2,yy),ln,font=f,fill=fg); yy+=size+44
    p=f'{M}/{name}.png'; c.save(p); return p
YEL=(255,214,10,245); DK=(20,20,40,235)
t0=card('c0',['2000s handheld games,','but on your wrist'],70,230,pill=YEL)
t1=card('c1',['Real boss fights.'],82,230,pill=(255,255,255,240))
t2=card('c2',['Send this to your player 2'],58,230,pill=DK,fg=(255,255,255))
t3=card('c3',['STAR Ace on Apple Watch'],48,1620,pill=(255,255,255,240))
t4=card('c4',['Now on the App Store | @ariagames.app'],38,1735,pill=DK,fg=(255,255,255))
ai=card('cai',['AI-generated scenes'],32,1805,pill=(0,0,0,120),fg=(255,255,255))
gp=f'{M}/g30_b4.mp4'; gq=f'{M}/g30_b6.mp4'
inp=['-t','3','-i',f'{M}/pov.mp4',
 '-framerate','30','-start_number','1','-t','3.34','-i',f'{M}/r3d/f%04d.png',
 '-ss','1','-t','2','-i',gp,'-ss','1','-t','1.7','-i',gq,
 '-framerate','30','-start_number','101','-t','3.34','-i',f'{M}/r3d/f%04d.png']
for p in (t0,t1,t2,t3,t4,ai): inp+=['-loop','1','-t',str(T),'-i',p]   #5..10
inp+=['-i',MUS]  #11
fit="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
gpf="split[x][y];[x]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30,eq=brightness=-0.15[bb];[y]scale=1000:-2[ff];[bb][ff]overlay=40:(H-h)/2,setsar=1,fps=30,format=yuv420p"
fc=(f"[0:v]{fit},setpts=PTS-STARTPTS[a];[1:v]{fit},setpts=PTS-STARTPTS[b];[2:v]{gpf},setpts=PTS-STARTPTS[g];[3:v]{gpf},setpts=PTS-STARTPTS[h];[4:v]{fit},setpts=PTS-STARTPTS[e];"
 "[a][b][g][h][e]concat=n=5:v=1:a=0[v0];"
 "[v0][5:v]overlay=0:0:enable='lt(t,3.0)'[v1];[v1][6:v]overlay=0:0:enable='between(t,3.2,6.3)'[v2];"
 "[v2][7:v]overlay=0:0:enable='gte(t,10.0)'[v3];[v3][8:v]overlay=0:0:enable='gte(t,10.0)'[v4];[v4][9:v]overlay=0:0:enable='gte(t,10.0)'[v5];[v5][10:v]overlay=0:0:enable='gte(t,0)'[v6];"
 f"[v6]setpts=PTS-STARTPTS,fade=t=in:d=0.2,fade=t=out:st={T-0.4}:d=0.4,format=yuv420p[v]")
subprocess.check_call(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[v]','-map','11:a','-t',str(T),
 '-af',f'afade=t=in:d=0.3,afade=t=out:st={T-0.8}:d=0.8','-r','30','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','160k',OUT])
print('ok',OUT)
