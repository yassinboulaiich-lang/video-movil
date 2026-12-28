"""Sonido de "¿Ganaste la discusión?": musica y efectos por codigo, con los mismos tiempos que la imagen."""
import sonido_cinco as SC
from sonido_cinco import *
def campana(t, g=.5, n=1):
    """campana de boxeo"""
    for k in range(n): u = tt(.9); ef('campana de boxeo', t+.17*k, sum(a*np.sin(2*np.pi*f*u)*np.exp(-u*d) for f, a, d in ((830, 1., 5), (1245, .6, 7), (2010, .5, 9), (2790, .35, 13)))+.5*np.r_[ruido(.02, 1500, 8000), np.zeros(len(u)-int(.02*SR))], g*.6)
def aplausos(t, d, g=.35):
    r = np.random.default_rng(5); x = np.zeros(int(d*SR)+4000); n = int(d*95)
    for _ in range(n):
        i = int(r.uniform(0, d*.97)*SR); q = ruido(.022, r.uniform(700, 1300), r.uniform(2600, 5200))*np.exp(-tt(.022)*170); x[i:i+len(q)] += q*r.uniform(.4, 1.)
    x = x[:int(d*SR)]; u = tt(d)[:len(x)]; ef('aplausos', t, x*np.minimum(1, u/.08)*np.clip((d-u)/.25, 0, 1), g)
def latido(t, g=.8): ef('latido', t, tono(82, 46, .13, 20), g); pon(S, tono(70, 42, .12, 24), t+.13, g*.7)
def splash(t, g=.6, d=.5): u = tt(d); ef('salpicon', t, (ruido(d, 500, 7500)*np.exp(-u*9)+.6*ruido(d, 200, 1200)*np.exp(-u*14))*np.minimum(1, u/.008), g); [gota(t+.12+.06*i, .16) for i in range(4)]
def sube_(t, a, b, d=.25, g=.22): u = tt(d); ef('barra', t, np.sign(np.sin(2*np.pi*np.cumsum(a*(b/a)**(u/d))/SR))*.5*np.sin(np.pi*u/d)**.4, g)
def confe(t, g=.45): ef('confeti', t, tono(300, 90, .12, 25)+.7*ruido(.12, 800, 6000)*np.exp(-tt(.12)*30), g); [pon(S, ruido(.03, 3000, 9000)*np.exp(-tt(.03)*90), t+.12+.05*i, .10) for i in range(9)]
def vapor_(t, d=.5, g=.16): u = tt(d); ef('vapor', t, ruido(d, 2500, 9000)*np.sin(np.pi*u/d)**.7, g)
def llanto(t, d, g=.15): u = tt(d); f = 620-120*u/d+45*np.sin(2*np.pi*6.5*u); ef('llanto', t, fil(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)), 'bandpass', (500, 2400))*np.sin(np.pi*u/d)**.4*(.7+.3*np.sin(2*np.pi*6.5*u)), g)
def rie(t, g=.18): [ef('risa', t+.09*i, tono(620-30*i, 480-30*i, .06, 12), g) for i in range(5)]
def efectos():
    e = en; r = lambda i, s, k: pw(i, s, k)-e(i)
    pum(.02, 1.); rasca(.03); splash(.07, .75); whoosh(0, .16, .35); pum(pw('a1', 'decir', .6), .55); agua('a1', .035)
    [ef('grillo', e('a2')+.32+.30*j+.055*i, np.sin(2*np.pi*4300*tt(.035))*np.sin(np.pi*tt(.035)/.035), .16) for j in range(2) for i in range(4)]; gota(pw('a2', 'ducha', .7)+.04, .5); whoosh(e('a2')+.02, .4, .16, 200, 1500)
    [pop(e('a3')+.12+.11*i, 260+40*(i % 3), .14) for i in range(4)]; T = pw('a3', 'champú', .55); pop(T, 620, .45); boing(T+.05, 330, .14)
    whoosh(e('v1')-.10, .28, .3); pop(e('v1')+.10, 520, .45); T = pw('v2', 'bueno', .5); vapor_(T-.05, .5, .22); [clic(e('v2')+.15+.16*i, .16) for i in range(4)]; T = pw('v2', 'quieras', .68); u = tt(.5); ef('desinfle', T+.1, np.sin(2*np.pi*np.cumsum(330-150*u/.5)/SR)*np.exp(-u*3), .22)
    whoosh(e('r1')-.02, .3, .3); agua('r1', .04); tp = pw('r1', 'perfecta', .68); [tic(e('r1')+.12*i, i % 2, .24) for i in range(int((tp-.3-e('r1'))/.12))]; pop(pw('r1', 'nueve', .2)-.05, 480, .35); baja(e('r1')+.1, .5, .12, 200, 420); camp(tp, (84, 88, 91), .42, .04)
    for q, k in (('pruebas', .06), ('fechas', .4), ('capturas', .7)): T = pw('r2', q, k)-.04; whoosh(T-.15, .18, .2); pum(T, .8); boing(T+.04, 200, .12)
    campana(e('g1')+.02, .55, 2); pum(e('g1')+.54, .8); whoosh(e('g1')+.42, .2, .3); [pop(e('g1')+.1+.13*i, 500+90*i, .14) for i in range(6)]
    pum(e('g2')+.06, .7); whoosh(e('g2'), .2, .3); pop(e('g2')+.36, 300, .3); T = pw('g2', 'sin', .45); baja(T, .55, .22); clic(T+.66, .8); boing(T+.68, 160, .2)
    aplausos(e('g3')-.05, dur('g3')+.35, .55); confe(e('g3')+.02); camp(e('g3')+.3, (72, 76, 79), .22)
    llanto(e('g4')+.05, dur('g4')+pw('g5', 'ahí', .4)-e('g5')-.15, .15); [gota(e('g4')+.15+.16*i, .16) for i in range(9)]; pop(e('g5')+.42, 420, .3); T = pw('g5', 'ahí', .4); rie_ = boing(T+.30, 260, .16)
    boing(e('c1')+.04, 300, .2); camp(e('c1')+.30, (76, 79, 84, 88), .32); [pop(e('c1')+.45+.17*i, 600+80*(i % 3), .12) for i in range(5)]
    T = pw('c2', 'vez', .1)+.05; clic(T, 1.); ef('claqueta', T, tono(1200, 700, .05, 60)+.8*ruido(.05, 1500, 8000)*np.exp(-tt(.05)*90), .6); T = pw('c2', 'dramático', .5); pum(T-.02, .8); [ef('orquesta', T+dt_, sum(np.sign(np.sin(2*np.pi*f_(m)*tt(d_))) for m in (50, 53, 57, 62))*.25*np.exp(-tt(d_)*k)*np.minimum(1, tt(d_)/.01), .30) for dt_, d_, k in ((0, .16, 9), (.20, .9, 3))]; vapor_(T, 1., .10)
    pop(pw('p1', 'haces', .4), 520, .4); gota(e('p1')+.1, .2); boing(pw('p1', 'haces', .4)+.03, 380, .14)
    to, tc = pw('p2', 'odia', .3), pw('p2', 'sin', .6); te = tc+.62; [ef('crujido', e('p2')+.05+.13*i, ruido(.05, 300, 1500), .22) for i in range(4)]; boing(to, 190, .35, .6); [pop(to+.05+.05*i, 420+70*i, .18) for i in range(4)]; pum(tc, .8); clic(tc, .5); [ef('crujido', tc+.25+.08*i, ruido(.04, 300, 1500), .2) for i in range(4)]; boing(te, 210, .4, .6); [pop(te+.05+.05*i, 480+70*i, .18) for i in range(4)]
    t1, t2, t3 = pw('p3', 'escena', .2), pw('p3', 'pudiera', .45), pw('p3', 'final', .75); pon(S, ruido(dur('p3'), 1200, 4000)*(.5+.5*np.sign(np.sin(2*np.pi*13*tt(dur('p3'))))), e('p3'), .05); clic(t1, .7); clic(t3-.12, .7)
    for a, d in ((t1, t2-t1), (t3-.05, .3)): u = tt(max(d, .1)); ef('rebobinar', a, np.sin(2*np.pi*np.cumsum(700+900*u/u[-1]+260*np.sin(2*np.pi*17*u))/SR)*np.sin(np.pi*u/u[-1])**.5, .13)
    camp(t2+.02, (79, 84), .25); [pop(e('p4')+.1+.3*i, 200, .3) for i in range(2)]; whoosh(e('p5')+.2, .2, .3); whoosh(pw('p5', 'no', .4)-.1, .2, .3); pum(e('p5')+.30, .3); pum(pw('p5', 'no', .4)-.03, .3); T = pw('p5', 'callado', .65); camp(T+.05, (72, 76, 79, 84), .32); cuac(T+.22, .28); confe(T+.05, .3)
    ts = pw('k1', 'serio', .77)-.05; whoosh(e('k1')+.05, .3, .15); clic(ts, .9); rie(e('k1')+.95, .2); u = tt(PL['k1']['fin']-ts); ef('sirena', ts, np.sin(2*np.pi*np.cumsum(np.where((u*4.5) % 1 < .5, 880, 660))/SR), .16); pum(ts, .4); [clic(ts+.05+.07*i, .16) for i in range(6)]
    sube_(e('k2')+.10, 160, 420, .45); vapor_(e('k2')+.1, .6, .22); u = tt(.5); ef('grunido', e('k2')+.2, fil(np.sign(np.sin(2*np.pi*np.cumsum(95+12*np.sin(2*np.pi*21*u))/SR)), 'lowpass', 700)*np.sin(np.pi*u/.5), .25)
    [latido(e('k3')+.06+.30*i, .9) for i in range(int((dur('k3')-.06)/.30))]; sube_(e('k3')+.3, 300, 520, .5, .14)
    camp(e('k4')+.05, (67, 71, 74, 79), .22, .18); [ef('tintineo', e('k4')+.30+.75*i, (np.sin(2*np.pi*2300*tt(.35))+.5*np.sin(2*np.pi*6233*tt(.35)))*np.exp(-tt(.35)*16), .12) for i in range(3)]; [ef('nam', PL['k4']['fin']-.95+.16*i, ruido(.07, 400, 3000)*np.exp(-tt(.07)*30), .25) for i in range(4)]
    i = 'k5'; tr, tf = pw(i, 'repites', .28), pw(i, 'enfadas', .6); T = [pw(i, 'más', .1), tr, tf-.31, tf]; te = tf+.35; whoosh(e(i), .2, .25); [sube_(q, 220+110*j, 330+130*j, .22, .24) for j, q in enumerate(T)]; vapor_(tr, te-tr, .22); [latido(q, .55) for q in T]; pum(te, 1.1); splash(te, .7, .7); rompe(te+.03)
    boing(e('q1')+.08, 280, .2); pop(e('q1')+.08, 420, .3); T = pw('q2', 'molestó', .68)+.18; [ef('lapiz', e('q2')+.22+.09*k, ruido(.06, 1800, 6500)*np.sin(np.pi*tt(.06)/.06), .14) for k in range(int((T-e('q2')-.22)/.09))]; camp(T+.03, (76, 83), .32); whoosh(e('q2'), .3, .18)
    for q, k, fr in (('hablarlo', .4, 480), ('soltarlo', .64, 620)): T = pw('q3', q, k)-.05; whoosh(T-.12, .2, .22); pop(T+.02, fr, .45); boing(T+.05, fr*.6, .10)
    T = pw('q4', 'calma', .66); ef('brindis', T+.08, (np.sin(2*np.pi*2100*tt(.5))+.5*np.sin(2*np.pi*3350*tt(.5)))*np.exp(-tt(.5)*9), .22); [pop(T+.08+.09*k, 560+80*k, .16) for k in range(3)]; whoosh(e('q4'), .3, .14); camp(T+.2, (72, 79), .18)
    T = pw('q5', 'levántate', .13); boing(T, 300, .25); whoosh(T-.05, .25, .25); [tic(T+.30+.09*k, k % 2, .22) for k in range(int((PL['q5']['fin']-T-.45)/.09))]; [pop(pw('q5', 'ocupe', .55)-.35+.16*k, 420+90*k, .25) for k in range(3)]
    u = tt(.6); [ef('chirrido', e('z1')+.1+.92*k, np.sin(2*np.pi*np.cumsum(620+90*np.sin(2*np.pi*1.7*u))/SR)*np.sin(np.pi*u/.6)**2, .05) for k in range(3)]; pum(pw('z1', 'confiesa', .06), .5); T = pw('z1', 'quién', .28); whoosh(T-.12, .25, .3); pum(T, .7); rie(pw('z1', 'sin', .6)+.15); rie(e('z2')+.28, .22); pop(e('z2')+.28, 520, .3); agua('z2', .03)
    T = pw('z3', 'nada', .27); ef('cremallera', T+.20, ruido(.22, 1500, 8000)*(np.sign(np.sin(2*np.pi*np.cumsum(60+160*tt(.22)/.22)/SR)) > 0), .32)
if __name__ == '__main__':
    v, _ = sf.read(os.path.join(B, 'voz.wav')); v = np.r_[v, np.zeros(max(0, N-len(v)))][:N]; m = musica(132, ((60, 65, 69, 72), (62, 65, 70, 74), (58, 62, 65, 70), (60, 64, 67, 70)), (77, 81, 84, 81, 82, 86, 82, 77, 79, 82, 86, 84, 82, 79, 76, 79)); efectos()
    act = np.abs(v) > .02*np.abs(v).max(); rv = np.sqrt((v[act]**2).mean()); m *= rv*10**(-20/20)/np.sqrt((m**2).mean()); env = np.convolve(act.astype(float), np.ones(int(.12*SR))/int(.12*SR), 'same')
    s = S*rv*2.6/np.abs(S).max(); s = np.tanh(s/(rv*1.8))*rv*1.8*(1-.45*np.clip(env*2, 0, 1)); g = np.ones(N); gs = np.ones(N); at = lambda q, i: next(p for p in W if PL[i]['inicio']-.05 <= p['ini'] < PL[i]['fin'] and q in p['txt'].lower())
    # silencio total: en "Vale" y antes del final; solo musica fuera: en los remates
    for a, b in ((at('contestó', 'v3')['fin'], PL['v3']['fin']-.03), (at('nada', 'z3')['fin']+.50, PL['z3']['fin']-.02)): g[int(a*SR):int(b*SR)] = 0; gs[int(a*SR):int(b*SR)] = 0
    for a, b in ((0, PL['a1']['fin']+.95), (at('ex', 'g5')['fin'], PL['g5']['fin']), (at('haces', 'p1')['fin'], PL['p1']['fin']), (at('enfadas', 'k5')['fin'], PL['k5']['fin'])): g[int(a*SR):int(b*SR)] = 0
    k = int(.03*SR); K = np.ones(k)/k; g = np.convolve(g, K, 'same'); gs = np.convolve(gs, K, 'same'); s *= gs; s[:int(.30*SR)] *= 1.8; x = v+m*g+s; sf.write(os.path.join(B, 'mezcla.wav'), x/np.abs(x).max()*.9, SR); print('mezcla', round(D, 2), 's;', len(LOG), 'efectos; tipos distintos por tramo de 10 s:', [len({n for t, n in LOG if a <= t < a+10}) for a in range(0, int(D), 10)]); q = lambda y: 20*np.log10(np.sqrt((y[act]**2).mean())/rv); print('bajo la voz: musica %.1f dB, efectos %.1f dB' % (q(m*g), q(s)))
