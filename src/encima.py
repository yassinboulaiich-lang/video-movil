"""Capa nitida por encima de la imagen: barra de ENFADO y subtitulo (palabra activa en blanco, las demas en gris, clave en recuadro)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/usr/share/fonts/opentype/montserrat/Montserrat-%s.otf'; X4 = 2
def ancho(ps, T=70): fb = ImageFont.truetype(F % 'ExtraBold', T); return sum(fb.getlength(p)+20 for p in ps)-20
def capa(k=None, palabras=(), act=0, clave=False, nombre='ENFADO', bajo=(47, 150, 255), alto=(255, 38, 52), W=1080, H=1920):
    s = X4; im = Image.new('RGBA', (W*s, H*s), (0, 0, 0, 0)); som = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = ImageDraw.Draw(som); R = lambda *a: [v*s for v in a]
    if k is not None:
        x, y0, y1 = 158, *((735, 500) if len(nombre) > 7 else (1120, 650)); u = min(max((k-.25)/.45, 0), 1); u = u*u*(3-2*u); c = tuple(int(a+(b-a)*u) for a, b in zip(bajo, alto)); q.rounded_rectangle(R(x-34, y1-14, x+34, y0+14), 34*s, fill=(8, 4, 26, 200)); d.rounded_rectangle(R(x-30, y1-10, x+30, y0+10), 30*s, fill=(16, 9, 38, 235), outline=(255, 244, 224, 255), width=5*s); y = y0-(y0-y1)*k
        d.rounded_rectangle(R(x-19, min(y, y0-38), x+19, y0), 19*s, fill=c+(255,)); d.rounded_rectangle(R(x-11, min(y, y0-38)+10, x-5, y0-14), 3*s, fill=(255, 255, 255, 95)); f = ImageFont.truetype(F % 'ExtraBold', (29 if len(nombre) < 8 else 26)*s); d.text((x*s, (y1-36)*s), nombre, font=f, fill=(255, 247, 232, 255), anchor='mm', stroke_width=4*s, stroke_fill=(16, 9, 38, 255))
    if palabras:
        T = 70; fb, fr = ImageFont.truetype(F % 'ExtraBold', T*s), ImageFont.truetype(F % 'SemiBold', T*s); L = [[]]; an = lambda i: fb.getlength(palabras[i]); e = 20*s
        for i in range(len(palabras)):
            if L[-1] and sum(an(j)+e for j in L[-1]+[i])-e > 760*s: L.append([])
            L[-1].append(i)
        for n, l in enumerate(L):
            x = (W*s-(sum(an(j)+e for j in l)-e))/2; y = (345+84*n)*s
            for j in l:
                a = j == act
                if a and clave: d.rounded_rectangle([x-16*s, y-44*s, x+an(j)+16*s, y+46*s], 14*s, fill=(*alto, 255))
                for z in (q, d): z.text((x+an(j)/2, y), palabras[j], font=fb if a else fr, anchor='mm', fill=((255, 255, 255, 255) if a else (190, 186, 214, 255)) if z is d else (6, 3, 22, 230), stroke_width=(3 if z is d else 9)*s, stroke_fill=(16, 9, 38, 255))
                x += an(j)+e
    som = som.filter(ImageFilter.GaussianBlur(7*s)); return Image.alpha_composite(som, im).resize((W, H), Image.LANCZOS)
# ---------- ganchos: pegatinas, puntos, cuenta atras, aviso de movil ----------
def _f(p, t): return ImageFont.truetype(F % p, t*2)
def pegatina(txt, tam=58, c='#FFD84A', ct='#2B1450', rol=0, borde='#FFFFFF'):
    f = _f('ExtraBold', tam); L = txt.split('\n'); w = int(max(f.getlength(l) for l in L)); h = int(tam*2*1.16*len(L)); p = int(tam*.62)*2; W, H = w+2*p, h+int(tam*.40)*2; im = Image.new('RGBA', (W+40, H+40), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = min(H//2, 56)
    d.rounded_rectangle((20, 28, 20+W, 30+H), r, fill=(8, 4, 26, 150)); d.rounded_rectangle((12, 12, 12+W, 12+H), r, fill=c, outline=borde, width=9)
    for i, l in enumerate(L): d.text((12+W/2, 12+H/2+(i-(len(L)-1)/2)*tam*2*1.16), l, font=f, fill=ct, anchor='mm')
    return im.resize((im.width//2, im.height//2), Image.LANCZOS).rotate(rol, Image.BICUBIC, expand=True)
def suelto(txt, tam=70, c='#FFFFFF'):
    f = _f('ExtraBold', tam); W = int(f.getlength(txt))+60; im = Image.new('RGBA', (W, tam*3), (0, 0, 0, 0)); ImageDraw.Draw(im).text((W/2, tam*1.5), txt, font=f, fill=c, anchor='mm', stroke_width=12, stroke_fill=(22, 9, 48, 255)); return im.resize((W//2, im.height//2), Image.LANCZOS)
def aviso(tit, txt):
    """notificacion de movil"""
    im = Image.new('RGBA', (1360, 270), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((14, 22, 1350, 262), 64, fill=(8, 4, 26, 150)); d.rounded_rectangle((8, 8, 1344, 248), 64, fill=(255, 253, 248, 248)); d.rounded_rectangle((44, 44, 212, 212), 44, fill='#F6AE92'); [d.ellipse((x-24, 98, x+24, 154), fill='#FFFFFF') for x in (98, 158)]; [d.ellipse((x-12, 112, x+14, 146), fill='#2B1450') for x in (100, 160)]; d.arc((102, 142, 154, 188), 10, 170, fill='#B4383F', width=9)
    d.text((250, 84), tit, font=_f('ExtraBold', 34), fill='#7A1FB0', anchor='lm'); d.text((250, 166), txt, font=_f('SemiBold', 38), fill='#2B1450', anchor='lm'); d.text((1300, 84), 'ahora', font=_f('SemiBold', 26), fill='#9A8FB8', anchor='rm'); return im.resize((680, 135), Image.LANCZOS)
def puntos(n):
    """marcador del test: tres casillas que se marcan"""
    im = Image.new('RGBA', (440, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((70, 10, 330, 980), 80, fill=(16, 9, 38, 225), outline=(255, 244, 224, 255), width=8); d.text((200, 74), 'TEST', font=_f('ExtraBold', 34), fill='#FFD84A', anchor='mm')
    for i in range(3):
        y = 220+225*i; on = i < n; d.ellipse((110, y-90, 290, y+90), fill='#22C07A' if on else (70, 56, 112, 255), outline=(255, 244, 224, 255), width=7)
        if on: d.line([(155, y+4), (188, y+42), (250, y-38)], fill='white', width=26, joint='curve'); [d.ellipse((x-13, z-13, x+13, z+13), fill='white') for x, z in ((155, y+4), (250, y-38))]
        else: d.text((200, y), str(i+1), font=_f('ExtraBold', 48), fill=(170, 156, 214, 255), anchor='mm')
    d.text((200, 880), f'{n}/3', font=_f('ExtraBold', 58), fill='#FFFFFF', anchor='mm'); return im.resize((176, 400), Image.LANCZOS)
def cuenta(n, k):
    """numero gigante con anillo que se vacia"""
    im = Image.new('RGBA', (760, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((30, 30, 730, 730), fill=(22, 9, 48, 215)); d.arc((40, 40, 720, 720), -90, -90+360*max(k, .001), fill={4: '#4F8CFF', 3: '#22C07A', 2: '#FFC24B', 1: '#FF2F5E'}[n], width=56); d.text((380, 372), str(n), font=_f('ExtraBold', 190), fill='#FFFFFF', anchor='mm'); return im.resize((380, 380), Image.LANCZOS)
def pegar(im, s, x, y, k=1., alfa=1.):
    """pega s centrada en x, y con escala k y opacidad alfa"""
    if k <= .02 or alfa <= .02: return
    q = s if abs(k-1) < .004 else s.resize((max(1, int(s.width*k)), max(1, int(s.height*k))), Image.BICUBIC)
    if alfa < .99: q = q.copy(); q.putalpha(q.getchannel('A').point(lambda v: int(v*alfa)))
    im.paste(q, (int(x-q.width/2), int(y-q.height/2)), q)
