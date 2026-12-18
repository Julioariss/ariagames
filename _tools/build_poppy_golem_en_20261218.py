#!/usr/bin/env python3
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.expanduser('~/Documents/Claude/Projects/ariagames'); D=f'{R}/content/2026-12-18'; W=f'{D}/work'
V=os.path.expanduser('~/Developer/PetalPop/dist/PetalPop150.xcarchive/Products/Applications/PetalPopHome.app')
GP=f'{R}/content/2026-11-29/work/pp_s5_en.mov'; MUS=f'{R}/content/2026-11-29/gem/Just_One_More_Try.mp3'
OUT=f'{D}/daily_20261218_poppypop_golem_en.mp4'; T=14.5
def font(s):
    for f in ['/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf','/System/Library/Fonts/Supplemental/Arial Black.ttf']:
        if os.path.exists(f): return ImageFont.truetype(f,s)
def card(name,lines,size,y,pill=(255,255,255,235),fg=(60,30,80)):
    c=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(c); f=font(size); yy=y
    for ln in lines:
        tw=d.textlength(ln,font=f); pad=34
        d.rounded_rectangle([540-tw/2-pad,yy-14,540+tw/2+pad,yy+size+22],radius=34,fill=pill)
        d.text((540-tw/2,yy),ln,font=f,fill=fg); yy+=size+46
    p=f'{W}/{name}.png'; c.save(p); return p
t1=card('g_t1',["She's 3 feet tall.","The golem is not."],84,230)
t2=card('g_t2',['One magic flower.'],80,230,pill=(255,94,150,240),fg=(255,255,255))
t3=card('g_t3',['Final boss. Your move.'],80,230,pill=(60,30,80,235),fg=(255,255,255))
t4=card('g_t4',['Poppy Pop','Apple Watch + iPhone game'],70,520,pill=(255,255,255,240))
t5=card('g_t5',['Now on the App Store','Follow @ariagames.app'],54,1500,pill=(60,30,80,235),fg=(255,255,255))
ai=card('g_ai',['AI-generated scenes'],34,1790,pill=(0,0,0,120),fg=(255,255,255))
def cin(n,ss,d): return ['-ss',str(ss),'-t',str(d),'-i',f'{V}/vid_{n}.mp4']
inp=[]
inp+=cin('boss44',4.2,3.2)   #0
inp+=cin('boss9',3.6,2.8)    #1
inp+=cin('boss50',3.2,3.0)   #2
inp+=['-ss','4','-t','3.2','-i',GP] #3
inp+=['-loop','1','-t','2.3','-i',f'{V}/vid_world9.mp4'] if False else cin('world9',6.5,2.3) #4
for p in (t1,t2,t3,t4,t5,ai): inp+=['-loop','1','-t',str(T),'-i',p]  #5..10
inp+=['-i',MUS] #11
fit="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
gpf="split[x][y];[x]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30,eq=brightness=-0.15[bb];[y]scale=1000:-2[ff];[bb][ff]overlay=40:(H-h)/2+40,setsar=1,fps=30,format=yuv420p"
fc=(f"[0:v]{fit},setpts=PTS-STARTPTS[a];[1:v]{fit},setpts=PTS-STARTPTS[b];[2:v]{fit},setpts=PTS-STARTPTS[c];[3:v]{gpf},setpts=PTS-STARTPTS[g];[4:v]{fit},setpts=PTS-STARTPTS[e];"
    "[a][b][c][g][e]concat=n=5:v=1:a=0[v0];"
    # tiempos: a 0-3.2, b 3.2-6.0, c 6.0-9.0, g 9.0-12.2, e 12.2-14.5
    "[v0][5:v]overlay=0:0:enable='lt(t,3.2)'[v1];[v1][6:v]overlay=0:0:enable='between(t,3.2,6)'[v2];"
    "[v2][7:v]overlay=0:0:enable='between(t,9.2,12.2)'[v3];[v3][8:v]overlay=0:0:enable='gte(t,12.2)'[v4];"
    "[v4][9:v]overlay=0:0:enable='gte(t,12.6)'[v5];[v5][10:v]overlay=0:0:enable='lt(t,9)+gte(t,12.2)'[v6];"
    "[v6]setpts=PTS-STARTPTS,fade=t=in:d=0.2,fade=t=out:st=14.1:d=0.4,format=yuv420p[v]")
subprocess.check_call(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[v]','-map','11:a','-t',str(T),
 '-af',f'afade=t=in:d=0.3,afade=t=out:st={T-0.8}:d=0.8','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','160k',OUT])
print('ok',OUT)
