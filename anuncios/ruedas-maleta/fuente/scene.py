import bpy,sys,math,random
from mathutils import Vector
shot=sys.argv[1]; f0,f1,step=map(int,sys.argv[2:5]); W,H,SPP=map(int,sys.argv[5:8]); out=sys.argv[8]
FPS=24; pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection
def lin(h):
    v=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((c/12.92 if c<.04045 else ((c+.055)/1.055)**2.4) for c in v)+(1,)
def mat(n,c,r=.5,m=0,e=0):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=next(x for x in M.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    b.inputs['Emission Color'].default_value=lin(c); b.inputs['Emission Strength'].default_value=e; M['b']=b.name; return M
def emi(M): return M.node_tree.nodes[M['b']].inputs['Emission Strength']
def empty(p=None,loc=(0,0,0)):
    o=bpy.data.objects.new('e',None); C.objects.link(o); o.parent=p; o.location=loc; return o
def add(me,M,p=None,loc=(0,0,0),rot=(0,0,0),smooth=False):
    o=bpy.data.objects.new('o',me); C.objects.link(o); o.parent=p; o.location=loc; o.rotation_euler=rot
    if M and not me.materials: me.materials.append(M)
    if smooth:
        for q in me.polygons:q.use_smooth=True
    return o
def box(sz,M,p=None,loc=(0,0,0),bev=.01,rot=(0,0,0),seg=3):
    x,y,z=[a/2 for a in sz]; me=bpy.data.meshes.new('b')
    me.from_pydata([(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    o=add(me,M,p,loc,rot,True)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=seg; d.harden_normals=True
    return o
def lathe(prof,M,p=None,loc=(0,0,0),n=72,closed=True):
    # prof [(r,y)] about Y axis
    k=len(prof); vs=[(r*math.cos(2*pi*i/n),y,r*math.sin(2*pi*i/n)) for i in range(n) for r,y in prof]
    fs=[(i*k+j,i*k+(j+1)%k,((i+1)%n)*k+(j+1)%k,((i+1)%n)*k+j) for i in range(n) for j in range(k if closed else k-1)]
    me=bpy.data.meshes.new('l'); me.from_pydata(vs,[],fs); me.update()
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=add(me,M,p,loc,(0,0,0),True); d=o.modifiers.new('b','BEVEL'); d.width=.04*max(r for r,_ in prof); d.segments=3; d.limit_method='ANGLE'; d.angle_limit=.6; return o
def limb(a,b,r,M,p=None):
    a,b=Vector(a),Vector(b); L=(b-a).length
    pr=[(0.0001,-r)]+[(r*math.cos(t),-r*math.sin(-t) if 0 else r*math.sin(t)) for t in [(-pi/2+pi/2*i/8) for i in range(1,9)]]+[(r*math.cos(t),L+r*math.sin(t)) for t in [(pi/2*i/8) for i in range(0,8)]]+[(.0001,L+r)]
    o=lathe(pr,M,p,a,24,False); o.modifiers.clear(); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((0,1,0)).rotation_difference(b-a); return o
def ball(r,M,p=None,loc=(0,0,0),sc=(1,1,1)):
    o=limb((0,0,0),(0,1e-4,0),r,M,p); o.location=loc; o.scale=sc; return o
def key(o,attr,f,v,interp='BEZIER'):
    setattr(o,attr,v); o.keyframe_insert(attr,frame=f)
def area(loc,tgt,sz,pw,col='ffffff'):
    l=bpy.data.lights.new('a','AREA'); l.size=sz; l.energy=pw; l.color=lin(col)[:3]; o=bpy.data.objects.new('a',l); C.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
rub=mat('rub','1b1c20',.55); hub=mat('hub','aeb4bd',.35,.3); plas=mat('plas','2a2c33',.4); orange=mat('org','ff5a2c',.42)
shell=mat('shell','2f7de0',.32); shell2=mat('shell2','2568c0',.35); metal=mat('metal','c9ced6',.25,.9)
def cover(R,p,M=orange,loc=(0,0,0)):
    g=empty(p,loc); w=R*.62; t=R*.16
    pr=[(R*.72,-w/2-t*.8),(R*.72,-w/2),(R*1.0,-w/2),(R*1.0,w/2),(R*.72,w/2),(R*.72,w/2+t*.8),(R+t*.6,w/2+t*.8),(R+t,w/2+t*.3),(R+t,w*.2),(R+t*.72,w*.16),(R+t*.72,w*.06),(R+t,w*.03),(R+t,-w*.03),(R+t*.72,-w*.06),(R+t*.72,-w*.16),(R+t,-w*.2),(R+t,-w/2-t*.3),(R+t*.6,-w/2-t*.8)]
    o=lathe(pr,M,g,n=96); o.modifiers[0].width=R*.02
    return g
def wheel(R,p,loc=(0,0,0)):
    g=empty(p,loc); w=R*.6
    lathe([(R*.66,-w/2),(R,-w/2),(R,w/2),(R*.66,w/2)],rub,g)
    lathe([(R*.14,-w*.4),(R*.68,-w*.4),(R*.68,w*.4),(R*.14,w*.4)],hub,g)
    for i in range(5):
        a=2*pi*i/5; box((R*.36,w*.12,R*.16),plas,g,(R*.42*math.cos(a),-w*.41,R*.42*math.sin(a)),R*.03,(0,-a,0))
    lathe([(.0001,-w*.62),(R*.16,-w*.62),(R*.16,w*.62),(.0001,w*.62)],metal,g,n=32); return g
def caster(R,p,loc,cov=None):
    g=empty(p,loc); off=R*.62
    ws=[wheel(R,g,(0,s*off,0)) for s in(-1,1)]
    box((R*.5,R*.3,R*1.7),plas,g,(0,0,R*.6),R*.08); box((R*1.9,R*1.9,R*.42),plas,g,(0,0,R*1.45),R*.15)
    if cov:
        for x in ws: cover(R,x,cov)
    return ws
def suitcase(p,R=.042,cov=None):
    g=empty(p); base=R*(1.16 if cov else 1)
    body=empty(g,(0,0,base)); ws=[]
    for x in(-.17,.17):
        for y in(-.085,.085): ws+=caster(R,body,(x,y,0),cov)
    z=R*1.6; box((.46,.27,.66),shell,body,(0,0,z+.33),.05,seg=6)
    for i in range(6): box((.03,.285,.56),shell2,body,(-.165+.066*i,0,z+.33),.012)
    box((.012,.29,.68),plas,body,(.0,0,z+.33),.004) if 0 else None
    for y in(-.07,.07): limb((.12,y,z+.66),(.12,y,z+1.0),.009,metal,body)
    limb((.12,-.07,z+1.0),(.12,.07,z+1.0),.017,plas,body)
    return g,body,ws
def look(cam,loc,tgt):
    cam.location=loc; cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); C.objects.link(cam); S.camera=cam; cd.sensor_fit='VERTICAL'
wd=bpy.data.worlds.new('w'); S.world=wd; wd.use_nodes=True; bg=next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND')
def world(c,s): bg.inputs[0].default_value=lin(c); bg.inputs[1].default_value=s
upd=[]
def street(cov,lights):
    world('27356e',.55); rnd=random.Random(4)
    tm=[mat('t%d'%i,c,.6) for i,c in enumerate(['7d8296','70758a','888da0'])]; mes=[]
    for M in tm:
        o=box((.235,.235,.1),M,None,(0,0,-50),.014); mes.append(o)
    for i in range(-22,23):
        for j in range(-12,9):
            s=rnd.choice(mes); o=bpy.data.objects.new('t',s.data); C.objects.link(o); d=o.modifiers.new('b','BEVEL'); d.width=.014; d.segments=2
            o.location=(i*.25,j*.25,-.05-rnd.random()*.006); o.rotation_euler=(0,0,rnd.choice([0,pi/2]))
    box((14,14,.1),mat('gr','2b2d3a',.9),None,(0,0,-.13),0)
    wall=mat('wall','c98a6b',.85); trim=mat('trim','efe2d0',.7); dark=mat('dk','20263f',.3); shut=mat('sh','2f6b62',.6)
    box((14,.4,12),wall,None,(0,2.5,6),0); box((14,.5,.5),trim,None,(0,2.46,.25),.02)
    # door
    box((1.15,.1,2.3),trim,None,(1.15,2.28,1.15),.03); box((.95,.1,2.15),shut,None,(1.15,2.22,1.07),.02); ball(.04,metal,None,(.8,2.14,1.05))
    ws=[]; sil=mat('sil','2a1a18',.9)
    for r in range(3):
        for c in range(3):
            x=-1.65+c*1.65; z=3.35+r*2.05; k=r*3+c
            box((1.05,.12,1.45),trim,None,(x,2.27,z),.02); M=mat('w%d'%k,'ffc65c',.4,0,0); M.node_tree.nodes[M['b']].inputs['Base Color'].default_value=lin('1c2547')
            box((.88,.05,1.28),M,None,(x,2.215,z),0)
            for s in(-1,1): box((.3,.06,1.4),shut,None,(x+s*.68,2.24,z),.015)
            box((1.2,.3,.07),trim,None,(x,2.18,z-.77),.015)
            g=empty(None,(x+.05,2.165,z-1.3)); ball(.145,sil,g,(0,0,.64),(1,.12,1.15)); limb((0,0,.35),(0,0,.52),.06,sil,g); ball(.31,sil,g,(0,0,.17),(1.02,.05,.85))
            if k%3==1: ball(.085,sil,g,(0,0,.85),(1,.2,.9))
            if k%3==2:
                for a in(-1,1): ball(.1,sil,g,(a*.13,0,.62),(1,.12,1.7))
            if k%2==0: limb((.27,0,.3),(.36,0,.52),.04,sil,g); limb((.36,0,.52),(.27,0,.74),.04,sil,g); ball(.06,sil,g,(.26,0,.78),(1,.3,1))
            ws.append((M,g,z,k)); 
    order=[4,1,6,8,3,0,5,7,2]
    def u(f):
        for M,g,z,k in ws:
            n=order.index(k); v=lights(f,n); emi(M).default_value=2.6*v[0]; g.location.z=z-.68; g.scale.z=max(.02,v[1]); g.hide_render=v[1]<=.02
            g.rotation_euler.y=.08*math.sin(f*.5+k)*v[1]
            for ch in g.children: ch.hide_render=v[1]<=.02
    upd.append(u)
    # lamp
    limb((-1.75,1.6,0),(-1.75,1.6,2.35),.035,plas); ball(.15,mat('lamp','ffdca0',.4,0,9),None,(-1.75,1.6,2.5))
    pl=bpy.data.lights.new('p','POINT'); pl.energy=130; pl.color=lin('ffcf90')[:3]; pl.shadow_soft_size=.2; o=bpy.data.objects.new('p',pl); C.objects.link(o); o.location=(-1.75,1.3,2.5)
    area((-3,-5,7),(0,1,1.5),4,420,'9fb4ff'); area((3,-4,3),(0,0,.5),2,110,'ffd9b0')
    return suitcase(None,cov=cov)
def person(p):
    j=mat('jean','34466f',.8); hood=mat('hood','f2c14e',.8); skin=mat('skin','d99a78',.6); hair=mat('hair','3a2418',.8); shoe=mat('shoe','f4f1ec',.6)
    g=empty(p); up=empty(g); 
    limb((0,0,.86),(0,0,1.22),.17,hood,up); ball(.135,skin,up,(.02,0,1.58)); ball(.148,hair,up,(-.02,0,1.615),(1,1,.92)); limb((0,0,1.36),(0,0,1.44),.055,skin,up); ball(.11,hood,up,(-.09,0,1.38),(1,1.2,.8)); ball(.028,skin,up,(.155,0,1.56))
    legs=[]
    for s in(-1,1):
        h=empty(g,(0,s*.085,.82)); limb((0,0,0),(0,0,-.36),.085,j,h); kn=empty(h,(0,0,-.38)); limb((0,0,0),(0,0,-.32),.07,j,kn); limb((-.02,0,-.375),(.13,0,-.385),.055,shoe,kn); legs.append((h,kn,s))
    fa=empty(up,(0,.2,1.3)); limb((0,0,0),(.03,.02,-.28),.055,hood,fa); limb((.03,.02,-.28),(.15,.0,-.5),.05,hood,fa); ball(.055,skin,fa,(.18,0,-.54))
    limb((0,-.19,1.3),(-.2,-.2,1.12),.055,hood,up); limb((-.2,-.2,1.12),(-.39,-.1,1.09),.048,hood,up); ball(.055,skin,up,(-.44,-.05,1.085))
    def w(f):
        a=f/FPS*2*pi*.95
        for h,k,s in legs:
            q=a+(0 if s>0 else pi); h.rotation_euler.y=-.45*math.sin(q); k.rotation_euler.y=.75*max(0,math.cos(q))+.08
        fa.rotation_euler.y=.45*math.sin(a+pi)*-1; g.location.z=.02*abs(math.cos(a))
    upd.append(w); return g
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
rattle=0; V=.85
def roll(sc,x0,R,amt):
    g,body,ws=sc; z0=body.location.z; r=random.Random(1)
    J=[(r.uniform(-1,1),r.uniform(-1,1),r.uniform(0,1)) for _ in range(999)]
    def u(f):
        x=x0+V*f/FPS; g.location.x=x; a,b,c=J[f%999]
        body.location.z=z0+c*.012*amt; body.rotation_euler=(a*.02*amt,b*.025*amt,0)
        for w in ws: w.rotation_euler.y=(V*f/FPS)/R
    upd.append(u); return g
if shot in('wide1','wide2'):
    n1=shot=='wide1'
    def L(f,n):
        if n1: t=(f-14-n*7.5); return ((0 if t<0 else 1 if t>3 else (.3 if t%2<1 else 1)), ease((t-5)/7))
        t=(f-6-n*3.6); return ((1 if t<0 else 0), 1-ease((t+8)/7))
    sc=street(None if n1 else orange,L); g=roll(sc,-2.55 if n1 else -1.9,.042,1 if n1 else .06)
    p=person(g); p.location=(.62,-.02,0)
    g.location.y=-.2; cd.lens=42
    def c(f):
        t=f/110; look(cam,(0,-12.2+.6*t,2.5),(0,1.5,2.95))
        if n1: cam.location.z+=.012*math.sin(f*2.7)
    upd.append(c)
elif shot in('close1','close2'):
    n1=shot=='close1'; sc=street(None if n1 else orange,lambda f,n:((1,1) if n1 else(0,0))); g=roll(sc,-1.2,.042,1.1 if n1 else .05); g.location.y=-.2
    person(g).location=(.95,-.02,0); cd.lens=50; cd.dof.use_dof=True; cd.dof.aperture_fstop=1.6; r=random.Random(3)
    area((0,-2.2,1.3),(0,-.2,.1),1.2,40,'ffe6cc')
    def c(f):
        x=-1.2+V*f/FPS; j=(.006 if n1 else 0); look(cam,(x+.62+r.uniform(-j,j),-1.25,.2+r.uniform(-j,j)),(x+.08,-.25,.19)); cd.dof.focus_distance=1.1
    upd.append(c)
elif shot=='fit':
    world('ffffff',.35); bgm=mat('bg','a393f2',.9); R=.5
    box((30,30,.1),bgm,None,(0,0,-.05),0); box((30,.1,30),bgm,None,(0,7,5),0)
    ws=caster(R,None,(0,0,R*1.16)); body=box((3.2,1.9,3),shell,None,(.9,.3,R*1.16+R*1.65+1.5),.3,seg=6)
    for i in range(6): box((.16,2.0,2.5),shell2,None,(-.4+.5*i,.3,R*1.16+R*1.65+1.5),.06)
    cv=cover(R,ws[0]); c2=cover(R,ws[1]); cd.lens=60
    area((-4,-5,6),(0,0,1),3,700,'fff2e6'); area((5,-4,3),(0,0,1),3,260,'dfe9ff'); area((0,-6,1.2),(0,0,.6),2,90)
    def u(f):
        t=ease((f-26)/20); y=-1.75*(1-t); s=1+.17*math.sin(pi*min(1,max(0,(f-36)/12)))
        if f>48: s=1+.07*math.exp(-(f-48)/4)*math.cos((f-48)*1.1)
        cv.location.y=y; cv.scale=(s,1,s); cv.rotation_euler=(0.35*(1-t),(f-46)*.03 if f<46 else 0,.55*(1-t)); cv.location.z=.12*(1-t)
        sp=max(0,f-58); 
        for w in ws: w.rotation_euler.y=.004*sp*sp if sp<20 else 1.6+.16*(sp-20)
        a=-.62+.0035*f; d=6.9-.012*f; look(cam,(math.sin(a)*d,-math.cos(a)*d,1.75),(-.02,-.35,.95))
    upd.append(u)
elif shot=='end':
    world('ffffff',.4); bgm=mat('bg','a393f2',.9)
    box((30,30,.1),bgm,None,(0,0,-.05),0); box((30,.1,30),bgm,None,(0,5,5),0)
    g,b,ws=suitcase(None,cov=orange); g.scale=(2,2,2); g.location=(0,1.3,0); g.rotation_euler.z=.5
    cs=[orange,mat('c2','2bb39a',.42),mat('c3','ffc83d',.42),mat('c4','23262e',.45)]; R=.17; hs=[]
    for i,M in enumerate(cs): h=cover(R,None,M,(-.69+.46*i,-.85-.0*i,R*1.16)); h.rotation_euler.z=.35; hs.append(h)
    area((-3,-4,5),(0,0,.8),3,330,'fff2e6'); area((4,-3,2.5),(0,0,.8),3,130,'dfe9ff'); cd.lens=55
    def u(f):
        for i,h in enumerate(hs):
            t=max(0,f-4-i*4); s=1-math.exp(-t/2.6)*math.cos(t*.55); s=max(.001,s); h.scale=(s,s,s)
        g.rotation_euler.z=.5+.004*f; look(cam,(0,-8.4+.004*f,1.9),(0,0,1.42))
    upd.append(u)
S.render.engine='CYCLES'; c=S.cycles; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.caustics_reflective=False
S.render.use_persistent_data=True; S.render.resolution_x=W; S.render.resolution_y=H; S.render.use_motion_blur=False
S.view_settings.view_transform='AgX'; 
try: S.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
S.view_settings.exposure=.2; S.render.image_settings.file_format='PNG'
for f in range(f0,f1,step):
    for u in upd:u(f)
    S.render.filepath=f'{out}/{shot}_{f:04d}.png'; bpy.ops.render.render(write_still=True)
