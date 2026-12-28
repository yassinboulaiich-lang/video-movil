"""Mezcla comun de los videos 5, 6 y 7: voz + musica por partes + efectos -> build/<video>/mezcla.wav"""
import sonido_cinco as SC, musica as MU
from sonido_cinco import *
from scipy.ndimage import uniform_filter1d
def fin(i, s, k=0):
    """segundo en que acaba la k-esima aparicion de una palabra en el plano i"""
    L = [p['fin'] for p in W if PL[i]['inicio']-.05 <= p['ini'] < PL[i]['fin'] and s in p['txt'].lower()]; assert L, (i, s); return L[min(k, len(L)-1)]
def ini(i, s, k=0): L = [p['ini'] for p in W if PL[i]['inicio']-.05 <= p['ini'] < PL[i]['fin'] and s in p['txt'].lower()]; assert L, (i, s); return L[min(k, len(L)-1)]
fp = lambda i: PL[i]['fin']
def mezcla(partes, bpm, silencio=(), mudo=(), voz=-18.5, hueco=-12.5):
    """silencio: tramos sin nada; mudo: tramos sin musica"""
    v, _ = sf.read(os.path.join(B, 'voz.wav')); v = np.r_[v, np.zeros(max(0, N-len(v)))][:N]; act = np.abs(v) > .02*np.abs(v).max(); rv = np.sqrt((v[act]**2).mean()); m = MU.bajo_voz(MU.componer(partes, bpm), act, rv, voz, hueco); env = uniform_filter1d(act.astype(float), int(.12*SR), mode='constant')
    s = S*rv*2.6/np.abs(S).max(); s = np.tanh(s/(rv*1.8))*rv*1.8*(1-.45*np.clip(env*2, 0, 1)); g = np.ones(N); gs = np.ones(N)
    for a, b in silencio: g[int(a*SR):int(b*SR)] = 0; gs[int(a*SR):int(b*SR)] = 0
    for a, b in mudo: g[int(a*SR):int(b*SR)] = 0
    k = int(.03*SR); g = uniform_filter1d(g, k, mode='nearest'); gs = uniform_filter1d(gs, k, mode='nearest'); s *= gs; s[:int(.30*SR)] *= 1.6; m = m*g[:, None]; x = v[:, None]+m+s[:, None]; sf.write(os.path.join(B, 'mezcla.wav'), x/np.abs(x).max()*.9, SR)
    q = lambda y: 20*np.log10(np.sqrt((y[act]**2).mean())/rv); print('mezcla', round(D, 2), 's;', len(LOG), 'efectos; tipos por tramo de 10 s:', [len({n for t, n in LOG if a <= t < a+10}) for a in range(0, int(D), 10)], '; bajo la voz: musica %.1f dB, efectos %.1f dB' % (q(m), q(s[:, None])))
