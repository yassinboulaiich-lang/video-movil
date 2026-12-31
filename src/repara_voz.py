"""Pausas mal puestas dentro de una frase: las recoloca con el audio sin cortar, sin cambiar la duracion total. VID=movil|gratis python src/repara_voz.py"""
import json, os, shutil, numpy as np, soundfile as sf
from video import B, PLANOS
v = os.environ['VID']; f = os.path.join(B, 'voz.wav'); o = os.path.join(B, 'voz_antes.wav')
if not os.path.exists(o): shutil.copy(f, o)
a, sr = sf.read(o); b, _ = sf.read(os.path.join(B, 'v115.wav')); n0 = len(a); s = lambda t: int(round(t*sr))
def pon(ini, fin, voz0, voz1, desf):
    """silencio en [ini, fin] menos v115 en [voz0, voz1] (tiempo del video), con desfase v115 = t+desf"""
    a[s(ini):s(fin)] = 0; q = b[s(voz0+desf):s(voz1+desf)].copy(); k = s(.012); q[:k] *= np.linspace(0, 1, k); q[-k:] *= np.linspace(1, 0, k); a[s(voz0):s(voz0)+len(q)] = q
d = json.load(open(PLANOS)); P = d['palabras']
def t_(txt, cerca, ini, fin):
    p = min((p for p in P if p['txt'] == txt), key=lambda p: abs(p['ini']-cerca)); p['ini'], p['fin'] = ini, fin
if v == 'movil':
    pon(4.42, 5.35, 4.88, 5.35, -.34)          # «Nada. [pausa] Lo guardas.»
    pon(25.20, 26.52, 25.20, 26.18, -1.09)     # «A nueve de cada diez. [pausa]»
    t_('Lo', 4.5, 4.88, 5.04); t_('guardas.', 4.7, 5.04, 5.61); t_('nueve', 25.2, 25.194, 25.43); t_('de', 25.4, 25.43, 25.56); t_('cada', 25.9, 25.56, 25.733); t_('diez.', 26.07, 25.733, 26.05)
if v == 'gratis':
    pon(27.05, 27.645, 27.05, 27.345, -.70)    # «¿El bueno, [pausa] o el gratis?»
    t_('bueno,', 26.9, 26.943, 27.34); t_('o', 27.6, 27.65, 27.73)
assert len(a) == n0; sf.write(f, a, sr); json.dump(d, open(PLANOS, 'w'), ensure_ascii=False, indent=1); print('voz reparada', len(a)/sr)
