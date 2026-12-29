"""Sonido de "¿Le gustas o no?": voz + efectos (y una copia con musica suave)."""
from sonido_patata import *
import mezcla as MZ, sys, shutil
def corazones(t, n=5, g=.14): [pop(t+.06*i, 520+90*i, g) for i in range(n)]
def aire(t, d, g=.05): u = tt(d); ef('ambiente', t, ruido(d, 120, 520)*np.sin(np.pi*u/d)**.5, g)
def efectos():
    e = en
    T, X, G = ini('q1', 'engancha'), ini('q1', 'claro'), ini('q1', 'gustas'); pum(.02, .8); pop(.03, 520, .5); camp(.05, (76, 83), .30); [pop(.30+.18*i, 420+40*i, .16) for i in range(3)]; baja(T-.02, .35, .22); pop(T-.04, 260, .3); pop(X-.30, 560, .45); corazones(X-.2, 5); [latido(X-.1+.34*i, .45) for i in range(3)]; clic(G+.04, .8); pop(G+.10, 330, .4); boing(G+.12, 280, .18)
    T = ini('q2', 'ganó'); [clic(e('q2')+.10+.48*i, 1.1) for i in range(3)]; [pum(e('q2')+.11+.48*i, .35) for i in range(3)]; whoosh(T-.25, .30, .30); pum(T+.05, .8); camp(T+.06, (72, 76, 79, 84), .34); publico(T+.05, .9, .20); boing(ini('q2', 'menos'), 320, .14)
    T, X, V = ini('q3', 'cuarenta'), ini('q3', 'chicos'), ini('q3', 'visto'); pum(T, .6); [pop(T+.08*i, 480+80*i, .34) for i in range(3)]; whoosh(X-.25, .22, .24); pop(X-.05, 620, .38); camp(V-.10, (79, 84), .28); [clic(V+.12*i, .35) for i in range(3)]
    T = ini('q4', 'mucho'); whoosh(T-.34, .25, .26); pop(T-.20, 520, .40); camp(T, (76, 80, 83, 88), .34); corazones(T+.05, 5)
    T = ini('q5', 'normal'); whoosh(T-.34, .25, .22); pop(T-.20, 420, .36); camp(T, (72,), .30); cuac(T+.16, .20)
    A, B, S_ = ini('q6', 'mucho'), ini('q6', 'normal'), ini('q6', 'sabe'); pop(A-.2, 520, .38); camp(A, (76, 80), .25); whoosh(B-.14, .22, .28); clic(B+.08, .8); whoosh(S_-.24, .22, .30); pum(S_, .7); boing(S_+.05, 230, .24); [latido(S_-.9+.34*i, .35) for i in range(3)]
    T, X = ini('q7', 'atraídas'), ini('q7', 'sabían'); Y = max(X-.1, T+.5); r0 = e('q7')+.1; tictac(r0, max(3, int((Y-r0-.15)/.075)), .075, .20); pum(Y, 1.); pop(Y, 380, .5); camp(Y+.04, (72, 76, 79, 84, 88), .38); publico(Y, 1., .28); corazones(Y+.12, 7)
    P, Q = ini('q8', 'más'), ini('q8', 'pensaban'); [pop(q, 440+70*i, .32) for i, q in enumerate((P-.25, P+.05, Q-.05, Q+.12, Q+.28))]; camp(Q, (79, 83), .20); [latido(e('q8')+.15+.36*i, .4) for i in range(int(dur('q8')/.36)-1)]
    T, X = ini('q9', 'odia'), ini('q9', 'respuesta'); whoosh(e('q9'), .28, .26, 200, 1800); [(whoosh(q-.16, .14, .2), pum(q, .7), boing(q+.03, 170, .24)) for q in (T, X)]; aire(e('q9'), dur('q9'), .05)
    V, M = ini('q10', 'vueltas'), ini('q10', 'más'); t = e('q10')+.05
    while t < fp('q10')-.05: ef('pasitos', t, tono(230, 120, .05, 45), .30); t += max(.075, .20-.055*(t-e('q10')))
    [whoosh(V+.42*i, .34, .18+.04*i, 300, 2200) for i in range(int((fp('q10')-V)/.42))]; boing(M+.1, 300, .16)
    A, G = ini('q11', 'alguien'), ini('q11', 'gustándote'); u = tt(max(.5, G-.10-e('q11')-.1)); ef('inflar', e('q11')+.1, np.sin(2*np.pi*np.cumsum(170+420*(u/u[-1])**1.6+9*np.sin(2*np.pi*8*u))/SR)*np.clip(u/.1, 0, 1), .16); pum(G-.06, .9); pop(G-.06, 760, .6); camp(G, (76, 80, 83, 88), .36); corazones(G+.05, 7); [latido(G+.25+.32*i, .5) for i in range(max(1, int((fp('q11')-G-.25)/.32)))]
    A, X = ini('q12', 'amor'), ini('q12', 'duda'); [latido(e('q12')+.1+.38*i, .38) for i in range(int((A-e('q12'))/.38))]; baja(A, .4, .2); whoosh(X-.40, .42, .36); pum(X, .7); camp(X, (67, 73), .30); boing(X+.06, 210, .18)
    P = ini('q13', 'pregunta'); teclas(e('q13')+.10, max(.2, P-e('q13')-.25), .30); clic(P-.05, .9); whoosh(P-.02, .30, .32, 600, 5000); pop(P+.02, 640, .45); camp(P+.16, (79, 86), .26)
    T, X = ini('q14', 'no'), ini('q14', 'duele'); whoosh(T-.15, .20, .34); pum(T+.06, 1.2); clic(T+.06, 1.); campana(T+.07, .30); boing(T+.12, 180, .26); pop(X-.02, 520, .36); [pop(T+.40+.12*i, 900+80*i, .10) for i in range(3)]
    T, X = ini('q15', 'quizá'), ini('q15', 'meses'); pop(T-.05, 460, .4); camp(T, (74, 78), .24); [papel(T+.45+.14*i, 1, .24) for i in range(int((fp('q15')-T-.5)/.14))]; tictac(T+.45, int((fp('q15')-T-.5)/.25), .25, .22); baja(X-.05, .5, .18); grillo(X+.15, 4, .10)
    T = ini('q16', 'sígueme'); pop(e('q16')+.05, 520, .4); clic(T+.36, 1.3); pum(T+.36, .5); camp(T+.38, (76, 81, 84), .32); corazones(T+.42, 6)
    T = ini('v1', 'vota'); whoosh(e('v1'), .14, .3); pum(e('v1')+.12, 1.); rasca(e('v1')+.10); boing(e('v1')+.2, 260, .2); pop(T-.08, 620, .5); campana(T, .30); camp(T+.03, (79, 84), .25)
    L_ = [ini('v2', 'a,'), ini('v2', 'b'), ini('v2', 'c?')]; whoosh(e('v2'), .25, .24); [(pop(q, 460+130*i, .5), camp(q+.02, (72+4*i, 79+4*i), .26)) for i, q in enumerate(L_)]
    for i, k in enumerate(('tres', 'dos', 'uno')): T = ini('v3', k); pum(T-.05, .8); ef('cuenta', T-.05, tono(880 if i < 2 else 1320, 880 if i < 2 else 1320, .22, 7), .30)
    r0 = e('v3')+.05; tictac(r0, int((fp('v3')-r0)/.12), .12, .24)
    T = ini('t1', 'test'); pum(T, .7); camp(T, (67, 72, 76, 79, 84), .34, .045); publico(T+.05, .9, .26)
    punto = lambda t: (clic(t, .8), camp(t+.02, (84, 91), .38, .06), ef('punto', t+.02, tono(990, 1480, .12, 9), .26))
    T = ini('t2', 'línea'); [ef('sigilo', e('t2')+.12+.30*i, tono(260+40*(i % 2), 200, .09, 18), .24) for i in range(int((T-e('t2')-.2)/.30))]; pop(T-.10, 640, .4); punto(T+.05)
    T = ini('t3', 'entero'); [ef('deslizar', e('t3')+.08+.13*i, ruido(.07, 1500, 6000)*np.sin(np.pi*tt(.07)/.07), .20) for i in range(int((T-e('t3')-.1)/.13))]; punto(T)
    T = ini('t4', 'jaja'); [ef('suspense', e('t4')+.15+.42*i, tono(160+22*i, 150+22*i, .30, 5), .24) for i in range(int((T-e('t4')-.3)/.42))]; pop(T-.05, 540, .45); rie(T+.12, .16); punto(T+.05)
    A, X, H_ = ini('t5', 'elegido'), ini('t5', 'nombre'), ini('t5', 'hijos'); pum(e('t5')+.04, .7); confe(e('t5')+.05, .32); [latido(e('t5')+.4+.34*i, .4) for i in range(2)]; [pop(A+.10+.16*i, 520+110*i, .45) for i in range(3)]; camp(X, (72, 76, 79), .26); boing(H_, 300, .22); cuac(H_+.18, .24)
    T, X = ini('t6', 'nota'), ini('t6', 'comentarios'); pop(T-.20, 520, .4); [tic(T+.17*i, i % 2, .26) for i in range(4)]; whoosh(X-.15, .25, .25); pum(X, .6); camp(X, (76, 81), .28)
    T = ini('q9', 'cerebro'); bzz(e('q9')+.22, .30, .30); camp(e('q9')+.30, (88, 93), .22)
    N_, M, X = ini('q17', 'noche'), ini('q17', 'mirar'), ini('q17', 'escrito'); [ef('grillo', N_+.05*i, np.sin(2*np.pi*4300*tt(.035))*np.sin(np.pi*tt(.035)/.035), .10) for i in range(4)]; whoosh(M-.32, .35, .26); clic(M+.08, .8); pop(X+.08, 520, .5); camp(X+.10, (76, 83), .26); [latido(X+.30+.34*i, .42) for i in range(max(1, int((fp('q17')-X-.4)/.34)))]
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos(); p = ((0, 'A'), (en('q3'), 'B'), (en('v1'), 'T'), (en('q7'), 'A'), (en('q9'), 'T'), (en('q11'), 'A'), (en('q12'), 'B'), (en('t1'), 'A'), (en('q13'), 'C'), (en('q15'), 'B'), (en('q16'), 'A')); d = os.path.join(B, 'mezcla.wav')
    mezcla(p, 122, silencio=((fin('q7', 'atraídas')+.08, max(ini('q7', 'las')-.03, fin('q7', 'atraídas')+.10)),), voz=-20); shutil.copy(d, os.path.join(B, 'mezcla_musica.wav'))
    MZ.MU.bajo_voz = lambda m, *a: m*0; LOG2 = len(LOG); mezcla(p, 122)
