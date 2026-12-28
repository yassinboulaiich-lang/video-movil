"""Musica original por codigo, en estereo y con partes que siguen la historia.
partes: lista de (segundo de inicio, estilo) con estilo A (alegre), B (intriga), T (tension que crece) o C (luminosa)."""
import numpy as np
from scipy.ndimage import uniform_filter1d
from sonido import SR, N, D, fil, cuerda, f_, tt
r = np.random.default_rng(7)
# un acorde por compas: (bajo, notas). Tonalidad de fa
F, DM, GM, C7, BB, AM, A7 = (41, (60, 65, 69)), (38, (62, 65, 69)), (43, (62, 67, 70)), (36, (60, 64, 70)), (46, (62, 65, 70)), (45, (60, 64, 69)), (45, (61, 64, 67))
ARM = {'A': (F, DM, GM, C7, F, DM, GM, C7), 'B': (DM, DM, GM, A7, DM, BB, GM, A7), 'T': (DM, DM, BB, BB, GM, GM, A7, A7), 'C': (BB, C7, AM, DM, BB, C7, F, F)}
# melodias: por compas, (corchea, nota, corcheas que dura)
MEL = {'A': (((0, 77, 1), (1, 81, 1), (2, 84, 2), (5, 81, 1), (6, 82, 1)), ((0, 81, 2), (3, 77, 1), (4, 74, 3)), ((0, 74, 1), (1, 79, 1), (2, 82, 2), (5, 79, 1), (6, 81, 1)), ((0, 79, 2), (3, 76, 1), (4, 72, 3)),
             ((0, 77, 1), (1, 81, 1), (2, 84, 2), (5, 86, 1), (6, 84, 1)), ((0, 81, 1), (2, 84, 1), (4, 86, 3)), ((0, 82, 1), (1, 81, 1), (2, 79, 1), (4, 82, 1), (6, 86, 1)), ((0, 84, 3), (4, 76, 1), (6, 79, 1))),
       'B': (((0, 74, 1), (3, 73, 1), (4, 74, 1)), ((2, 77, 1), (3, 76, 1), (4, 74, 2)), ((0, 79, 1), (3, 77, 1), (4, 74, 1)), ((2, 73, 1), (3, 76, 1), (4, 69, 2)), ((0, 74, 1), (3, 73, 1), (4, 74, 1)), ((2, 82, 1), (3, 81, 1), (4, 77, 2)), ((0, 79, 1), (2, 77, 1), (4, 76, 1), (6, 74, 1)), ((0, 73, 3),)),
       'T': tuple(((0, 74+k, 1), (2, 77+k, 1), (4, 74+k, 1), (6, 77+k, 1)) for k in (0, 0, 0, 0, 5, 5, -1, -1)),
       'C': (((0, 86, 2), (3, 84, 1), (4, 82, 2), (6, 86, 2)), ((0, 88, 3), (4, 84, 2), (6, 79, 2)), ((0, 84, 2), (3, 81, 1), (4, 76, 2), (6, 79, 2)), ((0, 81, 4), (6, 77, 1), (7, 81, 1)),
             ((0, 86, 2), (3, 84, 1), (4, 82, 2), (6, 86, 2)), ((0, 88, 2), (3, 91, 1), (4, 88, 2), (6, 84, 2)), ((0, 89, 5), (6, 84, 1), (7, 86, 1)), ((0, 81, 3), (4, 77, 3)))}
def marimba(m, g=1): t = tt(.7); f = f_(m); return g*(np.sin(2*np.pi*f*t)*np.exp(-t*7)+.32*np.sin(2*np.pi*3.93*f*t)*np.exp(-t*22)+.10*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*60))
def glock(m): t = tt(1.); f = f_(m); return .5*np.sin(2*np.pi*f*t)*np.exp(-t*5)+.25*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*12)
def clarinete(m, d):
    t = tt(d+.06); vib = 1+.004*np.sin(2*np.pi*5.2*t)*np.clip((t-.15)/.2, 0, 1); ph = 2*np.pi*np.cumsum(f_(m)*vib)/SR
    return (np.sin(ph)+.42*np.sin(3*ph)+.20*np.sin(5*ph)+.08*np.sin(2*ph)+.07*np.sin(7*ph))*np.clip(t/.025, 0, 1)*np.clip((d+.06-t)/.06, 0, 1)*.5
def bajo(m, d): t = tt(d); f = f_(m); x = np.sin(2*np.pi*f*t)+.55*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.30*np.sin(6*np.pi*f*t)*np.exp(-t*9); return np.tanh(1.6*x*np.exp(-t*3.2))*np.clip(t/.004, 0, 1)*np.clip((d-t)/.03, 0, 1)
def bombo(): t = tt(.22); return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*38))/SR)*np.exp(-t*15)
def palma(): t = tt(.16); return fil(r.normal(size=len(t)), 'bandpass', (900, 4200))*(np.exp(-t*32)+.6*np.exp(-np.abs(t-.012)*420)+.5*np.exp(-np.abs(t-.024)*420))
def huevo(): t = tt(.06); return fil(r.normal(size=len(t)), 'highpass', 6500)*np.minimum(1, t/.012)*np.exp(-t*60)
def aro(): t = tt(.05); return np.sin(2*np.pi*1650*t)*np.exp(-t*110)+.4*np.sin(2*np.pi*820*t)*np.exp(-t*80)
def componer(partes, bpm=126):
    M = np.zeros((N+SR*3, 2)); q = 60/bpm; e = q/2; bar = 4*q; memo = {}
    def pon(x, t, g=1., pan=0.):
        i = int(max(t, 0)*SR)
        if i < N: M[i:i+len(x), 0] += x*g*np.sqrt((1-pan)/2)*1.414; M[i:i+len(x), 1] += x*g*np.sqrt((1+pan)/2)*1.414
    uke = lambda m: memo.setdefault(m, cuerda(f_(m), 1.0)); oct8 = lambda k: k*e+(.16*e if k % 2 else 0)          # corcheas con un poco de swing
    n = int(np.ceil(D/bar)); est = [[s for t, s in partes if t <= b*bar+bar*.45][-1] for b in range(n)]; j = 0
    for b in range(n):
        j = 0 if b and est[b] != est[b-1] else (j+1 if b else 0); s = est[b]; T = b*bar; ba, ac = ARM[s][j % 8]; fin = b+1 < n and est[b+1] != s; h = lambda: r.uniform(-.004, .006)
        # bajo y bateria
        for k, m, g in {'A': ((0, ba, 1), (3, ba+7, .6), (4, ba+7, .9), (6, ba+12, .6)), 'B': ((0, ba, .9), (4, ba+7, .8)), 'T': tuple((i, ba, .8) for i in range(8)), 'C': ((0, ba, 1), (2, ba+12, .6), (3, ba, .7), (4, ba+7, .9), (6, ba+12, .7), (7, ba+7, .5))}[s]: pon(bajo(m, e*(1.7 if s != 'T' else .8)), T+oct8(k)+h(), .42*g)
        for k in {'A': (0, 4), 'B': (0,), 'T': (0, 2, 4, 6), 'C': (0, 3, 4)}[s]: pon(bombo(), T+oct8(k), .55 if s != 'B' else .35)
        for k in {'A': (2, 6), 'B': (), 'T': (), 'C': (2, 6)}[s]: pon(palma(), T+oct8(k)+h(), .30, .1)
        if s in 'BT': [pon(aro(), T+oct8(k), .20, -.3) for k in ((2, 6) if s == 'B' else (1, 3, 5, 7))]
        for k in range(8): pon(huevo(), T+oct8(k)+h(), (.24 if k % 2 else .13)*(1 if s in 'AC' else .6), .45)
        # armonia
        for k, sub in {'A': ((1, 1), (2, 0), (5, 1), (6, 0), (7, 1)), 'B': (), 'T': (), 'C': ((0, 0), (2, 0), (3, 1), (5, 1), (6, 0), (7, 1))}[s]:
            for i, m in enumerate(ac if not sub else ac[::-1]): pon(uke(m), T+oct8(k)+.010*i+h(), .20, -.35)
        if s in 'BT': [pon(marimba(ac[(k//2) % 3]-(12 if s == 'B' else 0)), T+oct8(k), (.16 if s == 'B' else .13+.02*(j % 8)), -.3) for k in ((1, 3, 5, 7) if s == 'B' else range(8))]
        if s == 'C':
            t = tt(bar+.2); w = np.clip(t/.2, 0, 1)*np.clip((bar+.2-t)/.25, 0, 1); [pon(sum(np.sin(2*np.pi*f_(m)*dt*t) for dt in (.997, 1.003))*w, T, .035, p) for m, p in zip(ac, (-.6, 0, .6))]
        # melodia: cambia de instrumento y descansa para dejar sitio a la voz
        for k, m, d in MEL[s][j % 8]:
            t = T+oct8(k)+h()
            if s == 'A': pon(marimba(m), t, .34, .25); (j//8) % 2 and pon(clarinete(m-12, d*e*.9), t, .10, -.2)
            elif s == 'B': pon(clarinete(m-12, d*e*.55), t, .24, .2)
            elif s == 'T': pon(marimba(m-12), t, .16+.02*(j % 8), .3)
            else: pon(marimba(m-12), t, .30, .25); pon(glock(m), t, .13, .4)
        if fin: [pon(marimba(m), T+(4+i)*e, .22+.05*i, .1) for i, m in enumerate((72, 74, 76, 79))]           # subida hacia la parte siguiente
    # sala pequena
    t = tt(.8); wet = np.zeros_like(M)
    from scipy.signal import fftconvolve
    for c in (0, 1): wet[:, c] = fftconvolve(M[:, c], fil(r.normal(size=len(t)), 'bandpass', (350, 6000))*np.exp(-t*7.5), 'full')[:len(M)]
    M += wet*.16*np.sqrt((M**2).mean())/np.sqrt((wet**2).mean())*2; M = np.stack([fil(M[:, c], 'highpass', 55) for c in (0, 1)], 1); s = np.sqrt((M**2).mean()); return (np.tanh(M/(s*3.5))*s*3.5)[:N]
def bajo_voz(M, act, rv, voz=-18.5, hueco=-12.5):
    """nivela la musica respecto a la voz (dB) y la deja respirar cuando nadie habla"""
    e = np.clip(uniform_filter1d(act.astype(float), int(.25*SR), mode='constant')*1.6, 0, 1); return M*(rv/np.sqrt((M**2).mean())*10**((hueco+(voz-hueco)*e)/20))[:, None]
