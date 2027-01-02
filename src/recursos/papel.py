"""papel pintado original, repetible: rayas anchas y ramitas"""
import numpy as np; from PIL import Image,ImageDraw,ImageFilter
n=2048; S=Image.new('RGB',(n,n),'#1F5358'); d=ImageDraw.Draw(S)
for i in range(4): d.rectangle((i*512+256,0,i*512+511,n),fill='#1A474D'); [d.rectangle((i*512+q-3,0,i*512+q+3,n),fill='#3C7470') for q in (256,508)]
def rama(x,y):
    for dx in (-n,0,n):
        for dy in (-n,0,n):
            X,Y=x+dx,y+dy; d.line((X,Y+70,X,Y-60),fill='#C79A4B',width=7); d.ellipse((X-15,Y-92,X+15,Y-52),fill='#D9A755')
            for k,z in ((-1,20),(1,20),(-1,-22),(1,-22)): d.polygon([(X,Y+z+18),(X+k*30,Y+z-4),(X+k*52,Y+z-34),(X+k*16,Y+z-20)],fill='#B9873C')
for i in range(8):
    for j in range(4): rama(i*256+128-0,j*512+(128 if i%2 else 384))
a=np.asarray(S).astype(float); r=np.random.default_rng(1).normal(size=(n,n)); a+=r[...,None]*5; Image.fromarray(a.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)).save('tx/papel_d.jpg',quality=93)
