import re,subprocess,os
from PIL import Image,ImageDraw,ImageFont
def ts(s):
    h,m,r=s.split(':');return int(h)*3600+int(m)*60+float(r.replace(',','.'))
cues=[]
for blk in open('star_voice.vtt').read().split('\n\n'):
    m=re.search(r'([\d:.,]+) --> ([\d:.,]+)\n(.+)',blk,re.S)
    if m: cues.append((ts(m.group(1)),ts(m.group(2)),m.group(3).replace('\n',' ').strip()))
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',64)
ins=[];fc=["[1:v]scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960[a]","[2:v]scale=1080:960:force_original_aspect_ratio=decrease[g]","[0:v][a]overlay=0:'8*sin(t*5)'[b]","[b][g]overlay=(W-w)/2:960+(960-h)/2:shortest=1[c0]"]
for i,(a,b,t) in enumerate(cues):
    im=Image.new('RGBA',(1080,200),(0,0,0,0));d=ImageDraw.Draw(im)
    words=t.split();lines=[' '.join(words[:len(words)//2+len(words)%2]),' '.join(words[len(words)//2+len(words)%2:])] if len(t)>28 else [t]
    for k,l in enumerate(lines):
        w=d.textlength(l,font=font);d.text(((1080-w)/2,k*80),l,font=font,fill='white',stroke_width=6,stroke_fill='black')
    im.save(f'scap{i}.png');ins+=['-i',f'scap{i}.png']
    fc.append(f"[c{i}][{i+4}:v]overlay=0:820:enable='between(t,{a:.2f},{b:.2f})'[c{i+1}]")
cmd=['ffmpeg','-v','error','-y','-f','lavfi','-i','color=c=0x120E2A:s=1080x1920:d=15.576000','-loop','1','-t','15.576000','-i','host_male.jpg','-stream_loop','-1','-i','gp_star.mp4','-i','star_voice.mp3']+ins+['-filter_complex',';'.join(fc),'-map',f'[c{len(cues)}]','-map','3:a','-t','15.576000','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','aria_star_v0.mp4']
print(subprocess.run(cmd,capture_output=True,text=True).stderr[-400:])
