"""pizarra con miles de marcas de tiza, en grupos de cinco"""
import numpy as np; from PIL import Image,ImageDraw,ImageFilter
n=4096; r=np.random.default_rng(3); S=Image.new('RGB',(n,n),'#24352F'); k=Image.new('L',(n,n),0); d=ImageDraw.Draw(k)
for j in range(34):
    for i in range(30):
        x=40+i*136+r.uniform(-8,8); y=30+j*120+r.uniform(-6,6); v=int(r.uniform(150,235))
        for q in range(4): a=x+q*21+r.uniform(-3,3); d.line((a,y+r.uniform(0,8),a+r.uniform(-5,5),y+84+r.uniform(-6,6)),fill=v,width=int(r.uniform(5,8)))
        d.line((x-12,y+66+r.uniform(-8,8),x+80,y+20+r.uniform(-8,8)),fill=v,width=6)
g=np.asarray(k.filter(ImageFilter.GaussianBlur(1))).astype(float)*(.55+.45*r.random((n,n))); a=np.asarray(S).astype(float); m=np.asarray(Image.fromarray((r.random((64,64))*255).astype('uint8')).resize((n,n),Image.BICUBIC)).astype(float)/255
a=a*(.85+.3*m[...,None]); a=a+(np.array([238,232,214])-a)*(g/255)[...,None]; Image.fromarray(a.clip(0,255).astype('uint8')).save('tx/rayas_d.jpg',quality=92)
