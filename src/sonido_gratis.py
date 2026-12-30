"""Sonido de "La trampa de gratis": voz, musica por partes y efectos."""
from sonido_movil import *
def caja_reg(t, g=.4): ef('caja', t, ruido(.05, 1500, 7000)*np.exp(-tt(.05)*60), g*.7); camp(t+.07, (88, 95), g, .03)
def trasto(t, n=5, g=.3, paso=.07):
    """cosas que caen en un cajon de madera"""
    r = np.random.default_rng(int(t*100)); [ef('trasto', t+paso*i+.02*r.uniform(), ruido(.09, 200+500*r.uniform(), 1400+2600*r.uniform())*np.exp(-tt(.09)*42), g*(.7+.5*r.uniform())) for i in range(n)]
def desliza(t, d, g=.26): u = tt(d); ef('cajon', t, ruido(d, 180, 1100)*np.sin(np.pi*u/d)**.7, g); ef('tope', t+d, ruido(.09, 70, 500)*np.exp(-tt(.09)*38), g*2.2)
def pato_s(t, g=.3): ef('patito', t, tono(760, 1180, .08, 9), g); ef('patito', t+.10, tono(1100, 700, .10, 10), g*.8)
def efectos():
    e = en
    X = ini('g1', 'querías'); pum(.02, .6); trasto(.04, 7, .36); [pop(.10+.10*i, 420+70*i, .28) for i in range(5)]; pato_s(.42, .26); trasto(.95, 4, .2, .12); rasca(X-.04); pop(X, 330, .3)
    A, B_ = ini('g2', 'llavero'), ini('g2', 'bolígrafos'); whoosh(A-.18, .2, .24); camp(A, (91, 96), .28, .05); [ef('llaves', A+.12*i, tono(3200+300*i, 3000, .06, 26), .16) for i in range(4)]; [pop(B_-.12+.12*i, 480+110*i, .4) for i in range(3)]; [clic(B_-.04+.12*i, .5) for i in range(3)]
    G, T = ini('g3', 'gorra'), ini('g3', 'tuyo'); whoosh(G-.2, .22, .3); pum(G+.05, .6); boing(G+.08, 300, .16); [ef('paso', q, ruido(.06, 90, 500)*np.exp(-tt(.06)*50), .4) for q in (T-.70, T-.50, T-.32)]; cuac(T+.05, .34)
    G = ini('g4', 'gratis'); pum(G, 1.); caja_reg(G+.02, .5); camp(G, (72, 76, 79, 84), .36, .04); confe(G, .4)
    D_, V = ini('c1', 'dos'), ini('c1', 'venta'); camp(e('c1')+.05, (67, 72, 76), .26, .07); pop(D_-.06, 460, .42); pop(D_+.12, 560, .42); publico(V, .6, .14)
    X, Q = ini('c2', 'buenísimo'), ini('c2', 'quince'); whoosh(e('c2')-.04, .22, .24); camp(X, (76, 80, 83, 88, 92), .28, .07); caja_reg(Q-.06, .34)
    X, Q = ini('c3', 'normalito'), ini('c3', 'uno.'); cuac(e('c3')+.10, .22); grillo(X+.2, 2, .10); pop(Q-.08, 330, .36); clic(Q, .6)
    X, L_ = ini('c4', 'eligió'), ini('c4', 'lógico'); whoosh(X-.12, .2, .24); corazones(X, 5); publico(X, .8, .22); camp(L_, (79, 84), .24)
    B_, C_, G = ini('c5', 'bajaron'), ini('c5', 'catorce'), ini('c5', 'gratis'); [(pop(B_+.35+.10*i, 640-120*i, .38), baja(B_+.38+.10*i, .3, .16)) for i in range(2)]; clic(C_-.06, .9); caja_reg(C_-.04, .3); tictac(ini('c5', 'normalito'), 4, .13, .2); pum(G, 1.1); camp(G, (72, 76, 79, 84, 88), .42, .04); caja_reg(G+.03, .5); confe(G, .4); publico(G+.05, 1.0, .40); whoosh(G-.14, .2, .3)
    S1, V, A, B_ = ini('c6', 'espera'), ini('c6', 'vota'), ini('c6', 'bueno'), ini('c6', 'gratis'); rasca(S1-.06); pum(S1, .9); [pop(V-.05+.14*i, 440+150*i, .42) for i in range(2)]; boing(V+.1, 260, .14); camp(A, (76,), .3); camp(B_, (83,), .3)
    for i, k in enumerate(('tres', 'dos', 'uno')): T = ini('c7', k); ef('reloj', T, tono(1500, 900, .035, 60), .5); pum(T, .35+.12*i)
    tictac(e('c7')+.15, max(2, int((dur('c7')-.2)/.2)), .2, .20)
    G, X = ini('c8', 'gratis'), ini('c8', 'siete'); pum(G, 1.); camp(G, (72, 76, 79, 84, 88), .4, .05); confe(G+.02, .45); aplausos(G+.1, max(.6, fp('c8')-G-.15), .26); [pop(X-.35+.055*i, 420+45*i, .24) for i in range(10)]
    X, M = ini('d1', 'diferencia'), ini('d1', 'misma'); [ef('balanza', e('d1')+.05+.45*i, tono(2100-160*i, 1900, .16, 9), .14) for i in range(4)]; pop(X-.05, 520, .36); pop(X+.09, 600, .36); camp(M, (79, 79), .28, .10)
    G, A = ini('d2', 'gratis'), ini('d2', 'alegría'); pum(G, .8); pop(G-.04, 520, .4); camp(A, (76, 81, 84, 88), .34, .05); confe(A, .42); publico(A, .8, .28); boing(A+.05, 330, .16)
    X, C_ = ini('d3', 'deja'), ini('d3', 'cuentas'); [clic(e('d3')+.10+.11*i, .7) for i in range(max(2, int((X-e('d3')-.25)/.11)))]; whoosh(X-.05, .34, .4); trasto(X+.80, 4, .34, .05); baja(C_, .4, .22); pum(C_, .7)
    T = ini('t1', 'test'); pum(T, .8); camp(T, (67, 72, 76, 79, 84), .36, .045); publico(T+.05, .8, .26); confe(T, .3); punto = lambda t: (clic(t, .8), camp(t+.02, (84, 91), .38, .06), ef('punto', t+.02, tono(990, 1480, .12, 9), .26))
    X, Y = ini('t2', 'comprado'), ini('t2', 'envío'); [(ef('cajas', X-.12+.14*i, ruido(.08, 90, 700)*np.exp(-tt(.08)*42), .55), pop(X-.12+.14*i, 330+40*i, .2)) for i in range(8)]; caja_reg(Y-.10, .4); punto(Y+.05)
    X, Y = ini('t3', 'sobres'), ini('t3', 'kétchup'); desliza(e('t3')+.02, .28); papel(e('t3')+.28, max(5, int((Y-e('t3')-.3)/.10)), .26, .10); boing(e('t3')+.35, 220, .16); chof = ef('chof', Y-.02, ruido(.22, 150, 1300)*np.exp(-tt(.22)*14), .5); punto(Y+.05)
    X, N_ = ini('t4', 'cola'), ini('t4', 'necesitabas'); publico(e('t4')+.05, 1., .16); [ef('paso', q, ruido(.06, 90, 500)*np.exp(-tt(.06)*50), .32) for q in np.arange(e('t4')+.1, N_-.4, .30)]; camp(X, (84, 88, 91), .28, .07); cuac(N_-.10, .30); punto(N_+.05)
    X, N_ = ini('t5', 'cajón'), ini('t5', 'cierra'); [ef('empuja', q, ruido(.20, 160, 900)*np.sin(np.pi*tt(.20)/.20), .34) for q in np.arange(e('t5')+.08, N_-.25, .35)]; pum(N_, 1.1); trasto(N_, 8, .42, .05); [pop(N_+.04+.07*i, 420+80*i, .3) for i in range(4)]; pato_s(N_+.22, .3)
    P, X, S_ = ini('e1', 'pregúntate'), ini('e1', 'euro'), ini('e1', 'eso'); pop(P-.05, 560, .4); ef('moneda', X-.08, tono(2900, 2850, .5, 7), .22); ef('moneda', X-.05, tono(4350, 4300, .4, 8), .12); pop(S_-.12, 420, .36); [ef('llaves', S_-.05+.09*i, tono(3200, 3000, .05, 28), .13) for i in range(3)]
    N_, Q, G = ini('e2', 'no,'), ini('e2', 'quieres.'), ini('e2', 'gratis'); bzz(N_-.04, .28, .34); pum(N_, .6); whoosh(Q, .32, .36); trasto(Q+.62, 3, .26, .06); camp(G-.05, (79, 83, 86, 91), .32, .06); corazones(G, 6); boing(G-.25, 300, .16)
    T, G = ini('e3', 'sígueme'), ini('e3', 'gratis'); pop(e('e3')+.05, 520, .4); clic(T+.36, 1.3); pum(T+.36, .5); camp(T+.38, (76, 81, 84), .32); corazones(T+.42, 6); caja_reg(G-.05, .36)
    X = ini('e4', 'abras'); tonada(e('e4')+.08, max(2, int((X-e('e4')-.25)/.17)), .10); desliza(X-.05, .34, .30); trasto(X+.30, 7, .30, .10); pato_s(X+.62, .22); trasto(X+1.0, 4, .2, .12)
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos()
    p = ((0, 'T'), (en('g4'), 'A'), (en('c1'), 'B'), (en('c4'), 'A'), (en('c6'), 'T'), (en('c8'), 'A'), (en('d1'), 'B'), (en('d2'), 'A'), (en('t5'), 'T'), (en('e1'), 'C'), (en('e3'), 'A'), (en('e4'), 'T'))
    mezcla(p, 122, mudo=((ini('g3', 'tuyo')+.0, en('g4')+.05), (ini('c5', 'gratis')-.22, ini('c5', 'gratis'))), voz=-18.5)
