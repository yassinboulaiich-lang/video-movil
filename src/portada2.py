"""python src/portada2.py <fotograma.png> <salida.png> "LINEA 1:tam:color" ...  (texto de portada, zona y 300-700)"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/montserrat/Montserrat-Black.otf'; im=Image.open(sys.argv[1]).convert('RGBA'); c=Image.new('RGBA',im.size); d=ImageDraw.Draw(c); y=300
for l in sys.argv[3:]:
    t,s,k=l.rsplit(':',2); s=int(s); f=ImageFont.truetype(F,s); assert d.textlength(t,font=f)<900,(t,d.textlength(t,font=f)); y+=s*.55; d.text((540,y),t,font=f,fill=k,anchor='mm',stroke_width=10,stroke_fill='#150C14'); y+=s*.55
b=Image.new('RGBA',im.size,(8,4,12,0)); b.putalpha(c.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.8))); im.alpha_composite(b,(0,8)); im.alpha_composite(c); im.convert('RGB').save(sys.argv[2])
