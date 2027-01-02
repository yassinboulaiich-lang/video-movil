"""Sonido de "No puedes": grillo, megafonia, servo a compas... y el compas que se descuadra."""
from sonido_jajaja import *
def grillo(t, n=3, g=.10): [ef('grillo', t+.30*i+.045*k, np.sin(2*np.pi*4300*tt(.03))*np.sin(np.pi*tt(.03)/.03), g) for i in range(n) for k in range(3)]
def servo(t, d=.32, f=300, g=.15): u = tt(d); ef('servo', t, fil(np.sign(np.sin(2*np.pi*np.cumsum(f+110*np.sin(np.pi*u/d))/SR)), 'bandpass', (200, 2200))*np.sin(np.pi*u/d)**.6, g)
def roce(t, d=.22, g=.16): u = tt(d); ef('roce', t, ruido(d, 1500, 6000)*np.sin(np.pi*u/d)**1.3, g)
def din(t, g=.22): [camp(t+.28*i, (m,), g) for i, m in enumerate((76, 72, 67))]
def timbre_(t, g=.3): u = tt(.9); ef('telefono', t, (np.sin(2*np.pi*1400*u)+np.sin(2*np.pi*1750*u))*(.3+.7*(np.sin(2*np.pi*20*u) > 0))*np.clip((.9-u)/.1, 0, 1), g*.5)
def efectos():
    e = en; [roce(q, .18, .17) for q in np.arange(.1, fp('a1')-.15, .30)]; grillo(e('a2')-.15, 2, .13)
    D_ = ini('a3', 'dedo'); whoosh(D_-.55, .45, .24, 300, 1500); voz_ja(D_+.02, 200, 5, .30, .13); pum(D_+.30, .5); cruje(e('a4')+.1, .25, .1); nota(ini('a4', 'cambiado'), 47, .24); whoosh(fp('a4')-.35, .35, .28)
    K = ini('b1', 'chivato'); pop(K-.15, 640, .4); camp(K, (83,), .2); din(e('b2')+.02, .22); I = ini('b2', 'izquierda'); [ef('aviso', I+.286*i, tono(980, 980, .11, 12), .20) for i in range(4)]; clic(fp('b2')-.12, .7)
    B_ = ini('b3', 'baja'); [clic(B_-.1+.09*i, .6-.03*i) for i in range(9)]; baja(B_-.1, .9, .22)
    whoosh(e('c1')-.15, .3, .34); R_ = ini('c1', 'engañaron'); servo(e('c1')+.2, .5, 260, .24); servo(R_, .55, 340, .24); m = 1/1.1
    [servo(q, .40, 290+40*(i % 2), .12) for i, q in enumerate(np.arange(e('c2')+.05, fp('c2')-.3, m/1.))]; [roce(q, .25, .12) for q in np.arange(e('c2')+.05, fp('c2')-.3, m)]
    X, P = ini('c3', 'retrasarlo'), ini('c3', 'menos'); clic(X, .9); clic(P, .9); [(servo(q, .30, 300, .12), roce(q+(.0 if q < X else .1 if q < P else .22), .20, .18)) for q in np.arange(e('c3')+.05, fp('c3')-.2, .625)]; voz_ja(ini('c3', 'parpadeo')-.05, 210, 2, .14)
    L_ = ini('c4', 'llegaba'); clic(L_, 1.); [(servo(q, .28, 310, .12), roce(q+.30, .2, .2)) for q in np.arange(e('c4')+.05, fp('c4')-.3, .555)]; voz_ja(e('c4')+.15, 200, 4, .16); voz_ja(L_+.1, 215, 5, .22); voz_ja(ini('c4', 'cosquillas')+.15, 225, 5, .22)
    baja(e('d1')+.32, .7, .32); clic(e('d1')+.55, .9); timbre_(ini('d1', 'pero')-.1, .26); nota(ini('d1', 'nadie'), 42, .28); C_ = ini('d2', 'cuándo'); aire_(e('d2'), fp('e1')-e('d2'), .08); nota(C_, 40, .32); servo(fp('d2')-.45, .35, 240, .10)
    servo(ini('e1', 'cómo')+.35, .5, 230, .16); servo(fp('e1')-.95, .7, 210, .26)
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos()
    mezcla(((0, 'B'), (en('a3'), 'A'), (en('b1'), 'T'), (en('b3'), 'A'), (en('c1'), 'T'), (en('c2'), 'B'), (en('c3'), 'T'), (en('c4'), 'C'), (en('d1'), 'B')), 112, mudo=((en('a2')-.1, en('a3')+.2), (en('d1')+.3, fp('e1')),), voz=-19)
