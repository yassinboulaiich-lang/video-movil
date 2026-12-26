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
    W = J['palabras']; nn = lambda q: q.strip('¿?¡!.,":«»').lower()
    pal = lambda i, s, k=.5: next((p['ini'] for p in W if PL[i]['inicio']-.05 <= p['ini'] < PL[i]['fin'] and s in p['txt'].lower()), en(i, k))
    acorde = lambda t, ms, g=.35, d=.05: [pon(S, cuerda(f_(m), 1.1), t+d*i, g) for i, m in enumerate(ms)]
    copa = lambda t, f=2300, g=.12: pon(S, (np.sin(2*np.pi*f*tt(.35))+.5*np.sin(2*np.pi*f*2.71*tt(.35)))*np.exp(-tt(.35)*16), t, g)
    paso_ = lambda t, g=.25: pon(S, tono(150, 70, .07, 40), t, g)
    murm = lambda i: pon(S, ruido(dur(i), 250, 900)*(.6+.4*np.sin(2*np.pi*2.3*tt(dur(i))))*np.clip(np.minimum(tt(dur(i)), dur(i)-tt(dur(i)))/.08, 0, 1), en(i), .028)
    for i in ('r1', 'r2', 'r4', 'r5', 'r6', 'w2', 'z1'): murm(i)
    copa(en('r1', .38), 1900, .25); copa(en('r1', .38)+.05, 2600, .14); pop(en('r2')+.05, 420, .3)
    u = tt(.5); pon(S, np.sin(2*np.pi*np.cumsum(330-150*u/.5)/SR)*np.exp(-u*3)*.8, en('r3', .60), .28)          # se le hiela la sonrisa
    pon(S, tono(900, 180, .22, 1), en('5b'), .10); pon(S, tono(110, 50, .3, 12)+.3*ruido(.3, 80, 500)*np.exp(-tt(.3)*14), en('5b')+.23, .7)
    [pon(S, tono(2200, 1800, .02, 160), en('6a')+.1+.5*i, .25) for i in range(int(dur('6a')/.5))]
    pon(S, ruido(dur('6b'), 1200, 4000)*(.5+.5*np.sign(np.sin(2*np.pi*13*tt(dur('6b'))))), en('6b'), .022); acorde(en('7')+.04, (67, 72), .5, .09)
    for i in range(int(dur('9')*5)): paso_(en('9')+i*.2, .3)
    pon(S, tono(110, 50, .3, 12), en('10')+.29, .6); clic(max(pal('10', 'luz'), en('10', .5)), .9); pop(en('11')+.1, 380, .4)
    tb = pal('s1', 'abre', .6); [paso_(en('s1')+(tb-en('s1'))*.62*(i+1)/5, .35) for i in range(5)]; pon(S, ruido(.4, 200, 1400)*np.exp(-tt(.4)*7), tb, .4); u = tt(.45); pon(S, np.sin(2*np.pi*np.cumsum(300+240*u/.45+40*np.sin(2*np.pi*31*u))/SR)*np.sin(np.pi*u/.45), tb-.08, .07); fsh(en('s2')+.05, .3, .25); acorde(en('s2')+.35, (72, 78), .3, .0)
    clic(en('13', .62), .7); [pop(en('13', .62)+.05+.06*i, 700+90*(i % 4), .16) for i in range(6)]
    fsh(en('16', .27), .9, .32, 250, 2200); [paso_(en('17')+i/3., .18) for i in range(int(dur('17')*.42*3))]
    [clic(en('18')+.06+.14*i, .8) for i in range(2)]; [clic(en('18')+.45+.55*i, .55) for i in range(4)]; acorde(pal('18', 'mitad', .7)-.33, (55, 58, 61), .4, .02)
    T = pal('19', 'uno', .5); pon(S, tono(300, 90, .12, 25)+.7*ruido(.12, 800, 6000)*np.exp(-tt(.12)*30), T, .5); acorde(T+.03, (72, 76, 79, 84)); [pon(S, ruido(.03, 3000, 9000)*np.exp(-tt(.03)*90), T+.15+.05*i, .10) for i in range(10)]
    clic(en('f1')+.02, .9); [paso_(en('f1')+i/3., .14) for i in range(int(dur('f1')*.6*3))]; [clic(en('20')+.02+.09*i, .5-.02*i) for i in range(9)]
    u = tt(.4); pon(S, np.sin(2*np.pi*(360*u+14*np.sin(2*np.pi*9*u)/14))*(1+.6*np.sin(2*np.pi*24*u))*np.sin(np.pi*u/.4)**.7, en('20', .8), .16)                 # la paloma del suelo
    fsh(en('25')+.05, .4, .2); u = dur('25')*.55; pon(S, tono(260, 780, max(u-.3, .2), .3), en('25')+.3, .06); [pop(en('25', .55)+.045*i, 520+55*(i % 6), .17) for i in range(16)]
    T = pal('r4', 'caíste', .6); pop(T, 480, .4); acorde(T+.03, (76, 79, 84), .3)
    d2 = dur('22'); [pon(S, tono(1900 if i % 2 else 1500, 1200, .025, 130), en('22')+i*.25, .28) for i in range(int(d2/.25))]; [pon(S, tono(260, 160, .03, 90), en('22')+.09+i*.349+.05*j, .16) for i in range(int(d2/.349)) for j in range(3)]
    fsh(en('23')+.10, .28, .3, 200, 1500); u = tt(min(1.3, dur('23')-.45)); pon(S, fil(rg.normal(size=len(u)), 'bandpass', (300, 1500))*(np.sin(2*np.pi*21*u) > .3), en('23')+.42, .05)
    [paso_(en('r5')+i*.2, .28) for i in range(int(dur('r5')*5))]; [copa(en('r5')+.15+i*.31, 1700+300*(i % 3), .10) for i in range(int(dur('r5')/.31)-1)]; copa(pal('r5', '40', .7), 2100, .3)
    T = pal('r6', 'igualmente', .55); [pop(T-.1+.035*i, 380+60*i, .16) for i in range(6)]
    T = pal('w1', 'abrió', .8); pop(T, 600, .45); [pon(S, tono(2200, 1800, .02, 160), T+.35+.4*i, .3) for i in range(3) if T+.35+.4*i < PL['w1']['fin']]
    T = pal('w2', 'quiero', .85)-.15; pop(T, 480, .45); acorde(T+.05, (76, 80, 83), .3); [pop(en('29')+.1+.09*i, 440+50*i, .14) for i in range(6)]; fsh(en('28', .2), dur('28')*.5, .14, 700, 4000)
    pon(S, ruido(.09, 700, 5000)*np.exp(-tt(.09)*55), en('27', .42), 1.); acorde(en('27', .42)+.05, (79, 84, 88), .22, .06); acorde(pal('z1', 'igualmente')+.05, (72, 76, 79, 84, 88), .45)
    return S
if __name__ == '__main__':
    v, _ = sf.read(os.path.join(B, 'voz.wav')); v = np.r_[v, np.zeros(max(0, N-len(v)))][:N]; m = musica(); s = fx(); act = np.abs(v) > .02*np.abs(v).max(); rv = np.sqrt((v[act]**2).mean()); m *= rv*10**(-20/20)/np.sqrt((m**2).mean()); s *= rv*1.1/np.abs(s).max()*1.6
    g = np.ones(N); W = J['palabras']; nn = lambda q: q.strip('¿?¡!.,":').lower(); sil = []        # silencio total de musica en los remates
    at = lambda s, i: next(p for p in W if PL[i]['inicio']-.05 <= p['ini'] < PL[i]['fin'] and s in p['txt'].lower())
    sil += [(at('igualmente', 'r3')['fin'], PL['r3']['fin']), (at('eso', '7')['fin'], PL['7']['fin']), (at('espero', '22')['fin'], PL['22']['fin']), (at('quiero', 'w2')['fin'], PL['w2']['fin']), (at('dice', 'z1')['fin'], at('igualmente', 'z1')['ini']), (at('abrió', 'w1')['ini'], PL['w1']['fin'])]
    for a, b in sil: g[int(a*SR):int(b*SR)] = 0
    k = int(.03*SR); g = np.convolve(g, np.ones(k)/k, 'same'); g[-int(.12*SR):] *= np.linspace(1, .3, int(.12*SR)); x = v+m*g+s; sf.write(os.path.join(B, 'mezcla.wav'), x/np.abs(x).max()*.9, SR); print('mezcla', round(D, 2), 's')
