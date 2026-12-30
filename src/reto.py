"""Separa el silencio del reto en su propio plano (s12). Se ejecuta despues de voz.py."""
import json
from video import PLANOS
J = json.load(open(PLANOS)); P = J['planos']; i = next(k for k, p in enumerate(P) if p['id'] == 's11')
if P[i+1]['id'] != 's12':
    f = int(round((next(w['ini'] for w in J['palabras'] if w['txt'] == 'rías.')+.55)*30)); a = P[i]; b = dict(id='s12', ancla='', f0=f, f1=a['f1'], inicio=round(f/30, 4), fin=a['fin']); a['f1'] = f; a['fin'] = b['inicio']; P.insert(i+1, b); json.dump(J, open(PLANOS, 'w'), ensure_ascii=False, indent=1); print('reto', round(b['fin']-b['inicio'], 2), 's; s11', a['f1']-a['f0'], 'fotogramas; total', J['frames'])
