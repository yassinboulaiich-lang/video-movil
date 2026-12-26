"""Personajes: volumen unico por voxeles (campo de distancia), esqueleto y cara."""
import bpy, numpy as np, os, hashlib
from mathutils import Matrix, Vector
from skimage.measure import marching_cubes
from scipy.interpolate import RegularGridInterpolator
from scipy.sparse import coo_matrix, diags
from materiales import mat, mat_cuerpo, hexc

CACHE = os.path.join(os.path.dirname(__file__), '..', 'build', 'cache'); os.makedirs(CACHE, exist_ok=True)
V = lambda *a: np.array(a, float)
def nrm(v): v = np.asarray(v, float); return v/(np.linalg.norm(v)+1e-9)

# ---------- campo de distancia ----------
def elip(p, c, r):
    q = (p-np.array(c))/np.array(r); k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q/np.array(r), axis=-1)
    return k0*(k0-1)/(k1+1e-6)
def caps(p, a, b, ra, rb):
    a = np.array(a); b = np.array(b); ba = b-a; h = np.clip(((p-a)@ba)/(ba@ba), 0, 1)
    return np.linalg.norm(p-a-h[..., None]*ba, axis=-1)-(ra+(rb-ra)*h)
def smin(a, b, k):
    h = np.clip(k-np.abs(a-b), 0, None)/k; return np.minimum(a, b)-h*h*k*.25
def smax(a, b, k): return -smin(-a, -b, k)
def malla(f, lo, hi, paso):
    ejes = [np.arange(lo[i], hi[i]+paso, paso) for i in range(3)]
    P = np.stack(np.meshgrid(*ejes, indexing='ij'), -1).astype(np.float32)
    v, t, _, _ = marching_cubes(f(P), 0, spacing=(paso,)*3)
    return v+np.array(lo), t[:, ::-1]
def suaviza(v, t, n=4, l=.5):
    A = ady(len(v), t)
    for i in range(n): v = v+l*(A@v-v); v = v-.52*(A@v-v)
    return v
def ady(n, t):
    i = np.r_[t[:, 0], t[:, 1], t[:, 2], t[:, 1], t[:, 2], t[:, 0]]; j = np.r_[t[:, 1], t[:, 2], t[:, 0], t[:, 0], t[:, 1], t[:, 2]]
    A = coo_matrix((np.ones(len(i)), (i, j)), (n, n)).tocsr(); A.data[:] = 1
    return diags(1/np.maximum(A.sum(1).A1 if hasattr(A.sum(1), 'A1') else np.asarray(A.sum(1)).ravel(), 1))@A
def normales(v, t):
    n = np.zeros_like(v); f = np.cross(v[t[:, 1]]-v[t[:, 0]], v[t[:, 2]]-v[t[:, 0]])
    for k in range(3): np.add.at(n, t[:, k], f)
    return n/(np.linalg.norm(n, axis=1, keepdims=True)+1e-12)
def cache(clave, fn):
    h = os.path.join(CACHE, hashlib.md5(clave.encode()).hexdigest()+'.npz')
    if os.path.exists(h): return dict(np.load(h))
    d = fn(); np.savez(h+f'.{os.getpid()}.npz', **d); os.replace(h+f'.{os.getpid()}.npz', h); return d
def objeto(nombre, v, t, m, col=None):
    me = bpy.data.meshes.new(nombre); me.from_pydata([tuple(x) for x in v], [], [tuple(int(i) for i in x) for x in t])
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.update()
    o = bpy.data.objects.new(nombre, me); (col or bpy.context.scene.collection).objects.link(o)
    if m: me.materials.append(m)
    return o
def esculpe(nombre, f, lo, hi, paso, m, suave=4):
    clave = nombre+str(paso)+str(f.__code__.co_code)+str(f.__code__.co_consts)
    def g():
        v, t = malla(f, lo, hi, paso); return dict(v=suaviza(v, t, suave), t=t)
    d = cache(clave, g); return objeto(nombre, d['v'], d['t'], m)

# ---------- rotaciones ----------
def rot(eje, g):
    return np.array(Matrix.Rotation(np.radians(g), 3, eje))
def eul(x=0, y=0, z=0): return rot('Z', z)@rot('Y', y)@rot('X', x)
def marco(d, n):
    d = nrm(d); n = np.asarray(n, float); n = nrm(n-d*(n@d)); return np.stack([d, n, np.cross(d, n)], 1)
def estira(d, s): d = nrm(d); return np.eye(3)+(s-1)*np.outer(d, d)

# ---------- esqueleto humano ----------
HIP, CHE = V(0, 0, .46), V(0, 0, .62)
SH, EL, WR = V(.145, 0, .775), V(.315, 0, .605), V(.475, 0, .445)
LE, KN, AN = V(.095, 0, .42), V(.10, 0, .24), V(.10, 0, .075)
NK, HD = V(0, 0, .83), V(0, .02, .95)
esp = lambda v, s: v*V(s, 1, 1)

def partes(p):
    d = {}
    d['cad'] = smin(elip(p, (0, 0, .47), (.175, .145, .13)), caps(p, (0, 0, .47), (0, 0, .56), .155, .15), .05)
    d['pec'] = smin(caps(p, (0, 0, .58), (0, 0, .74), .15, .135), caps(p, (-.10, 0, .765), (.10, 0, .765), .072, .072), .08)
    d['cue'] = caps(p, (0, 0, .80), (0, 0, .95), .066, .07)
    h = smin(elip(p, (0, 0, 1.235), (.335, .30, .355)), elip(p, (0, -.03, 1.105), (.285, .25, .215)), .12)
    h = smin(h, elip(p, (0, -.315, 1.135), (.045, .05, .038)), .035)
    for s in (-1, 1):
        o = smin(h, elip(p, (s*.335, .015, 1.16), (.045, .06, .08)), .03)
        h = smax(o, -elip(p, (s*.385, -.025, 1.165), (.02, .035, .045)), .02)
    d['cab'] = h
    for s, n in ((1, 'I'), (-1, 'D')):
        d['bra'+n] = caps(p, esp(SH, s), esp(EL, s), .064, .054); d['ant'+n] = caps(p, esp(EL, s), esp(WR, s), .054, .04)
        u = nrm(V(s, 0, -1)); pal = nrm(V(-s, 0, -1)); w = esp(WR, s)
        q = lambda a, b, c: w+u*a+pal*b+V(0, -1, 0)*c     # a=dedos, b=palma, c=pulgar
        m = caps(p, q(.045, 0, -.012), q(.06, 0, .012), .044, .044)
        for c, l in ((.032, .125), (0, .138), (-.032, .122)):
            m = smin(m, caps(p, q(.07, 0, c*.8), q(l, .008, c*1.08), .0205, .0185), .013)
        m = smin(m, caps(p, q(.03, .008, .025), q(.075, .016, .078), .024, .019), .022)
        d['man'+n] = m
        d['mus'+n] = caps(p, esp(LE, s), esp(KN, s), .088, .072); d['gem'+n] = caps(p, esp(KN, s), esp(AN, s), .072, .06)
        d['pie'+n] = smax(smin(elip(p, (s*.10, -.045, .055), (.075, .125, .06)), elip(p, (s*.10, .02, .06), (.068, .08, .06)), .04), .004-p[..., 2], .02)
    return d
HUESOS = ['cad', 'pec', 'cue', 'cab']+[a+b for b in 'ID' for a in ('bra', 'ant', 'man', 'mus', 'gem', 'pie')]
def cuerpo_sdf(p):
    d = partes(p); r = smin(d['cad'], d['pec'], .09)
    for n in 'ID':
        b = smin(smin(d['bra'+n], d['ant'+n], .03), d['man'+n], .03); r = smin(r, b, .055)
    pi = [smin(smin(d['mus'+n], d['gem'+n], .03), d['pie'+n], .03) for n in 'ID']
    r = smin(r, smin(pi[0], pi[1], .012), .05)
    return smin(smin(r, d['cue'], .05), d['cab'], .05)

def cuerpo_humano(manga, pant, cuello):
    def g():
        v, t = malla(cuerpo_sdf, (-.68, -.42, -.03), (.68, .36, 1.64), .0125); v = suaviza(v, t, 3)
        d = partes(v); D = np.stack([d[h] for h in HUESOS], 1); m = D.min(1, keepdims=True)
        W = np.exp(-((D-m)/.016)); W[W < 1e-3] = 0; W /= W.sum(1, keepdims=True)
        A = ady(len(v), t)
        for _ in range(6): W = .5*W+.5*(A@W)
        W[W < .01] = 0; W /= W.sum(1, keepdims=True)
        k = np.array(HUESOS)[D.argmin(1)]; ax = np.abs(v[:, 0]); brazo = np.isin(k, ['braI', 'antI', 'manI', 'braD', 'antD', 'manD'])
        s = ((ax-.145)-(v[:, 2]-.775))/np.sqrt(2)
        cue = (cuello-np.clip(-v[:, 1], 0, 1)*.28)-v[:, 2]
        cue[np.isin(k, ['cab'])] = -.1
        cam = np.where(brazo, manga-s, np.minimum(cue, .1)); cam = np.minimum(cam, v[:, 2]-.44+100*brazo)
        pan = np.where(brazo, -.1, np.minimum(.44-v[:, 2]+.002, v[:, 2]-pant))
        zap = np.where(brazo, -.1, .098-v[:, 2]-np.clip(v[:, 1], -.02, .1)*.0)
        n = normales(v, t); sm = lambda x: np.clip(x/.012, 0, 1)
        v = v+n*(sm(cam)*.013+sm(pan)*.007+sm(zap)*.006)[:, None]
        return dict(v=v, t=t, W=W, cam=cam, pan=pan, zap=zap)
    return cache(f'hum8 {manga} {pant} {cuello}', g)
def mapa_cara(f, clave, z0, z1, x1, y0=-.7):
    def g():
        xs = np.linspace(-x1, x1, 90); zs = np.linspace(z0, z1, 90); X, Z = np.meshgrid(xs, zs, indexing='ij'); Y = np.full(X.shape, y0)
        for _ in range(90): Y += np.clip(f(np.stack([X, Y, Z], -1)), -.05, .05)*.9; Y = np.minimum(Y, .05)
        return dict(xs=xs, zs=zs, Y=Y)
    d = cache(clave, g); I = RegularGridInterpolator((d['xs'], d['zs']), d['Y'], bounds_error=False, fill_value=0.)
    return lambda x, z: I(np.stack([np.asarray(x, float), np.asarray(z, float)], -1)).reshape(np.shape(x))

# ---------- cara ----------
def casquete(r, ang, n=20, m=28, polo=(0, -1, 0)):
    """casquete esferico hacia -Y"""
    v = [(0, -r, 0)]; t = []
    for i in range(1, n+1):
        a = np.radians(ang)*i/n
        for j in range(m): b = 2*np.pi*j/m; v.append((r*np.sin(a)*np.cos(b), -r*np.cos(a), r*np.sin(a)*np.sin(b)))
    for j in range(m): t.append((0, 1+j, 1+(j+1) % m))
    for i in range(n-1):
        for j in range(m): a = 1+i*m+j; b = 1+i*m+(j+1) % m; t.append((a, a+m, b+m, b))
    return np.array(v), t
class Cara:
    """Ojos con parpados, cejas y boca que se deforman sobre la superficie de la cabeza."""
    BASE = dict(gx=0, gz=0, lid=0., low=0., lidrol=0, bz=0., brol=0., bcurv=.25, w=.085, open=0., smile=.5, bx=0., bocaz=0., teeth=1., tongue=1., pup=1., rub=0.)
    def __init__(s, y, ojos, rojo, piel, pelo, ceja=(.0, .15), boca=-.19, iris='#3A2418', esc=1.):
        s.y = y; s.ojos = ojos; s.boca = boca; s.ceja = ceja; s.esc = esc; s.rojo = rojo; s.objs = []; s.ojo = []
        blanco = mat('ojo_blanco', '#FBF6EC', .25); ir = mat('iris'+iris, iris, .2); br = mat('brillo', '#FFFFFF', .2, emis=1.2)
        par = mat('parpado'+piel, piel, .6)
        for sd in (-1, 1):
            x = ojos[0]*sd; z = ojos[1]; yy = float(y(x, z))+rojo[1]*.42
            incl = np.degrees(np.arctan2(float(y(x+.03*sd, z)-y(x-.03*sd, z)), .06))*sd*.6
            L = Matrix.Translation((x, yy, z))@Matrix.Rotation(np.radians(incl), 4, 'Z')@Matrix.Diagonal((*rojo, 1))
            e = {}
            for n, r, a, m in (('bla', 1, 180, blanco), ('iri', 1.016, 31, ir), ('bri', 1.03, 8.5, br), ('bri2', 1.03, 4.5, br), ('sup', 1.075, 90, par), ('inf', 1.07, 90, par)):
                v, t = casquete(r, a); e[n] = objeto('cara_'+n, v, t, m); e['v'+n] = np.array(v); s.objs.append(e[n])
            s.ojo.append((sd, L, e))
        s.mceja = mat('ceja'+pelo, pelo, .8)
        s.mb = mat('boca_dentro', '#5A1A22', .6); s.md = mat('dientes', '#FFF9EE', .35); s.ml = mat('lengua', '#E8707A', .5); s.mc = mat('comisura', '#6B2E2A', .7)
        s.o = {n: objeto('cara_'+n, [(0, 0, 0)], [], m) for n, m in (('cejaI', s.mceja), ('cejaD', s.mceja), ('boca', s.mb), ('dien', s.md), ('leng', s.ml), ('labio', s.mc))}
        s.objs += list(s.o.values())
    def tubo(s, o, x, z, r, fuera, plano=.75):
        """tubo conico apoyado en la superficie"""
        P = np.stack([x, s.y(x, z)-fuera, z], 1); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)+1e-9
        N = np.tile(V(0, -1, 0), (len(P), 1)); B = np.cross(T, N); B /= np.linalg.norm(B, axis=1, keepdims=True)+1e-9; N = np.cross(B, T)
        m = 12; a = np.linspace(0, 2*np.pi, m, endpoint=False)
        v = (P[:, None]+r[:, None, None]*(np.cos(a)[None, :, None]*B[:, None]+plano*np.sin(a)[None, :, None]*N[:, None])).reshape(-1, 3)
        t = [(i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j) for i in range(len(P)-1) for j in range(m)]
        s.pon(o, v, t)
    def pon(s, o, v, t):
        me = o.data; me.clear_geometry(); me.from_pydata([tuple(q) for q in v], [], t)
        me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.update()
    def franja(s, o, x, zu, zl, fuera, n=8):
        k = np.linspace(0, 1, n)[None]; Z = zu[:, None]*(1-k)+zl[:, None]*k; X = np.repeat(x[:, None], n, 1); Y = s.y(X, Z)-fuera
        s.pon(o, np.stack([X, Y, Z], -1).reshape(-1, 3), [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(x)-1) for j in range(n-1)])
    def actualiza(s, M, e):
        E = {**s.BASE, **e}; k = s.esc
        for sd, L, ob in s.ojo:
            W = M@L
            def pon(n, Q, dx=1.):
                v0 = e_v[n]; v = v0*V(dx, 1, dx); v = v*(np.linalg.norm(v0, axis=1, keepdims=True)/(np.linalg.norm(v, axis=1, keepdims=True)+1e-9)); ob[n].data.vertices.foreach_set('co', (v@Q.T).astype(np.float32).ravel()); ob[n].data.update(); ob[n].matrix_world = W
            e_v = {q: ob['v'+q] for q in ('bla', 'iri', 'bri', 'bri2', 'sup', 'inf')}
            g = lambda ax, az: rot('Z', ax)@rot('X', az)
            gx, gz = E['gx']*27, E['gz']*27; ob['bla'].matrix_world = W
            pon('iri', g(gx, -gz), E['pup']); pon('bri', g(gx+9, -gz-12)); pon('bri2', g(gx-11, -gz+11))
            lid = min(E['lid']+(E.get('guino', 0) if sd > 0 else 0), 1.)
            sup = 78-lid*98; inf = -78+max(E['low'], lid*.55)*88; inf = min(inf, sup+4) if lid < .97 else -18
            pon('sup', rot('Y', E['lidrol']*sd)@rot('X', -(sup+90))); pon('inf', rot('X', -(inf-90)))
        u = np.linspace(-1, 1, 15); rr = np.sqrt(np.clip(1-np.abs(u)**4, 0, 1))
        for sd, n in ((-1, 'cejaI'), (1, 'cejaD')):
            x0 = (s.ojos[0]+s.ceja[0])*sd; ho = .075*k
            z = s.ojos[1]+s.ceja[1]*k+E['bz']*.07*k+E.get('bz'+('m' if sd < 0 else 'p'), 0)*.07*k-u*sd*np.tan(np.radians(E['brol']))*ho-E['bcurv']*.045*k*u*u
            s.tubo(s.o[n], x0+u*ho, z, .0185*k*rr+.001, .008*k)
        w = E['w']*k; op = E['open']*k; z0 = s.boca_z+E['bocaz']*k; x = np.linspace(-1, 1, 25); cx = E['bx']*k
        arc = E['smile']*.055*k*(x*x-.35)
        env = np.sqrt(np.clip(1-x*x, 0, 1)); zu = z0+arc+op*.28*env; zl = z0+arc-op*.72*env
        X = cx+x*w
        s.franja(s.o['boca'], X, zu, zl, .0035*k)
        ab = op > .012*k
        for n in ('dien', 'leng', 'boca'): s.o[n].hide_render = bool(not ab)
        if ab:
            q = np.abs(x) < .93; s.franja(s.o['dien'], X[q], zu[q], np.maximum(zu[q]-min(.024*k, op*.3)*env[q]**.5, zl[q]), .0055*k)
            s.o['dien'].hide_render = bool(E['teeth'] < .5)
            q = np.abs(x) < .8; top = zl[q]+(op*.36)*np.clip(1-(x[q]/.8)**2, 0, 1)**.6; s.franja(s.o['leng'], X[q], np.minimum(top, zu[q]), zl[q], .006*k); s.o['leng'].hide_render = bool(E['tongue'] < .5)
            a = np.linspace(0, 2*np.pi, 49); cz = np.where(np.sin(a) > 0, .28, .72)*op*np.sin(a); c = np.cos(a); LX = cx+c*w; LZ = z0+E['smile']*.055*k*(c*c-.35)+cz; r = np.full(49, .0055*k)
        else: LX = X; LZ = z0+arc; r = .0095*k*np.sqrt(np.clip(1-np.abs(x)**6, 0.02, 1))
        s.tubo(s.o['labio'], LX, LZ, r, .003*k)
        for n in s.o: s.o[n].matrix_world = M
    @property
    def boca_z(s): return s.ojos[1]+s.boca

PELOS = {}
def pelo(estilo):
    def base(p, frente=.0, g=.034, corte=1.24, k=.05):
        h = elip(p, (0, .015, 1.25), (.335+g, .30+g, .355+g))
        return h, smax(h, (corte+frente)-p[..., 2]-p[..., 1]*1.25, k)
    def f(p):
        h, b = base(p)
        if estilo == 'nico':
            b = smin(b, caps(p, (-.10, -.10, 1.555), (.17, -.245, 1.585), .125, .062), .09)
            b = smin(b, caps(p, (-.08, .0, 1.59), (.06, -.10, 1.70), .125, .045), .09)
            return smin(b, caps(p, (-.12, .10, 1.55), (-.20, .09, 1.645), .12, .045), .08)
        if estilo == 'melena':
            b = smin(b, smax(elip(p, (0, .09, 1.12), (.40, .27, .43)), -(p[..., 1]+.03+.0*p[..., 0]), .05), .05)
            return smin(b, elip(p, (.13, -.19, 1.52), (.2, .12, .075)), .06)
        if estilo == 'mono': return smin(b, elip(p, (0, .06, 1.70), (.13, .13, .12)), .03)
        if estilo == 'rizos':
            for c in ((0, 0, 1.6), (.2, 0, 1.54), (-.2, 0, 1.54), (.3, .06, 1.38), (-.3, .06, 1.38), (.1, -.17, 1.55), (-.1, -.17, 1.55), (0, .22, 1.5), (.2, .2, 1.35), (-.2, .2, 1.35)): b = smin(b, elip(p, c, (.125,)*3), .03)
            return b
        if estilo == 'raya': return smin(b, caps(p, (-.17, -.13, 1.54), (.2, -.19, 1.545), .055, .08), .05)
        if estilo == 'punta': return smin(b, caps(p, (0, -.04, 1.56), (0, -.17, 1.74), .14, .045), .07)
        if estilo == 'coleta': return smin(smin(b, elip(p, (0, .37, 1.42), (.07,)*3), .03), caps(p, (0, .42, 1.40), (0, .47, 1.08), .10, .045), .05)
        if estilo == 'calvo': return smax(h, (1.02)-p[..., 2]-(p[..., 1]-.12)*2, .04)+np.clip(p[..., 2]-1.30, 0, 1)*.9
        return b
    d = cache('pelo5 '+estilo, lambda: (lambda v, t: dict(v=suaviza(v, t, 5), t=t))(*malla(f, (-.52, -.42, .6), (.52, .62, 1.9), .0145)))
    return d

class Humano:
    def __init__(s, nombre='Nico', piel='#E3B98F', pelo_c='#4A2C20', estilo='nico', camisa='#7C93AE', pant='#6B82A0', zap='#C9584A', manga=.50, bajo=.10, cuello=.835, esc=1., iris='#3A2418', ribete=None, dibujo=None, zapato=None):
        d = cuerpo_humano(manga, bajo, cuello); s.v = d['v']; s.W = d['W']; s.esc = esc; s.n = nombre
        s.obj = objeto(nombre, d['v'], d['t'], mat_cuerpo(nombre, piel, camisa, pant, zap, ribete or camisa, dibujo))
        me = s.obj.data
        for a in ('cam', 'pan', 'zap'): me.attributes.new(a, 'FLOAT', 'POINT').data.foreach_set('value', d[a].astype(np.float32))
        me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', d['v'].astype(np.float32).ravel())
        h = pelo(estilo); s.pelo = objeto(nombre+'_pelo', h['v'], h['t'], mat('pelo'+pelo_c, pelo_c, .62, ruido=.12))
        y = mapa_cara(lambda p: partes(p)['cab'], 'cara_h4', .85, 1.6, .36)
        s.cara = Cara( y, (.122, 1.225), (.090, .058, .114), piel, pelo_c, boca=-.20, iris=iris)
        s.objs = [s.obj, s.pelo]+s.cara.objs; s.pose = {}
    def corta(s, z):
        g = s.obj.vertex_groups.new(name='v'); g.add([int(i) for i in np.where(s.v[:, 2] > z)[0]], 1., 'ADD'); m = s.obj.modifiers.new('m', 'MASK'); m.vertex_group = 'v'; return s
    def ver(s, si):
        for o in s.objs: o.hide_render = not si; o.hide_viewport = not si
    def posa(s, pos=(0, 0, 0), giro=0, incl=None, hip=(0, 0, 0), hipr=(0, 0, 0), pecho=(0, 0, 0), cab=(0, 0, 0), manoI=None, manoD=None, codoI=(.6, .5, -.6), codoD=(-.6, .5, -.6),
             dedI=None, dedD=None, palI=None, palD=None, pieI=None, pieD=None, rodI=(0, -1, 0), rodD=(0, -1, 0), prI=0, prD=0, squash=1., cabs=1., cara={}):
        """Todo en espacio del personaje (mira a -Y). incl: rotacion 3x3 extra del cuerpo entero."""
        M = {}; R0 = eul(*hipr); H = HIP+V(*hip)
        def T(R, a, b): return R, b-R@a           # x -> R x + t, lleva a->b
        sq = np.diag([1/np.sqrt(squash), 1/np.sqrt(squash), squash])
        Rc = R0@eul(*pecho); cad = T(R0@sq, HIP, H); M['cad'] = cad; ap = lambda m, x: m[0]@x+m[1]
        c0 = ap(cad, CHE); M['pec'] = T(Rc@sq, CHE, c0); nk = ap(M['pec'], NK); Rh = Rc@eul(*cab)
        M['cue'] = T(Rc@eul(*(np.array(cab)*.5)), NK, nk); hd = ap(M['cue'], HD); M['cab'] = T(Rh*cabs, HD, hd)
        for n, sd, mano, codo, ded, pal in (('I', 1, manoI, codoI, dedI, palI), ('D', -1, manoD, codoD, dedD, palD)):
            a = ap(M['pec'], esp(SH, sd))
            if mano is None: w = ap(M['pec'], V(sd*.25, -.05, .365))
            else: w = V(*mano)
            s._ik(M, 'bra'+n, 'ant'+n, a, w, V(*codo), esp(SH, sd), esp(EL, sd), esp(WR, sd), V(0, 1, 0), 1.7)
            d0 = nrm(V(sd, 0, -1)); p0 = nrm(V(-sd, 0, -1)); fd = M['ant'+n][2]
            if ded is None: dd = fd
            else: dd = nrm(V(*ded))
            if pal is None: Rm = M['ant'+n][3] if ded is None else marco(dd, M['ant'+n][3]@p0)@marco(d0, p0).T
            else: Rm = marco(dd, V(*pal))@marco(d0, p0).T
            M['man'+n] = T(Rm*1.2, esp(WR, sd), M['ant'+n][4])
        for n, sd, pie, rod, pr in (('I', 1, pieI, rodI, prI), ('D', -1, pieD, rodD, prD)):
            a = ap(cad, esp(LE, sd)); w = V(*pie)+V(0, 0, AN[2]) if pie is not None else esp(AN, sd)
            s._ik(M, 'mus'+n, 'gem'+n, a, w, V(*rod), esp(LE, sd), esp(KN, sd), esp(AN, sd), V(0, -1, 0), 1.25)
            Rp = eul(*pr) if np.ndim(pr) else eul(pr, 0, 0); M['pie'+n] = T(Rp, esp(AN, sd), M['gem'+n][4])
        G = rot('Z', giro)*s.esc if incl is None else np.asarray(incl)*s.esc; t = V(*pos)
        X = np.zeros_like(s.v)
        for i, h in enumerate(HUESOS):
            w = s.W[:, i]; q = w > 0; X[q] += w[q, None]*(s.v[q]@M[h][0].T+M[h][1])
        X = X@G.T+t; s.obj.data.vertices.foreach_set('co', X.astype(np.float32).ravel()); s.obj.data.update()
        def m4(h): R = G@M[h][0]; m = Matrix(R.tolist()).to_4x4(); m.translation = Vector(G@M[h][1]+t); return m
        s.M = {h: m4(h) for h in HUESOS}; s.pelo.matrix_world = s.M['cab']; s.cara.actualiza(s.M['cab'], cara)
        return s
    def mano(s, n, a=.07, b=.05, c=0.):
        """matriz para un objeto sujeto en la mano (origen en la palma)"""
        sd = 1 if n == 'I' else -1; u = nrm(V(sd, 0, -1)); pal = nrm(V(-sd, 0, -1)); P = esp(WR, sd)+u*a+pal*b+V(0, -1, 0)*c
        return s.M['man'+n]@Vector(P)
    @staticmethod
    def _ik(M, na, nb, a, w, polo, r0, r1, r2, pol0, maxs):
        l1 = np.linalg.norm(r1-r0); l2 = np.linalg.norm(r2-r1); D = w-a; L = np.linalg.norm(D)+1e-9; st = 1.
        if L > (l1+l2)*.985: st = min(L/((l1+l2)*.985), maxs)
        l1s, l2s = l1*st, l2*st; Lc = np.clip(L, abs(l1s-l2s)+.02, (l1s+l2s)*.999); u = D/L
        p = polo-u*(polo@u); p = nrm(p) if np.linalg.norm(p) > 1e-4 else V(0, 0, 1)
        c = (l1s**2+Lc**2-l2s**2)/(2*l1s*Lc); c = np.clip(c, -1, 1); e = a+u*l1s*c+p*l1s*np.sqrt(1-c*c); fin = a+u*Lc
        ax = nrm(np.cross(u, p)); u0 = nrm(r2-r0); ax0 = nrm(np.cross(u0, pol0))
        for h, x0, x1, y0, y1 in ((na, r0, r1, a, e), (nb, r1, r2, e, fin)):
            d0 = nrm(x1-x0); d = nrm(y1-y0); Rr = marco(d, ax)@marco(d0, ax0).T; R = Rr@estira(d0, st); M[h] = (R, y0-R@x0, d, Rr, y1)

# ---------- Cerebrito ----------
def cer_sdf(p, solo=False):
    b = smin(elip(p, (0, 0, .36), (.25, .225, .215)), elip(p, (0, .0, .30), (.235, .215, .17)), .08)
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    if not solo:
        for c, a in ((0., .02), (.13, .035), (-.13, -.035)):     # tres pliegues suaves arriba
            sx = c+a*np.sin(y*14+c*20)+.0; b = b+.030*np.exp(-((x-sx)/.024)**2)*np.clip((z-.43+np.abs(c)*.25)/.06, 0, 1)
    return b
def cer_partes(p):
    d = {'cab': cer_sdf(p)}
    for s, n in ((1, 'I'), (-1, 'D')):
        a, b = V(s*.20, 0, .29), V(s*.33, 0, .22); u = nrm(b-a); m = caps(p, a, b, .036, .032); d['bra'+n] = m
        h = elip(p, b+u*.03, (.045, .042, .04)); h = smin(h, caps(p, b+u*.02, b+u*.035+V(0, -.055, .01), .02, .017), .02)
        d['man'+n] = h
        d['mus'+n] = caps(p, (s*.09, 0, .17), (s*.095, 0, .06), .04, .036)
        d['pie'+n] = smax(elip(p, (s*.10, -.035, .045), (.068, .115, .055)), .004-z_(p), .015)
    return d
z_ = lambda p: p[..., 2]
CH = ['cab', 'braI', 'manI', 'musI', 'pieI', 'braD', 'manD', 'musD', 'pieD']
def cer_todo(p):
    d = cer_partes(p); r = d['cab']
    for n in 'ID': r = smin(smin(r, smin(d['bra'+n], d['man'+n], .02), .04), smin(d['mus'+n], d['pie'+n], .015), .03)
    return r
class Cerebrito:
    def __init__(s, esc=1.):
        def g():
            v, t = malla(cer_todo, (-.48, -.32, -.02), (.48, .3, .64), .0085); v = suaviza(v, t, 3); d = cer_partes(v); D = np.stack([d[h] for h in CH], 1)
            W = np.exp(-(D-D.min(1, keepdims=True))/.012); W /= W.sum(1, keepdims=True); A = ady(len(v), t)
            for _ in range(6): W = .5*W+.5*(A@W)
            W[W < .01] = 0; W /= W.sum(1, keepdims=True); k = np.isin(np.array(CH)[D.argmin(1)], ['pieI', 'pieD'])
            zap = np.where(k, np.minimum(.085-v[:, 2]+.0, .1), -.1); v = v+normales(v, t)*(np.clip(zap/.01, 0, 1)*.007)[:, None]
            return dict(v=v, t=t, W=W, zap=zap)
        d = cache('cer7', g); s.v = d['v']; s.W = d['W']; s.esc = esc; piel = '#F6AE92'
        s.obj = objeto('Cerebrito', d['v'], d['t'], mat_cuerpo('Cerebrito', piel, piel, piel, '#5DB6B0', piel, None, sss=.12)); me = s.obj.data
        for a in ('cam', 'pan'): me.attributes.new(a, 'FLOAT', 'POINT').data.foreach_set('value', np.full(len(s.v), -.1, np.float32))
        me.attributes.new('zap', 'FLOAT', 'POINT').data.foreach_set('value', d['zap'].astype(np.float32)); me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', d['v'].astype(np.float32).ravel())
        y = mapa_cara(lambda p: cer_sdf(p, True), 'cara_c4', .1, .6, .27, -.5)
        s.cara = Cara( y, (.085, .365), (.066, .045, .082), piel, '#B4583F', ceja=(.005, .135), boca=-.125, esc=.72, iris='#2B2340'); s.objs = [s.obj]+s.cara.objs
    ver = Humano.ver
    def posa(s, pos=(0, 0, 0), giro=0, incl=None, cuerpo=(0, 0, 0), alto=0., squash=1., manoI=None, manoD=None, pieI=None, pieD=None, dedI=None, dedD=None, cara={}):
        sq = np.diag([1/np.sqrt(squash), 1/np.sqrt(squash), squash]); R = eul(*cuerpo)@sq; c = V(0, 0, .16); M = {'cab': (R, c+V(0, 0, alto)-R@c)}
        ap = lambda m, x: m[0]@x+m[1]
        for n, sd, w, ded in (('I', 1, manoI, dedI), ('D', -1, manoD, dedD)):
            a0, b0 = V(sd*.20, 0, .29), V(sd*.33, 0, .22); a = ap(M['cab'], a0); b = V(*w) if w is not None else ap(M['cab'], V(sd*.315, -.03, .20))
            d0 = nrm(b0-a0); d = nrm(b-a); Rr = marco(d, V(0, -1, .01))@marco(d0, V(0, -1, .01)).T; st = np.linalg.norm(b-a)/np.linalg.norm(b0-a0); Q = Rr@estira(d0, st)
            M['bra'+n] = (Q, a-Q@a0); M['man'+n] = (Rr, b-Rr@b0)
        for n, sd, w in (('I', 1, pieI), ('D', -1, pieD)):
            a0, b0 = V(sd*.09, 0, .17), V(sd*.095, 0, .06); a = ap(M['cab'], a0); b = V(*w)+V(0, 0, .06) if w is not None else b0
            d0 = nrm(b0-a0); d = nrm(b-a); Rr = marco(d, V(1, 0, 0))@marco(d0, V(1, 0, 0)).T; Q = Rr@estira(d0, np.linalg.norm(b-a)/np.linalg.norm(b0-a0)); M['mus'+n] = (Q, a-Q@a0); M['pie'+n] = (np.eye(3), b-b0)
        G = rot('Z', giro)*s.esc if incl is None else np.asarray(incl)*s.esc; t = V(*pos); X = np.zeros_like(s.v)
        for i, h in enumerate(CH): w = s.W[:, i]; q = w > 0; X[q] += w[q, None]*(s.v[q]@M[h][0].T+M[h][1])
        s.obj.data.vertices.foreach_set('co', (X@G.T+t).astype(np.float32).ravel()); s.obj.data.update()
        def m4(h): m = Matrix((G@M[h][0]).tolist()).to_4x4(); m.translation = Vector(G@M[h][1]+t); return m
        s.M = {h: m4(h) for h in CH}; s.cara.actualiza(s.M['cab'], cara); return s
    def mano(s, n, dy=-.03): sd = 1 if n == 'I' else -1; return s.M['man'+n]@Vector((sd*.355, dy, .205))
