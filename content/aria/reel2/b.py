import subprocess,os
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
F=lambda s:ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',s)
W0='../2026-11-29/work/'
def run(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode:print('ERR',r.stderr[-500:])
def cap(text,p,y,size=74):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);f=F(size)
    words=text.split();lines=[];cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)>960:lines.append(cur);cur=w
        else:cur=t
    lines.append(cur);yy=y
    for l in lines:
        x=(W-d.textlength(l,font=f))/2
        for dx,dy in [(-4,0),(4,0),(0,-4),(0,4),(-4,-4),(4,4),(-4,4),(4,-4)]:d.text((x+dx,yy+dy),l,font=f,fill=(0,0,0,255))
        d.text((x,yy),l,font=f,fill=(255,255,255,255));yy+=88
    im.save(p)
parts=[('r_st9.mp4',1.0,4.0,"Your Apple Watch can do THIS?"),('r_st5.mp4',0.5,4.0,"Fly. Lock on. Dodge."),('r_bo2.mp4',0.0,6.0,"Boss fights. On your wrist.")]
segs=[]
for i,(s,ss,t,c) in enumerate(parts):
    cap(c,f'reel2/c{i}.png',1330)
    fc=("[0:v]crop=416:392:0:104,scale=1080:1020:flags=lanczos[fg];[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:8,eq=brightness=-0.2[bg];"
        "[bg][fg]overlay=0:300[v];[v][1:v]overlay=0:0[o]")
    run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(t),'-i',W0+s,'-i',f'reel2/c{i}.png','-filter_complex',fc,'-map','[o]','-r','60','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'reel2/s{i}.mp4'])
    segs.append(f'reel2/s{i}.mp4')
# end card
run(['ffmpeg','-v','error','-y','-loop','1','-t','3.2','-framerate','60','-i','ep0v2/F_card2.png','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','reel2/s3.mp4'])
segs.append('reel2/s3.mp4')
durs=[4.0,4.0,6.0,3.2];tr=0.25
ins=[];
for s in segs:ins+=['-i',s]
fc='';last='0:v';off=0
for i in range(1,4):
    off+=durs[i-1]-tr
    fc+=f"[{last}][{i}:v]xfade=transition=fade:duration={tr}:offset={off:.2f}[x{i}];";last=f'x{i}'
tot=sum(durs)-3*tr
fc+=f"[4:a]volume=0.9,afade=t=in:d=0.8,afade=t=out:st={tot-1.2:.2f}:d=1.2[a]"
run(['ffmpeg','-v','error','-y']+ins+['-i','../../music/novastrike-bgm3.m4a','-filter_complex',fc,'-map',f'[{last}]','-map','[a]','-t',f'{tot:.2f}','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','60','-c:a','aac','-ar','44100','ARIA_STARAce_reel_v3.mp4'])
print('done',tot)
