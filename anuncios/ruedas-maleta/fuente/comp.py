import os,subprocess,math
from PIL import Image,ImageDraw,ImageFont
D=[('wide1',100,2),('close1',66,1),('fit',110,1),('close2',64,1),('wide2',54,2),('end',84,1)]
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
def F_(s): return ImageFont.truetype(F,s)
W,H=1080,1920
def cap(txt,size,fg='white',bg=None):
    f=F_(size); L=txt.split('\n'); d=ImageDraw.Draw(Image.new('RGBA',(1,1))); ws=[d.textlength(l,font=f) for l in L]; lh=int(size*(1.36 if bg else 1.08)); w=int(max(ws))+90; h=lh*len(L)+60
    im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im)
    if bg:
        for i,l in enumerate(L): d.rounded_rectangle(((w-ws[i])/2-32,20+i*lh,(w+ws[i])/2+32,20+(i+1)*lh+4),24,fill=bg)
    for i,l in enumerate(L): d.text((w/2,20+i*lh+lh/2),l,font=f,fill=fg,anchor='mm',**({} if bg else dict(stroke_width=9,stroke_fill='#14162a')))
    assert w<=1040,(txt,w); return im
O='#ff5a2c';K='#14162a'
# shot, in, out, image, centre-y
C=[('wide1',0,40,cap('5:00 AM',150),1130),('wide1',40,100,cap('Y todo tu edificio\nsabe que te vas',92,K,'white'),1130),
('close1',5,30,cap('No eres tú.',120),380),('close1',30,66,cap('Son tus\nRUEDAS',170,'#ffd23f'),420),
('fit',4,48,cap('Fundas de silicona',92,K,'white'),330),('fit',49,110,cap('Encajan y listo',104,'white',O),330),
('close2',6,34,cap('Mismo suelo.',120),380),('close2',34,64,cap('Misma maleta.',120),380),
('wide2',5,54,cap('Shhh…',170),1130),
('end',2,84,cap('Tus vecinos te lo\nagradecerán',96,K,'white'),330),('end',26,84,cap('Enlace aquí abajo',76,'white',O),1130)]
note=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',26)
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i mix.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart ad.mp4'.split(),stdin=subprocess.PIPE)
for s,n,st in D:
    for f in range(n):
        im=Image.open(f'fr/{s}_{f//st*st:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS)
        for c,a,b,t,y in C:
            if c==s and a<=f<b:
                k=f-a; z=1-math.exp(-(k+1)/1.6)*math.cos((k+1)*.7)*.6
                q=t if abs(z-1)<.004 else t.resize((int(t.width*z),int(t.height*z)),Image.BICUBIC); im.paste(q,((W-q.width)//2,y-q.height//2),q)
        ImageDraw.Draw(im).text((W/2,130),'Recreación 3D',font=note,fill='white',anchor='mm',stroke_width=2,stroke_fill=K)
        p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
