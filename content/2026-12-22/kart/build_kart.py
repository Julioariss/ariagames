import subprocess, numpy as np, cv2, os, math
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; BPM=float(open('bpm.txt').read()); B=60/BPM; SR=44100
HOME=os.path.expanduser('~'); GAME=os.path.expanduser('~/Documents/Claude/Projects/ariagames/content/2026-12-22/work/kart_k3.mov')
MUS='mus_new.mp3'
IMP='/System/Library/Fonts/Supplemental/Impact.ttf'; SF='/System/Library/Fonts/SFNS.ttf'
def load(f,ss,dur,cx=.5,extra=1.12):
    n=round(dur*FPS); w,h=int(W*extra)//2*2,int(H*extra)//2*2
    vf=f"fps={FPS},scale=-2:{h}:flags=lanczos,crop={w}:{h}:(iw-{w})*{cx}:0,unsharp=5:5:0.8,eq=contrast=1.08:saturation=1.15"
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-t',str(dur+.2),'-i',f,'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,h,w,3); return [a[min(i,len(a)-1)] for i in range(n)]
def cam(im,k,n,z0,z1,shake):
    z=z0+(z1-z0)*k/max(1,n-1); s=shake*math.exp(-k/5); dx=s*math.sin(k*2.7); dy=s*math.cos(k*3.3)
    h,w=im.shape[:2]; cw,ch=W/z,H/z
    M=np.float32([[z,0,W/2-z*(w/2+dx)],[0,z,H/2-z*(h/2+dy)]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def ttxt(lines,maxw=960,skew=-.14):
    ims=[]
    for t,sz,c1,c2 in lines:
        f=ImageFont.truetype(IMP,sz)
        while f.getlength(t)>maxw-60: sz-=4; f=ImageFont.truetype(IMP,sz)
        tw=int(f.getlength(t)); im=Image.new('RGBA',(tw+120,int(sz*1.35)+30),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.text((60,22),t,font=f,fill=(12,4,20,255),stroke_width=17,stroke_fill=(10,6,34,255))
        m=Image.new('L',im.size,0); ImageDraw.Draw(m).text((60,14),t,font=f,fill=255)
        g=np.linspace(0,1,im.height)[:,None,None]; g=np.clip((g-.2)/.6,0,1); col=(np.array(c1)*(1-g)+np.array(c2)*g)
        gi=Image.fromarray(np.broadcast_to(col,(im.height,im.width,3)).astype(np.uint8)); im.paste(gi,(0,0),m)
        nw=im.width+int(abs(skew)*im.height); im=im.transform((nw,im.height),Image.AFFINE,(1,-skew,skew*im.height,0,1,0),Image.BICUBIC); ims.append(im)
    w=max(i.width for i in ims); h=sum(int(i.height*.8) for i in ims)+40; o=Image.new('RGBA',(w,h),(0,0,0,0)); y=0
    for i in ims: o.alpha_composite(i,((w-i.width)//2,y)); y+=int(i.height*.8)
    return np.array(o)
def bubble(t,sz=150):
    f=ImageFont.truetype(IMP,sz); w=int(f.getlength(t))+170; h=330; o=Image.new('RGBA',(w,h+90),(0,0,0,0)); d=ImageDraw.Draw(o)
    cx,cy=w/2,h/2; p=[]
    for i in range(44):
        a=2*math.pi*i/44; r=1.0 if i%2 else .84; p.append((cx+math.cos(a)*r*(w/2-8),cy+math.sin(a)*r*(h/2-8)))
    tail=[(w*.42,h*.78),(w*.56,h*.78),(w*.40,h+80)]
    d.polygon(tail,fill='white',outline=(12,4,20)); d.line(tail+[tail[0]],fill=(12,4,20),width=10)
    d.polygon(p,fill='white'); d.line(p+[p[0]],fill=(12,4,20),width=11,joint='curve'); d.polygon([(w*.43,h*.72),(w*.55,h*.72),(w*.42,h*.98)],fill='white')
    d.text((cx,cy+2),t,font=f,fill=(214,32,20),anchor='mm'); return np.array(o)
def put(fr,ov,cx,cy,s=1.0,a=1.0):
    if s!=1: ov=cv2.resize(ov,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR)
    h,w=ov.shape[:2]; x,y=int(cx-w/2),int(cy-h/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    c=ov[y0-y:y1-y,x0-x:x1-x]; al=c[...,3:4]/255.*a; fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*(1-al)+c[...,2::-1]*al).astype(np.uint8)
def pop(k): return 1.0 if k>6 else [1.55,1.3,1.1,.95,.98,1.02,1.0][k]
YO=((255,250,90),(255,205,0)); RD=((120,245,255),(0,170,255)); WH=((255,255,255),(255,255,255))
small=np.array(Image.new('RGBA',(10,10))); 
def lab(t,sz=30,a=190):
    f=ImageFont.truetype(SF,sz); w=int(f.getlength(t))+30; o=Image.new('RGBA',(w,sz+18),(0,0,0,0)); ImageDraw.Draw(o).text((w/2,sz/2+9),t,font=f,fill=(255,255,255,a),anchor='mm',stroke_width=2,stroke_fill=(0,0,0,150)); return np.array(o)
AI=lab('AI-generated scenes',30,255)
beats=[('A',3),('B',3),('C',2),('D',4),("E",3),("F",4),('G',8)]
marks=[];t=0
for n,b in beats: marks.append((n,round(t*B*FPS),round((t+b)*B*FPS))); t+=b
N=marks[-1][2]; T=N/FPS
def seg(n): return next((a,b) for m,a,b in marks if m==n)
def D(n): a,b=seg(n); return (b-a)/FPS
A=load('n1.mp4',.55,D('A')); Bv=load('n1.mp4',4.5,D('B')); C=load('n1.mp4',7.12,D('C'))
lut=np.clip(255*(np.arange(256)/255.)**.72,0,255).astype(np.uint8); Bv=[cv2.LUT(x,lut) for x in Bv]
bgD=[cv2.GaussianBlur(x,(0,0),16) for x in load('n1.mp4',3.4,D('D'))]
def loadE(f,ss,dur):
    n=round(dur*FPS); h=1288
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-t',str(dur+.2),'-i',f,'-vf',f"fps={FPS},scale={W}:{h}:flags=lanczos,unsharp=5:5:0.8,eq=contrast=1.08:saturation=1.15",'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,h,W,3); out=[]
    for i in range(n):
        g=a[min(i,len(a)-1)]; bg=cv2.resize(g,(1611,1920)); bg=cv2.GaussianBlur(bg[:,265:265+W],(0,0),28); bg=(bg*.65).astype(np.uint8)
        y=(H-h)//2+50; bg[y:y+h]=g; out.append(bg)
    return out
E=loadE(GAME,13.0,D('E')); Fc=load('n2.mp4',2.8,D('F')); Gv=load('n2.mp4',5.4,D('G'))
def caption(t,emo,sz=66):
    f=ImageFont.truetype(SF,sz); f.set_variation_by_axes([100,28,400,800]) if False else None
    try: f.set_variation_by_name('Bold')
    except Exception: pass
    w=int(f.getlength(t)); o=Image.new('RGBA',(w+150,130),(0,0,0,0)); d=ImageDraw.Draw(o); d.text((20,28),t,font=f,fill='white',stroke_width=7,stroke_fill=(0,0,0,255))
    ef=ImageFont.truetype('/System/Library/Fonts/Apple Color Emoji.ttc',96); e=Image.new('RGBA',(130,130),(0,0,0,0)); ImageDraw.Draw(e).text((8,8),emo,font=ef,embedded_color=True); e=e.resize((104,104)); o.alpha_composite(e,(w+34,18)); return np.array(o)
CAP=caption('bro celebrated too early','\U0001F921')
tG=ttxt([('KART WATCH GP',230,*YO)]); b1=bubble('AAAAH!!')
def badge():
    o=Image.new('RGBA',(640,190),(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle([4,4,636,186],40,fill=(0,0,0,255),outline=(255,255,255,255),width=5)
    d.text((320,52),'Download on the',font=ImageFont.truetype(SF,40),fill='white',anchor='mm'); d.text((320,122),'App Store',font=ImageFont.truetype(SF,88),fill='white',anchor='mm',stroke_width=1,stroke_fill='white'); return np.array(o)
bd=badge(); l1=lab('Apple Watch + iPhone',54,255); l2=lab('ariagames.dev/go',60,255)
P=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE) if False else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    n,a,b=next(m for m in marks if m[1]<=i<m[2]); k=i-a; L=b-a
    if n=='A': fr=cam(A[k],k,L,.9,1.08,0)
    if n=='B': fr=cam(Bv[k],k,L,.92,1.22,12)
    if n=='C': fr=cam(C[k],k,L,.92,1.12,20)
    if n=='D':
        fr=(cam(bgD[k],k,L,.95,1.1,0)*.8).astype(np.uint8)
        g=cv2.imread(f'r3d/f{min(k+1,63):04d}.png',cv2.IMREAD_UNCHANGED); al=g[...,3:4]/255.; fr=(fr*(1-al)+g[...,:3]*al).astype(np.uint8)
    if n=='E': fr=cam(E[k],k,L,1.0,1.04,0)
    if n=='F': fr=cam(Fc[k],k,L,.93,1.15,24 if k<35 else 0)
    if n=='G':
        fr=cam(Gv[k],k,L,.92,.92,0); tt=k/FPS
        q=k-(L-52)
        if q>=0: put(fr,tG,W/2,560,pop(q)); put(fr,bd,W/2,760,pop(q))
    put(fr,CAP,W/2,1780 if n in 'DE' else 270)
    if k<2 and n!='A': fr=cv2.addWeighted(fr,.45 if k==0 else .75,np.full_like(fr,255),.55 if k==0 else .25,0)
    P.stdin.write(fr.tobytes())
P.stdin.close(); P.wait()
# ---- audio: musica desde su parte con energia, alineada al pulso + efectos
def aud(f,ss=0,dur=None):
    c=['ffmpeg','-nostdin','-v','error','-ss',str(ss)]+(['-t',str(dur)] if dur else [])+['-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-']; return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
m=aud(MUS); mono=m.mean(1); h=441; e=np.array([np.sqrt((mono[i:i+h]**2).mean()) for i in range(0,len(mono)-h,h)]); fl=np.maximum(0,np.diff(e))
best=max((sum(fl[int((s+j*B)*100)-1:int((s+j*B)*100)+2].max() for j in range(36))+2*(e[int(s*100):int(s*100)+80].mean()-e[int(s*100)-60:int(s*100)].mean())*4,s) for s in np.arange(0.8,20.0,.01)); s0=best[1]
print('musica desde',round(s0,2),'dur',round(T,2),marks)
n=int(T*SR); mix=m[int(s0*SR):int(s0*SR)+n]*.8; rng=np.random.default_rng(3)
def add(x,t,g):
    i=int(t*SR); x=x[:max(0,n-i)]; mix[i:i+len(x)]+= (x if x.ndim==2 else x[:,None])*g
def boom(d=.9): 
    t=np.arange(int(d*SR))/SR; f=38+95*np.exp(-t*16); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4.5); nz=np.convolve(rng.normal(size=len(t)),np.ones(14)/14,'same')*np.exp(-t*11); return np.tanh(1.8*x+1.2*nz)
def whoosh(d=.4):
    t=np.arange(int(d*SR))/SR; nz=rng.normal(size=len(t)); k=np.convolve(nz,np.ones(9)/9,'same')-np.convolve(nz,np.ones(60)/60,'same'); return k*np.sin(np.pi*t/d)**2*1.5
st={q:x/FPS for q,x,_ in marks}
gi=int(st['G']*SR); m0,m1=gi+int((3*B-.77)*SR),gi+int(3*B*SR); mix[m0:m1]*=.0
add(aud('n1.mp4',.55,D('A')),0,.8); add(aud('n1.mp4',4.5,D('B')),st['B'],.7); add(aud('n2.mp4',2.8,D('F')),st['F'],.8); add(aud('n2.mp4',5.4,D('G')),st['G'],1.0)
tk=np.arange(int(.12*SR))/SR; tick=(np.sin(2*np.pi*2600*tk)+.6*np.sin(2*np.pi*4100*tk))*np.exp(-tk*45); add(tick,st['G']+3*B-.37,.6); add(boom(),st['G']+3*B,.7)
for q,g in (('B',.7),('C',.6),('D',.5),('E',.6),('F',.6)): add(boom(),st[q],g)
for q in 'BCDEF': add(whoosh(),max(0,st[q]-.3),.35)
fd=int(.5*SR); mix[-fd:]*=np.linspace(1,0,fd)[:,None]; mix=np.tanh(mix*1.05); mix.astype(np.float32).tofile('a.f32')
subprocess.run(f"ffmpeg -nostdin -v error -y -i v.mp4 -f f32le -ar {SR} -ac 2 -i a.f32 -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 44100 -c:v copy -c:a aac -b:a 192k -movflags +faststart muestra.mp4",shell=True,check=True); print('OK')
