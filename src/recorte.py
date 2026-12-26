"""Recorta voz2.mp3 a las frases elegidas -> build/voz_corta.wav, src/guion.txt y build/palabras_crudo.json"""
import json, sys, re, numpy as np, soundfile as sf, subprocess, os
from voz import norm, R, B
W = json.load(open(sys.argv[1])); c = [norm(w['txt']) for w in W]; T = os.path.join(B, 'v2.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(R, 'voz2.mp3'), '-vn', '-ac', '1', '-ar', '48000', T], check=True); x, SR = sf.read(T)
FR = ['El camarero te dijo que aproveche y tú le contestaste: igualmente.', 'Eso fue hace cuatro años.', 'Son las tres y siete de la mañana y le sigues dando vueltas.', '¿Y por qué haces eso?', 'De día, tu cabeza no tiene ni un minuto libre.',
 'Pero de noche apagas la luz y todo eso desaparece. Y una cabeza sin nada que hacer se busca algo. Así que baja al sótano, abre una caja vieja y saca justo eso: lo del camarero.',
 'Unos psicólogos les dieron a unos estudiantes una camiseta que daba vergüenza llevar y los hicieron entrar uno a uno en una sala con gente. Al salir, les preguntaron: ¿cuántos se han fijado en quién sale en tu camiseta? Ellos dijeron: la mitad. La verdad: más o menos, uno de cada cuatro.',
 'Vas por la vida creyendo que llevas un foco encima y que todo el mundo te mira, pero es que los demás también creen que llevan uno y están muy ocupados mirando el suyo.',
 'En otro estudio juntaron a desconocidos para charlar un rato.', 'la gente creía que había caído peor de lo que había caído de verdad. O sea, que igual al camarero hasta le caíste bien.',
 'Dime una vergüenza de otra persona, de alguien que conozcas, de hace cuatro años. Venga, te espero. Cuesta, ¿eh? Pues a los demás les cuesta igual acordarse de la tuya.',
 'Ah, el camarero.', 'Aquella noche atendió 40 mesas. 11 personas le dijeron: igualmente. Llegó a casa, se metió en la cama y a las 3 de la mañana abrió los ojos. Estaba pensando en el día que se despidió de su jefe con un te quiero.',
 'Escríbela en los comentarios, que aquí todos tenemos una. Y si conoces a alguien que le da vueltas a todo, mándaselo. Venga, que descanses. ¿Qué se dice? Igualmente.']
quita = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else set()
h = int(.01*SR); e = np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0, len(x)-h, h)])
def silencio(a, b):  # punto mas callado entre a y b
    i, j = int(max(a, 0)*100), max(int(b*100), int(max(a, 0)*100)+3); s = np.convolve(e[i:j], np.ones(3)/3, 'same'); return (i+int(np.argmin(s)))/100
k = 0; P = []; Y = []; t = 0; g = []
for n, f in enumerate(FR):
    if str(n) in quita: continue
    q = f.split(); z = [norm(v) for v in q]
    i = next((i for i in range(k, len(c)-len(z)+1) if sum(a == b for a, b in zip(c[i:i+len(z)], z)) >= .8*len(z) and c[i] == z[0]), None)
    if i is None: print('NO ENCUENTRO', f); continue
    j = i+len(z); a = silencio((W[i-1]['fin'] if i else 0)-.12, W[i]['ini']+.06) if i else 0; b = silencio(W[j-1]['fin']-.06, W[j]['ini']+.12) if j < len(W) else len(x)/SR
    s = x[int(a*SR):int(b*SR)].copy(); m = 300; s[:m] *= np.linspace(0, 1, m); s[-m:] *= np.linspace(1, 0, m)
    for w, o in zip(q, W[i:j]): P.append(dict(txt=w, ini=t+max(0, o['ini']-a), fin=t+o['fin']-a))
    Y += [s, np.zeros(int(.12*SR))]; t += len(s)/SR+int(.12*SR)/SR; g.append(f[0].upper()+f[1:]); P[-len(q)]['txt'] = q[0][0].upper()+q[0][1:]; k = j; print(n, round(a, 2), round(b, 2), round(b-a, 1), [v for v, u in zip(z, c[i:j]) if v != u])
sf.write(os.path.join(B, 'voz_corta.wav'), np.concatenate(Y), SR); json.dump(P, open(os.path.join(B, 'palabras_crudo.json'), 'w'), ensure_ascii=False); open(os.path.join(R, 'src', 'guion.txt'), 'w').write('\n'.join(g)+'\n'); print(round(t, 1), 's')
