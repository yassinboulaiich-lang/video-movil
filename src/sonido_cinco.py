"""Sonido de "A las 5 empiezo": musica y efectos por codigo, con los mismos tiempos que la imagen."""
from sonido import *
W = J['palabras']; S = np.zeros(N); LOG = []
def pw(i, s, k):   # mismo calculo que w() en render.py, en segundos absolutos
    return next((p['ini'] for p in W if PL[i]['inicio']-.05 <= p['ini'] < PL[i]['fin'] and s in p['txt'].lower()), en(i, k))
def ef(n, t, x, g): LOG.append((t, n)); pon(S, x, t, g)
def whoosh(t, d=.32, g=.30, lo=350, hi=3800): ef('whoosh', t, ruido(d, lo, hi)*np.sin(np.pi*np.linspace(0, 1, int(d*SR)))**2, g)
def pop(t, f=480, g=.34): ef('pop', t, tono(f, f*2.2, .07, 28), g)
def tic(t, a=0, g=.34): ef('tictac', t, tono(2300 if not a else 1600, 1500 if not a else 1100, .03, 120)+.4*ruido(.03, 2000, 8000)*np.exp(-tt(.03)*200), g)
def clic(t, g=.5): ef('clic', t, np.r_[ruido(.02, 1500, 7000)*np.exp(-tt(.02)*220), tono(900, 300, .04, 70)*.7], g)
def pum(t, g=.75): ef('golpe', t, tono(140, 45, .35, 11)+.45*ruido(.35, 80, 900)*np.exp(-tt(.35)*18), g)
def boing(t, f=210, g=.22, d=.45): u = tt(d); ef('rebote', t, np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-u*5)*np.sin(2*np.pi*11*u)))/SR)*np.exp(-u*6), g)
def camp(t, ms, g=.3, d=.05):
    LOG.append((t, 'campanita')); [pon(S, cuerda(f_(m), 1.0), t+d*i, g) for i, m in enumerate(ms)]
def cuac(t, g=.35):
    for k in (0, .13): u = tt(.12); f = 420-900*u; x = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*u/.12)**.6; ef('cuac', t+k, fil(x, 'bandpass', (500, 2600)), g)
def baja(t, d=.55, g=.25, a=420, b=95): u = tt(d); ef('camara lenta', t, np.sin(2*np.pi*np.cumsum(a*(b/a)**(u/d))/SR)*np.sin(np.pi*u/d)**.5, g)
def gota(t, g=.25): ef('gota', t, tono(700, 1900, .06, 30), g)
def paso_(t, g=.25): pon(S, tono(150, 70, .07, 40), t, g)
def agua(i, g=.05): pon(S, ruido(dur(i), 900, 7000)*np.clip(np.minimum(tt(dur(i)), dur(i)-tt(dur(i)))/.05, 0, 1), en(i), g)
def rasca(t):
    """disco rayado: ruido y tono que van y vuelven"""
    d = .42; u = tt(d); v = np.sin(2*np.pi*(3.2*u+4.5*u*u)); f = 260+1500*np.abs(v); n = ruido(d, 700, 6500)*np.abs(v)**.7; x = .55*np.sin(2*np.pi*np.cumsum(f)/SR)*np.abs(v)+.9*n; ef('disco rayado', t, x*np.minimum(1, (d-u)/.03), .75)
def rompe(t):
    pum(t, .6); r = np.random.default_rng(3)
    for _ in range(16): f = r.uniform(1800, 5200); pon(S, np.sin(2*np.pi*f*tt(.12))*np.exp(-tt(.12)*34), t+r.uniform(0, .16), .10)
    ef('rotura', t, ruido(.16, 1500, 9000)*np.exp(-tt(.16)*26), .5)
def efectos():
    e = en
    # primer segundo
    pum(.10, 1.); rasca(.11); rompe(.56)
    [pop(e('h2')+.02+.05*i, 260+30*i, .12) for i in range(5)]; boing(e('h2', .42), 260); 
    [tic(e('h3')+.10+.42*i, i % 2, .5) for i in range(int((dur('h3')-.1)/.42)+1) if .1+.42*i < dur('h3')]
    T = pw('h4', 'seis', .7)-.18; whoosh(e('h4')+.10, .25, .2); pum(T, .45); clic(T, .4)
    pop(e('n1')+.12, 520, .45); T = pw('n1', 'mañana', .75)-.12; whoosh(T-.28, .28, .28); pum(T, .8); boing(T+.05, 170, .18)
    whoosh(e('n2')+.05, .28, .25); camp(e('n2')+.30, (76, 83), .25)
    u = tt(dur('n3')*.55); ef('tripas', e('n3')+.28, np.sin(2*np.pi*np.cumsum(70+22*np.sin(2*np.pi*7*u)+15*np.sin(2*np.pi*2.3*u))/SR)*np.sin(np.pi*u/u[-1])**.5*(1+.5*np.sin(2*np.pi*19*u)), .55); camp(pw('n3', 'hambre', .65), (84,), .5)
    clic(e('k1')+.03, .7); whoosh(e('k1')+.05, .25, .2); T = pw('k1', 'nada', .7); u = tt(.5); ef('desinfle', T+.15, np.sin(2*np.pi*np.cumsum(330-150*u/.5)/SR)*np.exp(-u*3), .22); [pop(e('k1')+.45+.25*i, 300, .10) for i in range(2)]
    tb = pw('k2', 'cinco', .45); tc = max(pw('k2', 'por', .7), e('k2')+tb-e('k2')+.5); clic(e('k2')+.05, .7); pum(tb-.25, .4); pop(tb-.20, 620, .3); clic(tb+.22, .7); boing(tc, 300, .22)
    [paso_(e('d1')+i/6.4, .25) for i in range(int(dur('d1')*.4*6.4))]; whoosh(e('d1')+.05, .3, .2); cuac(pw('d1', 'concentro', .75))
    agua('d2'); agua('d3', .035); [tic(e('d2')+.13*i, i % 2, .22) for i in range(int(dur('d2')/.13))]; pop(min(pw('d2', 'minutos', .35), e('d2', .5)), 520, .4)
    T = pw('d3', 'año', .75); clic(e('d3')+.75*(T-e('d3')), .3); pum(e('d3')+.75*(T-e('d3')), .3); camp(T, (72, 76, 79, 84), .3)
    boing(e('c1')+.2, 150, .2); T = pw('c1', 'celular', .7)-.12; ef('ziup', T-.20, tono(300, 1700, .2, 2), .22); clic(T, .6)
    [pop(e('c2')+.18+.17*i, 560+90*(i % 4), .18) for i in range(int((dur('c2')-.2)/.17))]
    T0 = min(pw('c3', 'parpadea', .1)+.42, e('c3', .4)); T0 = e('c3')+min(pw('c3', 'parpadea', .1)-e('c3')+.42, dur('c3')*.4); whoosh(T0-.14, .3, .32, 150, 1200); th = max(pw('c3', 'once', .8)-.10, T0+.45); pum(th, .7); boing(th+.06, 190, .16)
    camp(e('e1')+.1, (64, 67), .16, .12); T = pw('e2', 'miedo', .55); tx = max(pw('e2', 'mal', .9)-.15, T+.5)
    [ef('latido', e('e2')+i/2.2+.05, tono(80, 48, .12, 22), .5) for i in range(int(dur('e2')*2.2))]; whoosh(T-.25, .35, .25); [ef('boli', tx+.13*i, ruido(.11, 1800, 7000), .30) for i in range(2)]
    T = pw('e3', 'siente', .5); pum(T, .25); [gota(T+.25+.17*i, .2) for i in range(6) if T+.25+.17*i < PL['e3']['fin']]
    T = pw('e4', 'salida', .75); [paso_(e('e4')+.17*i, .2) for i in range(int((T-e('e4'))/.17))]; whoosh(T-.15, .3, .25); camp(T, (72, 76, 79, 84), .32)
    pop(e('e5')+.08, 420, .3); camp(e('e5', .42), (67, 72, 76, 79, 84), .4, .06); boing(e('e6')+.10, 330, .16); whoosh(pw('e6', 'descansado', .7)-.12, .4, .22, 200, 1500)
    T = pw('b1', 'tres', .85); [(tic(e('b1')+.25*i, i % 2, .22)) for i in range(int((T-e('b1'))/.25))]; [clic(e('b1', k), .5) for k in (.27, .5)]; ef('timbre', T, (np.sin(2*np.pi*1900*tt(.5))+np.sin(2*np.pi*2350*tt(.5)))*(np.sin(2*np.pi*22*tt(.5)) > 0)*np.exp(-tt(.5)*3), .16)
    boing(e('t1')+.2, 240, .2); pop(pw('t1', 'trampa', .7), 600, .35); T = e('t2')+min(.42, dur('t2')*.25); clic(T, .9); camp(T+.12, (79, 84), .28); [ef('ñam', T+.75+.14*i, ruido(.07, 400, 3000)*np.exp(-tt(.07)*30), .4) for i in range(4) if T+.75+.14*i < PL['t2']['fin']]
    [clic(e('t3')+.10+.26*i, .6) for i in range(int((dur('t3')-.1)/.26))]; [pop(e('t3')+.22+.17*i, 500+60*(i % 6), .14) for i in range(int((dur('t3')-.3)/.17))]
    whoosh(e('m1')+.15, .35, .2, 200, 1500); pop(e('m1')+.55, 300, .3); u = tt(.75); ef('rugido', e('m2')+.18, fil(np.sign(np.sin(2*np.pi*np.cumsum(88-28*u/.75+7*np.sin(2*np.pi*23*u))/SR))+.6*rg.normal(size=len(u)), 'lowpass', 900)*np.sin(np.pi*u/.75)**.6, .40); baja(e('m2')+.02, .6, .2)
    T = pw('s1', 'terminarlo', .8); [ef('crujido', e('s1')+.1+.22*i, ruido(.05, 300, 1500), .16) for i in range(int((T-e('s1'))/.22))]; whoosh(T-.05, .55, .35, 200, 2500); baja(T+.02, .5, .18, 500, 160)
    T = pw('s2', 'dos', .6)-.10; whoosh(T-.3, .3, .25); pum(T, .9); boing(T+.05, 180, .2); [tic(T+.4+.35*i, i % 2, .35) for i in range(6) if T+.4+.35*i < PL['s2']['fin']]
    t1 = e('s3', .70); [clic(e('s3')+.08+(t1-e('s3')-.08)*i/19, .30) for i in range(19)]; camp(t1+.06, (72, 79, 84), .35)
    ta = pw('s4', 'arreglar', .8)-.05-e('s4'); [ef('martillo', e('s4')+.20+.26*i, tono(950, 700, .06, 45)+.3*ruido(.06, 2000, 7000)*np.exp(-tt(.06)*80), .35) for i in range(9) if .20+.26*i < ta]; camp(e('s4')+ta+.05, (76, 79, 84, 88), .36)
    [ef('grillo', e('s5')+.25+.42*j+.055*i, np.sin(2*np.pi*4300*tt(.035))*np.sin(np.pi*tt(.035)/.035), .12) for j in range(int((dur('s5')-.3)/.42)) for i in range(4)]; whoosh(e('s5')+.1, dur('s5')*.8, .10, 200, 1200)
    tl = e('s6')+max(pw('s6', 'otra', .5)-.05-e('s6'), .5); whoosh(tl-.02, .36, .40); u = tt(.36); ef('grito', tl+.04, np.sin(2*np.pi*np.cumsum(1100-600*u/.36+60*np.sin(2*np.pi*14*u))/SR)*np.sin(np.pi*u/.36), .10); pum(tl+.42, .9); ef('zumbido', tl+.80, np.sign(np.sin(2*np.pi*120*tt(.25)))*.5, .10)
    for i, s in enumerate(('comida', 'ducha', 'celular')): T = pw('q1', s, (.4, .6, .85)[i])-.1; whoosh(T-.08, .2, .22); pop(T+.05, 420+120*i, .4); (cuac(T+.12, .22) if i == 1 else clic(T+.12, .4))
    pop(e('q2')+.05, 700, .35); d = dur('q3'); ts = e('q3')+d*.52; [paso_(e('q3')+i/14, .3) for i in range(int(d*.5*14))]; whoosh(e('q3')+.05, d*.35, .28); u = tt(.34); ef('frenazo', ts-.30, np.sin(2*np.pi*np.cumsum(1500+260*np.sin(2*np.pi*31*u)-500*u)/SR)*np.sin(np.pi*u/.34)**.6, .13); boing(ts, 170, .2); [tic(ts+.11*i, i % 2, .28) for i in range(1, int((d*.48-.62)/.11)+1)]; clic(PL['q3']['fin']-.62, .6); camp(PL['q3']['fin']-.60, (72, 76), .22)
if __name__ == '__main__':
    v, _ = sf.read(os.path.join(B, 'voz.wav')); v = np.r_[v, np.zeros(max(0, N-len(v)))][:N]; m = musica(128, ((62, 66, 69, 74), (59, 66, 71, 74), (55, 62, 67, 71), (57, 64, 69, 73)), (78, 81, 86, 81, 83, 86, 83, 78, 79, 83, 86, 88, 85, 81, 76, 81)); efectos()
    act = np.abs(v) > .02*np.abs(v).max(); rv = np.sqrt((v[act]**2).mean()); m *= rv*10**(-20/20)/np.sqrt((m**2).mean()); env = np.convolve(act.astype(float), np.ones(int(.12*SR))/int(.12*SR), 'same')
    s = S*rv*2.6/np.abs(S).max(); s = np.tanh(s/(rv*1.8))*rv*1.8*(1-.45*np.clip(env*2, 0, 1))      # los efectos bajan cuando suena la voz
    g = np.ones(N); at = lambda s, i: next(p for p in W if PL[i]['inicio']-.05 <= p['ini'] < PL[i]['fin'] and s in p['txt'].lower())
    for a, b in ((.10, W[0]['ini']), (at('nada', 'k1')['fin'], PL['k1']['fin']), (at('parpadea', 'c3')['fin'], at('once', 'c3')['ini']), (at('va', 'm1')['fin'], PL['m2']['fin']), (at('no', 's5')['fin'] if any(p['txt'].lower().startswith('no') and PL['s5']['inicio'] < p['ini'] < PL['s5']['fin'] for p in W) else PL['s5']['fin']-.4, PL['s5']['fin'])): g[int(a*SR):int(b*SR)] = 0
    k = int(.03*SR); g = np.convolve(g, np.ones(k)/k, 'same'); s[int(.74*SR):int((W[0]['ini']-.02)*SR)] = 0      # silencio breve antes de la primera frase
    s[:int(.74*SR)] *= 1.7; x = v+m*g+s; sf.write(os.path.join(B, 'mezcla.wav'), x/np.abs(x).max()*.9, SR); q = np.array([t for t, _ in LOG]); print('mezcla', round(D, 2), 's;', len(q), 'efectos; por tramo de 10 s (tipos distintos):', [len({n for t, n in LOG if a <= t < a+10}) for a in range(0, int(D), 10)]); r = lambda y: 20*np.log10(np.sqrt((y[act]**2).mean())/rv); print('bajo la voz: musica %.1f dB, efectos %.1f dB' % (r(m*g), r(s)))
