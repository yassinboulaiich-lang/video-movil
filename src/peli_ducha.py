"""peli_ducha.py <carpeta con filme_*.png>: monta la pelicula del techo (a = lo que paso, r = rebobinado, b = lo que te gustaria)"""
import sys, os, glob
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); O = os.path.join(R, 'build', 'ducha_peli'); os.makedirs(O, exist_ok=True); F = '/usr/share/fonts/opentype/montserrat/Montserrat-ExtraBold.otf'
fs = sorted(glob.glob(os.path.join(sys.argv[1], 'filme_*.png'))); n = len(fs); ft = lambda s: ImageFont.truetype(F, s)
def boc(im, txt, c, ct, tam):
    d = ImageDraw.Draw(im); w = d.textlength(txt, font=ft(tam)); x0, y0 = 24, 22; d.rounded_rectangle((x0, y0, x0+w+44, y0+tam+34), 22, fill=c, outline='#2B2340', width=5); d.polygon([(x0+60, y0+tam+31), (x0+104, y0+tam+31), (x0+92, y0+tam+66)], fill=c); d.text((x0+22, y0+10), txt, font=ft(tam), fill=ct)
def tri(d, x, y, s, c, izq): d.polygon([(x+s, y), (x+s, y+s*1.1), (x, y+s*.55)] if izq else [(x, y), (x, y+s*1.1), (x+s, y+s*.55)], fill=c)
for i, f in enumerate(fs):
    a = Image.open(f).convert('RGB'); k = i/(n-1)
    x = a.copy(); (boc(x, 'VALE.', '#FFFFFF', '#2B2340', 56) if k > .62 else None); tri(ImageDraw.Draw(x), 424, 24, 32, '#FFFFFF', False); x.save(f'{O}/a{i:02d}.png')
    y = ImageEnhance.Color(a).enhance(1.25); (boc(y, '¡PUES NO!', '#FFC94D', '#8E1F32', 56) if k > .15 else None); tri(ImageDraw.Draw(y), 424, 24, 32, '#FFFFFF', False); y.save(f'{O}/b{i:02d}.png')
    r = ImageEnhance.Color(Image.open(fs[n-1-i]).convert('RGB')).enhance(.25); d = ImageDraw.Draw(r); [d.rectangle((0, (h*83+i*37) % 360, 480, (h*83+i*37) % 360+9), fill='#EDEDFF') for h in range(4)]; [tri(d, 200+44*q, 145, 54, '#FFFFFF', True) for q in (0, 1)]; r.save(f'{O}/r{i:02d}.png')
print(n, 'fotogramas por version')
