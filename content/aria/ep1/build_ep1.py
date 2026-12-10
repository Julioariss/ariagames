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
    im=Image.new('RGB',(W,H),(10,12,28));d=ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0,y),(W,y)],fill=(10+int(30*y/H),12+int(10*y/H),28+int(50*y/H)))
    def c(t,y,s,col=(255,255,255)):
        f=F(s);d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=col)
    c('STAR Ace',560,150,(255,210,80))
    c('Free to download on Apple Watch',760,52)
    c('Send this to the friend',1000,76)
    c("you'd beat.",1095,76)
    c('Follow @ariagames.app',1400,56,(160,200,255))
    c('Aria vs Max - Ep. 2 soon',1480,44,(200,200,200))
    im.save(p)
cap('Who beats the boss first?','c_a.png',1480)
cap("MAX's run",'c_b1.png',1480)
cap("ARIA's run",'c_b2.png',1480)
cap("Send this to the friend you'd beat",'c_c.png',1480)
card('c_end.png')
V=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','60']
A=['-c:a','aac','-ar','44100','-ac','2']
def seg_clip(src,t,png,out,a,b):
    fc=f"[0:v]scale=1080:1920:flags=lanczos[v];[v][1:v]overlay=0:0:enable='between(t,{a},{b})'[o]"
    run(['ffmpeg','-v','error','-y','-t',str(t),'-i',src,'-loop','1','-framerate','60','-i',png,'-filter_complex',fc,'-map','[o]','-map','0:a']+V+A+['-shortest',out])
def seg_game(src,ss,t,png,out):
    fc=("[0:v]crop=416:392:0:104,scale=1080:1020:flags=lanczos[fg];[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:8,eq=brightness=-0.2[bg];"
        "[bg][fg]overlay=0:300[v];[v][1:v]overlay=0:0[o]")
    run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(t),'-i',src,'-loop','1','-framerate','60','-i',png,'-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-filter_complex',fc,'-map','[o]','-map','2:a']+V+A+['-shortest','-t',str(t),out])
seg_clip('clip1.mp4',10,'c_a.png','s0.mp4',0,3)
seg_game(G+'r_st9.mp4',1.0,3.0,'c_b1.png','s1.mp4')
seg_game(G+'r_bo2.mp4',0.0,5.0,'c_b2.png','s2.mp4')
seg_clip('clip2.mp4',9,'c_c.png','s3.mp4',2.0,9)
run(['ffmpeg','-v','error','-y','-loop','1','-t','3.2','-framerate','60','-i','c_end.png','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-map','0:v','-map','1:a']+V+A+['-shortest','-t','3.2','s4.mp4'])
ins=[]
for i in range(5):ins+=['-i',f's{i}.mp4']
tot=10+3+5+9+3.2
fc="".join(f'[{i}:v]' for i in range(5))+"concat=n=5:v=1:a=0[v];"+"".join(f'[{i}:a]' for i in range(5))+"concat=n=5:v=0:a=1[sp];"
fc+=f"[5:a]volume=0.55,afade=t=in:d=0.5,afade=t=out:st={tot-1.2:.2f}:d=1.2[m];[sp]asplit=2[sp1][sp2];[m][sp1]sidechaincompress=threshold=0.04:ratio=8:attack=20:release=300[md];[md][sp2]amix=inputs=2:duration=first:normalize=0,volume=1.6[a]"
run(['ffmpeg','-v','error','-y']+ins+['-i','../../../music/novastrike-bgm3.m4a','-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{tot:.2f}']+V+['-c:a','aac','-ar','44100','ARIAgamesTech_ep1_v1.mp4'])
print('done',tot)
