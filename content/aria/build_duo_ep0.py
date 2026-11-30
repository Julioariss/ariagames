import subprocess
from PIL import Image,ImageDraw,ImageFont
P='/Users/julioarisserey/Documents/Claude/Projects/ariagames/'
F=lambda s:ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',s)
subprocess.run(['ffmpeg','-v','error','-y','-ss','3.5','-i',P+'promo/intro_ariagames_limpia.mp4','-frames:v','1','bgs.png'])
bg=Image.open('bgs.png').convert('RGB').getpixel((540,1250))
# tagline cover + new channel subtitle (appears 2.4s-3.97s)
im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im)
d.rectangle((250,1095,830,1175),fill=bg+(255,))
t='TECH CHANNEL';w=d.textlength(t,font=F(46));d.text(((1080-w)/2,1100),t,font=F(46),fill=(20,20,20,255))
t2='APPLE WATCH GAMES · APPS · THE TECH BEHIND THEM';f2=F(22);w=d.textlength(t2,font=f2);d.text(((1080-w)/2,1155),t2,font=f2,fill=(200,30,40,255))
im.save('ep_sub.png')
# lower thirds on duo clip
lt=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(lt)
d.rounded_rectangle((40,60,560,150),20,fill=(0,0,0,150))
d.text((70,72),'ARIAgames Tech',font=F(44),fill='white')
d.text((70,122),'',font=F(1))
lt.save('ep_lt.png')
nm=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(nm)
for x,n in [(120,'ARIA'),(700,'MAX')]:
    d.rounded_rectangle((x,1500,x+260,1570),18,fill=(0,0,0,170));w=d.textlength(n,font=F(40));d.text((x+(260-w)/2,1512),n,font=F(40),fill='white')
nm.save('ep_names.png')
cmd=['ffmpeg','-v','error','-y','-i',P+'promo/intro_ariagames_limpia.mp4','-i','duo_intro_raw.mp4','-i','ep_sub.png','-i','ep_lt.png','-i','ep_names.png','-filter_complex',
"[0:v]fps=30,scale=1080:1920,setsar=1[a];[a][2:v]overlay=0:0:enable='between(t,2.2,4)'[av];"
"[1:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[b];[b][3:v]overlay=0:0[b1];[b1][4:v]overlay=0:0:enable='between(t,0.3,5)'[bv];"
"[0:a]aresample=44100,aformat=channel_layouts=stereo[aa];[1:a]aresample=44100,aformat=channel_layouts=stereo[ba];"
"[av][aa][bv][ba]concat=n=2:v=1:a=1[v][a]",'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','duo_ep0_v1.mp4']
r=subprocess.run(cmd,capture_output=True,text=True);print(r.stderr[-500:])
