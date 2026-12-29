"""Capa nitida por encima de la imagen: barra de ENFADO y subtitulo (palabra activa en blanco, las demas en gris, clave en recuadro)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/usr/share/fonts/opentype/montserrat/Montserrat-%s.otf'; X4 = 2
def ancho(ps, T=70): fb = ImageFont.truetype(F % 'ExtraBold', T); return sum(fb.getlength(p)+20 for p in ps)-20
def capa(k=None, palabras=(), act=0, clave=False, nombre='ENFADO', bajo=(47, 150, 255), alto=(255, 38, 52), W=1080, H=1920):
    s = X4; im = Image.new('RGBA', (W*s, H*s), (0, 0, 0, 0)); som = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = ImageDraw.Draw(som); R = lambda *a: [v*s for v in a]
    if k is not None:
        x, y0, y1 = 172, *((900, 530) if len(nombre) > 7 else (1120, 650)); u = min(max((k-.25)/.45, 0), 1); u = u*u*(3-2*u); c = tuple(int(a+(b-a)*u) for a, b in zip(bajo, alto)); q.rounded_rectangle(R(x-34, y1-14, x+34, y0+14), 34*s, fill=(8, 4, 26, 200)); d.rounded_rectangle(R(x-30, y1-10, x+30, y0+10), 30*s, fill=(16, 9, 38, 235), outline=(255, 244, 224, 255), width=5*s); y = y0-(y0-y1)*k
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
