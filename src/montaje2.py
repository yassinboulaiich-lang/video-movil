"""montaje2.py <fotogramas> <salida.mp4> <paso>: imagen + barra + subtitulos nitidos + sonido. Tambien escribe el srt."""
import sys, os, json, subprocess, re, numpy as np
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from PIL import Image
from video import B, PLANOS, D, CFG
import encima
if CFG.get('estela'): import estela
d, out, paso = sys.argv[1], os.path.abspath(sys.argv[2]), int(sys.argv[3]); J = json.load(open(PLANOS)); PL = {p['id']: p for p in J['planos']}; W = J['palabras']; N = J['frames']
QUITA = str.maketrans('', '', '"«»'); FPS = CFG.get('fps', 30); C = json.load(open(os.path.join(D, 'capa.json'))); nn = lambda s: s.strip('¿?¡!.,;:"«»').lower()
def bloques():
    """bloques de 1 a 4 palabras que caben en UNA linea, cortando por el sentido"""
    b, L = [], []; ancho = lambda q: encima.ancho([x['txt'].translate(QUITA) for x in q]); pl = lambda x: next(i for i, p in PL.items() if p['inicio']-.06 <= x['ini'] < p['fin']+.01)
    for i, w in enumerate(W):
        if b and (len(b) == 4 or ancho(b+[w]) > 760 or pl(b[-1]) != pl(w)): L.append(b); b = []
        b.append(w)
        if w['txt'].translate(QUITA)[-1] in '.,?!:;': L.append(b); b = []
    if b: L.append(b)
    i = 1
    while i < len(L):      # nada de palabras cortas sueltas al final de un bloque ("de", "y", "que")
        a = L[i-1]
        if len(a) > 1 and nn(a[-1]['txt']) in ('de', 'y', 'que', 'a', 'la', 'las', 'los', 'el', 'un', 'una', 'en', 'te', 'no', 'si', 'le', 'su', 'más', 'por', 'más', 'tu') and a[-1]['txt'][-1] not in '.,?!:;' and pl(a[-1]) == pl(L[i][0]) and len(L[i]) < 4 and ancho([a[-1]]+L[i]) <= 760: L[i].insert(0, a.pop())
        i += 1
    return L
BL = bloques()
def nivel(t):
    k = [(PL[p]['inicio']+(next((x['ini'] for x in W if PL[p]['inicio']-.05 <= x['ini'] < PL[p]['fin'] and s in x['txt'].lower()), PL[p]['inicio'])-PL[p]['inicio'] if s else 0)+dt, v) for p, s, dt, v in C['niveles']]; a = [q for q in k if q[0] <= t]; z = [q for q in k if q[0] > t]
    if not a: return z[0][1]
    if not z: return a[-1][1]
    (t0, v0), (t1, v1) = a[-1], z[0]; u = (t-t0)/max(t1-t0, 1e-6); u = u*u*(3-2*u); return v0+(v1-v0)*u
@lru_cache(64)
def capa(k, i, j): return encima.capa(None if k < 0 else k/60, tuple(x['txt'].translate(QUITA) for x in BL[i]) if i >= 0 else (), j, i >= 0 and nn(BL[i][j]['txt']) in C['claves'], C['nombre'], C['bajo'], C['alto'])
def estado(f):
    t = f/FPS; p = next(q for q in J['planos'] if q['f0'] <= f < q['f1']); k = round(nivel(t)*60) if p['id'] in C['con_barra'] else -1; i = max((n for n, b in enumerate(BL) if b[0]['ini']-.06 <= t), default=-1)
    if p['id'] in C.get('sin_texto', []): i = -1
    if i >= 0 and t > BL[i][-1]['fin']+.45 and (i+1 >= len(BL) or BL[i+1][0]['ini']-t > .1): i = -1
    j = max((n for n, x in enumerate(BL[i]) if x['ini']-.05 <= t), default=0) if i >= 0 else 0; g = f-p['f0']; return os.path.join(d, f"{p['id']}_{g//paso*paso:04d}.png"), (k, i, j)
_P = {}
def pieza(fn, *a): return _P.setdefault((fn, a), getattr(encima, fn)(*a)) if (fn, a) not in _P else _P[(fn, a)]
def cuando(p, s, dt):
    q = PL[p]; return next((x['ini'] for x in W if q['inicio']-.05 <= x['ini'] < q['fin'] and s and s in x['txt'].lower()), q['inicio'])+dt
def rebote(t, d=.24, a=2.):
    x = min(max(t/d, 0), 1); return 0. if x <= 0 else 1+(a+1)*(x-1)**3+a*(x-1)**2
G_ = [(g[0], cuando(g[0], g[1], g[2]), g[3], g[4], g[5]) for g in C.get('ganchos', []) if g[0] in PL]
_c = [i for i, g in enumerate(G_) if g[3] == 'cuenta']
for i, j in zip(_c, _c[1:]+[None]): g = G_[i]; G_[i] = (g[0], g[1], (G_[j][1] if j is not None else PL[g[0]]['fin'])-g[1], g[3], g[4])
def ganchos(im, f):
    t = f/FPS; p = next(q['id'] for q in J['planos'] if q['f0'] <= f < q['f1'])
    for q, t0, dur, tipo, o in G_:
        u = t-t0
        if q != p: continue
        if not 0 <= u < dur: continue
        fuera = min(1, (dur-u)/.12); k = rebote(u)*fuera
        if tipo == 'peg': encima.pegar(im, pieza('pegatina', *o['a']), o['x'], o['y'], k*(1+.025*np.sin(9*u)))
        elif tipo == 'mas': encima.pegar(im, pieza('suelto', *o['a']), o.get('x', 290), o.get('y', 640)-90*u/dur, rebote(u), min(1, (dur-u)/.25))
        elif tipo == 'aviso': y = o['y']; h = 1-(1-min(u/.22, 1))**3; encima.pegar(im, pieza('aviso', *o['a']), 540, y-60*(1-h), 1., min(h*1.2, 1)*fuera)
        elif tipo == 'puntos': n = sum(t >= cuando(a, b, c) for a, b, c in C['suma'] if a in PL); ult = max((cuando(a, b, c) for a, b, c in C['suma'] if a in PL and t >= cuando(a, b, c)), default=-9); encima.pegar(im, pieza('puntos', n), 150, 625, 1+.16*np.exp(-7*(t-ult))*(t-ult < 1))
        elif tipo == 'cuenta': encima.pegar(im, encima.cuenta(o['n'], 1-u/dur), o['x'], o['y'], o.get('k', 1)*rebote(u, .18))
@lru_cache(12)
def _px(f): return np.array(Image.open(estado(f)[0]).convert('RGB'))
def movida(f):
    p = next(q for q in J['planos'] if q['f0'] <= f < q['f1']); v = lambda g: _px(g) if p['f0'] <= g < p['f1'] else None; return Image.fromarray(estela.estela(v(f-1), _px(f), v(f+1)))
def cuadro(f): r, e = estado(f); im = movida(f) if CFG.get('estela') and paso == 1 else Image.open(r).convert('RGB'); im = im if im.size == (1080, 1920) else im.resize((1080, 1920), Image.BICUBIC); c = capa(*e); im.paste(c, (0, 0), c); ganchos(im, f); return im.tobytes()
def srt(r):
    h = lambda t: '%02d:%02d:%02d,%03d' % (t//3600, t//60 % 60, t % 60, round(t*1000) % 1000); open(r, 'w').write('\n'.join(f"{i+1}\n{h(b[0]['ini'])} --> {h(min(b[-1]['fin']+.15, BL[i+1][0]['ini'] if i+1 < len(BL) else 1e9))}\n{' '.join(x['txt'] for x in b)}\n" for i, b in enumerate(BL)))
def medir(mez, af):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', mez, '-af', af+'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; m = json.loads(re.search(r'\{[^{}]*\}\s*$', r[:r.rindex('}')+1]).group()); return float(m['input_i']), float(m['input_tp'])
def volumen(mez, OBJ=-12.5, TECHO=-1.5):
    G = OBJ-medir(mez, '')[0]; cad = lambda G: f"volume={G:.2f}dB,aresample=192000,alimiter=limit={10**(TECHO/20):.4f}:attack=4:release=70:level=false,aresample=48000"
    for _ in range(4): G += OBJ-medir(mez, cad(G)+',')[0]
    print(os.path.basename(mez), 'volumen: %.1f LUFS, pico %.1f dBTP, ganancia %.1f dB' % (*medir(mez, cad(G)+','), G)); return cad(G)
if __name__ == '__main__':
    falta = [f for f in range(N) if not os.path.exists(estado(f)[0])]
    if falta: raise SystemExit(f'Faltan {len(falta)} fotogramas: {[os.path.basename(estado(f)[0]) for f in falta[:5]]}')
    srt(os.path.join(B, 'subtitulos.srt')); tmp = os.path.join(B, 'mudo.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast' if paso > 1 else 'medium', '-crf', '15' if paso == 1 else '22', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', tmp], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(3) as ex:
        for i in range(0, N, 24): [p.stdin.write(b) for b in ex.map(cuadro, range(i, min(N, i+24)))]
    p.stdin.close(); assert p.wait() == 0
    for m, o in ((('mezcla.wav', out),) if CFG.get('una') else (('mezcla.wav', out), ('mezcla_musica.wav', out[:-4]+'_con_musica.mp4'))):
        r = os.path.join(B, m); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', r, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', volumen(r), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{N/FPS:.4f}', '-movflags', '+faststart', o], check=True); print('listo', o, N, 'fotogramas')
