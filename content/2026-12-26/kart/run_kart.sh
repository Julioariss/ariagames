#!/bin/bash
cd ~/Documents/Claude/Projects/ariagames/content/2026-12-26/kart; rm -rf seq r3d; mkdir -p seq r3d
G=$HOME/Documents/Claude/Projects/ariagames/content/2026-12-26/kart/k12t.mp4
ffmpeg -nostdin -v error -y -ss 3.0 -t 2.1 -i $G -vf "fps=30,scale=832:992:flags=lanczos" seq/s%04d.png
# Reloj oficial (aprobado por Julio 21-dic): watch_pro.py. Colores por juego con BAND/RIM1/RIM2. FR = cuadros del tramo D
SEQ=seq OUT=r3d FR=${FR:-63} SPP=${SPP:-12} DQ=${DQ:-BALANCED} PCT=${PCT:-100} BAND=0.45,0.02,0.015 RIM1=0.3,0.7,1.0 RIM2=1.0,0.7,0.2 /Applications/Blender.app/Contents/MacOS/Blender -b -P ~/Documents/Claude/Projects/ariagames/_tools/estilo_historia/watch_pro.py > blender.log 2>&1; grep -E "RENDER_OK|Error" blender.log | tail -3
python3 build_kart.py && python3 ~/Developer/NovaStrike/build_out/video1/fps_check.py muestra.mp4 25
ffmpeg -nostdin -v error -y -i muestra.mp4 -vf "fps=2.2,scale=170:-2,tile=12x4" -frames:v 1 sheet.jpg
ffmpeg -nostdin -hide_banner -i muestra.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|LRA|Peak):" | tr '\n' ' '; ls -la muestra.mp4; echo FIN
