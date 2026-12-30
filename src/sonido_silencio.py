"""Sonido de "El silencio incomodo": voz, musica por partes y efectos. En el reto, silencio de verdad."""
from sonido_quiza import *
import mezcla as MZ
def zumbido(t, d, g=.10):
    """la mosca"""
    u = tt(d); f = 190+26*np.sin(2*np.pi*1.7*u)+9*np.sin(2*np.pi*5.3*u); ph = 2*np.pi*np.cumsum(f)/SR; ef('mosca', t, (np.sign(np.sin(ph))*.5+np.sin(2*ph)*.4)*np.clip(u/.08, 0, 1)*np.clip((d-u)/.08, 0, 1)*(.65+.35*np.sin(2*np.pi*1.1*u)), g)
def sirena(t, d, g=.07): u = tt(d); ph = 2*np.pi*np.cumsum(620+240*np.sin(2*np.pi*1.75*u))/SR; ef('sirena', t, fil(np.sign(np.sin(ph)), 'bandpass', (400, 2600))*np.clip(u/.05, 0, 1)*np.clip((d-u)/.1, 0, 1), g)
def viento(t, d, g=.10): u = tt(d); ef('viento', t, ruido(d, 250, 900)*np.sin(np.pi*u/d)*(1+.4*np.sin(2*np.pi*.9*u)), g)
def trago(t, g=.4): ef('trago', t, tono(210, 95, .10, 18), g); ef('trago', t+.10, tono(130, 240, .08, 22), g*.7)
def soplo(t, d, g=.22): u = tt(d); ef('suspiro', t, ruido(d, 400, 3200)*np.sin(np.pi*np.minimum(u/d*1.2, 1))**.8*np.exp(-u*1.2), g)
def lluvia_(t, d, g=.10): u = tt(d); ef('lluvia', t, ruido(d, 2200, 8000)*np.clip(u/.2, 0, 1)*np.clip((d-u)/.15, 0, 1), g)
def efectos():
    e = en
    T, X, S_ = ini('s1', 'silencio'), ini('s1', 'cuatro'), ini('s1', 'tonterías'); pum(.02, .7); camp(.03, (55, 61), .26); tictac(.12, int((S_-.25)/.25), .25, .22); [latido(.25+.42*i, .35) for i in range(int((S_-.4)/.42))]; [clic(X+.02+.10*i, .3) for i in range(4)]; whoosh(S_-.16, .16, .24); pop(S_, 420, .55); cuac(S_+.06, .50); boing(S_+.30, 300, .16)
    A, B_ = ini('s2', 'acaba'), ini('s2', 'tema'); [ef('charla', e('s2')+.08+.15*i, tono((330, 420, 380, 460)[i % 4], (300, 470, 340, 420)[i % 4], .10, 9), .14) for i in range(int((A-e('s2')-.15)/.15))]; pop(A-.08, 300, .4); viento(A, fp('s2')-A, .16); [ef('rueda', A+.18+.24*i, ruido(.09, 700, 3500)*np.exp(-tt(.09)*30), .22) for i in range(int((fp('s2')-A-.2)/.24))]; grillo(B_+.15, 5, .12)
    G, X = ini('s3', 'grita'), ini('s3', 'di'); whoosh(e('s3')-.05, .22, .3); sirena(e('s3'), dur('s3'), .10); papel(e('s3')+.1, 4, .22, .16); pum(X-.03, 1.1); acople(X, .35, .10); campana(X, .22)
    P, X = ini('s4', 'parece'), ini('s4', 'refresca'); trago(e('s4')+.12); pop(P-.05, 520, .42); camp(X, (88, 93, 96), .24); grillo(X+.35, 4, .12)
    A = ini('s5', 'agosto'); pum(e('s5')+.02, .9); rasca(e('s5')); ef('chicharra', e('s5')+.05, ruido(dur('s5')-.1, 4200, 6200)*(.5+.5*np.sin(2*np.pi*26*tt(dur('s5')-.1))), .07); [gota(e('s5')+.25+.23*i, .28) for i in range(int((dur('s5')-.3)/.23))]; pop(A-.12, 360, .45); boing(A, 190, .2)
    X, N_ = ini('s6', 'unas'), ini('s6', 'normal'); pop(e('s6')+.05, 500, .35); clic(e('s6')+.12, .8); [ef('charla', e('s6')+.45+.17*i, tono((330, 430, 370, 480)[i % 4], (300, 480, 330, 430)[i % 4], .10, 9), .09) for i in range(int((dur('s6')-.6)/.17))]; camp(ini('s6', 'experimento'), (72, 76, 79), .26); [clic(X+.35+.35*i, .2) for i in range(3)]; camp(N_, (76, 81), .24)
    X, Y = ini('s7', 'silencio'), ini('s7', 'segundos'); whoosh(e('s7'), .2, .22); [ef('charla', e('s7')+.1+.17*i, tono(400-30*(i % 3), 360, .10, 9), .09) for i in range(int((X-e('s7')-.25)/.17))]; baja(X-.05, .5, .3); clic(X, 1.); tictac(X+.25, int((fp('s7')-X-.25)/.25), .25, .24); pum(Y, .5)
    X, Y = ini('s8', 'notaron'), ini('s8', 'no.'); whoosh(e('s8'), .2, .2); [pop(X+.1+.14*i, 420+60*i, .28) for i in range(3)]; [pop(Y-.05+.09*i, 380-50*i, .45) for i in range(3)]; pum(Y, .6); cuac(Y+.28, .24)
    X = ini('s9', 'rechazadas'); baja(e('s9')+.05, .6, .25); [pop(X-.60+.10*i, 260, .28) for i in range(3)]; lluvia_(X-.5, fp('s9')-X+.45, .13); ef('trueno', X-.02, ruido(.7, 45, 240)*np.exp(-tt(.7)*4), .6); [gota(X+.1+.16*i, .2) for i in range(4)]
    P, C_, H = ini('s10', 'probar'), ini('s10', 'cuatro'), ini('s10', 'hablar'); whoosh(e('s10'), .14, .28); pum(e('s10')+.12, .8); boing(e('s10')+.2, 260, .18); camp(P, (76, 81, 84), .3); pop(C_-.06, 560, .45); [clic(C_+.1*i, .5) for i in range(4)]; ef('chist', H, ruido(.22, 3000, 9000)*np.sin(np.pi*tt(.22)/.22), .22)
    X = ini('s11', 'rías'); pop(X-.22, 480, .4); pum(X, .6); ef('chist', e('s11')+.05, ruido(.25, 3000, 9000)*np.sin(np.pi*tt(.25)/.25), .18)
    z = e('s12'); d = dur('s12'); [ef('reloj', z+.02+i, tono(1500, 900, .035, 60), .34) for i in range(4)]; zumbido(z+.05, .85, .10); zumbido(z+d-.85, .8, .12); trago(z+1.62, .32); [gota(z+q, .18) for q in (1.25, 2.55)]; [latido(z+2.05+.5*i, .16+.08*i) for i in range(4)]; grillo(z+2.9, 5, .10)
    X, M, K = ini('s13', 'aguantado'), ini('s13', 'mirado'), ini('s13', 'comentarios'); soplo(e('s13')+.05, .6, .34); confe(e('s13')+.06, .4); publico(e('s13')+.1, .7, .2); whoosh(M-.3, .28, .34); pum(M, .8); chan(M+.04, .16); pop(K, 620, .4)
    X, N_ = ini('s14', 'confunde'), ini('s14', 'no'); whoosh(e('s14'), .22, .22); clic(X, .6); chirr(X, .35, .10); clic(N_-.10, 1.2); pum(N_-.04, 1.); chan(N_, .20); llanto(N_+.35, max(.3, fp('s14')-N_-.45), .13)
    X, P = ini('s15', 'suelta'), ini('s15', 'pilla'); q = max(.22, (dur('s15')-.45)/6); [(whoosh(e('s15')+.15+q*i, .22, .22, 400, 3000), pop(e('s15')+.17+q*i, 380+60*(i % 4), .3)) for i in range(6)]; cuac(e('s15')+.25, .35); cuac(e('s15')+.25+3*q, .35); sirena(e('s15'), dur('s15'), .04); pum(P, .7)
    T = ini('t1', 'test'); pum(T, .8); camp(T, (67, 72, 76, 79, 84), .36, .045); publico(T+.05, .8, .26); confe(T, .3)
    punto = lambda t: (clic(t, .8), camp(t+.02, (84, 91), .38, .06), ef('punto', t+.02, tono(990, 1480, .12, 9), .26))
    H, I, A = ini('t2', 'hablado'), ini('t2', 'tiempo'), ini('t2', 'ascensor'); [pop(q, 460+90*i, .36) for i, q in enumerate((H-.15, I-.05, I+.35))]; ef('ascensor', e('t2'), np.sin(2*np.pi*70*tt(dur('t2')))*.6+.2*np.sin(2*np.pi*140*tt(dur('t2'))), .07); ef('timbre', A-.10, tono(1320, 1318, .5, 6), .2); lluvia_(I+.4, .5, .10); punto(A+.02)
    R_, N_, X = ini('t3', 'reído'), ini('t3', 'nadie'), ini('t3', 'nada'); [(rie(R_+.36*i, .22), pop(R_+.13*i, 540+80*i, .3)) for i in range(max(1, min(3, int((N_-R_)/.36))))]; baja(N_, .4, .24); grillo(N_+.25, 5, .13); punto(X+.02)
    X, M, H = ini('t4', 'sacado'), ini('t4', 'mirar'), ini('t4', 'hora'); whoosh(X-.2, .22, .22); clic(X+.1, .8); bzz(X+.2, .2, .18); tictac(M+.05, max(2, int((H-M-.1)/.12)), .12, .26); campana(H-.04, .4, 2); pum(H-.05, .7); punto(H+.10)
    P, A = ini('t5', 'peligro'), ini('t5', 'ascensor'); confe(e('t5')+.03, .32); publico(e('t5')+.05, .6, .24); pum(P-.05, 1.); [ef('alarma', P+.02+.26*i, tono(740 if i % 2 else 560, 740 if i % 2 else 560, .20, 4), .20) for i in range(int((fp('t5')-P)/.26))]; whoosh(P+.08, .24, .3); whoosh(P+.20, .24, .3); portazo(A+.1, .5)
    X = ini('e1', 'respira'); u = X+.1-e('e1')-.1; ef('inspirar', e('e1')+.1, ruido(u, 600, 4200)*np.sin(np.pi*tt(u)/u)**1.5, .20); soplo(X+.18, max(.4, fp('e1')-X-.2), .30); camp(X, (67, 74, 79, 83), .24, .09); aire(e('e1'), dur('e1'), .05)
    P, O = ini('e2', 'pregunta'), ini('e2', 'otra'); pop(P-.05, 560, .45); camp(P, (76, 83), .26); [pop(O+.05+.16*i, 480+110*i, .38) for i in range(3)]; [ef('charla', O+.3+.13*i, tono((520, 640, 580, 700)[i % 4], (560, 700, 520, 640)[i % 4], .08, 9), .11) for i in range(int((fp('e2')-O-.35)/.13))]; corazones(O+.1, 6); camp(O, (72, 76, 79, 84), .28)
    X = ini('e3', 'buscando'); whoosh(e('e3')-.04, .2, .3); pum(e('e3')+.1, 1.); sirena(e('e3'), dur('e3'), .09); bzz(e('e3')+.25, .3, .25); acople(e('e3')+.12, .3, .08); [pop(X+.15*i, 420+60*i, .25) for i in range(3)]
    T = ini('e4', 'sígueme'); pop(e('e4')+.05, 520, .4); clic(T+.36, 1.3); pum(T+.36, .5); camp(T+.38, (76, 81, 84), .32); corazones(T+.42, 6)
    X, Y, Z = ini('e5', 'blanco'), ini('e5', 'delante'), ini('e5', 'pregúntate'); tonada(e('e5')+.10, max(2, int((X-e('e5')-.3)/.17)), .10); ef('timbre', e('e5')+.70, tono(1320, 1318, .5, 6), .14); rasca(X-.06); pum(X, .8); pop(X+.02, 330, .4); trago(Y+.25, .35); [latido(q, .3) for q in np.arange(Y, fp('e5')-.2, .42)]; tictac(Z, max(1, int((fp('e5')-Z-.1)/.25)), .25, .2)
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos(); z0, z1 = en('s12')-.12, fp('s12')-.02
    p = ((0, 'T'), (en('s2'), 'A'), (en('s3'), 'T'), (en('s4'), 'B'), (en('s6'), 'A'), (en('s7'), 'B'), (en('s10'), 'A'), (en('s13'), 'A'), (en('s14'), 'B'), (en('t1'), 'A'), (en('e1'), 'C'), (en('e3'), 'T'), (en('e4'), 'A'), (en('e5'), 'A'))
    mezcla(p, 122, mudo=((ini('s1', 'tonterías')-.05, en('s2')), (ini('s2', 'acaba'), en('s3')), (ini('s4', 'refresca')+.2, en('s5')+.6), (ini('s7', 'silencio'), en('s8')), (z0, z1), (ini('t3', 'nadie'), en('t4')), (ini('e5', 'blanco'), D)), voz=-18.5)
