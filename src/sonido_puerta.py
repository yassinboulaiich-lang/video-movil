"""Sonido de "¿A qué venía yo?"."""
from sonido_punto import *
from mezcla import *
def portazo(t, g=.9): pum(t, g); ef('puerta', t+.01, ruido(.10, 200, 2200)*np.exp(-tt(.10)*40), .35)
def chirr(t, d=.3, g=.13): u = tt(d); ef('bisagra', t, fil(np.sign(np.sin(2*np.pi*np.cumsum(420+260*u/d+50*np.sin(2*np.pi*13*u))/SR)), 'bandpass', (500, 3000))*np.sin(np.pi*u/d), g)
def tijera(t, n=2, g=.22, v=.13): [(ef('tijeras', t+v*i, ruido(.05, 3500, 9500)*np.exp(-tt(.05)*60), g), ef('tijeras', t+v*i+.05, np.sin(2*np.pi*4200*tt(.08))*np.exp(-tt(.08)*45), g*.6)) for i in range(n)]
def cajon(t, g=.4): ef('cajon', t, ruido(.22, 200, 1600)*np.sin(np.pi*tt(.22)/.22), g); pum(t+.20, .5)
def grillo(t, n=5, g=.15): [ef('grillo', t+.055*i+.12*(i//3), np.sin(2*np.pi*4300*tt(.035))*np.sin(np.pi*tt(.035)/.035), g) for i in range(n)]
def papel(t, n=3, g=.26, v=.11): [ef('hojas', t+v*i, ruido(.07, 1500, 7000)*np.exp(-tt(.07)*35), g) for i in range(n)]
def pasos(t, t2, v=.14, g=.34): [paso_(t+v*i, g) for i in range(max(0, int((t2-t)/v)))]
def tictac(t, n, v=.18, g=.2): [ef('tictac', t+v*i, tono(1500 if i % 2 else 1100, 900, .03, 90), g) for i in range(n)]
def rebob(t, d, g=.16): u = tt(d); ef('rebobinar', t, np.sin(2*np.pi*np.cumsum(700+900*u/d+260*np.sin(2*np.pi*17*u))/SR)*np.clip(u/.03, 0, 1)*np.clip((d-u)/.05, 0, 1), g)
def efectos():
    e = en
    portazo(.08, 1.); rasca(.14); whoosh(0, .10, .35); boing(.22, 230, .18); pop(.10, 520, .35)
    [pop(e('a2')+q, 440+90*i, .28) for i, q in enumerate((.15, .50))]; T = ini('a2', 'pie'); pop(T, 640, .35); [paso_(T+q, .3) for q in (0, .1)]
    T = pw('a3', 'contestar', .75); ef('zumbido', e('a3')+.05, np.sin(2*np.pi*100*tt(1.6))*np.sin(np.pi*tt(1.6)/1.6), .12); chirr(e('a3')+.55, .3, .08); pop(T-.35, 360, .35); grillo(T, 6)
    whoosh(e('v1')-.08, .22, .28); pop(e('v1')+.08, 520, .4); boing(e('v1')+.12, 320, .14)
    T = ini('v2', 'misión'); S_ = ini('v2', 'segundos'); tictac(e('v2')+.08, int((S_+.3-e('v2'))/.14), .14); whoosh(S_+.32, .25, .2); camp(T-.03, (72, 79, 84), .34); pop(T, 700, .3)
    for q, T in (('v3', ini('v3', 'decisión')), ('z4', ini('z4', 'decisión'))): whoosh(e(q)+.03, .3, .32); pum(e(q)+.34, .7); camp(T-.03, (67, 72, 76), .32); tijera(T+.2, 2)
    X, A = ini('v4', 'puerta')+.12, ini('v4', 'acabó'); chirr(e('v4'), .2); pasos(e('v4')+.05, X-.05); pum(X, 1.); campana(X+.02, .22); [pum(X+.55+.16*i, .3) for i in range(2)]; pop(A, 380, .35); baja(A+.2, .4, .2)
    ef('viento', e('v5')+.05, ruido(.95, 300, 1100)*np.sin(np.pi*tt(.95)/.95)*(1+.4*np.sin(2*np.pi*2.2*tt(.95))), .34); [pop(e('v5')+.2+.4*i, 200, .10) for i in range(2)]
    T = ini('b1', 'no'); cajon(e('b1')+.05); pop(e('b1')+.30, 460, .3); cuac(T+.05, .36)
    T = ini('b2', 'tampoco'); cajon(e('b2')+.05); u = tt(.45); ef('ronquido', e('b2')+.40, fil(np.sign(np.sin(2*np.pi*70*u)), 'lowpass', 500)*np.sin(np.pi*u/.45), .2); pop(T, 340, .4)
    T, X = ini('b3', 'aceituna'), ini('b3', 'disimular'); pop(T, 700, .3); whoosh(T, .45, .14, 900, 2600); pop(T+.48, 300, .45); [ef('mordisco', T+.52+.11*i, ruido(.04, 400, 2600)*np.exp(-tt(.04)*70), .25) for i in range(2)]; [ef('silbido', X+q, tono(a, b, .18, 4), .13) for q, a, b in ((0, 1300, 1700), (.24, 1700, 1250))]
    T, X = ini('b4', 'quién'), ini('b4', 'vive'); pum(T-.05, .55); boing(T, 260, .16); [pop(T+.12*i, 420+60*i, .2) for i in range(4)]; grillo(fin('b4', 'solo'), 6)
    T = ini('c1', 'aquí'); papel(e('c1')+.08, int((T-e('c1')-.2)/.10), .24, .10); pop(T-.05, 520, .4); camp(T, (72, 76), .22)
    whoosh(e('c2')+.12, .25, .3); papel(e('c2')+.15, 1, .4); cuac(ini('c2', 'qué'), .36)
    V, T = ini('p1', 'viejo'), ini('p1', 'tranquilo'); chan(V-.08, .22); [ef('crujido', V+.15+.14*i, ruido(.04, 300, 1500), .18) for i in range(3)]; ef('rasgar', T, ruido(.16, 1500, 9000)*np.clip(1-tt(.16)/.16, 0, 1), .45); pop(T+.08, 620, .35)
    T = ini('p2', 'efecto'); [pum(e('p2')+.10+.15*i, .45) for i in range(2)]; whoosh(T-.16, .15, .25); pum(T, 1.); chirr(T+.04, .28); camp(T+.12, (67, 74), .25)
    S_, R_ = ini('p3', 'escenas'), ini('p3', 'serie'); [(clic(q, .9), whoosh(q+.02, .25, .28)) for q in (S_-.02, R_-.12)]; clic(e('p3')+.60, .9); u = tt(.55); ef('proyector', e('p3')+.05, ruido(.55, 1200, 5000)*(np.sin(2*np.pi*24*u) > .5), .10); pop(e('p3')+.55, 520, .3)
    P_, K = ini('p4', 'puerta'), pw('p4', 'capítulo', .9); chirr(e('p4')+.15, .3); pasos(P_-.35, P_+.4, .16); whoosh(K-.2, .2, .28); clic(K-.05, 1.); camp(K, (74, 79, 83), .3); pop(K, 460, .3)
    T = ini('p5', 'archiva'); cajon(e('p5')+.02, .3); whoosh(e('p5')+.30, .3, .25); pum(T+.12, 1.); campana(T+.14, .12)
    T = ini('p6', 'misión'); pop(e('p6')+.7, 240, .3); baja(T, .5, .28); pop(T-.1, 300, .3); ef('viento', e('p6')+.1, ruido(.6, 300, 1100)*np.sin(np.pi*tt(.6)/.6), .16)
    whoosh(e('e1')+.12, .18, .22); pum(e('e1')+.32, .95); camp(e('e1')+.42, (72, 79), .24); papel(e('e1')+.05, 1)
    M, T = ini('e2', 'mil'), ini('e2', 'cabeza'); [pum(q, .45) for q in (e('e2')+.12, M-.25, M+.05, M+.35)]; [ef('despertador', e('e2')+.40+.12*i, tono(1900, 1900, .06, 12), .16) for i in range(5)]; cuac(M+.40, .3); pum(T+.1, .9); [pum(T+.22+.10*i, .5) for i in range(4)]; ef('platos', T+.15, ruido(.5, 2500, 9000)*np.exp(-tt(.5)*8), .25)
    V, L = ini('q1', 'voz'), ini('q1', 'levantarte'); pop(e('q1')+.06, 480, .35); camp(V-.05, (72, 76, 79), .3); ef('pitido', V+.10, tono(1500, 2300, .16, 6), .12); boing(L, 320, .16); pop(L+.35, 420, .25)
    T = ini('q2', 'tijeras'); ef('pitido', e('q2')+.02, tono(1300, 2100, .14, 6), .14); pum(e('q2')+.05, .5); tijera(T, 4); pop(T, 640, .3)
    pop(e('q3')+.25, 330, .35); grillo(ini('q3', 'raro')+.05, 5); boing(e('q3')+.3, 210, .12)
    T = ini('q4', 'llegas'); camp(T, (72, 76, 79, 84), .36); confe(T); aplausos(T+.1, .8, .28); tijera(ini('q4', 'tijeras'), 2)
    T = ini('q5', 'vuelve'); pop(e('q5')+.15, 420, .35); cuac(e('q5')+.55, .24); rebob(T, .9); pasos(T+.08, fp('q5')-.05, .13, .25); clic(T, .7); chirr(T+.05, .2)
    T = ini('q6', 'sentada'); [ef('tarareo', e('q6')+.25+.22*i, np.sin(2*np.pi*f_(m)*tt(.18))*np.sin(np.pi*tt(.18)/.18), .14) for i, m in enumerate((79, 83, 81, 84))]; camp(T-.1, (79, 84), .3); pop(T-.05, 760, .35); [pop(T+.15+.12*i, 900, .14) for i in range(2)]
    [pop(pw('z1', q, k)-.04, 480+130*i, .4) for i, (q, k) in enumerate((('qué', .3), ('buscar', .5), ('tú', .75)))]; whoosh(e('z1')+.02, .25, .2); camp(pw('z1', 'tú', .75), (76, 81), .22)
    T = ini('z2', 'sienta'); pasos(e('z2'), T-.2, .16); ef('sofa', T, ruido(.25, 80, 700)*np.exp(-tt(.25)*14), .5); boing(T+.03, 200, .18); pop(T+.32, 680, .25)
    T = e('z3'); pop(T+.05, 760, .45); camp(T+.06, (72, 76, 79, 84, 88), .38); pum(T+.10, .7); tijera(T+.25, 3); whoosh(T, .2, .2)
    T = e('z5'); portazo(T+.22, .9); chirr(T+.12, .12); pasos(T+.25, fp('z5')-.05, .13)
if __name__ == '__main__':
    LOG.clear(); efectos(); mezcla(((0, 'A'), (en('c1'), 'B'), (en('p1'), 'A'), (en('p2'), 'B'), (en('p5'), 'T'), (en('e1'), 'A'), (en('q1'), 'C'), (en('z1'), 'A')), 118, silencio=((en('v5')+.0, en('v5')+.10), (fin('b4', 'solo')+.02, fin('b4', 'solo')+.22), (fp('z5')-.16, fp('z5')-.02)), mudo=((0, fp('a1')+.05), (en('v5')-.05, fp('v5')), (fin('b4', 'solo'), fp('b4')), (ini('q3', 'raro'), fp('q3')), (en('z5'), fp('z5'))))
