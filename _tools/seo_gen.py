#!/usr/bin/env python3
# Genera paginas por juego en 15 idiomas (reutiliza el texto ya traducido de cada home),
# sitemap.xml con hreflang y enlaces internos. Re-ejecutable.
import re, os, json, datetime, uuid
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
B='https://ariagames.dev'
LANGS=['en','es','pt','de','fr','it','nl','pl','tr','ja','ko','th','id','zh','zh-hant']
HL={'zh':'zh-Hans','zh-hant':'zh-Hant'}
G=[('kart','kartwatchgp','Kart Watch GP','6821168181','RacingGame'),
   ('staracce','staracce','Star Ace : Watch Shooter','6821445432','ShooterGame'),
   ('poppypop','poppypop','Poppy Pop','6821664713','PuzzleGame')]
today=datetime.date.today().isoformat()
def home(l): return '/' if l=='en' else '/%s/'%l
def gurl(l,slug): return (home(l)+slug+'/')
def hf(l): return 'index.html' if l=='en' else l+'/index.html'
def alts(fn):
    return ''.join('<link rel="alternate" hreflang="%s" href="%s%s">'%(HL.get(l,l),B,fn(l)) for l in LANGS)+'<link rel="alternate" hreflang="x-default" href="%s%s">'%(B,fn('en'))
def txt(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',h)).strip()
pages=[]
for l in LANGS:
    s=open(hf(l),encoding='utf-8').read()
    for sid,slug,name,aid,genre in G:
        m=re.search(r'<section id="%s".*?</section>'%sid,s,re.S)
        if not m: print('skip',l,sid); continue
        sec=m.group(0)
        sec=re.sub(r'<b data-n="(\d+)">0</b>',r'<b data-n="\1">\1</b>',sec)
        sec=re.sub(r'class="([^"]*?)\s*\brv\b',r'class="\1',sec)
        sec=re.sub(r'src="(?!/|http)',r'src="/',sec).replace('src="/../','src="/')
        sec=re.sub(r'<h[13]>(.*?)</h[13]>',r'<h1>\1</h1>',sec,count=1,flags=re.S)
        sec=sec.replace('id="%s"'%sid,'id="game"',1)
        mono=txt(re.search(r'<span class="mono">(.*?)</span>',sec,re.S).group(1))
        desc=txt(re.search(r'<p>(.*?)</p>',sec,re.S).group(1))
        lis=[txt(x) for x in re.findall(r'<li>(.*?)</li>',sec,re.S)]
        others=' · '.join('<a href="%s">%s</a>'%(gurl(l,g[1]),g[2]) for g in G if g[0]!=sid)
        ld={"@context":"https://schema.org","@type":["VideoGame","SoftwareApplication"],"name":name,"url":B+gurl(l,slug),
            "description":desc,"inLanguage":HL.get(l,l),"genre":genre,"gamePlatform":"Apple Watch","operatingSystem":"watchOS",
            "applicationCategory":"GameApplication","installUrl":"https://apps.apple.com/app/id"+aid,
            "image":B+'/art/%s.jpg'%sid,"publisher":{"@type":"Organization","name":"ARIAgames","url":B+'/'}}
        if lis: ld["featureList"]=lis
        title='%s — %s | ARIAgames'%(name,mono)
        doc=('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
             '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">%s'
             '<meta property="og:type" content="website"><meta property="og:site_name" content="ARIAgames"><meta property="og:title" content="%s">'
             '<meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/art/%s.jpg">'
             '<meta name="twitter:card" content="summary_large_image"><meta name="apple-itunes-app" content="app-id=%s">'
             '<link rel="stylesheet" href="/style.css?v=27"><script type="application/ld+json">%s</script></head><body>'
             '<header class="wrap" style="padding:22px 0"><a href="%s" style="color:inherit;text-decoration:none;font-weight:900;letter-spacing:-.02em;font-size:20px">ARIAgames</a></header>'
             '<main>%s<div class="wrap" style="padding:10px 0 60px;opacity:.85">%s</div></main>'
             '<footer class="wrap" style="padding:30px 0;opacity:.6;font-size:13px"><a href="%s" style="color:inherit">ARIAgames</a> · © 2026</footer></body></html>')%(
             l,title,desc.replace('"','&quot;'),B+gurl(l,slug),alts(lambda x:gurl(x,slug)),name,desc.replace('"','&quot;'),B+gurl(l,slug),B,sid,aid,
             json.dumps(ld,ensure_ascii=False,separators=(',',':')),home(l),sec,others,home(l))
        p=gurl(l,slug).strip('/')+'/index.html'
        os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(doc); pages.append(gurl(l,slug))
    # enlace interno: nombre del juego en la home -> pagina del juego
    o=s
    for sid,slug,name,aid,genre in G:
        s=re.sub(r'(<section id="%s".*?<span class="mono">.*?</span>)<(h[13])>(?!<a)(.*?)</\2>'%sid,
                 lambda m:'%s<%s><a href="%s" style="color:inherit;text-decoration:none">%s</a></%s>'%(m.group(1),m.group(2),gurl(l,slug),m.group(3),m.group(2)),s,count=1,flags=re.S)
    if s!=o: open(hf(l),'w',encoding='utf-8').write(s)
css=open('style.css',encoding='utf-8').read()
if '.copy h1{' not in css:
    open('style.css','a',encoding='utf-8').write('.copy h1{font-size:clamp(34px,4.4vw,60px);line-height:.98;margin:10px 0 16px;font-weight:900;font-style:italic;letter-spacing:-.045em}.copy h1 em{color:var(--red)}\n')
def u(fn): return ''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod>%s</url>\n'%(B,fn(l),today,''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>'%(HL.get(x,x),B,fn(x)) for x in LANGS)) for l in LANGS)
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+u(home)
for g in G: sm+=u(lambda l,g=g:gurl(l,g[1]))
sm+=''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n'%(B,x,today) for x in ['/apps/','/go/','/support.html','/privacy.html'])+'</urlset>\n'
open('sitemap.xml','w').write(sm)
print('pages',len(pages))
