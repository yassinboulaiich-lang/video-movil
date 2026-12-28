"""montaje.py <carpeta de fotogramas> <salida.mp4> <paso>: une los PNG, quema subtitulos y normaliza el sonido"""
import sys, os, json, subprocess, re
from video import R, B, PLANOS
d, out, paso = sys.argv[1], os.path.abspath(sys.argv[2]), int(sys.argv[3]); J = json.load(open(PLANOS)); L = []; falta = []
for p in J['planos']:
    for f in range(p['f1']-p['f0']):
        q = os.path.abspath(os.path.join(d, f"{p['id']}_{f//paso*paso:04d}.png"))
        if not os.path.exists(q): falta.append(os.path.basename(q)); continue
        L.append(q)
if falta: raise SystemExit(f'Faltan {len(falta)} fotogramas: {falta[:5]}')
l = os.path.join(B, 'lista.txt'); open(l, 'w').write(''.join(f"file '{q}'\nduration {1/30:.8f}\n" for q in L)+f"file '{L[-1]}'\n"); mez = os.path.join(B, 'mezcla.wav'); OBJ, TECHO = -12.5, -1.5
def medir(af):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', mez, '-af', af+'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; m = json.loads(re.search(r'\{[^{}]*\}\s*$', r[:r.rindex('}')+1]).group()); return float(m['input_i']), float(m['input_tp'])
# volumen final: ganancia + limitador con sobremuestreo, ajustado hasta clavar el objetivo
G = OBJ-medir('')[0]; cad = lambda G: f"volume={G:.2f}dB,aresample=192000,alimiter=limit={10**(TECHO/20):.4f}:attack=4:release=70:level=false,aresample=48000"
for _ in range(4): i, tp = medir(cad(G)+','); G += OBJ-i
af = cad(G); print('volumen: %.1f LUFS, pico %.1f dBTP, ganancia %.1f dB' % (*medir(af+','), G))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', l, '-i', mez, '-filter_complex', f"[0:v]fps=30,scale=1080:1920:flags=lanczos,ass={os.path.join(B, 'sub.ass')}:fontsdir=/usr/share/fonts/opentype/montserrat,format=yuv420p[v];[1:a]{af}[a]", '-map', '[v]', '-map', '[a]', '-frames:v', str(len(L)), '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out], check=True); print('listo', out, len(L), 'fotogramas')
