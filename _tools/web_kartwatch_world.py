# Cambia Kart Watch GP por KartWatch World en toda la web. Uso: web_kartwatch_world.py <carpeta del sitio>
import sys, os, re, glob
from PIL import Image
S=sys.argv[1]; K=os.path.expanduser('~/Developer/KartWatchGP_iOS/')
H={'.':'19 original tracks in full 3D, 6 cups and ten racers with wild powers. Steer with one finger on iPhone, iPad and Apple Watch.',
'de':'19 originale Strecken in 3D, 6 Cups und zehn Fahrer mit wilden Spezialkräften. Lenken mit einem Finger auf iPhone, iPad und Apple Watch.',
'es':'19 pistas originales en 3D, 6 copas y diez pilotos con poderes únicos. Se maneja con un dedo en iPhone, iPad y Apple Watch.',
'fr':'19 circuits originaux en 3D, 6 coupes et dix pilotes aux pouvoirs uniques. Pilotage à un doigt sur iPhone, iPad et Apple Watch.',
'id':'19 lintasan orisinal 3D, 6 piala, dan sepuluh pembalap dengan kekuatan unik. Kemudikan dengan satu jari di iPhone, iPad, dan Apple Watch.',
'it':'19 piste originali in 3D, 6 coppe e dieci piloti con poteri unici. Si guida con un dito su iPhone, iPad e Apple Watch.',
'ja':'オリジナル19コースをフル3Dで。6つのカップ、必殺技を持つ10人のレーサー。iPhone、iPad、Apple Watchで指1本で操作。',
'ko':'풀 3D 오리지널 트랙 19개, 컵 6개, 고유한 필살기를 가진 레이서 10명. iPhone, iPad, Apple Watch에서 손가락 하나로 조작하세요.',
'nl':'19 originele banen in 3D, 6 cups en tien coureurs met unieke krachten. Stuur met één vinger op iPhone, iPad en Apple Watch.',
'pl':'19 oryginalnych tras w 3D, 6 pucharów i dziesięciu kierowców z unikalnymi mocami. Steruj jednym palcem na iPhonie, iPadzie i Apple Watch.',
'pt':'19 pistas originais em 3D, 6 copas e dez pilotos com poderes únicos. Dirija com um dedo no iPhone, iPad e Apple Watch.',
'th':'สนามต้นฉบับ 3D 19 สนาม 6 ถ้วย และนักแข่ง 10 คนที่มีพลังเฉพาะตัว บังคับด้วยนิ้วเดียวบน iPhone, iPad และ Apple Watch',
'tr':'3D 19 orijinal pist, 6 kupa ve benzersiz güçlere sahip on yarışçı. iPhone, iPad ve Apple Watch’ta tek parmakla sür.',
'zh':'19 条全 3D 原创赛道、6 个杯赛、10 位拥有独特绝招的车手。在 iPhone、iPad 和 Apple Watch 上单指操控。',
'zh-hant':'19 條全 3D 原創賽道、6 個盃賽、10 位擁有獨特絕招的車手。在 iPhone、iPad 和 Apple Watch 上單指操控。'}
ST={'de':'Lenke mit einem Finger oder neige dein iPhone oder iPad.','es':'Maneja con un dedo, o inclinando tu iPhone o iPad.','fr':'Dirige avec un doigt, ou incline ton iPhone ou ton iPad.','id':'Kemudikan dengan satu jari, atau miringkan iPhone atau iPad.','it':'Guida con un dito, oppure inclina il tuo iPhone o iPad.','ja':'指1本で操作。iPhoneとiPadは傾けても曲がれます。','ko':'손가락 하나로 조작하거나 iPhone, iPad를 기울이세요.','nl':'Stuur met één vinger, of kantel je iPhone of iPad.','pl':'Steruj jednym palcem albo przechylaj iPhone’a lub iPada.','pt':'Dirija com um dedo ou inclinando o iPhone ou iPad.','th':'บังคับด้วยนิ้วเดียว หรือเอียง iPhone หรือ iPad','tr':'Tek parmakla sür ya da iPhone veya iPad’ini eğ.','zh':'单指操控，也可以倾斜 iPhone 或 iPad。','zh-hant':'單指操控，也可以傾斜 iPhone 或 iPad。'}
BU={'es':', burbujas','pt':', bolhas','de':', Blasen','fr':', bulles','it':', bolle','nl':', bellen','pl':', bańki','id':', gelembung','tr':', baloncuk'}
CR=re.compile('Digital Crown|crown|corona|coroa|couronne|クラウン|크라운|表冠|錶冠',re.I)
n=0
for f in glob.glob(S+'/**/*.html',recursive=True)+[S+'/llms.txt']:
    r=os.path.relpath(f,S)
    if r.startswith(('content','_','promo','chk')) or not os.path.exists(f): continue
    s=o=open(f,encoding='utf-8').read(); l=r.split('/')[0] if r.split('/')[0] in H else '.'
    if 'Kart Watch' not in s: continue
    if r in ('index.html',f'{l}/index.html'):
        s=re.sub(r'(data-i="0".*?<p>).*?(</p>)',lambda m:m.group(1)+H[l]+m.group(2),s,count=1,flags=re.S)
        i=s.index('id="s1"'); s=s[:i]+s[i:].replace('data-n="18">18<','data-n="19">19<',1)
    s=s.replace('Karts en 3D: muy pronto en iPhone, iPad y Apple Watch. Hoy en la tienda: Kart Watch GP','Karts en 3D para iPhone, iPad y Apple Watch').replace('3D karts: coming soon to iPhone, iPad and Apple Watch. In the store today: Kart Watch GP','3D karts for iPhone, iPad and Apple Watch')
    s=s.replace('Kart Watch <em>GP</em>','KartWatch <em>World</em>').replace('Kart Watch GP','KartWatch World')
    if 'kartwatchgp/index.html' in r:
        s=s.replace('data-n="18">18<','data-n="19">19<')
        if l=='.': s=s.replace('with 18 tracks','with 19 tracks in 3D').replace('18 original tracks','19 original 3D tracks').replace('is a kart racing game made for Apple Watch','is a 3D kart racing game for iPhone, iPad and Apple Watch').replace('Kart racing game for Apple Watch','3D kart racing game for iPhone, iPad and Apple Watch').replace('is a kart racing game for Apple Watch','is a 3D kart racing game for iPhone, iPad and Apple Watch').replace('Racing · Apple Watch<','Racing · iPhone · iPad · Apple Watch<').replace('Steer with the Digital Crown or by touch, with haptic feedback.','Steer with one finger, or tilt your iPhone or iPad.').replace('Turn the Digital Crown or use the touch controls.','Drag one finger across the screen. It works the same on iPhone, iPad and Apple Watch.').replace('homing bolts, bubbles, oil slicks and magnets','missiles, oil slicks and magnets').replace('A complete championship on your wrist. Drift','A full kart championship in 3D on iPhone, iPad and Apple Watch. Drift').replace('Updated December 23, 2026','Updated December 27, 2026')
    if 'kartwatchgp/index.html' in r and l!='.':
        for m in set(re.findall(r'<(?:li|p|dd)>([^<]*)</',s)):
            if CR.search(m): s=s.replace(m,ST[l])
        s=s.replace(BU.get(l,'~~'),'').replace('Racing · Apple Watch<','Racing · iPhone · iPad · Apple Watch<')
    s=re.sub(r'(img/kart\.png|art/kart\.jpg|shots/k[0-3]\.jpg)(\?v=\d+)?(?=")',r'\1?v=20',s)
    if s!=o: open(f,'w',encoding='utf-8').write(s); n+=1
print('paginas',n)
ic=sorted(glob.glob(K+'iOSApp/Assets.xcassets/AppIcon.appiconset/*.png')+glob.glob(K+'iOSGame/Game.xcassets/AppIcon.appiconset/*.png'),key=os.path.getsize)[-1]; print(ic)
i=Image.open(ic).convert('RGBA').resize((512,512),3)
m=Image.open(S+'/img/kart.png').convert('RGBA').getchannel('A')
if m.getextrema()[0]<255: i.putalpha(m)
i.save(S+'/img/kart.png')
a=Image.open(K+'store/shots_world/iphone_1.png').convert('RGB'); w=int(a.height*2000/1116); a.crop(((a.width-w)//2,0,(a.width+w)//2,a.height)).resize((2000,1116),3).save(S+'/art/kart.jpg',quality=88)
for k,q in enumerate((6,1,2,5)):
    im=Image.open(K+f'store/shots_200/watch_{q}.png').convert('RGB'); z=max(422/im.width,514/im.height); im=im.resize((round(im.width*z),round(im.height*z)),3); x=(im.width-422)//2; im.crop((x,0,x+422,514)).save(S+f'/shots/k{k}.jpg',quality=88)
