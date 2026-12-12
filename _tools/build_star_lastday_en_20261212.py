#!/usr/bin/env python3
# Reel POV de muñeca (fórmula viral v3): foto Gemini con pantalla verde + gameplay real del simulador de reloj.
import subprocess, numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.expanduser('~/Documents/Claude/Projects/ariagames'); SRC=f'{R}/content/2026-11-28'; D=f'{R}/content/2026-12-12'; W=f'{D}/work'
IMG=f'{R}/content/2026-11-29/gem/wrist_green2.jpg'; GP=f'{R}/content/2026-11-29/work/r_st9.mp4'; MUS=f'{R}/content/2026-11-29/gem/Starfighter_Last_Stand.mp3'
OUT=f'{D}/daily_20261212_staracce_lastday_en.mp4'
im=Image.open(IMG).convert('RGB'); iw,ih=im.size
a=np.asarray(im).astype(int); m=(a[:,:,1]>150)&(a[:,:,1]>a[:,:,0]+60)&(a[:,:,1]>a[:,:,2]+60)
ys,xs=np.where(m); x0,x1=np.percentile(xs,.5),np.percentile(xs,99.5); y0,y1=np.percentile(ys,.5),np.percentile(ys,99.5)
cx,cy=(x0+x1)/2,(y0+y1)/2; bw,bh=int(x1-x0)+8,int(y1-y0)+8; bw-=bw%2; bh-=bh%2
print('img',iw,ih,'screen',int(x0),int(y0),bw,bh)
# encuadre: recorte 9:16 centrado en el reloj con la pantalla ~42% del ancho
cw=int(bw/0.40); cw-=cw%2; ch=int(cw*16/9); ch-=ch%2
cw=min(cw,iw); ch=min(ch,ih)
X=int(max(0,min(iw-cw,cx-cw/2))); Y=int(max(0,min(ih-ch,cy-ch*0.52)))
T=8.5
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
t1=card('pv_t1',['50% off ends tonight.','Beat this boss?'],74,250)
t2=card('pv_t2',['Last day.','Comment STAR'],86,250,pill=(255,120,30,240),fg=(255,255,255))
t3=card('pv_t3',['Free to start - link in bio'],56,1560,pill=(60,30,80,225),fg=(255,255,255))
t4=card('pv_t4',['STAR Ace - Apple Watch game'],46,1680,pill=(255,255,255,210),fg=(20,30,70))
fc=(f"[1:v]trim=0.2:{0.2+T},setpts=PTS-STARTPTS,crop=iw:ih*0.76:0:ih*0.24,scale={bw}:{bh}:force_original_aspect_ratio=increase,crop={bw}:{bh},setsar=1[g];"
    f"[0:v]loop=-1:1:0,trim=0:{T},setpts=PTS-STARTPTS,format=rgba,colorkey=0x00FF00:0.32:0.10,despill=type=green[fg];"
    f"color=black:s={iw}x{ih}:d={T}:r=30[bg];[bg][g]overlay={int(x0)-4}:{int(y0)-4}[b2];[b2][fg]overlay=0:0,"
    f"crop=w={int(cw*0.94)//2*2}:h={int(ch*0.94)//2*2}:x='{X}+{cw}*0.03*(0.5+0.5*t/{T})+7*sin(2.1*t)+3*sin(5.3*t)':y='{Y}+{ch}*0.03*(0.5+0.5*t/{T})+6*cos(1.7*t)+3*sin(4.1*t)',"
    f"scale=1080:1920,setsar=1,fps=30[v0];"
    f"[v0][2:v]overlay=0:0:enable='lt(t,3.7)'[v1];[v1][3:v]overlay=0:0:enable='gte(t,3.7)'[v2];"
    f"[v2][4:v]overlay=0:0:enable='gte(t,4.8)'[v3];[v3][5:v]overlay=0:0,format=yuv420p[v]")
subprocess.check_call(['ffmpeg','-v','error','-y','-loop','1','-i',IMG,'-i',GP,'-i',t1,'-i',t2,'-i',t3,'-i',t4,'-i',MUS,
  '-filter_complex',fc,'-map','[v]','-map','6:a','-t',str(T),'-af',f'afade=t=in:d=0.3,afade=t=out:st={T-0.6}:d=0.6',
  '-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','160k','-shortest',OUT])
print('ok',OUT)
