"""Sonido de "La canción pegada"."""
from sonido_puerta import *
from mezcla import *
def acople(t, d=.5, g=.12): u = tt(d); ef('acople', t, np.sin(2*np.pi*(2350*u+18*np.sin(2*np.pi*9*u)))*np.clip(u/.06, 0, 1)*np.clip((d-u)/.1, 0, 1), g)
def tonada(t, n=6, g=.15, v=.17, m=(72, 76, 79, 76, 81, 79)): [ef('melodía', t+v*i, (np.sign(np.sin(2*np.pi*f_(m[i % len(m)])*tt(v*.9)))*.35+np.sin(2*np.pi*f_(m[i % len(m)])*tt(v*.9)))*np.exp(-tt(v*.9)*7), g) for i in range(n)]
def publico(t, d=.9, g=.24): u = tt(d); ef('público', t, ruido(d, 500, 2600)*np.sin(np.pi*u/d)*(1+.3*np.sin(2*np.pi*7*u)), g)
def efectos():
    e = en
    pum(.05, 1.); rasca(.08); clic(.03, .8); whoosh(0, .1, .3); whoosh(.10, .3, .2); T = pw('a1', 'mi', .33); pum(T-.02, .55); pop(T, 560, .35); T = pw('a1', 'la', .6); pop(T, 640, .35); camp(pw('a1', 'amor', .75), (72, 76, 79, 84), .32); boing(.18, 300, .14)
    T = ini('a2', 'dos'); tictac(e('a2')+.02, 1); pum(T, .7); clic(T, 1.); camp(T+.05, (60, 67), .28); pop(T+.12, 420, .2)
    T = ini('a3', 'concierto'); whoosh(e('a3')+.02, .3, .28); pop(e('a3')+.12, 520, .3); publico(T-.1, 1.0, .30); pum(T, .8); [pum(e('a3')+.40+.36*i, .28) for i in range(2)]
    M, G_ = ini('v1', 'mañana'), ini('v1', 'madruga'); pop(e('v1')+.06, 520, .4); boing(e('v1')+.1, 330, .13); whoosh(M-.15, .2, .22); [ef('despertador', G_+.10*i, tono(1900, 1900, .06, 12), .22) for i in range(5)]; baja(M, .35, .14)
    T, X = ini('v2', 'tiene'), ini('v2', 'micrófono'); pop(e('v2')+.06, 500, .4); whoosh(e('v2'), .25, .22); camp(T-.03, (72, 79), .22); [pum(X+.02+.10*i, .3) for i in range(1)]; acople(X+.12, .6)
    N_, X = ini('r1', 'no'), ini('r1', 'canción'); papel(e('r1')+.03, 2, .3); [pop(N_+.10*i, 480-50*i, .3) for i in range(3)]; cuac(X+.05, .32)
    A, B = ini('r2', 'trozo'), ini('r2', 'repite'); pop(A, 520, .35); tonada(e('r2')+.10, 4, .12); [(rasca(q-.05), pop(q, 600+100*i, .3)) for i, q in enumerate((B, B+.32))]
    V = ini('r3', 'veces'); tictac(e('r3')+.05, max(2, int((V-e('r3')-.05)/.045)), .045, .22); pum(V, 1.); campana(V+.02, .28); baja(V+.15, .4, .18)
    T = ini('p1', 'pega'); whoosh(T-.22, .2, .28); ef('chof', T, fil(ruido(.16, 150, 1800), 'lowpass', 1500)*np.exp(-tt(.16)*22), .7); boing(T+.10, 190, .22); [ef('crujido', T+.28+.12*i, ruido(.04, 300, 1500), .16) for i in range(2)]
    [(whoosh(q-.14, .14, .2), pum(q, .7), camp(q+.02, (72+4*i, 79+2*i), .2)) for i, q in enumerate((ini('p2', 'fácil'), ini('p2', 'repite'), ini('p2', 'oído')))]; pop(e('p2')+.08, 460, .25)
    A, T = ini('p3', 'aburre'), ini('p3', 'play'); tictac(e('p3')+.10, int((A-e('p3'))/.2), .2, .16); baja(e('p3')+.22, .45, .16); whoosh(T-.3, .25, .25); clic(T, 1.2); pum(T, .8); tonada(T+.06, 3, .14, .13)
    T = ini('p4', 'ella'); u = tt(max(.4, T-e('p4')-.3)); ef('suspense', e('p4')+.35, np.sin(2*np.pi*np.cumsum(150+190*(u/u[-1])**2+6*np.sin(2*np.pi*7*u))/SR)*np.clip(u/.1, 0, 1), .20); [latido(e('p4')+.2+.40*i, .4) for i in range(3)]; pop(T+.05, 700, .3); [pop(e('p4')+.15+.18*i, 330, .14) for i in range(3)]
    T = ini('p5', 'volumen'); [ef('volumen', e('p5')+.05+.05*i, tono(420+90*i, 440+90*i, .045, 25), .2) for i in range(max(2, int((T+.05-e('p5'))/.05)))]; pum(T, 1.); publico(T, .8, .3); tonada(T+.03, 5, .20, .12); acople(T+.35, .3, .07)
    T, X = ini('q1', 'mastica'), ini('q1', 'chicle'); pop(e('q1')+.06, 480, .35); camp(T-.10, (72, 76, 79), .28); whoosh(X+.02, .4, .2, 900, 2600); pop(X+.42, 320, .4); [ef('masticar', X+.55+.12*i, ruido(.05, 300, 1400)*np.exp(-tt(.05)*50), .24) for i in range(3)]
    T, X = ini('q2', 'estudiado'), ini('q2', 'boca'); [ef('masticar', e('q2')+.05+.16*i, ruido(.05, 300, 1400)*np.exp(-tt(.05)*50), .20) for i in range(4)]; pum(T, .6); camp(T+.03, (72, 79), .2); P_ = fp('q2')-.24; u = tt(P_-X+.20); ef('globo', X-.20, np.sin(2*np.pi*np.cumsum(260+420*(u/u[-1])**1.5)/SR)*np.clip(u/.08, 0, 1)*.8, .17); pum(P_, .8); pop(P_, 900, .6)
    T, X = ini('q3', 'cuesta'), ini('q3', 'cantar'); tonada(e('q3')+.03, 2, .15, .14); ef('chof', T-.05, fil(ruido(.14, 150, 1800), 'lowpass', 1500)*np.exp(-tt(.14)*22), .6); u = tt(.75); ef('mmmf', X-.08, fil(np.sign(np.sin(2*np.pi*np.cumsum(150+30*np.sin(2*np.pi*5*u))/SR)), 'lowpass', 420)*np.sin(np.pi*u/.75), .28); boing(X+.3, 170, .14)
    T, X = ini('q4', 'entera'), ini('q4', 'final'); pasos(e('q4')+.05, X, .39/2, .26); tonada(e('q4')+.10, int((X-e('q4')-.1)/.22), .10, .22); camp(X, (72, 76, 79, 84), .36); pop(X+.03, 640, .3); whoosh(e('q4'), .25, .2)
    T = ini('q5', 'funciona'); aplausos(T-.1, .9, .28); pop(T-.05, 560, .4); [pum(e('q5')+.10+.39*i, .3) for i in range(3)]; camp(T, (76, 83), .24); whoosh(e('q5'), .2, .2)
    T = ini('s1', 'silencio'); [ef('masticar', e('s1')+.12+.17*i, ruido(.05, 300, 1400)*np.exp(-tt(.05)*50), .26) for i in range(int((T-e('s1')-.3)/.17))]; pop(T-.10, 300, .3); grillo(T+.95, 5, .12)
    [ef('ronquido', e('s2')+q, fil(np.sign(np.sin(2*np.pi*62*tt(.42))), 'lowpass', 380)*np.sin(np.pi*tt(.42)/.42), .12) for q in (.15,)]
    T = ini('z1', 'tú'); pop(e('z1')+.06, 520, .4); whoosh(T-.16, .18, .25); pum(T, .55); camp(T, (76, 81), .25); boing(e('z1')+.25, 330, .12)
    A, B, X = ini('z2', 'escríbela'), ini('z2', 'pegamos'), ini('z2', 'todos'); [pop(q, 560+90*i, .38) for i, q in enumerate((A+.10, A+.42, B-.05, X-.10))]; boing(B+.02, 300, .16); tonada(B+.05, 4, .13, .13); camp(X, (72, 79, 84), .28); teclas(A+.15, .55, .18)
    T = ini('z3', 'apaga'); tonada(e('z3'), 2, .10, .14); clic(T+.10, 1.3); u = tt(.35); ef('apagón', T+.12, np.sin(2*np.pi*np.cumsum(420-360*u/.35)/SR)*(1-u/.35), .24); grillo(fin('z3', 'micrófono')+.25, 5, .13)
    T = ini('z4', 'encender'); clic(T+.05, 1.4); pop(T+.10, 760, .3)
if __name__ == '__main__':
    LOG.clear(); efectos(); s = ini('s1', 'silencio'); mezcla(((0, 'A'), (en('r1'), 'A'), (en('p1'), 'B'), (en('p4'), 'T'), (en('q1'), 'C'), (en('z1'), 'A')), 124, silencio=((fin('s1', 'silencio')+.08, fin('s1', 'silencio')+.34), (fin('z3', 'micrófono')+.02, fin('z3', 'micrófono')+.24), (fp('z4')-.12, fp('z4')-.02)), mudo=((0, .10), (ini('q2', 'ocupada'), fp('q2')), (s-.05, fp('s2')), (ini('z3', 'apaga')+.10, fp('z4'))))
