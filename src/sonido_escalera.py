"""Sonido de "La escalera parada": eco de metro, silencio en el aire y cinco tropiezos que hacen ritmo."""
from sonido_agujero import *
from sonido_silencio import zumbido
def paso_(t, g=.34): ef('paso', t, ruido(.07, 90, 700)*np.exp(-tt(.07)*45), g); ef('pasoeco', t+.17, ruido(.07, 90, 420)*np.exp(-tt(.07)*40), g*.28)
def motor(t, d, g=.11): u = tt(d); ef('motor', t, fil(np.sign(np.sin(2*np.pi*(46*u+.25*np.sin(2*np.pi*5*u)))), 'bandpass', (40, 420))*np.clip(u/.25, 0, 1)*np.clip((d-u)/.3, 0, 1), g)
def metal_(t, g=.3): u = tt(.5); ef('metal', t, sum(np.sin(2*np.pi*q*u)*np.exp(-u*(7+i*3)) for i, q in enumerate((310, 742, 1190, 1820)))*.5, g)
def salpica(t, g=.4): u = tt(.45); ef('salpica', t, ruido(.45, 500, 5200)*np.exp(-u*9)*(.6+.4*np.sin(2*np.pi*23*u)), g); [gota(t+.12+.09*i, .14) for i in range(4)]
def efectos():
    e = en; aire_(0, fp('a4'), .07); [paso_(q) for q in np.arange(.12, fp('a1')-.1, .47)]; clic(ini('a2', 'cartel')-.05, .8); camp(ini('a2', 'viendo')+.05, (76, 81), .2, .07)
    Z = ini('a3', 'escalón')+.25; [paso_(q, .3) for q in (e('a3')+.15, e('a3')+.62)]; metal_(Z, .42); pum(Z, .7); baja(Z+.1, .8, .2); salpica(ini('a3', 'esto')+.38, .5)
    A_ = ini('a4', 'atrás'); cruje(A_-.1, .3, .16); nota(ini('a4', 'culpa'), 41, .28); metal_(ini('a4', 'escalón')+.35, .12)
    whoosh(e('b1')-.15, .3, .34); clic(e('b1')+.1, .8); motor(e('b1')+.1, ini('b3', 'apagaban')-e('b1')+.2, .15); [paso_(q, .26) for q in np.arange(e('b1')+.2, e('b1')+1.2, .38)]; cuac(ini('b1', 'plataforma')+.1, .16); [camp(q, (72+4*i, 79+4*i), .16) for i, q in enumerate((e('b2')+.7, e('b2')+2.0))]
    O = ini('b3', 'apagaban')+.15; baja(O, .7, .22); clic(O+.25, 1.); camp(ini('b3', 'puedes'), (76,), .16); P = ini('b4', 'pisarla')+.05; metal_(P, .3); pum(P+.42, 1.1); trasto(P+.46, 4, .32, .07)
    L_ = ini('c1', 'leído'); nota(e('c1')+.1, 48, .22); whoosh(L_, .7, .28, 150, 1300); metal_(ini('c1', 'mueve')+.1, .22)
    Y = ini('c2', 'ya'); camp(ini('c2', 'mecánica'), (72, 76), .18, .08); cruje(Y-.55, .55, .34); clic(Y+.02, 1.); pum(Y+.04, .8); camp(Y+.1, (67, 72, 76, 79), .24, .06)
    M, T_ = ini('c3', 'pises'), ini('c3', 'tú'); cruje(M-.45, .5, .26); gotas = np.arange(ini('c3', 'llega')+.1, T_-.3, .33); [ef('reloj', q, tono(1500 if i % 2 else 1150, 900, .03, 90), .17) for i, q in enumerate(gotas)]; boing(T_-.18, 240, .34); pum(T_-.06, .9)
    [(metal_(e('d1')+.18+.46*i, .28), pum(e('d1')+.18+.46*i, .5), pop(e('d1')+.40+.46*i, 380+70*i, .2)) for i in range(5)]; camp(ini('d2', 'vídeo')+.1, (76, 83), .2, .07); pop(ini('d2', 'servir'), 520, .28)
    clic(ini('e1', 'parada'), .7); N_ = ini('e1', 'muevo'); cruje(N_-.1, .35, .14); aire_(e('e2'), fp('e2')-e('e2'), .07); [paso_(q, .28) for q in np.arange(e('e2')+.1, ini('e2', 'alguien'), .42)]
    F_ = ini('e2', 'enciende'); clic(F_+.05, 1.); motor(F_+.1, max(.4, fp('e2')-F_-.1), .30); camp(F_+.2, (79, 76, 72), .18, .09)
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos()
    mezcla(((0, 'B'), (en('b1'), 'A'), (en('b4'), 'B'), (en('c1'), 'T'), (en('c2'), 'A'), (en('c3'), 'T'), (en('d1'), 'C'), (en('e1'), 'B')), 116, mudo=((ini('a3', 'escalón')+.2, en('a4')+.3), (ini('b4', 'pisarla'), ini('b4', 'igual')), (ini('e1', 'muevo')+.2, ini('e2', 'enciende')+.1)), voz=-19)
