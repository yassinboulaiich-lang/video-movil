"""Sonido de "Has escrito jajaja": teclas y nevera, sello de oficina, y la risa que cae en seco."""
from sonido_escalera import *
def voz_ja(t, f0=180, n=5, g=.2, v=.155):
    """carcajada sintetica: silabas 'ja' con formantes, cada una un poco mas grave"""
    for i in range(n):
        d = .115; u = tt(d); f = f0*(1.18-.05*i); s = sum(np.sin(2*np.pi*f*k*u)*(np.exp(-((f*k-800)/260)**2)+.6*np.exp(-((f*k-1250)/300)**2)+.15/k) for k in range(1, 14)); ef('carcajada', t+v*i, (s*.8+.35*ruido(d, 700, 3200)*np.exp(-u*50))*np.sin(np.pi*u/d)**.7, g*(1-.07*i))
def coro_(t, d, g=.10): [voz_ja(t+.04+.11*i+.62*k, f, 4, g*(.8+.2*(i % 2)), .15+.008*i) for i, f in enumerate((150, 235, 190, 290)) for k in range(max(1, int(d/.62)))]
def tecla(t, g=.18): ef('tecla', t, ruido(.03, 1500, 6500)*np.exp(-tt(.03)*160), g)
def sello(t): pum(t, .7); clic(t+.02, .9); ef('sello', t+.03, ruido(.07, 200, 1800)*np.exp(-tt(.07)*40), .3)
def nevera(t, d, g=.05): u = tt(d); ef('nevera', t, (np.sin(2*np.pi*50*u)+.4*np.sin(2*np.pi*100*u)+.2*np.sin(2*np.pi*150*u))*np.clip(u/.3, 0, 1)*np.clip((d-u)/.3, 0, 1), g)
def efectos():
    e = en; nevera(0, fp('a2')); [tecla(q, .16+.05*(i % 2)) for i, q in enumerate(np.arange(.05, ini('a1', 'cara')-.05, .085))]; J_ = ini('a2', 'ja')+.02; [tecla(q) for q in np.arange(e('a2')+.1, J_-.5, .11)]; tecla(J_, .4); pop(J_+.03, 620, .34)
    [(sello(q), pop(q+.12, 520+60*i, .2)) for i, q in enumerate((ini('b1', 'tranquilo'), ini('b1', 'mala'), ini('b1', 'solos')))]; whoosh(e('b1')-.15, .3, .34)
    T_ = ini('c2', 'treinta'); [ef('lapiz', q, ruido(.06, 2500, 8000)*np.sin(np.pi*tt(.06)/.06), .16) for q in np.arange(ini('c1', 'apuntando'), fp('c1')-.1, .13)]; clic(T_, 1.); [pop(T_+.06+.09*i, 380+70*i, .24) for i in range(5)]; coro_(T_+.35, fp('c2')-T_-.45, .12)
    X = ini('d1', 'chiste'); [rasga(X-.05+.16*i, .14, .4) for i in range(2)]; camp(ini('d1', 'esto'), (64,), .2)
    for p in ('d2', 'd3'): coro_(ini(p, 'risas')-.10, .6, .17)
    [pum(ini('d4', q), .8) for q in ('cabeza', 'ninguna', 'gracia')]; [nota(ini('d4', q), m, .24) for q, m in (('cabeza', 45), ('ninguna', 44), ('gracia', 41))]
    [pop(e('e1')+.14+.10*i, 420+50*i, .2) for i in range(6)]; C_ = ini('e1', 'contigo'); [ef('puntillas', q, ruido(.04, 120, 700)*np.exp(-tt(.04)*80), .26) for q in np.arange(ini('e1', 'estoy')-.02, C_, .12)]; camp(C_, (72, 76, 79, 84), .26, .05); pum(C_, .35)
    nevera(e('f1'), fp('f1')-e('f1')); S_ = ini('f1', 'soplar'); ef('soplido', S_-.03, ruido(.26, 900, 4200)*np.sin(np.pi*tt(.26)/.26)**1.5, .34); coro_(e('f2')+.02, fp('f2')-e('f2')-.15, .16)
    nevera(e('g1'), 1.6, .05); M_ = ini('g1', 'mentira'); [ef('tono', M_+.35+.42*i, (np.sin(2*np.pi*425*tt(.22)))*np.clip(tt(.22)[::-1]/.02, 0, 1), .10) for i in range(2)]; F_ = ini('g1', 'faltaba')+.45; clic(F_-.12, .6); voz_ja(F_, 170, 4, .16); voz_ja(F_+.35, 235, 4, .11)
    Z = ini('g2', 'ja'); sello(Z); pop(Z+.10, 700, .32); camp(Z+.16, (88, 91), .18); voz_ja(ini('g2', 'acaso')+.55, 330, 2, .12)
if __name__ == '__main__':
    LOG.clear(); S[:] = 0; efectos()
    mezcla(((0, 'B'), (en('b1'), 'T'), (en('c1'), 'B'), (en('c2'), 'A'), (en('d1'), 'T'), (en('e1'), 'A'), (en('f1'), 'B'), (en('f2'), 'C'), (en('g1'), 'B'), (ini('g1', 'faltaba')+.4, 'C')), 104, mudo=((0, ini('a1', 'cara')), (ini('d2', 'risas')+.5, ini('d2', 'risas')+.9), (en('d4')-.1, en('e1')), (ini('g2', 'otro'), ini('g2', 'ja')+.1)), voz=-19)
