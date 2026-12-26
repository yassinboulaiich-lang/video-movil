"""montaje.py <carpeta de fotogramas> <salida.mp4> <paso>: une los PNG, quema subtitulos y normaliza el sonido"""
import sys, os, json, subprocess, re
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); d, out, paso = sys.argv[1], os.path.abspath(sys.argv[2]), int(sys.argv[3]); J = json.load(open(os.path.join(R, 'planos.json'))); L = []; falta = []
for p in J['planos']:
    for f in range(p['f1']-p['f0']):
        q = os.path.abspath(os.path.join(d, f"{p['id']}_{f//paso*paso:04d}.png"))
        if not os.path.exists(q): falta.append(os.path.basename(q)); continue
        L.append(q)
if falta: raise SystemExit(f'Faltan {len(falta)} fotogramas: {falta[:5]}')
l = os.path.join(R, 'build', 'lista.txt'); open(l, 'w').write(''.join(f"file '{q}'\nduration {1/30:.8f}\n" for q in L)+f"file '{L[-1]}'\n"); mez = os.path.join(R, 'build', 'mezcla.wav'); N = 'loudnorm=I=-14:TP=-1.5:LRA=11'
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', mez, '-af', N+':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; m = json.loads(re.search(r'\{[^{}]*\}\s*$', r[:r.rindex('}')+1]).group())
af = N+f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', l, '-i', mez, '-filter_complex', f"[0:v]fps=30,scale=1080:1920:flags=lanczos,ass={os.path.join(R, 'build', 'sub.ass')}:fontsdir=/usr/share/fonts/opentype/montserrat,format=yuv420p[v];[1:a]{af}[a]", '-map', '[v]', '-map', '[a]', '-frames:v', str(len(L)), '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out], check=True); print('listo', out, len(L), 'fotogramas')
