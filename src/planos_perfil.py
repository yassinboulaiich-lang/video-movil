"""Foto de perfil del canal: Nico y Cerebrito juntos, pensada para verse pequeña y dentro de un circulo."""
from cinco_sets import *
from planos_ducha import *
def _perfil(fondo, luzf):
    C = Camara(106, 16, 960); C.c.shift_y = 0; mundo('#FFF3E2', .55); f = mat('fperf'+fondo, fondo, 1., emis=.55); caja((0, 1.6, 1.2), (9, .1, 9), f, None, 0); disco = cil((0, 1.45, 1.24), .66, .04, mat('dperf'+luzf, luzf, 1., emis=.7), rot=(90, 0, 0), n=96)
    luz((-1.8, -3.2, 2.8), (0, -.4, 1.2), 150, 1.4, '#FFE9CC'); luz((2.2, -2.8, 1.4), (0, -.4, 1.2), 45, 1.6, '#CFE4FF', sombra=False); luz((.6, 1.1, 2.7), (0, -.4, 1.4), 70, .7, '#FFFFFF', sombra=False)
    n = nico(); c = Cerebrito(1.24)
    def f_(t):
        n.posa(pos=(-.22, -.40, 0), giro=6, cab=(-3, -9, 8), cara=c_(dict(FELIZ, open=.07, w=.12), 0, 0, gx=.10, lid=0), manoI=(.30, -.2, .62), manoD=(-.34, -.1, .50), **PIE)
        c.posa(pos=(.245, -.92, .60), giro=-8, cuerpo=(0, 6, 0), manoI=(.33, -.16, .22), manoD=(-.31, -.06, .20), cara=c_(dict(FELIZ, open=.09, pup=1.25), 0, 0, gx=-.05, lid=0)); C.pon((-.03, -5.2, 1.28), (-.03, -.5, 1.20))
    return f_
def pa(D, w): return _perfil('#1FA6A0', '#4FD3C6')
def pb(D, w): return _perfil('#F2A81D', '#FFD05A')
