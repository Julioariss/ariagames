import subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
F=lambda s:ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',s)
G='../../2026-12-16/work/'
def run(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode:print('ERR',r.stderr[-600:])
def cap(text,p,y,size=78):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);f=F(size)
    lines=[];cur=''
    for w in text.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)>960:lines.append(cur);cur=w
        else:cur=t
    lines.append(cur);yy=y
    for l in lines:
        x=(W-d.textlength(l,font=f))/2
        for dx,dy in [(-4,0),(4,0),(0,-4),(0,4),(-4,-4),(4,4),(-4,4),(4,-4)]:d.text((x+dx,yy+dy),l,font=f,fill=(0,0,0,255))
        d.text((x,yy),l,font=f,fill=(255,255,255,255));yy+=92
    im.save(p)
def card(p):
    im=Image.new('RGB',(W,H),(10,14,30));d=ImageDraw.Draw(im)
    for y in range(H):d.line([(0,y),(W,y)],fill=(10+int(30*y/H),12+int(10*y/H),28+int(50*y/H)))
    def c(t,y,s,col=(255,255,255)):
        f=F(s);d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=col)
    c('STAR Ace',560,120,(255,210,90))
    c('Now on the App Store - Apple Watch',760,52)
    c('Beat the boss',1000,76);c('before Max does.',1095,76)
    c('Follow @ariagames.app',1400,56,(160,200,255))
    c('ARIAgames Tech - Aria & Max',1480,44,(200,200,200))
    im.save(p)
cap('Max found a new game','c_a.png',1480);cap('One tiny ship.','c_b.png',1480)
cap('Survive 60 seconds','c_c.png',1480);card('c_end.png')
V=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30']
A=['-c:a','aac','-ar','44100','-ac','2']
def seg_clip(src,t,png,out,vo):
    fc="[0:v]scale=1080:1920:flags=lanczos[v];[v][1:v]overlay=0:0[o];[2:a]apad,atrim=0:%s[ao]"%t
    run(['ffmpeg','-v','error','-y','-t',str(t),'-i',src,'-loop','1','-framerate','30','-i',png,'-i',vo,'-filter_complex',fc,'-map','[o]','-map','[ao]']+V+A+['-t',str(t),out])
def seg_3d(t,png,out,vo):
    fc="[0:v]scale=1080:1920[v];[v][1:v]overlay=0:0[o];[2:a]apad,atrim=0:%s[ao]"%t
    run(['ffmpeg','-v','error','-y','-framerate','30','-i','b3d/r3d/f%04d.png','-loop','1','-framerate','30','-i',png,'-i',vo,'-filter_complex',fc,'-map','[o]','-map','[ao]']+V+A+['-t',str(t),out])
def seg_game(src,ss,t,png,out,vo):
    fc=("[0:v]fps=30,split=2[z1][z2];[z1]scale=1080:1288:flags=lanczos[fg];[z2]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:8,eq=brightness=-0.2[bg];[bg][fg]overlay=0:250[v];[v][1:v]overlay=0:0[o];[2:a]apad,atrim=0:%s[ao]"%t)
    run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(t),'-i',src,'-loop','1','-framerate','30','-i',png,'-i',vo,'-filter_complex',fc,'-map','[o]','-map','[ao]']+V+A+['-t',str(t),out])
seg_clip('clip1.mp4',8,'c_a.png','s0.mp4','v1.mp3')
seg_3d(4.5,'c_b.png','s1.mp4','v2.mp3')
seg_game(G+'raw_bo4.mov',0.5,7,'c_c.png','s2.mp4','v3.mp3')
run(['ffmpeg','-v','error','-y','-loop','1','-t','4','-framerate','30','-i','c_end.png','-i','v4.mp3','-filter_complex','[1:a]apad,atrim=0:4[ao]','-map','0:v','-map','[ao]']+V+A+['-t','4','s3.mp4'])
ins=[];tot=8+4.5+7+4
for i in range(4):ins+=['-i',f's{i}.mp4']
fc="".join(f'[{i}:v]' for i in range(4))+"concat=n=4:v=1:a=0[v];"+"".join(f'[{i}:a]' for i in range(4))+"concat=n=4:v=0:a=1[sp];"
fc+=f"[4:a]volume=0.5,afade=t=in:d=0.5,afade=t=out:st={tot-1.2:.2f}:d=1.2[m];[sp]asplit=2[sp1][sp2];[m][sp1]sidechaincompress=threshold=0.04:ratio=8:attack=20:release=300[md];[md][sp2]amix=inputs=2:duration=first:normalize=0,volume=1.6[a]"
run(['ffmpeg','-v','error','-y']+ins+['-i','music.mp3','-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{tot:.2f}']+V+['-c:a','aac','-ar','44100','ARIAgamesTech_ep6_staracE_v1.mp4'])
print('done',tot)
