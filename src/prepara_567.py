"""Prepara los videos de voz5, voz6 y voz7: guion, configuracion y voz5 sin la cifra que no se pudo confirmar.
uso: prepara_567.py <carpeta con voz5..7.mp3 y asr5..7.json>"""
import json, os, sys, subprocess, numpy as np, soundfile as sf
S = sys.argv[1]; R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
V = {}
V['punto'] = dict(n=5, salida='por_que_con_punto.mp4', guion='''"Ok". Con punto.
¿Por qué con punto? Nunca pone punto.
Este es Nico. Ha mandado un mensaje larguísimo, con corazón, con foto y con chiste.
Y le han contestado: "Ok".
Cerebrito ya tiene la lupa: "Algo le pasa. Seguro. Mira ese punto. Ese punto grita".
Nico relee la conversación entera. Desde marzo.
Escribe: "¿Te pasa algo?". Lo borra. Escribe: "Jaja". Lo borra también.
"Está escribiendo"... Ya no está escribiendo.
A estas alturas, Nico ya se ha mudado de país y se ha cambiado el nombre.
¿Por qué nos pasa?
Porque un mensaje no tiene cara, ni voz. Y a tu cerebro no le gustan los huecos: los rellena.
Y cuando tienes miedo, los rellena con lo peor.
Hay un estudio muy bueno. La gente creía que sabía si un correo iba en broma o en serio.
¿La realidad? Poco más de la mitad. Casi como lanzar una moneda.
¿Qué hacer? Antes de contestar, busca otras dos explicaciones. Va con prisa. Está en el baño.
Y si sigues con la duda, pregunta. Una vez. Sin el "jaja".
Por cierto, ¿sabes qué hacía la otra persona? Llevaba la compra en una mano y escribía con la otra.
¿Cuál es el mensaje más corto que te ha quitado el sueño?
Te leo. Y si solo te contesto...''',
 pausas=[('ok con punto', .45), ('nunca pone punto', .45), ('es nico', .25), ('con chiste', .30), ('contestado', .40), ('punto grita', .45), ('desde marzo', .40), ('pasa algo', .20), ('lo borra también', .40), ('está escribiendo', .45), ('ya no está escribiendo', .50), ('el nombre', .50), ('nos pasa', .40), ('ni voz', .25), ('los rellena', .35), ('lo peor', .45), ('en serio', .35), ('la realidad', .40), ('una moneda', .45), ('qué hacer', .35), ('el baño', .40), ('una vez', .35), ('el jaja', .45), ('otra persona', .40), ('la otra', .45), ('el sueño', .40), ('te leo', .30)],
 anclas=[('a1', ''), ('a2', '¿Por qué con'), ('a3', 'Nunca pone'), ('v1', 'Este es Nico.'), ('v2', 'Ha mandado un'), ('v3', 'Y le han'), ('c1', 'Cerebrito ya tiene'), ('c2', '"Algo le'), ('c3', 'Mira ese punto.'), ('n1', 'Nico relee'), ('n2', 'Escribe: "¿Te'), ('n3', '"Está escribiendo"...'), ('m1', 'A estas alturas,'), ('m2', 'y se ha cambiado'), ('p1', '¿Por qué nos'), ('p2', 'Porque un mensaje'), ('p3', 'Y a tu cerebro'), ('p4', 'Y cuando tienes'), ('e1', 'Hay un estudio'), ('e2', 'La gente creía'), ('e3', '¿La realidad?'), ('e4', 'Casi como lanzar'), ('q1', '¿Qué hacer?'), ('q2', 'Va con prisa.'), ('q3', 'Está en el'), ('q4', 'Y si sigues'), ('q5', 'Una vez.'), ('z1', 'Por cierto, ¿sabes'), ('z2', 'Llevaba la compra'), ('z3', '¿Cuál es el'), ('z4', 'Te leo.')], ocultar=['a1'])
V['puerta'] = dict(n=6, salida='a_que_venia_yo.mp4', guion='''¿A qué venía yo?
Estás en la cocina. De pie. Mirando la nevera como si te fuera a contestar.
Este es Nico. Hace diez segundos, en el sofá, tenía una misión clarísima.
Se levantó con decisión. Cruzó la puerta... y se acabó. Vacío.
Abre un cajón. No es aquí. Abre otro. Tampoco.
Se come una aceituna, para disimular. ¿Delante de quién? Si vive solo.
Cerebrito revisa sus papeles: "Aquí pone cocina. No pone para qué".
¿Te estás haciendo viejo? Tranquilo. Se llama el efecto de la puerta.
Tu cerebro guarda la vida por escenas, como una serie.
Y al cruzar una puerta, a veces cree que empieza otro capítulo.
Lo de antes lo archiva. Y tú te quedas sin la misión.
Está estudiado. Y pasa más cuando ya ibas con mil cosas en la cabeza.
¿Qué hacer? Dilo en voz alta antes de levantarte: "Voy por las tijeras".
Sí, pareces raro. Pero llegas con las tijeras.
¿Y si ya se te olvidó? Vuelve al sitio donde lo pensaste. A veces, la idea sigue ahí sentada.
Cuéntame: ¿qué fuiste a buscar tú hoy?
Nico vuelve al sofá. Se sienta. ¡Las tijeras!
Se levanta con decisión. Cruza la puerta...''',
 pausas=[('venía yo', .60), ('de pie', .25), ('contestar', .45), ('es nico', .25), ('clarísima', .40), ('con decisión', .25), ('cruzó la puerta', .50), ('se acabó', .30), ('vacío', .80), ('un cajón', .25), ('es aquí', .30), ('abre otro', .30), ('tampoco', .45), ('disimular', .50), ('de quién', .30), ('vive solo', .50), ('papeles', .25), ('para qué', .55), ('viejo', .40), ('tranquilo', .30), ('de la puerta', .45), ('una serie', .40), ('capítulo', .40), ('archiva', .30), ('la misión', .55), ('está estudiado', .30), ('la cabeza', .50), ('qué hacer', .40), ('levantarte', .25), ('las tijeras', .40), ('raro', .30), ('se te olvidó', .35), ('pensaste', .35), ('sentada', .50), ('tú hoy', .55), ('al sofá', .30), ('se sienta', .60)],
 anclas=[('a1', ''), ('a2', 'Estás en la'), ('a3', 'Mirando la nevera'), ('v1', 'Este es Nico.'), ('v2', 'Hace diez segundos,'), ('v3', 'Se levantó con'), ('v4', 'Cruzó la puerta...'), ('v5', 'Vacío.'), ('b1', 'Abre un cajón.'), ('b2', 'Abre otro.'), ('b3', 'Se come una'), ('b4', '¿Delante de quién?'), ('c1', 'Cerebrito revisa sus'), ('c2', 'No pone para'), ('p1', '¿Te estás haciendo'), ('p2', 'Se llama el'), ('p3', 'Tu cerebro guarda'), ('p4', 'Y al cruzar'), ('p5', 'Lo de antes'), ('p6', 'Y tú te'), ('e1', 'Está estudiado.'), ('e2', 'Y pasa más'), ('q1', '¿Qué hacer?'), ('q2', '"Voy por las'), ('q3', 'Sí, pareces raro.'), ('q4', 'Pero llegas con'), ('q5', '¿Y si ya'), ('q6', 'A veces, la'), ('z1', 'Cuéntame: ¿qué fuiste'), ('z2', 'Nico vuelve al'), ('z3', '¡Las tijeras!'), ('z4', 'Se levanta con'), ('z5', 'Cruza la puerta...')], ocultar=['a1'])
V['patata'] = dict(n=7, salida='la_cancion_pegada.mp4', guion='''"Tu patata, mi patata, la patata del amor".
Son las dos de la mañana, y en tu cabeza hay un concierto.
Este es Nico. Mañana madruga.
Este es Cerebrito. Tiene micrófono.
Lo peor es que no se sabe la canción. Se sabe un trozo. Y lo repite. Cuatrocientas veces.
¿Por qué se te pega? Porque es fácil, se repite y la has oído mucho.
Y cuando tu cerebro se aburre, le da al play.
Si intentas no pensar en ella... sube el volumen.
¿Cómo se quita? Mastica chicle. En serio, está estudiado: con la boca ocupada, a tu cerebro le cuesta más cantar por dentro.
O escucha la canción entera, hasta el final. A mucha gente le funciona.
Nico mastica. Silencio. Qué paz.
¿Cuál tienes pegada tú ahora mismo? Escríbela, y así se la pegamos a todos.
Cerebrito apaga el micrófono... y lo vuelve a encender.''',
 pausas=[('del amor', .55), ('la mañana', .20), ('un concierto', .50), ('es nico', .25), ('madruga', .40), ('es cerebrito', .25), ('tiene micrófono', .50), ('la canción', .30), ('un trozo', .30), ('lo repite', .35), ('veces', .55), ('se te pega', .40), ('oído mucho', .35), ('al play', .45), ('en ella', .60), ('el volumen', .60), ('se quita', .45), ('mastica chicle', .45), ('por dentro', .45), ('el final', .35), ('funciona', .50), ('nico mastica', .50), ('silencio', .90), ('qué paz', .80), ('ahora mismo', .35), ('a todos', .50), ('apaga el micrófono', .90)],
 anclas=[('a1', ''), ('a2', 'Son las dos'), ('a3', 'y en tu'), ('v1', 'Este es Nico.'), ('v2', 'Este es Cerebrito.'), ('r1', 'Lo peor es'), ('r2', 'Se sabe un'), ('r3', 'Cuatrocientas veces.'), ('p1', '¿Por qué se'), ('p2', 'Porque es fácil,'), ('p3', 'Y cuando tu'), ('p4', 'Si intentas no'), ('p5', 'sube el volumen.'), ('q1', '¿Cómo se quita?'), ('q2', 'En serio, está'), ('q3', 'a tu cerebro le'), ('q4', 'O escucha la'), ('q5', 'A mucha gente'), ('s1', 'Nico mastica.'), ('s2', 'Qué paz.'), ('z1', '¿Cuál tienes pegada'), ('z2', 'Escríbela, y así'), ('z3', 'Cerebrito apaga el'), ('z4', 'y lo vuelve')], ocultar=['a1'])
for vid, d in V.items():
    D = f'{R}/videos/{vid}'; B = f'{R}/build/{vid}'; os.makedirs(D+'/final', exist_ok=True); os.makedirs(B, exist_ok=True); n = d['n']; W = json.load(open(f'{S}/asr{n}.json')); ent = f'{S}/voz{n}.mp3'
    if n == 5:      # fuera "nueve de cada diez veces": se corta en los puntos de menos energia
        tmp = f'{B}/voz5_cortada.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ent, '-ac', '1', '-ar', '48000', tmp], check=True); x, sr = sf.read(tmp)
        def valle(a, b): h = int(.012*sr); k = min(range(int(a*sr), int(b*sr), 48), key=lambda i: (x[i:i+h]**2).mean()); return k+h//2
        i0, i1 = valle(40.04, 40.08), valle(41.36, 41.58); f = 1200; a, b = x[:i0].copy(), x[i1:].copy(); a[-f:] *= np.linspace(1, 0, f); b[:f] *= np.linspace(0, 1, f); sf.write(tmp, np.r_[a, b], sr); q = (i1-i0)/sr; print('corte voz5', i0/sr, i1/sr)
        W = [w for w in W if not (39.98 <= w['ini'] < 41.36)]; [w.update(ini=w['ini']-q, fin=w['fin']-q) for w in W if w['ini'] >= 41.36]; ent = tmp
    json.dump(W, open(f'{B}/palabras_crudo.json', 'w'), ensure_ascii=False); open(f'{D}/guion.txt', 'w').write(d['guion']+'\n')
    json.dump(dict(modulo='planos_'+vid, salida=d['salida'], entrada=.32, cola=.35, ocultar=d['ocultar'], pausas=[[''.join(c for c in __import__('unicodedata').normalize('NFD', f) if not __import__('unicodedata').combining(c)), s] for f, s in d['pausas']], anclas=[list(a) for a in d['anclas']]), open(f'{D}/video.json', 'w'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, f'{R}/src/voz.py', ent], env={**os.environ, 'VID': vid}, check=True)
