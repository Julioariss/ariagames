import subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
F=lambda s:ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',s)
G='../../2026-11-29/work/'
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
    for y in range(H):
        d.line([(0,y),(W,y)],fill=(10+int(30*y/H),12+int(10*y/H),28+int(50*y/H)))
    def c(t,y,s,col=(255,255,255)):
        f=F(s);d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=col)
    c('Poppy Pop',560,120,(255,150,190))
    c('Now on the App Store - Apple Watch',760,52)
    c('Send this to the friend',1000,76)
    c("you'd beat.",1095,76)
    c('Follow @ariagames.app',1400,56,(160,200,255))
    c('ARIAgames Tech - Aria & Max',1480,44,(200,200,200))
    im.save(p)
cap('Beat me at Poppy Pop?','c_a.png',1480)
cap('Swap the flowers','c_b1.png',1480)
cap('Combo!','c_b2.png',1480)
cap('Who cannot stop?','c_c.png',1480)
card('c_end.png')
V=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','60']
A=['-c:a','aac','-ar','44100','-ac','2']
def seg_clip(src,t,png,out,a,b):
    fc=f"[0:v]scale=1080:1920:flags=lanczos[v];[v][1:v]overlay=0:0:enable='between(t,{a},{b})'[o]"
    run(['ffmpeg','-v','error','-y','-t',str(t),'-i',src,'-loop','1','-framerate','60','-i',png,'-filter_complex',fc,'-map','[o]','-map','0:a']+V+A+['-shortest',out])
def seg_game(src,ss,t,png,out,vo,sp=1):
    fc=(f"[0:v]setpts={sp}*PTS,fps=60,split=2[z1][z2];[z1]crop=416:496:0:0,scale=1080:1288:flags=lanczos[fg];[z2]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:8,eq=brightness=-0.2[bg];"
        "[bg][fg]overlay=0:250[v];[v][1:v]overlay=0:0[o]")
    run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(t/sp),'-i',src,'-loop','1','-framerate','60','-i',png,'-i',vo,'-filter_complex',fc+';[2:a]apad,atrim=0:'+str(t)+'[ao]','-map','[o]','-map','[ao]']+V+A+['-t',str(t),out])
seg_clip('clip1.mp4',10,'c_a.png','s0.mp4',0,3)
seg_game(G+'pp_s3_en.mov',0.2,4.5,'c_b1.png','s1.mp4','v1.mp3')
seg_game(G+'pp_s5_en.mov',0.3,7.1,'c_b2.png','s2.mp4','v2.mp3',sp=2)
seg_game(G+'pp_s3_en.mov',4.4,5.2,'c_c.png','s3.mp4','v3.mp3')
run(['ffmpeg','-v','error','-y','-loop','1','-t','3.2','-framerate','60','-i','c_end.png','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-map','0:v','-map','1:a']+V+A+['-shortest','-t','3.2','s4.mp4'])
ins=[]
for i in (0,1,2,3,4):ins+=['-i',f's{i}.mp4']
tot=10+4.5+7.1+5.2+3.2
fc="".join(f'[{i}:v]' for i in (0,1,2,3,4))+"concat=n=5:v=1:a=0[v];"+"".join(f'[{i}:a]' for i in (0,1,2,3,4))+"concat=n=5:v=0:a=1[sp];"
fc+=f"[5:a]volume=0.55,afade=t=in:d=0.5,afade=t=out:st={tot-1.2:.2f}:d=1.2[m];[sp]asplit=2[sp1][sp2];[m][sp1]sidechaincompress=threshold=0.04:ratio=8:attack=20:release=300[md];[md][sp2]amix=inputs=2:duration=first:normalize=0,volume=1.6[a]"
run(['ffmpeg','-v','error','-y']+ins+['-i','music2.mp3','-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{tot:.2f}']+V+['-c:a','aac','-ar','44100','ARIAgamesTech_ep5_poppy_v1.mp4'])
print('done',tot)
