"""Sonido de "Un minuto antes": tictac, laboratorio, tuberias y una alarma que suena justo al cortar."""
from sonido_agujero import *
from sonido_silencio import zumbido
def sabana(t, d=.4, g=.16): u = tt(d); ef('sabana', t, ruido(d, 400, 2600)*np.sin(np.pi*u/d)**1.3*(.6+.4*np.sin(2*np.pi*5*u)), g)
def timbre(t, d=.5, g=.5): u = tt(d); ef('timbre', t, (np.sin(2*np.pi*2100*u)+.7*np.sin(2*np.pi*2730*u)+.4*np.sin(2*np.pi*4100*u))*(.35+.65*(np.sin(2*np.pi*24*u) > 0))*np.clip((d-u)/.05, 0, 1), g*.6)
def bip(t, n=3, g=.34): [ef('alarma', t+.16*i, np.sign(np.sin(2*np.pi*980*tt(.09)))*.5*np.clip(tt(.09)[::-1]/.01, 0, 1), g) for i in range(n)]
def tiza(t, d=.18, g=.32): u = tt(d); ef('tiza', t, ruido(d, 1800, 7000)*np.sin(np.pi*u/d)*(.5+.5*rg.uniform(size=len(u))), g)
def gotea(a, b, v=.5, g=.2): [ef('tictac', q, tono(1700 if i % 2 else 1300, 1000, .028, 100), g) for i, q in enumerate(np.arange(a, b, v))]
def efectos():
    e = en; T = ini('a1', 'siete'); gotea(.05, e('a2')-.1, .5, .30); pop(.30*dur('a1'), 420, .3); sabana(.3*dur('a1')+.1, .4, .14)
    E_, R_ = ini('a2', 'enfadado'), ini('a2', 'robado'); sabana(E_-.15, .35, .2); cuac(R_-.05, .2); gotea(R_+.4, fp('a2'), .5, .14); Q = ini('a3', 'quién'); clic(Q-.05, .9); camp(Q, (76, 83), .26, .06); nota(Q+.3, 45, .26)
    L_, B_ = ini('b1', 'dormir'), ini('b1', 'laboratorio'); whoosh(e('b1')-.15, .3, .34); zumbido(e('b1'), fp('b2')-e('b1'), .05); [(sabana(q, .45, .34), cruje(q+.08, .30, .2)) for q in (L_-.05, B_)]
    S_, N_, O = ini('b2', 'seis'), ini('b2', 'nueve'), ini('b2', 'otras'); clic(S_, .8); camp(S_, (72,), .24); whoosh(O-.12, .22, .28); clic(N_, .8); camp(N_, (79, 84), .24)
    F_, M = ini('c1', 'soltar'), ini('c1', 'cuatro'); whoosh(e('c1')-.15, .35, .34, 120, 1600); [ef('paso', q, ruido(.06, 90, 500)*np.exp(-tt(.06)*50), .3) for q in np.arange(M+.35, F_-.15, .26)]; cruje(F_-.1, .5, .30); clic(F_+.35, .9); vapor_(F_+.3, .7, .24); aire_(F_+.3, fp('c2')-F_-.3, .10)
    P = ini('c2', 'preparando'); [gota(q, .12) for q in np.arange(e('c2')+.1, P-.1, .31)]; [latido(q, .9) for q in np.arange(P+.02, fp('c2')-.1, .42)]; nota(P, 53, .26)
    X = ini('d1', 'trampa'); [ef('puntillas', q, ruido(.04, 120, 700)*np.exp(-tt(.04)*80), .26) for q in np.arange(e('d1')+.08, fp('d1')-.2, .42)]; camp(X+.1, (69, 68), .18, .12); ronca(e('d1')+.3, .14)
    V = ini('d2', 'avisar'); ronca(e('d2')+.15, .3); ronca(e('d2')+1.2, .26); timbre(V-.02, .46, .6); pum(V+.46, 1.1); trasto(V+.48, 5, .4, .06); cuac(ini('d2', 'movido')+.1, .24)
    S1, R1, A_ = ini('e1', 'sol'), ini('e1', 'ruido'), ini('e1', 'alguien'); camp(S1-.05, (84, 88), .18); ef('claxon', R1, sum(np.sign(np.sin(2*np.pi*f*tt(.3))) for f in (392, 494))*.3*np.clip(tt(.3)[::-1]/.05, 0, 1), .16); ronca(ini('e1', 'duermes')-.1, .2); clic(A_, .8); camp(A_+.03, (76, 83), .22, .06)
    T3 = ini('e2', 'treinta'); tiza(T3-.16, .22, .45); gotea(e('e2'), fp('e2'), .5, .2); [tiza(q, .14, .2) for q in np.arange(e('e3')+.1, fp('e3')-.3, .24)]; camp(ini('e3', 'ti'), (72, 76, 79), .2, .07)
    sabana(e('f1')+.15, .4, .22); gotea(e('f1')+.3, ini('f1', 'enfades'), .5, .16); camp(ini('f1', 'gracias')-.05, (77, 81, 84, 89), .24, .06); pop(e('f2')+.05, 560, .3); O = ini('f2', 'cierto'); whoosh(O-.2, .22, .2)
    D_ = ini('f3', 'domingo'); nota(D_+.55, 41, .34); gotea(D_+.5, fp('f3')-.35, .33, .26); clic(fp('f3')-.30, 1.); bip(fp('f3')-.28, 2, .5)
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos()
    mezcla(((0, 'B'), (en('a3'), 'B'), (en('b1'), 'B'), (en('c1'), 'T'), (en('d1'), 'B'), (en('e1'), 'B'), (en('e2'), 'A'), (en('f1'), 'C')), 108, mudo=((0, ini('a2', 'enfadado')), (ini('d2', 'seis')+.1, en('e1')), (ini('f3', 'domingo')+.35, fp('f3'))), voz=-19)
