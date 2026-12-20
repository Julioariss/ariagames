#!/usr/bin/env python3
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.expanduser('~/Documents/Claude/Projects/ariagames'); C=f'{R}/content'; D=f'{C}/2026-12-20'; W=f'{D}/work'
os.makedirs(W,exist_ok=True)
OUT=f'{D}/daily_20261220_staracce_survive60_en.mp4'; T=13.6
MUS=f'{C}/2026-11-18/work/music.m4a'
def font(s):
    for f in ['/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf','/System/Library/Fonts/Supplemental/Arial Black.ttf']:
        if os.path.exists(f): return ImageFont.truetype(f,s)
def card(name,lines,size,y,pill=(255,255,255,235),fg=(20,20,40)):
    c=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(c); f=font(size); yy=y
    for ln in lines:
        tw=d.textlength(ln,font=f); pad=34
        d.rounded_rectangle([540-tw/2-pad,yy-14,540+tw/2+pad,yy+size+22],radius=34,fill=pill)
        d.text((540-tw/2,yy),ln,font=f,fill=fg); yy+=size+46
    p=f'{W}/{name}.png'; c.save(p); return p
YEL=(255,214,10,245); DK=(20,20,40,235); RED=(255,60,80,245)
t0=card('n_t0',['Can you survive'],88,230,pill=YEL)
t1=card('n_t1',['60 seconds?'],96,230,pill=RED,fg=(255,255,255))
t2=card('n_t2',['An armada.'],96,230,pill=(255,255,255,240))
t3=card('n_t3',['Boss after boss.'],84,230,pill=YEL)
t4=card('n_t4',['Your wrist. Your call.'],80,230,pill=DK,fg=(255,255,255))
t5=card('n_t5',['STAR Ace on Apple Watch'],46,1625,pill=(255,255,255,240))
t6=card('n_t6',['Now on the App Store | @ariagames.app'],38,1735,pill=DK,fg=(255,255,255))
ai=card('n_ai',['AI-generated scenes'],34,1790,pill=(0,0,0,120),fg=(255,255,255))
V=f'{C}/2026-12-16/work'
inp=[]
inp+=['-ss','1.0','-t','2.8','-i',f'{C}/2026-11-18/gem/cosmo_cockpit_hyperspace.mp4']   #0
inp+=['-ss','3.0','-t','2.6','-i',f'{C}/2026-11-18/gem/starfighter_vs_armada.mp4']      #1
inp+=['-ss','2.0','-t','2.2','-i',f'{C}/2026-10-31/gem/staracce_gem_slalom.mp4']        #2
inp+=['-ss','22.0','-t','2.0','-i',f'{V}/raw_bo6.mov']                                  #3
inp+=['-ss','15.0','-t','2.0','-i',f'{V}/raw_bo10.mov']                                 #4
inp+=['-ss','26.0','-t','2.0','-i',f'{V}/raw_bo4.mov']                                  #5
for p in (t0,t1,t2,t3,t4,t5,t6,ai): inp+=['-loop','1','-t',str(T),'-i',p]               #6..13
inp+=['-i',MUS]                                                                         #14
fit="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
gpf="split[x][y];[x]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30,eq=brightness=-0.15[bb];[y]scale=1000:-2[ff];[bb][ff]overlay=40:(H-h)/2+40,setsar=1,fps=30,format=yuv420p"
fc=(f"[0:v]{fit},setpts=PTS-STARTPTS[a];[1:v]{fit},setpts=PTS-STARTPTS[b];[2:v]{fit},setpts=PTS-STARTPTS[c];[3:v]{gpf},setpts=PTS-STARTPTS[g];[4:v]{gpf},setpts=PTS-STARTPTS[h];[5:v]{gpf},setpts=PTS-STARTPTS[i];"
    "[a][b][c][g][h][i]concat=n=6:v=1:a=0[v0];"
    # a0-2.8 b2.8-5.4 c5.4-7.6 g7.6-9.6 h9.6-11.6 i11.6-13.6
    "[v0][6:v]overlay=0:0:enable='lt(t,1.4)'[v1];[v1][7:v]overlay=0:0:enable='between(t,1.2,2.8)'[v2];"
    "[v2][8:v]overlay=0:0:enable='between(t,2.8,5.4)'[v3];[v3][9:v]overlay=0:0:enable='between(t,5.4,9.6)'[v4];"
    "[v4][10:v]overlay=0:0:enable='gte(t,11.6)'[v5];[v5][11:v]overlay=0:0:enable='gte(t,7.6)'[v6];"
    "[v6][12:v]overlay=0:0:enable='gte(t,11.6)'[v7];[v7][13:v]overlay=0:0:enable='lt(t,7.6)'[v8];"
    f"[v8]setpts=PTS-STARTPTS,fade=t=in:d=0.2,fade=t=out:st={T-0.4}:d=0.4,format=yuv420p[v]")
subprocess.check_call(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[v]','-map','14:a','-t',str(T),
 '-af',f'afade=t=in:d=0.3,afade=t=out:st={T-0.8}:d=0.8','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','160k',OUT])
print('ok',OUT)
