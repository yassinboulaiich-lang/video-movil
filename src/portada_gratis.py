"""Portada de «gratis»: python src/portada_gratis.py <fotograma.png> <salida.png>"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/montserrat/Montserrat-Black.otf'; D=210
a=Image.open(sys.argv[1]).convert('RGB'); im=Image.new('RGB',a.size)
im.paste(a.crop((0,0,1080,1)).resize((1080,D)),(0,0))  # prolonga pared y cable
im.paste(a,(0,D)); im=im.convert('RGBA'); capa=Image.new('RGBA',im.size); d=ImageDraw.Draw(capa)
for t,y,s,c in (('¿GRATIS?',345,160,'#FFD84A'),('ES UNA TRAMPA',500,100,'#FFFFFF')):
    f=ImageFont.truetype(F,s); assert d.textlength(t,font=f)<900,d.textlength(t,font=f)
    d.text((540,y),t,font=f,fill=c,anchor='mm',stroke_width=12,stroke_fill='#2B0A4A')
som=Image.new('RGBA',im.size,(10,0,30,0)); som.putalpha(capa.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.75)))
im.alpha_composite(som,(0,8)); im.alpha_composite(capa); im.convert('RGB').save(sys.argv[2])
