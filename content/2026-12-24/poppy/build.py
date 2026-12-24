import subprocess, numpy as np, cv2, os, math
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; BPM=120.; B=60/BPM; SR=44100
HOME=os.path.expanduser('~'); GAME=os.path.expanduser('~/Documents/Claude/Projects/ariagames/content/2026-12-22/work/kart_k3.mov'); BL,DU='blocks.mov','duel.mov'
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
beats=[('A',3),('B',4),('C',2),('C2',3),('C3',3),('D',3),('E',4),('F',3),('G',4),('H',2),('I',9)]
marks=[];t=0
for n,b in beats: marks.append((n,round(t*B*FPS),round((t+b)*B*FPS))); t+=b
N=marks[-1][2]; T=N/FPS
def seg(n): return next((a,b) for m,a,b in marks if m==n)
def D(n): a,b=seg(n); return (b-a)/FPS
def game(f,ss,dur):
    n=round(dur*FPS); y0,hh=158,2410; h=1690; w=round(1320*h/hh)//2*2
    x=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-t',str(dur+.3),'-i',f,'-vf',f"fps={FPS},crop=1320:{hh}:0:{y0},scale={w}:{h}:flags=lanczos,eq=contrast=1.04:saturation=1.12",'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    a=np.frombuffer(x,np.uint8).reshape(-1,h,w,3); out=[]
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w-1,h+80],54,fill=255); m=(np.array(m)[...,None]/255.).astype(np.float32)
    for i in range(n):
        g=a[min(i,len(a)-1)]; s_=cv2.resize(g,(270,480)); s_=cv2.GaussianBlur(s_,(0,0),14); bg=(cv2.resize(s_,(W,H))*.7).astype(np.uint8)
        x0=(W-w)//2; y=H-h; bg[y:,x0:x0+w]=(bg[y:,x0:x0+w]*(1-m)+g*m).astype(np.uint8); out.append(bg)
    return out
V={'A':load('n1.mp4',.7,D('A')),'B':load('n1.mp4',3.55,D('B')),'C':game(BL,14.55,D('C')),'C2':game(BL,19.45,D('C2')),'C3':game(BL,42.0,D('C3')),'D':game(DU,8.8,D('D')),
 'E':[cv2.resize(cv2.GaussianBlur(cv2.resize(x,(270,480)),(0,0),5),x.shape[1::-1]) for x in load('n1.mp4',5.3,D('E'))],'F':load('n1.mp4',7.6,D('F')),'G':load('n2.mp4',.9,D('G')),'H':load('n2.mp4',3.45,D('H')),'I':load('n2.mp4',4.75,D('I'))}
Z={'A':(.9,1.0,0),'B':(.9,1.04,0),'C':(1,1.0,0),'C2':(1,1.0,0),'C3':(1,1.0,0),'D':(1,1.0,0),'E':(.95,1.1,0),'F':(.9,1.06,8),'G':(.9,1.0,14),'H':(.9,.98,0),'I':(.9,.93,0)}
def caption(t,emo,sz=66):
    f=ImageFont.truetype(SF,sz); f.set_variation_by_axes([100,28,400,800]) if False else None
    try: f.set_variation_by_name('Bold')
    except Exception: pass
    w=int(f.getlength(t)); o=Image.new('RGBA',(w+150,130),(0,0,0,0)); d=ImageDraw.Draw(o); d.text((20,28),t,font=f,fill='white',stroke_width=7,stroke_fill=(0,0,0,255))
    ef=ImageFont.truetype('/System/Library/Fonts/Apple Color Emoji.ttc',96); e=Image.new('RGBA',(130,130),(0,0,0,0)); ImageDraw.Draw(e).text((8,8),emo,font=ef,embedded_color=True); e=e.resize((104,104)); o.alpha_composite(e,(w+34,18)); return np.array(o)
CAP=caption('one flower. just one.','\U0001F338',76)
tG=ttxt([('POPPY POP',250,(255,255,255),(255,190,225))]); 
def badge():
    o=Image.new('RGBA',(640,190),(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle([4,4,636,186],40,fill=(0,0,0,255),outline=(255,255,255,255),width=5)
    d.text((320,52),'Download on the',font=ImageFont.truetype(SF,40),fill='white',anchor='mm'); d.text((320,122),'App Store',font=ImageFont.truetype(SF,88),fill='white',anchor='mm',stroke_width=1,stroke_fill='white'); return np.array(o)
bd=np.array(Image.open('badge.png').convert('RGBA').resize((620,round(620*Image.open('badge.png').height/Image.open('badge.png').width)),Image.LANCZOS)); l1=lab('Apple Watch + iPhone',54,255); l2=lab('ariagames.dev/go',60,255)
P=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE) if False else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    n,a,b=next(m for m in marks if m[1]<=i<m[2]); k=i-a; L=b-a
    fr=cam(V[n][k],k,L,*Z[n])
    if n=='E':
        fr=(fr*.85).astype(np.uint8); g=cv2.imread(f'r3d/f{min(k+1,58):04d}.png',cv2.IMREAD_UNCHANGED); al=g[...,3:4]/255.; fr=(fr*(1-al)+g[...,:3]*al).astype(np.uint8)
    if n=='I':
        q=k-(L-52)
        if q>=0: put(fr,tG,W/2,1290,pop(q)); put(fr,bd,W/2,1480,pop(q)); put(fr,l2,W/2,1620,pop(q))
    put(fr,CAP,W/2,165)
    if k<2 and n!='A': fr=cv2.addWeighted(fr,.45 if k==0 else .75,np.full_like(fr,255),.55 if k==0 else .25,0)
    P.stdin.write(fr.tobytes())
P.stdin.close(); P.wait()
# ---- audio: musica desde su parte con energia, alineada al pulso + efectos
def aud(f,ss=0,dur=None):
    c=['ffmpeg','-nostdin','-v','error','-ss',str(ss)]+(['-t',str(dur)] if dur else [])+['-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-']; return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
m=aud(MUS); mono=m.mean(1); h=441; e=np.array([np.sqrt((mono[i:i+h]**2).mean()) for i in range(0,len(mono)-h,h)]); fl=np.maximum(0,np.diff(np.log(e+1e-3)))
ph=max((sum(fl[int((p+q*B)*100)-1:int((p+q*B)*100)+2].max() for q in range(8,110)),p) for p in np.arange(0,.5,.01))[1]
def drop(a,b): return max((e[int(s_*100):int(s_*100)+100].mean()-e[int(s_*100)-60:int(s_*100)].mean(),s_) for s_ in np.arange(ph,56,B) if a<=s_<=b)[1]
st={q:x/FPS for q,x,_ in marks}; n=int(T*SR); rng=np.random.default_rng(3); mix=np.zeros((n,2),np.float32)
d1,d2=drop(6.5,9.5),drop(28.5,33); s1,s2=st['C'],st['F']; hit=st['I']+5*B
end=max(i for i in range(len(e)) if e[i]>.10)/100
def lay(src,t0,t1):
    a,b=int(t0*SR),min(n,int(t1*SR)); q=int(max(0,src)*SR); x=m[q:q+b-a].copy(); f=int(.006*SR); x[:f]*=np.linspace(0,1,f)[:,None]; x[-f:]*=np.linspace(1,0,f)[:,None]; mix[a:a+len(x)]+=x*.8
lay(d1-s1,0,s2); lay(d2,s2,st['I']+3*B); fin=ph+round((end-(T-hit)+.35-ph)/B)*B; lay(fin,hit,T)
print('fase',ph,'drops',d1,d2,'fin',fin,'end',end,'T',T,marks)
def add(x,t,g):
    i=int(t*SR); x=x[:max(0,n-i)]; mix[i:i+len(x)]+= (x if x.ndim==2 else x[:,None])*g
def boom(d=.9): 
    t=np.arange(int(d*SR))/SR; f=38+95*np.exp(-t*16); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4.5); nz=np.convolve(rng.normal(size=len(t)),np.ones(14)/14,'same')*np.exp(-t*11); return np.tanh(1.8*x+1.2*nz)
def whoosh(d=.4):
    t=np.arange(int(d*SR))/SR; nz=rng.normal(size=len(t)); k=np.convolve(nz,np.ones(9)/9,'same')-np.convolve(nz,np.ones(60)/60,'same'); return k*np.sin(np.pi*t/d)**2*1.5
for q,f,ss,g in (('A','n1.mp4',.7,.35),('B','n1.mp4',3.55,.5),('F','n1.mp4',7.6,.5),('G','n2.mp4',.9,.5),('H','n2.mp4',3.45,.4)): add(aud(f,ss,D(q)),st[q],g)
add(aud('n2.mp4',4.75,5*B),st['I'],.8)
def pl(f0,d=.25):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f0*t)+.4*np.sin(4*np.pi*f0*t))*np.exp(-t*14)
for q in ('C','C2','C3'):
    for z,f0 in enumerate((784,988,1175,1568)): add(pl(f0),st[q]+.45+z*.07,.16)
for q,g in (('C',.6),('F',.6),('G',.7)): add(boom(),st[q],g)
add(boom(),hit,.5)
for q in ('B','C','C2','C3','D','E','F','G','H'): add(whoosh(),max(0,st[q]-.3),.22)
fd=int(.5*SR); mix[-fd:]*=np.linspace(1,0,fd)[:,None]; mix=np.tanh(mix*1.05); mix.astype(np.float32).tofile('a.f32')
subprocess.run(f"ffmpeg -nostdin -v error -y -i v.mp4 -f f32le -ar {SR} -ac 2 -i a.f32 -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 44100 -c:v copy -c:a aac -b:a 192k -movflags +faststart muestra.mp4",shell=True,check=True); print('OK')
