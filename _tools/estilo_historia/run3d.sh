#!/bin/bash
cd ~/Developer/_duo/shots/newstyle; rm -rf seq r3d; mkdir -p seq r3d
G=~/Documents/Claude/Projects/ariagames/content/star_smooth/star_w_b6.mp4
ffmpeg -nostdin -v error -y -ss 3.0 -t 2.45 -i $G -vf "fps=30,scale=832:992:flags=lanczos" seq/s%04d.png
python3 - <<'EOF'
import os,re
s=open(os.path.expanduser('~/Documents/Claude/Projects/ariagames/content/2026-12-20/mix/watch3d.py')).read()
s=s.replace("sc.frame_start, sc.frame_end = 1, 135","sc.frame_start, sc.frame_end = 1, 72\nsc.render.film_transparent = True")
s=s.replace("mat('body', (0.96, 0.78, 0.80), 1.0, 0.22)","mat('body', (0.10, 0.10, 0.12), 1.0, 0.25)").replace("mat('band', (0.62, 0.42, 0.85), 0.0, 0.55)","mat('band', (0.01, 0.09, 0.42), 0.0, 0.5)")
s=s.replace("location=(0, 0, 3.7)","location=(0, 0, 2.55)").replace("energy = e","energy = e*0.8")
i=s.index("# animación"); j=s.index("sc.render.image_settings.file_format")
s=s[:i]+'''
r=math.radians
for f,rot,loc in [(1,(-35,-60,24),(0.12,-0.2,0.25)),(8,(-14,16,-9),(0,-0.06,0.12)),(14,(-10,-6,3),(0,-0.09,0)),(34,(-6,9,-4),(0,-0.09,0.1)),(57,(-3,-4,2),(0,-0.09,0.28)),(72,(0,0,0),(0,0,1.45))]:
    root.rotation_euler=tuple(r(x) for x in rot); root.location=loc
    root.keyframe_insert('rotation_euler',frame=f); root.keyframe_insert('location',frame=f)
'''+s[j:]
s=s.replace("sc.render.image_settings.file_format = 'PNG'","sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'")
open('star3d.py','w').write(s)
EOF
/Applications/Blender.app/Contents/MacOS/Blender -b -P star3d.py > blender.log 2>&1; grep -E "RENDER_OK|Error" blender.log | tail -3; ls r3d | wc -l
python3 build.py && python3 ~/Developer/NovaStrike/build_out/video1/fps_check.py muestra.mp4 25
ffmpeg -nostdin -v error -y -i muestra.mp4 -vf "fps=2,scale=200:-2,tile=10x3" -frames:v 1 sheet.jpg
ffmpeg -nostdin -hide_banner -i muestra.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|LRA|Peak):" | tr '\n' ' '; ls -la muestra.mp4; echo FIN
