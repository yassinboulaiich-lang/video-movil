"""Musica y efectos generados por codigo, sincronizados con planos.json. Mezcla -> build/mezcla.wav"""
import json, os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); B = os.path.join(R, 'build'); SR = 48000; J = json.load(open(os.path.join(R, 'planos.json'))); D = J['frames']/30; N = int(D*SR); rg = np.random.default_rng(1)
PL = {p['id']: p for p in J['planos']}; dur = lambda i: PL[i]['fin']-PL[i]['inicio']; en = lambda i, k=0: PL[i]['inicio']+k*dur(i)
def fil(x, t, f): return sosfilt(butter(2, np.array(f)/(SR/2), t, output='sos'), x)
def tt(d): return np.arange(int(d*SR))/SR
def pon(M, x, t, g=1.):
    i = int(t*SR)
    if i < len(M) and i >= 0: x = x[:len(M)-i]; M[i:i+len(x)] += x*g
def cuerda(f, d=.9):      # Karplus-Strong, timbre de ukelele
    n = int(SR/f); b = np.convolve(rg.uniform(-1, 1, n+2), [.33]*3, 'valid'); o = np.zeros(int(d*SR)); o[:n] = b
    for k in range(n, len(o), n-1 if n > 1 else 1):
        m = min(n-1, len(o)-k); s = o[k-n:k-n+m+1]; o[k:k+m] = .4975*(s[:m]+s[1:m+1]) if len(s) > m else 0
    return o*np.exp(-tt(d)*2.6)
f_ = lambda m: 440*2**((m-69)/12)
def musica():
    M = np.zeros(N); bpm = 116; q = 60/bpm; A = [(60, 64, 67, 72), (57, 64, 69, 72), (65, 69, 72, 77), (67, 71, 74, 79)]; mel = [76, 79, 84, 79, 81, 84, 81, 79, 77, 81, 84, 86, 83, 79, 74, 79]; C = {}
    cu = lambda m, d=.9: C.setdefault((m, d), cuerda(f_(m), d)); t = 0; i = 0
    while t < D:
        a = A[(i//4) % 4]; b = i % 4; pon(M, np.sin(2*np.pi*f_(a[0]-24+(7 if b == 2 else 0))*tt(.35))*np.exp(-tt(.35)*7), t, .5 if b in (0, 2) else 0)
        for k, (o, g) in enumerate(((0, .34), (.5, .22), (.75, .16))):
            for j, m in enumerate(a if k != 1 else a[::-1]): pon(M, cu(m), t+o*q+j*.011, g)
        if (i//16) % 2: pon(M, cu(mel[i % 16], 1.2), t+(.5*q if i % 3 == 1 else 0), .42); 
        pon(M, fil(rg.normal(size=int(.05*SR)), 'highpass', 6000)*np.exp(-tt(.05)*70), t+.5*q, .16)
        if b in (1, 3): pon(M, fil(rg.normal(size=int(.09*SR)), 'bandpass', (900, 3200))*np.exp(-tt(.09)*45), t, .22)
        t += q; i += 1
    return M
def ruido(d, lo, hi): return fil(rg.normal(size=int(d*SR)), 'bandpass', (lo, hi))
def tono(f0, f1, d, k=5): t = tt(d); f = f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k)
def fx():
    S = np.zeros(N); clic = lambda t, g=.5: (pon(S, ruido(.02, 1500, 7000)*np.exp(-tt(.02)*220), t, g), pon(S, tono(900, 300, .04, 70), t+.006, g*.7)); pop = lambda t, f=500, g=.3: pon(S, tono(f, f*2.2, .07, 28), t, g)
    fsh = lambda t, d=.35, g=.25, lo=400, hi=3500: pon(S, ruido(d, lo, hi)*np.sin(np.pi*np.linspace(0, 1, int(d*SR)))**2, t, g)
    # paloma: arrullo
    for o, d, f in ((.18, .16, 330), (.36, .42, 380)): u = tt(d); pon(S, np.sin(2*np.pi*(f*u+14*np.sin(2*np.pi*9*u)/9/2/np.pi*4))*(1+.6*np.sin(2*np.pi*24*u))*np.sin(np.pi*u/d)**.7, en('4', .30)+o, .22)
    u = tt(.75); pon(S, np.sin(2*np.pi*np.cumsum(1500+260*np.sin(2*np.pi*1.8*u)+25*np.sin(2*np.pi*6*u))/SR)*np.sin(np.pi*u/.75)**.5, en('3', .62), .055)     # silbido
    for i in range(5): pon(S, tono(190-i*12, 120, .10, 30)+.4*ruido(.10, 300, 1800)*np.exp(-tt(.1)*40), en('5a')+.12+.07*i, .35)
    pon(S, tono(900, 180, dur('5a')*.42, .6), en('5a', .55), .10); pon(S, tono(110, 50, .3, 12)+.3*ruido(.3, 80, 500)*np.exp(-tt(.3)*14), en('5b')+.23, .7)
    pon(S, ruido(dur('6b'), 1200, 4000)*(.5+.5*np.sign(np.sin(2*np.pi*13*tt(dur('6b'))))), en('6b'), .022)       # proyector
    for m, o in ((67, 0), (72, .09)): pon(S, cuerda(f_(m), .8), en('7')+.05+o, .5)
    for i in range(12): pop(en('8')+.25+.12*i, 420+40*(i % 5), .12)
    for i in range(int(dur('9')*5)): pon(S, tono(150, 70, .07, 40), en('9')+i*.2, .3)
    pon(S, tono(110, 50, .3, 12), en('10')+.29, .6); w = next((p['ini'] for p in J['palabras'] if PL['10']['inicio'] <= p['ini'] and p['txt'].startswith('luz')), en('10', .6)); clic(max(w, en('10', .5)), .9)
    pop(en('11')+.1, 380, .4); fsh(en('12')+.05, .3, .22, 300, 1800); clic(en('13', .62), .7)
    for i in range(7): pop(en('13', .62)+.05+.06*i+.02*(i % 3), 700+90*(i % 4), .16)
    pon(S, tono(520, 130, .45, 3), en('14')+.03, .16); fsh(en('15')+.08, .3, .2, 800, 5000); fsh(en('16', .42), .9, .32, 250, 2200)
    for i in range(2): clic(en('18')+.06+.14*i, .8)
    T = en('19', .52); pon(S, tono(300, 90, .12, 25)+.7*ruido(.12, 800, 6000)*np.exp(-tt(.12)*30), T, .5); [pon(S, cuerda(f_(m), .9), T+.03+.05*i, .35) for i, m in enumerate((72, 76, 79, 84))]; [pon(S, ruido(.03, 3000, 9000)*np.exp(-tt(.03)*90), T+.15+.05*i, .10) for i in range(10)]
    d2 = dur('22'); [pon(S, tono(1900 if i % 2 else 1500, 1200, .025, 130), en('22')+i*.25, .28) for i in range(int(d2/.25))]; [pon(S, tono(260, 160, .03, 90), en('22')+.09+i*.349+.05*j, .16) for i in range(int(d2/.349)) for j in range(3)]
    fsh(en('23')+.10, .28, .3, 200, 1500); u = tt(min(1.3, dur('23')-.45)); pon(S, fil(rg.normal(size=len(u)), 'bandpass', (300, 1500))*(np.sin(2*np.pi*21*u) > .3), en('23')+.42, .05)
    fsh(en('25')+.05, .4, .2); u = dur('25')*.55; pon(S, tono(260, 780, max(u-.3, .2), .3), en('25')+.3, .06); [pop(en('25', .55)+.045*i, 520+55*(i % 6), .17) for i in range(16)]
    pon(S, ruido(.09, 700, 5000)*np.exp(-tt(.09)*55), en('27', .42), 1.); [pon(S, cuerda(f_(m), 1.2), en('27', .42)+.05+.06*i, .22) for i, m in enumerate((79, 84, 88))]
    fsh(en('28', .2), dur('28')*.5, .14, 700, 4000); [pop(en('29')+.1+.09*i, 440+50*i, .14) for i in range(6)]; [pon(S, cuerda(f_(m), 1.2), D-.95+.05+.045*i, .45) for i, m in enumerate((72, 76, 79, 84, 88))]
    return S
if __name__ == '__main__':
    v, _ = sf.read(os.path.join(B, 'voz.wav')); v = np.r_[v, np.zeros(max(0, N-len(v)))][:N]; m = musica(); s = fx(); act = np.abs(v) > .02*np.abs(v).max(); rv = np.sqrt((v[act]**2).mean()); m *= rv*10**(-20/20)/np.sqrt((m**2).mean()); s *= rv*1.1/np.abs(s).max()*1.6
    g = np.ones(N); W = J['palabras']; nn = lambda q: q.strip('¿?¡!.,":').lower(); sil = []        # silencio total de musica en los remates
    for i, p in enumerate(W):
        if nn(p['txt']) == 'rápido': sil.append((p['fin'], W[i+1]['ini']))
        if nn(p['txt']) == 'mira' and i+2 < len(W) and nn(W[i+1]['txt']) == 'primero': sil.append((W[i-1]['fin']-.05, D-.95))
    sil.append((W[next(i for i, p in enumerate(W) if p['ini'] >= PL['8']['inicio']-.02)-1]['fin'], PL['8']['inicio'])); sil.append((en('4', .3), PL['4']['fin']))
    for a, b in sil: g[int(a*SR):int(b*SR)] = 0
    k = int(.03*SR); g = np.convolve(g, np.ones(k)/k, 'same'); g[-int(.12*SR):] *= np.linspace(1, .3, int(.12*SR)); x = v+m*g+s; sf.write(os.path.join(B, 'mezcla.wav'), x/np.abs(x).max()*.9, SR); print('mezcla', round(D, 2), 's')
