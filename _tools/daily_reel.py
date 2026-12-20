#!/usr/bin/env python3
"""Reel diario ARIAgames con CERO razonamiento del agente.
Uso:
  daily_reel.py next                      -> imprime app y piloto del dia (JSON)
  daily_reel.py build spec.json           -> arma el reel 9:16 y la hoja de contactos
  daily_reel.py log spec.json [IG_ID]     -> registra en clips_used.md, cm_log.md y hace commit
spec.json (Kart): {"app":"kartwatchgp","name":"Pip","clip":"/ruta/clip.mp4","music":"/ruta/m.mp3",
  "gameplay":"/ruta/gp.mov","tag":"Fastest ...","series":"Series 8+","icon":"kart.png","title":"Kart Watch GP","rgb":[200,50,40]}
"""
import os, sys, json, subprocess, datetime
R = os.path.expanduser('~/Documents/Claude/Projects/ariagames')
APPS = ['kartwatchgp', 'poppypop', 'staracce', 'ariaemu', 'ariaemu3d']
PILOTS = ['Ada', 'Hazel', 'Pip', 'Ember', 'Kodiak', 'Bruno', 'Cosmo', 'Remy']
TODAY = datetime.date.today().isoformat()
def sh(c): subprocess.run(c, shell=True, check=True)
def rows():
    return [l for l in open(f'{R}/content/clips_used.md') if l.startswith('20')]
def nxt():
    r = rows(); last_app = next((l.split('|')[1].strip() for l in reversed(r) if '|' in l), 'kartwatchgp')
    pend = [l for l in r if 'NO publicado' in l]
    app = APPS[(APPS.index(last_app) + 1) % len(APPS)] if last_app in APPS else APPS[0]
    pil = next((l for l in reversed(r) if 'kartwatchgp' in l and 'piloto' in l), '')
    last_p = next((p for p in PILOTS if f'piloto {p}' in pil), PILOTS[0])
    return {'app': app, 'pilot': PILOTS[(PILOTS.index(last_p) + 1) % len(PILOTS)], 'pending_unpublished': pend}
def build(spec):
    # REGLA DE JULIO (4-dic): todo gameplay debe verse fluido y rápido. Si la fuente no pasa el control, no se arma ni se publica.
    _gp = spec.get('gameplay') or spec.get('gp') or spec.get('GP')
    if _gp and subprocess.run(['python3', __file__.replace('daily_reel.py','fps_check.py'), _gp, '30']).returncode != 0:
        sys.exit('FALLA FLUIDEZ: gameplay con pocos fps. NO publicar. Graba de nuevo (STAR Ace: rec.sh fluido).')
    src = open(f'{R}/_tools/build_daily_gem_20261024.py').read()
    g = {'__name__': 'x'}; exec(src[:src.index('which = sys.argv[1]')], g)
    O = f'{R}/content/{TODAY}/work/b'; os.makedirs(O, exist_ok=True); n = spec['name'].lower()[:4]
    A, GP, M = spec['clip'], spec['gameplay'], spec['music']
    ov = g['txt']; segs = [g['intro'](f'{n}_h', ['POV: your wrist', 'is a racetrack.'])]
    T = [f"Meet {spec['name']}", 'Drift. Boost.', spec['tag']]
    for i, ss in enumerate([0.4, 3.6, 6.8]):
        segs.append(f'{O}/{n}_a{i}.mp4'); g['clip_seg'](segs[-1], A, ss, 2.6, ov(f'{n}_t{i}', [T[i]], 1330, 76))
    fc = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:6,eq=brightness=-0.2[bg];"
          "[b]scale=860:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-80[c];[c][1:v]overlay=0:0[o]")
    for i, (ss, t) in enumerate([(10.0, 'Drift and charge'), (16.0, 'Win the cup')]):
        segs.append(f'{O}/{n}_g{i}.mp4'); o = ov(f'{n}_gt{i}', [t], 1620, 84)
        sh(f'ffmpeg -v error -y -ss {ss} -t 2.2 -i "{GP}" -i {o} -filter_complex "{fc}" -map "[o]" -r 30 -pix_fmt yuv420p -an "{segs[-1]}"')
    e = g['endcard'](f'{n}_end', spec['title'], spec['icon'], spec['series'], tuple(spec['rgb']))
    segs.append(f'{O}/{n}_e.mp4'); g['still_seg'](segs[-1], e, 3.0, framed=False)
    out = f"{R}/content/{TODAY}/daily_{TODAY.replace('-','')}_{spec['app']}_{n}_en.mp4"
    g['finish'](segs, M, 0, out)
    sh(f'ffmpeg -v error -y -i "{out}" -vf "fps=1/2.5,scale=216:-1,tile=8x1" -frames:v 1 "{O}/sheet.jpg"')
    print(json.dumps({'video': out, 'sheet': f'{O}/sheet.jpg'}))
def log(spec, ig='-'):
    n = spec['name'].lower()[:4]
    v = f"content/{TODAY}/daily_{TODAY.replace('-','')}_{spec['app']}_{n}_en.mp4"
    m = os.path.basename(spec['music'])[:-4]
    with open(f'{R}/content/clips_used.md', 'a') as f:
        f.write(f"{TODAY} | {spec['app']} | piloto {spec['name']} (Gemini) + gameplay + musica Gemini {m} | {ig} | {v}\n")
    with open(f'{R}/content/cm_log.md', 'a') as f:
        f.write(f"{TODAY} REEL AUTO {spec['app']} {spec['name']} publicado IG {ig}\n")
    sh(f'cd {R} && git add -A content _tools && git commit -q -m "Reel diario {spec["app"]} {TODAY}" '
       '-m "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>" '
       '-m "Claude-Session: https://claude.ai/code/session_01KkCY866LL4GohpbNTvHbYS" && git push -q || true')
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'next': print(json.dumps(nxt(), ensure_ascii=False))
    elif c == 'build': build(json.load(open(sys.argv[2])))
    elif c == 'log': log(json.load(open(sys.argv[2])), sys.argv[3] if len(sys.argv) > 3 else '-')
