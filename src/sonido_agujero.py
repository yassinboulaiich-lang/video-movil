"""Sonido de "Tienes un agujero": casi silencio en el truco, melodia cuando empieza la chapuza."""
from sonido_gratis import *
from sonido_silencio import soplo
def aire_(t, d, g=.07): u = tt(d); ef('aire', t, ruido(d, 90, 420)*np.clip(u/.3, 0, 1)*np.clip((d-u)/.3, 0, 1)*(1+.3*np.sin(2*np.pi*.35*u)), g)
def nota(t, m, g=.3, d=1.6): u = tt(d); ef('piano', t, sum(np.sin(2*np.pi*f_(m)*k*u*(1+.0004*k*k))*np.exp(-u*(2.2+1.3*k))/k**1.2 for k in range(1, 7)), g)
def cruje(t, d=.35, g=.16): u = tt(d); ef('crujido', t, fil(np.sign(np.sin(2*np.pi*np.cumsum(70+60*u/d+18*np.sin(2*np.pi*7*u))/SR)), 'bandpass', (350, 2400))*np.sin(np.pi*u/d), g)
def rasga(t, d=.22, g=.4): u = tt(d); ef('papel', t, ruido(d, 1200, 8000)*np.sin(np.pi*u/d)**.6*(.5+.5*rg.uniform(size=len(u))), g)
def brochazo(t, d=.28, g=.3): u = tt(d); ef('brocha', t, ruido(d, 500, 3800)*np.sin(np.pi*u/d)**1.4, g)
def efectos():
    e = en; A = ini('a1', 'agujero'); M = ini('a1', 'mismo'); aire_(0, fp('a1'), .09); cruje(.02, .30, .2); rasga(A-.06, .25, .5); pum(A, .7); pop(A+.10, 420, .4); pop(M, 700, .28); gota(M+.12, .16)
    X = ini('b1', 'izquierdo'); whoosh(X-.25, .24, .26); pop(X+.02, 300, .36); P = ini('b2', 'palmo'); whoosh(P-.30, .30, .3); camp(P, (84,), .18)
    C_, T, Y = ini('b3', 'cruz'), ini('b3', 'despacio'), ini('b3', 'ya '.strip()); camp(C_, (88,), .26); [pop(ini('b3', 'arriba')-.25+.18*i, 480+60*i, .22) for i in range(4)]; aire_(T, Y-T+.8, .05)
    [ef('reloj', q, tono(1500 if i % 2 else 1150, 900, .03, 90), .15) for i, q in enumerate(np.arange(T+.62, Y-.05, .46))]; nota(ini('b3', 'está')+.24, 45, .34)
    S_ = ini('c1', 'saludando'); pop(e('c1')+.02, 560, .34); camp(e('c1')+.04, (79, 83), .22); baja(S_+.1, .6, .14)
    K = ini('d1', 'cable'); whoosh(e('d1')-.15, .4, .4, 120, 1500); aire_(e('d1'), fp('d3')-e('d1'), .10); [ef('pulso', q, tono(92, 58, .16, 16), .34) for q in np.arange(e('d1')+.1, e('d2'), .62)]; [ef('chispa', q, tono(2400, 3300, .04, 50), .08) for q in np.arange(K, fp('d1'), .17)]; nota(ini('d1', 'nada'), 41, .3)
    Q, L_ = ini('d2', 'caben'), ini('d2', 'llenas'); dt = (L_-.15-Q)/9; [(ef('luna', Q+dt*i, tono(190+14*i, 110, .12, 20), .6), ef('luna', Q+dt*i, ruido(.05, 300, 1800)*np.exp(-tt(.05)*60), .22)) for i in range(9)]; camp(L_+.02, (77, 81, 84), .2, .05)
    G = ini('d3', 'alguien'); [ef('paso', q, ruido(.06, 90, 500)*np.exp(-tt(.06)*50), .34) for q in np.arange(e('d3')+.08, G, .28)]; [ef('cubo', q, tono(900, 820, .07, 30), .08) for q in np.arange(e('d3')+.2, G, .56)]; pum(G+.05, .4); cuac(ini('d3', 'tapando')+.25, .18)
    a, b = ini('e1', 'pared'), ini('e1', 'más'); [(brochazo(q-.14, .26, .32), rasga(q-.02, .16, .24), pum(q+.12, .45)) for q in (a-.02, b-.25, b+.18)]; pop(b+.52, 260, .3)
    R_, I = ini('f1', 'alrededor'), ini('f1', 'inventa'); [pop(R_-.35+.32*i, 620-120*i, .24) for i in range(2)]; camp(I, (76, 80, 83), .26, .05)
    N_, P, E_ = ini('f2', 'negro'), ini('f2', 'papel'), ini('f2', 'él'); rasga(e('f2')+.12, .22, .34); pum(N_, .5); rasga(P-.10, .22, .46); pum(P+.1, .6); brochazo(P+.22, .2, .24); pop(E_-.45, 520, .36); camp(E_-.05, (79, 84), .24)
    aire_(e('f3'), fp('f4')-e('f3')); cruje(ini('f3', 'delante')-.15, .25, .1); nota(ini('f4', 'viendo')-.15, 44, .3); nota(ini('f4', 'contando')+.05, 39, .3)
    rasga(e('g1')+.02, .40, .5); boing(ini('g1', 'nota')+.25, 320, .14); camp(ini('g1', 'nota')+.38, (88, 91), .2)
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos(); T = ini('b3', 'despacio')
    mezcla(((0, 'B'), (en('b1'), 'B'), (en('c1'), 'A'), (en('d1'), 'B'), (en('d3'), 'A'), (en('f3'), 'B'), (en('g1'), 'A')), 112, mudo=((0, en('b1')), (T-.1, en('c1')), (en('f3')-.1, en('g1')+.15)), voz=-19)
