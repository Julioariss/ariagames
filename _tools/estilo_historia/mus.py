import subprocess,numpy as np,glob,os
C="Titan_Duel Summit_of_Cinders The_Burning_Crown Heat_Shield_Failure Crest_of_the_Boiling_Ridge Over_the_Boiling_Tide Point_of_Impact Breach_of_the_Titan Hammer_and_Hive Assault_on_the_Veyra_Core Clash_of_the_Iron_Star Final_Vector_Locked Trench_Velocity Redline_at_Sector_Nine Orbit_of_Defiance;(1) Gravity_Breach Against_The_Dying_Sun Ace_Pilot_at_Zero_Degrees Bellows_of_the_Colossus".replace(';',' ').split()
C=[c for c in C if c!='(1)']
sr=22050
for c in C:
    g=glob.glob(os.path.expanduser('~/Downloads/')+c+'*.mp3')
    if not g: print('no',c); continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',g[0],'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    h=512; n=len(x)//h-2; w=np.hanning(1024)
    S=np.abs(np.fft.rfft(np.stack([x[i*h:i*h+1024]*w for i in range(n)]),axis=1)); L=np.log1p(20*S)
    fl=np.maximum(0,np.diff(L,axis=0)).sum(1); fl-=fl.mean(); fps=sr/h
    ac=np.correlate(fl,fl,'full')[len(fl):]; lags=np.arange(1,len(ac)+1); bp=60*fps/lags; m=(bp>=110)&(bp<=200)
    bpm=bp[m][np.argmax(ac[m])]; rms=[np.sqrt((x[int(a*sr):int((a+3)*sr)]**2).mean()) for a in (0,3,6,12,20)]
    cen=(S*np.arange(S.shape[1])).sum()/S.sum()*sr/1024; clar=ac[m].max()/(fl**2).sum()
    print(f"{c:30s} {len(x)/sr:5.0f}s bpm {bpm:5.1f} clar {clar:.2f} brillo {cen:5.0f} rms",' '.join(f'{r:.3f}' for r in rms))
