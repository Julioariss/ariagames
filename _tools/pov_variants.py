#!/usr/bin/env python3
"""Variantes de reel POV de muñeca (grabar 1 vez -> N ganchos). Ingeniería inversa de las apps de UGC:
mismo cuerpo, distintos ganchos, CTA fija; se publica la que mejor retiene y se itera.
Uso: python3 _tools/pov_variants.py IMG_VERDE.jpg GAMEPLAY.mov MUSICA.mp3 SALIDA_PREFIJO \
       --start 0.7 --dur 10 --hooks "Hook A|Hook B|Hook C" [--mid "Texto 2" --mid-at 4.8] [--cta "Part 2 tomorrow"] [--tag "Poppy Pop on Apple Watch"]
Cada variante usa un tramo de música distinto (offset) para que IG/TikTok no la vean duplicada."""
import argparse, subprocess, numpy as np, os
from PIL import Image, ImageDraw, ImageFont
p=argparse.ArgumentParser(); p.add_argument('img'); p.add_argument('gp'); p.add_argument('mus'); p.add_argument('out')
p.add_argument('--start',type=float,default=0.7); p.add_argument('--dur',type=float,default=10)
p.add_argument('--hooks',required=True); p.add_argument('--mid',default=''); p.add_argument('--mid-at',type=float,default=99)
p.add_argument('--cta',default=''); p.add_argument('--tag',default='')
a=p.parse_args(); T=a.dur; W=os.path.dirname(os.path.abspath(a.out)) or '.'
im=Image.open(a.img).convert('RGB'); iw,ih=im.size; A=np.asarray(im).astype(int)
m=(A[:,:,1]>150)&(A[:,:,1]>A[:,:,0]+60)&(A[:,:,1]>A[:,:,2]+60); ys,xs=np.where(m)
x0,x1,y0,y1=[np.percentile(v,q) for v,q in ((xs,.5),(xs,99.5),(ys,.5),(ys,99.5))]
cx,cy=(x0+x1)/2,(y0+y1)/2; bw=(int(x1-x0)+8)//2*2; bh=(int(y1-y0)+8)//2*2
cw=min(iw,int(bw/0.40)//2*2); ch=min(ih,int(cw*16/9)//2*2)
X=int(max(0,min(iw-cw,cx-cw/2))); Y=int(max(0,min(ih-ch,cy-ch*0.52)))
def font(s):
    for f in ['/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf','/System/Library/Fonts/Supplemental/Arial Black.ttf']:
        if os.path.exists(f): return ImageFont.truetype(f,s)
def wrap(t,f,d,mw=900):
    out,cur=[],''
    for w in t.split():
        if d.textlength((cur+' '+w).strip(),font=f)>mw and cur: out.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    return out+([cur] if cur else [])
def card(name,text,size,y,pill,fg):
    c=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(c); f=font(size); yy=y
    for ln in wrap(text,f,d):
        tw=d.textlength(ln,font=f); d.rounded_rectangle([540-tw/2-34,yy-14,540+tw/2+34,yy+size+22],radius=34,fill=pill)
        d.text((540-tw/2,yy),ln,font=f,fill=fg); yy+=size+46
    path=f'{W}/_v_{name}.png'; c.save(path); return path
mid=card('mid',a.mid or ' ',86,250,(255,94,150,240),(255,255,255)) if a.mid else None
cta=card('cta',a.cta,60,1560,(60,30,80,225),(255,255,255)) if a.cta else None
tag=card('tag',a.tag,46,1680,(255,255,255,210),(60,30,80)) if a.tag else None
mdur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',a.mus]).decode())
for i,h in enumerate(a.hooks.split('|')):
    hk=card(f'h{i}',h.strip(),78,250,(255,255,255,235),(60,30,80))
    ins=['-loop','1','-i',a.img,'-i',a.gp,'-i',hk]; ov=[]; n=3
    end_h=a.mid_at if a.mid else T
    ov.append(f"[v0][2:v]overlay=0:0:enable='lt(t,{end_h})'[o0]"); last='o0'
    for pth,cond in ((mid,f"gte(t,{a.mid_at})"),(cta,f"gte(t,{min(T-1.5,a.mid_at+0.8)})"),(tag,'1')):
        if not pth: continue
        ins+=['-i',pth]; ov.append(f"[{last}][{n}:v]overlay=0:0:enable='{cond}'[o{n}]"); last=f'o{n}'; n+=1
    off=(i*7.3)%max(1,mdur-T-0.5); ins+=['-ss',f'{off:.2f}','-i',a.mus]
    fc=(f"[1:v]trim={a.start}:{a.start+T},setpts=PTS-STARTPTS,scale={bw}:{bh}:force_original_aspect_ratio=increase,crop={bw}:{bh},setsar=1[g];"
        f"[0:v]trim=0:{T},setpts=PTS-STARTPTS,format=rgba,colorkey=0x00FF00:0.32:0.10,despill=type=green[fg];"
        f"color=black:s={iw}x{ih}:d={T}:r=30[bg];[bg][g]overlay={int(x0)-4}:{int(y0)-4}[b2];[b2][fg]overlay=0:0,"
        f"crop=w={int(cw*0.94)//2*2}:h={int(ch*0.94)//2*2}:x='{X}+{cw}*0.03*(0.5+0.5*t/{T})+7*sin(2.1*t+{i})+3*sin(5.3*t)':y='{Y}+{ch}*0.03*(0.5+0.5*t/{T})+6*cos(1.7*t+{i})+3*sin(4.1*t)',"
        f"scale=1080:1920,setsar=1,fps=30[v0];"+';'.join(ov)+f";[{last}]format=yuv420p[v]")
    out=f'{a.out}_v{i+1}.mp4'
    subprocess.check_call(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','[v]','-map',f'{n}:a','-t',str(T),
        '-af',f'afade=t=in:d=0.3,afade=t=out:st={T-0.6}:d=0.6','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k',out])
    print('ok',out)
