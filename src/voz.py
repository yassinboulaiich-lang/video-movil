"""voz.py: acelera 1,15, recorta silencios, respeta las pausas marcadas y crea build/voz.wav + planos.json.
Entrada: build/palabras_crudo.json = [{txt, ini, fin}] sobre voz.mp3 (tiempos del reconocimiento)."""
import json, os, re, subprocess, unicodedata, difflib, sys, numpy as np, soundfile as sf
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); B = os.path.join(R, 'build'); SR = 48000; VEL = 1.15
def norm(s): return re.sub(r'[^a-z0-9ñ]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '~')) if not unicodedata.combining(c)).replace('~', 'ñ'))
def alinea(crudo, guion):
    """pega los tiempos al texto exacto del guion; interpola lo que el reconocimiento no acierta"""
    g = [p for l in open(guion) for p in l.split()]; a = [norm(x) for x in g]; b = [norm(x['txt']) for x in crudo]; T = [None]*len(g)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            for k in range(i2-i1): T[i1+k] = (crudo[j1+k]['ini'], crudo[j1+k]['fin'])
        elif op == 'replace':
            t0, t1 = crudo[j1]['ini'], crudo[j2-1]['fin']; L = np.array([len(x)+1 for x in a[i1:i2]], float); c = np.r_[0, np.cumsum(L)]/L.sum()
            for k in range(i2-i1): T[i1+k] = (t0+(t1-t0)*c[k], t0+(t1-t0)*c[k+1])
    return g, T
def procesa(entrada, crudo):
    tmp = os.path.join(B, 'v115.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', entrada, '-ac', '1', '-ar', str(SR), '-af', f'atempo={VEL}', tmp], check=True)
    x, _ = sf.read(tmp); g, T = alinea(crudo, os.path.join(R, 'src', 'guion.txt'))
    falta = [w for w, t in zip(g, T) if t is None]; print('palabras sin tiempo:', len(falta), falta[:12])
    P = [dict(txt=w, ini=t[0]/VEL, fin=t[1]/VEL) for w, t in zip(g, T) if t]
    h = int(.01*SR); e = np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0, len(x)-h, h)]); u = max(e.max()*.018, 1e-4)
    trozos = []; marcas = []; pos = 0.; prev = 0
    clave = [norm(p['txt']) for p in P]
    def pausa(i):   # pausa obligatoria tras la palabra i
        if clave[max(0, i-4):i+1][-5:] == ['y', 'por', 'que', 'haces', 'eso'] : return .40
        if clave[i] == 'rapido': return 1.20
        if clave[i+1:i+4] == ['mira', 'primero', 'detras']: return .40
    # silencios reales segun energia
    voz = e > u; sil = []; k = 0
    while k < len(voz):
        if not voz[k]:
            j = k
            while j < len(voz) and not voz[j]: j += 1
            sil.append((k*.01, j*.01)); k = j
        else: k += 1
    cortes = []
    for i in range(len(P)-1):
        c = [(max(0, min(b, P[i+1]['ini']+.15)-max(a, P[i]['fin']-.15)), a, b) for a, b in sil if b > P[i]['fin']-.15 and a < P[i+1]['ini']+.15 and b-a >= .04]; m = pausa(i)
        if c:
            _, a, b = max(c)
            if m or b-a > .35: cortes.append((a, b, m or .15))
        elif m: q = P[i]['fin']; cortes.append((q, q, m))
    ini = next((a for a, v in enumerate(voz) if v), 0)*.01; fin = (len(voz)-next((a for a, v in enumerate(voz[::-1]) if v), 0))*.01
    y = []; mapa = []; t = 0.; cur = max(0, ini-.04)
    for a, b, d in cortes+[(fin+.12, fin+.12, 0)]:
        if a < cur: continue
        s = x[int(cur*SR):int(a*SR)].copy(); n = min(len(s)//2, 240); s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n) if n else 1; mapa.append((cur, a, t)); y += [s, np.zeros(int(d*SR))]; t += len(s)/SR+int(d*SR)/SR; cur = b
    y = np.concatenate(y)
    def m_(q):
        for a, b, z in mapa:
            if q <= b: return z+max(0, q-a)
        a, b, z = mapa[-1]; return z+b-a
    for p in P: p['ini'], p['fin'] = round(m_(p['ini']), 3), round(m_(p['fin']), 3)
    sf.write(os.path.join(B, 'voz.wav'), y, SR); return P, len(y)/SR
ANCLAS = ['Saludaste a alguien', 'y no te estaba saludando', 'Y encima hiciste', 'Que nos conocemos', 'Eso fue hace años', 'Y tu cabeza te lo sigue poniendo', '¿Y por qué haces eso?', 'Tranqui', 'Mira, de día', 'Pero te tumbas', 'Oye, ¿te acuerdas', 'No, por favor', 'Que sí, que te lo pongo', '¿Y sabes por qué', 'Porque te importa la gente', 'Y ahora viene lo bueno', 'con una camiseta', 'Buah, me ha visto', '¿Sabes cuántos', 'O sea, que eso', '¿No te lo crees?', 'Rápido', '¿Ves?', 'Y te digo más', 'le caes mejor', 'Así que esta noche', 'Que lo estás haciendo', 'Mándaselo a esa', 'Y cuéntame la tuya', 'Ah, y la próxima vez', 'mira primero detrás']
def planos(P, dur, cola=.55):
    c = [norm(p['txt']) for p in P]; k = 0; t = []
    for a in ANCLAS:
        q = [norm(s) for s in a.split()]; k = next((i for i in range(k, len(c)-len(q)+1) if c[i:i+len(q)] == q), None)
        if k is None: raise SystemExit('No encuentro la frase ancla: '+a)
        t.append(max(0, P[k]['ini']-.05))
    t[0] = 0; F = 30; f = [int(round(x*F)) for x in t]+[int(round((dur+cola)*F))]; L = []
    for i in range(31):
        s = str(i+1); a, b = f[i], f[i+1]; div = {'5': .46, '6': .44}.get(s)
        for id_, x, y in ([(s, a, b)] if not div else [(s+'a', a, a+round((b-a)*div)), (s+'b', a+round((b-a)*div), b)]): L.append(dict(id=id_, ancla=ANCLAS[i], f0=x, f1=y, inicio=round(x/F, 4), fin=round(y/F, 4)))
    json.dump(dict(fps=F, frames=f[-1], planos=L, palabras=P), open(os.path.join(R, 'planos.json'), 'w'), ensure_ascii=False, indent=1); return L
if __name__ == '__main__':
    P, d = procesa(sys.argv[1], json.load(open(os.path.join(B, 'palabras_crudo.json')))); print('voz procesada', round(d, 2), 's'); L = planos(P, d); print([(p['id'], p['f1']-p['f0']) for p in L])
