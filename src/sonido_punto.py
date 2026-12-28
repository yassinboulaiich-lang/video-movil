"""Sonido de "¿Por qué con punto?"."""
from mezcla import *
from sonido_ducha import campana, aplausos, latido, splash, confe, vapor_, rie, llanto
def grito_(t, d, g=.4): u = tt(d); f = 520+260*np.minimum(1, u/.12)+40*np.sin(2*np.pi*9*u); ef('grito', t, fil(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)), 'bandpass', (450, 3200))*np.clip(u/.03, 0, 1)*np.clip((d-u)/.15, 0, 1), g)
def teclas(t, d, g=.2, v=.075): [ef('teclas', t+v*i, ruido(.02, 1800, 6000)*np.exp(-tt(.02)*180), g*(1+.3*(i % 3 == 0))) for i in range(int(d/v))]
def borra(t, n, g=.22): [ef('borrar', t+.035*i, tono(900-22*i, 500-12*i, .025, 60), g) for i in range(n)]
def bzz(t, d=.4, g=.3): u = tt(d); ef('vibracion', t, np.sin(2*np.pi*150*u)*(np.sin(2*np.pi*18*u) > -.2)*np.clip(u/.01, 0, 1)*np.clip((d-u)/.02, 0, 1), g)
def moneda(t, g=.25): ef('moneda', t, (np.sin(2*np.pi*2900*tt(.7))+.6*np.sin(2*np.pi*4350*tt(.7)))*np.exp(-tt(.7)*6)*(1+.4*np.sin(2*np.pi*22*tt(.7))), g)
def chan(t, g=.3): ef('chan chan', t, sum(np.sign(np.sin(2*np.pi*f_(m)*tt(.9))) for m in (45, 51, 57, 60))*.25*np.exp(-tt(.9)*3.5), g)
def efectos():
    e = en
    pum(.07, 1.); rasca(.10); whoosh(0, .12, .35); T = ini('a1', 'punto'); whoosh(T-.16, .16, .25); pum(T, .9); boing(T+.04, 240, .16)
    T = pw('a2', 'punto', .7); pop(T-.1, 500, .4); ef('crujido', e('a2')+.2, ruido(.05, 300, 1500), .2)
    T = ini('a3', 'punto'); [pop(e('a3')+q, 460+90*i, .3) for i, q in enumerate((.05, .28, .50))]; pum(T, 1.); [boing(T+.05+.07*i, 200-30*i, .10) for i in range(2)]
    whoosh(e('v1')-.08, .25, .28); pop(e('v1')+.08, 520, .4)
    tc, tf, tj = ini('v2', 'corazón'), ini('v2', 'foto'), ini('v2', 'chiste'); teclas(e('v2')+.1, tc-e('v2')-.15); pop(e('v2')+.35, 400, .25); camp(tc-.05, (76, 83), .35); clic(tf-.05, .9); ef('foto', tf, ruido(.09, 1200, 7000)*np.exp(-tt(.09)*40), .3); rie(tj+.02, .3); teclas(tc+.15, tf-tc-.2, .12)
    T = ini('v3', 'ok'); gota(T+.03, .45); u = tt(.5); ef('desinfle', T+.32, np.sin(2*np.pi*np.cumsum(330-150*u/.5)/SR)*np.exp(-u*3), .22)
    pop(e('c1')+.06, 380, .35); boing(e('c1')+.08, 300, .14); T = ini('c1', 'lupa'); whoosh(T-.25, .2, .2); camp(T, (72, 78, 84), .3)
    [ef('hilo', e('c2')+.03+.10*i, tono(300+60*i, 700+60*i, .06, 20), .2) for i in range(4)]; T = ini('c2', 'seguro'); pum(T, .6); pop(pw('c2', 'algo', .05), 300, .3)
    T = ini('c3', 'grita'); [ef('crujido', e('c3')+.2+.35*i, ruido(.04, 300, 1500), .16) for i in range(3)]; grito_(T-.02, fp('c3')-T-.05, .42); pum(T, .8); whoosh(T, .5, .3, 500, 5000)
    T = ini('n1', 'marzo'); [ef('hojas', e('n1')+.15+(T-e('n1')-.25)*(i/9)**.75, ruido(.07, 1500, 7000)*np.exp(-tt(.07)*35), .28) for i in range(1, 10)]; pum(T, .6); [ef('grillo', T+.45+.055*i, np.sin(2*np.pi*4300*tt(.035))*np.sin(np.pi*tt(.035)/.035), .14) for i in range(4)]
    t0, b0, t1, b1 = ini('n2', '¿te'), ini('n2', 'borra', 0), ini('n2', 'jaja'), ini('n2', 'borra', 1); teclas(t0-.12, .65, .3, .05); borra(b0-.02, 10, .3); pum(b0, .35); teclas(t1-.1, .3, .3); borra(b1-.02, 5, .3); pum(b1, .45); [gota(q, .2) for q in (b0+.5, b1+.45)]
    T = ini('n3', 'ya'); [pop(e('n3')+.10+.35*i+.10*j, 420+80*j, .16) for i in range(int((T-e('n3')-.2)/.35)) for j in range(3)]; pop(T+.02, 260, .5); baja(T+.25, .5, .28)
    [paso_(e('m1')+.12*i, .35) for i in range(int(dur('m1')/.12))]; whoosh(e('m1'), .35, .3); LOG.append((e('m1'), 'pasos')); cuac(e('m1')+.35, .22); pop(e('m1')+.15, 480, .3)
    pop(e('m2')+.08, 340, .4); boing(e('m2')+.14, 260, .2); camp(pw('m2', 'nombre', .75), (67, 71), .25)
    pop(e('p1')+.05, 520, .35); boing(e('p1')+.1, 380, .12)
    T, V = ini('p2', 'cara'), ini('p2', 'voz'); pop(T, 700, .5); [pop(T+q, 300, .22) for q in (.42, .47, .85)]; pop(V, 560, .5); boing(V+.38, 180, .18)
    H, R_ = ini('p3', 'huecos'), ini('p3', 'rellena'); ef('grunido', H-.05, fil(np.sign(np.sin(2*np.pi*np.cumsum(95+12*np.sin(2*np.pi*21*tt(.5)))/SR)), 'lowpass', 700)*np.sin(np.pi*tt(.5)/.5), .25); whoosh(R_-.22, .2, .3); pum(R_, 1.); [ef('crujido', R_+.12+.09*i, ruido(.04, 300, 1500), .2) for i in range(4)]
    M, Q, T = ini('p4', 'miedo'), ini('p4', 'rellena'), ini('p4', 'peor'); [latido(M+.05+.42*i, .55) for i in range(int((fp('p4')-M)/.42))]; [(whoosh(q-.14, .14, .25), pum(q, .85)) for q in (Q-.05, (Q+T)/2, T-.05)]; chan(T-.03, .22)
    whoosh(e('e1')-.05, .2, .25); pum(e('e1')+.18, .7); clic(e('e1')+.2, .6); camp(e('e1')+.35, (72, 79), .2)
    B_, E_ = ini('e2', 'broma'), ini('e2', 'serio'); [(pum(q, .6), clic(q, .8), campana(q+.03, .22)) for q in (B_, E_)]; pop(e('e2')+.12, 420, .3); whoosh(B_-.35, .2, .15)
    T = ini('e3', 'poco'); u = tt(max(.3, T-e('e3')-.1)); ef('contador', e('e3')+.12, np.sin(2*np.pi*np.cumsum(260+420*u/u[-1])/SR)*(np.sin(2*np.pi*16*u) > 0), .13); cuac(T+.16, .35); pop(T+.35, 340, .3)
    T = ini('e4', 'lanzar'); moneda(T, .35); whoosh(T, .4, .2); clic(T+.95, .5) if T+.95 < D else None
    C_, D_ = ini('q1', 'contestar'), ini('q1', 'dos'); pop(e('q1')+.06, 480, .35); ef('cristal', C_, (np.sin(2*np.pi*2300*tt(.5))+.5*np.sin(2*np.pi*3700*tt(.5)))*np.exp(-tt(.5)*10), .3); [pop(D_-.04+.16*i, 520+140*i, .4) for i in range(2)]; camp(D_+.3, (72, 76, 79), .22)
    [paso_(e('q2')+.11*i, .35) for i in range(7)]; whoosh(e('q2'), .4, .28); splash(e('q3')+.02, .35, .5); [gota(e('q3')+.3+.14*i, .25) for i in range(3)]
    T = ini('q4', 'pregunta'); teclas(e('q4')+.05, T-e('q4')-.2, .25); whoosh(T, .45, .35, 700, 5000); camp(T+.08, (79, 84), .25)
    T, X = ini('q5', 'sin'), ini('q5', 'jaja'); pop(pw('q5', 'una', .05), 520, .35); [paso_(e('q5')+.15+.14*i, .25) for i in range(4)]; pum(T, .6); boing(T+.03, 200, .18); [pum(X+.24+.05*i, .35) for i in range(3)]; baja(X, .4, .2)
    T = ini('z1', 'otra'); [ef('trueno', q, ruido(.8, 50, 500)*np.exp(-tt(.8)*5), .5) for q in (e('z1')+.55, T+.03)]; chan(T, .34); [latido(e('z1')+.9+.45*i, .4) for i in range(2)]; whoosh(e('z1')+.08, .3, .18)
    T = ini('z2', 'escribía'); camp(e('z2')+.03, (72, 76, 79, 84), .28); boing(e('z2')+.15, 230, .2); [(pop(e('z2')+.35+.22*i, 360, .25), pop(e('z2')+.63+.22*i, 280, .22)) for i in range(4)]; clic(T, .8); pop(T+.04, 640, .4); pop(T+.32, 900, .3)
    [pop(pw('z3', q, k), 480+120*i, .35) for i, (q, k) in enumerate((('mensaje', .2), ('corto', .4), ('quitado', .65)))]; whoosh(e('z3')+.05, .25, .2); pop(pw('z3', 'sueño', .85)-.2, 380, .35)
    bzz(ini('z4', 'contesto')+.02, .4, .30); pop(fin('z4', 'contesto')+.02, 300, .18)
if __name__ == '__main__':
    efectos(); mezcla(((0, 'A'), (en('n1'), 'B'), (en('m1'), 'A'), (en('p1'), 'B'), (en('p4'), 'T'), (en('e1'), 'A'), (en('q1'), 'C'), (en('z1'), 'T'), (en('z2'), 'A')), 122, silencio=((fin('v3', 'ok')+.02, fin('v3', 'ok')+.26), (fin('z4', 'contesto')+.12, fp('z4')-.02)), mudo=((0, fp('a1')+.05), (fin('v3', 'ok'), fp('v3')), (fin('n3', 'escribiendo', 1), fp('n3')), (ini('z1', 'otra')-.05, fp('z1')+.02), (ini('z4', 'solo'), fp('z4'))))
