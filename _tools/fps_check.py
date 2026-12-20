# Control de fluidez: falla si el video tiene <50 cuadros únicos por segundo o congelamientos >0.1 s.
import subprocess,sys,re
f=sys.argv[1]
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
o=subprocess.run(['ffmpeg','-i',f,'-vf','mpdecimate=hi=64:lo=32:frac=0.05','-loglevel','debug','-f','null','-'],capture_output=True,text=True).stderr
keep=len(re.findall(r'mpdecimate.* keep pts',o)); drop=len(re.findall(r'mpdecimate.* drop pts',o))
run=mx=0
for m in re.finditer(r'mpdecimate.* (keep|drop) pts',o):
    run = run+1 if m.group(1)=='drop' else 0; mx=max(mx,run)
fps=keep/dur if dur else 0
MIN=float(sys.argv[2]) if len(sys.argv)>2 else 50
ok = fps>=MIN and mx<=10
print(f"FPS_CHECK {f}: dur={dur:.1f}s unicos/s={fps:.1f} max_congelado={mx} cuadros -> {'OK' if ok else 'FALLA: NO PUBLICAR'}")
sys.exit(0 if ok else 1)
