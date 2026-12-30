"""Sonido de "El movil que no vibro": voz, musica por partes y efectos."""
from sonido_silencio import *
def motor(t, d, g=.06): u = tt(d); ef('motor', t, (np.sin(2*np.pi*62*u+1.5*np.sin(2*np.pi*.7*u))*.6+ruido(d, 60, 260)*.6)*np.clip(u/.05, 0, 1)*np.clip((d-u)/.05, 0, 1), g)
def vibra(t, d, g=.32):
    """zumbido de movil dentro de tela, con traqueteo"""
    u = tt(d); ef('vibra', t, fil(np.sign(np.sin(2*np.pi*158*u))*(.55+.45*np.sign(np.sin(2*np.pi*27*u))), 'bandpass', (90, 900))*np.clip(u/.015, 0, 1)*np.clip((d-u)/.02, 0, 1), g)
def ronca(t, g=.16): u = tt(.55); ef('ronquido', t, ruido(.55, 90, 420)*(.5+.5*np.sin(2*np.pi*24*u))*np.sin(np.pi*u/.55), g)
def efectos():
    e = en
    V, S_ = ini('v1', 'vibrado'), ini('v1', 'si'); pum(.02, .5); motor(0, fp('v3'), .055); vibra(.03, .55, .5); [vibra(q, .28, .34) for q in np.arange(.85, V-.05, .48)]; pop(S_, 500, .3); baja(V+.12, .35, .25); grillo(V+.35, 3, .10)
    A, N_ = ini('v2', 'sacas'), ini('v2', 'nada'); whoosh(A-.2, .24, .28); pop(A+.04, 560, .42); clic(A+.15, .7); clic(A+.27, .7); cuac(N_+.02, .32); whoosh(ini('v2', 'guardas'), .2, .2)
    O, A, N_ = ini('v3', 'otra'), ini('v3', 'ahora'), ini('v3', 'nada'); vibra(O, .32, .42); whoosh(A-.18, .22, .34); camp(A, (76, 81, 84, 88), .34, .05); boing(A+.05, 330, .18); rasca(N_-.05); cuac(N_+.10, .4)
    X, M = ini('v4', 'estaba'), ini('v4', 'mesa'); [vibra(e('v4')+.05+.35*i, .2, .55) for i in range(int((dur('v4')-.2)/.35))]; whoosh(X-.1, .26, .22); chan(M, .22); pum(M, .7)
    camp(e('k1')+.25, (72, 76, 79), .24); pop(e('k1')+.08, 480, .3)
    X, Y = ini('k2', 'trescientos'), ini('k2', 'pasaba'); [ef('tiza', e('k2')+.10+.12*i, ruido(.06, 1800, 6000)*np.exp(-tt(.06)*40), .25) for i in range(5)]; pop(X, 520, .3); [pop(Y-.25+.07*i, 460+70*i, .34) for i in range(4)]; publico(Y-.05, .5, .22)
    X = ini('k3', 'cuántos'); pum(e('k3')+.10, .7); boing(e('k3')+.16, 260, .16); camp(X-.05, (76, 83), .3)
    for i, k in enumerate(('a:', 'b:', 'c:')): T = ini('k4', k); whoosh(T-.12, .2, .26); pop(T, 420+110*i, .42); [vibra(T+.12+.16*j, .10, .16+.04*i) for j in range(i+1)]
    for i, k in enumerate(('tres', 'dos', 'uno')): T = ini('k5', k); ef('reloj', T, tono(1500, 900, .035, 60), .5); pum(T, .35+.12*i)
    tictac(e('k5')+.15, max(2, int((dur('k5')-.2)/.2)), .2, .20)
    T, N_ = ini('k6', 'c.'), ini('k6', 'nueve'); pum(T, 1.); camp(T, (72, 76, 79, 84, 88), .4, .05); confe(T+.02, .45); aplausos(T+.1, max(.6, fp('k6')-T-.15), .26); vibra(N_, .4, .24)
    X = ini('b1', 'mensaje'); whoosh(e('b1')-.05, .26, .30); [ef('madera', e('b1')+.3+.55*i, ruido(.07, 120, 700)*np.exp(-tt(.07)*45), .35) for i in range(3)]; pop(X-.08, 600, .4); camp(X, (79, 84), .22)
    X = ini('b2', 'vigila'); whoosh(e('b2')+.02, .18, .22); clic(X+.05, .8); clic(X+.18, .8); [ef('gira', e('b2')+.2+.46*i, ruido(.16, 500, 1600)*np.sin(np.pi*tt(.16)/.16), .18) for i in range(max(1, int((dur('b2')-.3)/.46)))]
    R_, G, X = ini('b3', 'roza'), ini('b3', 'grita'), ini('b3', 'escriben'); ef('tela', R_-.05, ruido(.55, 700, 3600)*np.sin(np.pi*tt(.55)/.55), .30); sirena(R_+.35, fp('b3')-R_-.35, .10); acople(G+.1, .3, .10); pum(ini('b3', 'nos')-.02, 1.1); [latido(q, .3) for q in np.arange(X, fp('b3')-.2, .3)]
    X, Y = ini('b4', 'cien'), ini('b4', 'perderse'); [(clic(X-.55+.18*i, .8), pop(X-.55+.18*i, 380+80*i, .34)) for i in range(4)]; campana(X, .30); sirena(e('b4'), X-e('b4'), .035); boing(Y, 240, .16)
    T = ini('t1', 'test'); pum(T, .8); camp(T, (67, 72, 76, 79, 84), .36, .045); publico(T+.05, .8, .26); confe(T, .3); punto = lambda t: (clic(t, .8), camp(t+.02, (84, 91), .38, .06), ef('punto', t+.02, tono(990, 1480, .12, 9), .26))
    X, S_ = ini('t2', 'mirado'), ini('t2', 'sonara'); tonada(e('t2')+.08, 3, .10); whoosh(X-.16, .22, .24); clic(X+.08, .9); pop(S_-.32, 420, .4); baja(S_-.2, .3, .18); punto(S_+.05)
    X, S_, H = ini('t3', 'mirado'), ini('t3', 'sabes'), ini('t3', 'qué'); pop(e('t3')+.08, 540, .36); clic(X+.08, .8); tictac(X+.2, max(2, int((S_-X-.4)/.18)), .18, .24); [pop(S_-.05+.10*i, 360+70*i, .4) for i in range(3)]; cuac(S_+.15, .22); punto(H+.05)
    X, H = ini('t4', 'buscado'), ini('t4', 'hablabas'); papel(e('t4')+.1, max(3, int((H-e('t4')-.2)/.16)), .26, .16); [ef('charla', e('t4')+.2+.17*i, tono((430, 520, 390, 480)[i % 4], (470, 410, 500, 380)[i % 4], .09, 9), .10) for i in range(int((H-e('t4')-.4)/.17))]; pum(H-.04, .9); camp(H, (88, 93), .26); punto(H+.08)
    X = ini('t5', 'tiene'); confe(e('t5')+.03, .3); publico(e('t5')+.05, .6, .22); [ef('paso', q, ruido(.06, 90, 500)*np.exp(-tt(.06)*50), .4) for q in np.arange(e('t5')+.1, fp('t5')-.1, .39)]; chan(X, .2); pum(X, .8); boing(X+.1, 180, .18)
    X = ini('e1', 'avisos'); [bzz(e('e1')+.05+.11*i, .07, .18) for i in range(3)]; clic(X-.02, 1.3); pum(X, .4); [pop(X+.10+.06*i, 620-60*i, .28) for i in range(6)]; camp(X+.08, (79, 76, 72), .24)
    X, B_ = ini('e2', 'cámbialo'), ini('e2', 'bolsillo'); whoosh(X, max(.3, B_-X), .32); ef('tela', B_, ruido(.2, 300, 1800)*np.exp(-tt(.2)*16), .5); pop(B_+.28, 520, .34)
    X = ini('e3', 'menos'); [ronca(q) for q in np.arange(e('e3')+.15, X-.5, 1.15)]; aire(e('e3'), dur('e3'), .04); rasca(X-.14); pop(X-.08, 640, .4)
    T = ini('e4', 'sígueme'); pop(e('e4')+.05, 520, .4); clic(T+.36, 1.3); pum(T+.36, .5); camp(T+.38, (76, 81, 84), .32); corazones(T+.42, 6)
    X = ini('e5', 'vibra'); motor(e('e5'), dur('e5'), .055); tonada(e('e5')+.10, max(2, int((X-e('e5')-.3)/.17)), .10); vibra(X-.03, .5, .5); [vibra(q, .28, .32) for q in np.arange(X+.7, fp('e5')-.30, .48)]; pum(X, .5)
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos()
    p = ((0, 'T'), (en('v3'), 'A'), (en('v4'), 'B'), (en('k1'), 'A'), (en('k5'), 'T'), (en('k6'), 'A'), (en('b1'), 'B'), (en('b3'), 'T'), (en('b4'), 'B'), (en('t1'), 'A'), (en('e1'), 'C'), (en('e4'), 'A'), (en('e5'), 'T'))
    mezcla(p, 122, mudo=((ini('v3', 'nada')-.08, en('v4')+.3), (ini('e3', 'menos')-.15, en('e4'))), voz=-18.5)
