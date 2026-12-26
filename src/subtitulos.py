"""Subtitulos: SRT y ASS con la palabra activa resaltada. Anchura medida con la tipografia real."""
import json, os, re
from PIL import ImageFont
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); J = json.load(open(os.path.join(R, 'planos.json'))); F = '/usr/share/fonts/opentype/montserrat/Montserrat-ExtraBold.otf'; TAM = 68; MAX = 620; ft = ImageFont.truetype(F, TAM)
an = lambda s: ft.getlength(s)+8; P = J['palabras']; PL = {p['id']: p for p in J['planos']}; OC = [(PL[i]['inicio'], PL[i]['fin']) for i in ('7', '18', '19')]
limpia = lambda s: s.replace('"', '').replace('...', '…')
def lineas(ws):
    t = [limpia(w['txt']) for w in ws]
    if an(' '.join(t)) <= MAX: return [t]
    op = [(max(an(' '.join(t[:i])), an(' '.join(t[i:]))), i) for i in range(1, len(t))]
    if not op: return None
    m, i = min(op); return [t[:i], t[i:]] if m <= MAX else None
DEB = {'a', 'de', 'la', 'el', 'lo', 'los', 'las', 'un', 'una', 'unos', 'y', 'que', 'te', 'se', 'ni', 'en', 'por', 'con', 'tu', 'le', 'no', 'me', 'al', 'cuando', 'como', 'cada', 'esa', 'tres', 'su', 'si', 'más'}
def bloques():
    B = []; act = []
    cort = {round(p['inicio'], 2) for p in J['planos']}
    fr = []; 
    for i, w in enumerate(P):
        act.append(w); u = re.search(r'[.,?!:…]["”]?$', w['txt']); sg = P[i+1] if i+1 < len(P) else None
        cambio = sg and any(w['ini'] < p['inicio'] <= sg['ini']+.06 for p in J['planos'])
        if u or cambio or not sg: fr.append(act); act = []
    for f in fr:       # reparte cada frase en trozos de 1-4 palabras evitando dejar articulos colgando
        n = len(f); mejor = {n: (0, [])}
        for i in range(n-1, -1, -1):
            for k in range(1, 5):
                if i+k <= n and i+k in mejor and (lineas(f[i:i+k]) is not None or k == 1):
                    pen = (k-3)**2*1.+(3 if k == 1 and n > 1 else 0)+(5 if i+k < n and re.sub(r'\W', '', f[i+k-1]['txt'].lower()) in DEB else 0)+mejor[i+k][0]
                    if i not in mejor or pen < mejor[i][0]: mejor[i] = (pen, [f[i:i+k]]+mejor[i+k][1])
        B += mejor[0][1]
    return B
def ts(t, s=','): t = max(t, 0); h, r = divmod(t, 3600); m, x = divmod(r, 60); return f'{int(h):02}:{int(m):02}:{int(x):02}{s}{int(round((x % 1)*1000))%1000:03}' if s == ',' else f'{int(h)}:{int(m):02}:{x:05.2f}'
if __name__ == '__main__':
    B = bloques(); os.makedirs(os.path.join(R, 'final'), exist_ok=True); srt = []; ev = []; mx = 0
    for i, b in enumerate(B):
        a = b[0]['ini']-.03; z = B[i+1][0]['ini']-.03 if i+1 < len(B) else b[-1]['fin']+.4; z = min(z, b[-1]['fin']+.35); L = lineas(b) or [[limpia(w['txt']) for w in b]]; mx = max(mx, *(an(' '.join(l)) for l in L)); srt.append(f"{i+1}\n{ts(a)} --> {ts(z)}\n"+'\n'.join(' '.join(l) for l in L)+'\n')
        if any(x-.02 <= a+.05 < y-.02 for x, y in OC): continue
        for j, w in enumerate(b):
            t0 = a if j == 0 else w['ini']-.02; t1 = b[j+1]['ini']-.02 if j+1 < len(b) else z; k = 0; s = []
            for l in L:
                r = []
                for x in l: r.append(('{\\c&H4BC2FF&}'+x+'{\\c&HE8F7FF&}') if k == j else x); k += 1
                s.append(' '.join(r))
            an_ = '{\\fscx90\\fscy90\\t(0,100,\\fscx100\\fscy100)}' if j == 0 else ''; ev.append(f"Dialogue: 0,{ts(t0, '.')},{ts(t1, '.')},S,,0,0,0,,{{\\an5\\pos(540,1280)}}{an_}"+'\\N'.join(s))
    open(os.path.join(R, 'final', 'subtitulos.srt'), 'w').write('\n'.join(srt)); asc = ImageFont.truetype(F, 1000); 
    from fontTools.ttLib import TTFont; f = TTFont(F); esc = (f['OS/2'].usWinAscent+f['OS/2'].usWinDescent)/f['head'].unitsPerEm      # libass mide por alto de linea
    open(os.path.join(R, 'build', 'sub.ass'), 'w').write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: S,Montserrat ExtraBold,{TAM*esc:.0f},&H00E8F7FF,&H00E8F7FF,&H00301A14,&H80000000,0,0,0,0,100,100,0,0,1,4,3,5,0,0,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+'\n'.join(ev)+'\n'); print(len(B), 'bloques; ancho maximo', round(mx), 'px')
