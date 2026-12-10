import subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
W,H=1080,1920
F=lambda s:ImageFont.truetype('/System/Library/Fonts/Supplemental/Impact.ttf',s)
def cover(video,t,lines,out,col=(255,214,10),sub=None):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',video,'-frames:v','1','/tmp/_f.png'])
    im=Image.open('/tmp/_f.png').convert('RGB').resize((W,H))
    im=ImageEnhance.Brightness(im).enhance(0.85);im=ImageEnhance.Color(im).enhance(1.25)
    ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
    d.rectangle([0,640,W,1280],fill=(0,0,0,120)); d.rectangle([0,1380,W,1700],fill=(10,12,28,235))
    im=Image.alpha_composite(im.convert('RGBA'),ov);d=ImageDraw.Draw(im)
    y=700
    for l in lines:
        f=F(150)
        while d.textlength(l,font=f)>980:f=F(f.size-6)
        x=(W-d.textlength(l,font=f))/2
        for dx in range(-8,9,4):
            for dy in range(-8,9,4):d.text((x+dx,y+dy),l,font=f,fill=(0,0,0,255))
        d.text((x,y),l,font=f,fill=col+(255,));y+=f.size+10
    if sub:
        f=F(64);x=(W-d.textlength(sub,font=f))/2
        for dx in (-4,4):
            for dy in (-4,4):d.text((x+dx,y+20+dy),sub,font=f,fill=(0,0,0,255))
        d.text((x,y+20),sub,font=f,fill=(255,255,255,255))
    f=F(54);t2='ARIAgames';d.rounded_rectangle([40,1560-130,40+d.textlength(t2,font=f)+50,1560-50],radius=20,fill=(220,30,40,255));d.text((65,1560-125),t2,font=f,fill=(255,255,255,255))
    im.convert('RGB').save(out)
A='../'
cover(A+'ep2/ARIAgamesTech_ep2_poppy_v1.mp4',13,['MATCH-3','ON YOUR WATCH?'],'cover_ep2.png',(255,170,210),'Poppy Pop - Apple Watch')
cover(A+'ep1/ARIAgamesTech_ep1_v1.mp4',18,['WHO BEATS','THE BOSS?'],'cover_ep1.png',(255,214,10),'Max vs Aria - STAR Ace')
cover(A+'ep3/ARIAgamesTech_ep3_kart_v1.mp4',12,['KART RACING','ON YOUR WRIST'],'cover_ep3.png',(255,214,10),'Kart Watch GP - Apple Watch')
