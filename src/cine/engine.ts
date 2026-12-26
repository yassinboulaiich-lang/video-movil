// Motor de render "cine oscuro": una pasada con MSAA + reflejo en el suelo + profundidad de campo por profundidad + resplandor.
import * as THREE from 'three';
import {FullScreenQuad} from 'three/examples/jsm/postprocessing/Pass.js';
import {studio, rng} from '../estilos/slot3d';
export const W = 1080, H = 1920, FLOOR = -3.72;
export type V3 = [number, number, number];
export const v = (p: V3) => new THREE.Vector3(...p);
export type Cam = {eye: V3; at: V3; fov?: number; focus?: number; blur?: number; px?: [number, number]; roll?: number}; // focus = distancia al foco (por defecto |eye-at|)
export type Grade = {exposure?: number; bloom?: number; fade?: number; blue?: number; red?: number; key?: number; flash?: number};
export type Set3 = {scene: THREE.Scene; world: THREE.Group; floor?: boolean; update: (t: number) => Cam & Grade; rig: Rig};
export type Rig = {blue: THREE.SpotLight; red: THREE.SpotLight; key: THREE.SpotLight; bokeh: THREE.Points; b0: Float32Array};

const vs = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const pass = (uniforms: Record<string, THREE.IUniform>, fragmentShader: string) => new FullScreenQuad(new THREE.ShaderMaterial({uniforms, vertexShader: vs, fragmentShader, depthTest: false, depthWrite: false, blending: THREE.NoBlending}));
const HF = {type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter};

export class Engine {
  r: THREE.WebGLRenderer; env: THREE.Texture; cam = new THREE.PerspectiveCamera(36, W / H, 1, 90);
  main: THREE.WebGLRenderTarget; half = new THREE.WebGLRenderTarget(W / 2, H / 2, HF); dof = new THREE.WebGLRenderTarget(W / 2, H / 2, HF);
  refl = new THREE.WebGLRenderTarget(W / 4, H / 4, HF); b1 = new THREE.WebGLRenderTarget(W / 4, H / 4, HF); b2 = new THREE.WebGLRenderTarget(W / 4, H / 4, HF); c1 = new THREE.WebGLRenderTarget(W / 12, H / 12, HF); c2 = new THREE.WebGLRenderTarget(W / 12, H / 12, HF);
  floorMat: THREE.ShaderMaterial; floor: THREE.Mesh; ldr = new THREE.WebGLRenderTarget(W, H, {minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter}); qAA; qHalf; qDof; qBright; qBlur; qFinal;
  constructor(el: HTMLCanvasElement) {
    this.r = new THREE.WebGLRenderer({canvas: el, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance'});
    const r = this.r; r.setPixelRatio(1); r.setSize(W, H, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.toneMapping = THREE.NoToneMapping;
    this.env = studio(r, [['#2a63ff', 9, [-9, 2, 2], [3, 14]], ['#ff1626', 9, [9, 1, 1], [3, 14]], ['#ffffff', 3, [-2.5, 10, 4], [5, 1.6]], ['#dfe6ff', 1.3, [3, 3, 11], [1.2, 9]], ['#3050ff', 3, [0, 5, -10], [12, 2]], ['#ffc27a', 2.6, [5, 7, 9], [5, 4]], ['#ffb060', 1.6, [-6, -4, 9], [6, 3]]]);
    this.main = new THREE.WebGLRenderTarget(W, H, {...HF, samples: 4, depthTexture: new THREE.DepthTexture(W, H, THREE.UnsignedIntType)});
    this.floorMat = new THREE.ShaderMaterial({uniforms: {t: {value: this.refl.texture}, bl: {value: 1}, rd: {value: 1}}, vertexShader: 'varying vec3 p;void main(){vec4 w=modelMatrix*vec4(position,1.);p=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
      fragmentShader: `uniform sampler2D t;uniform float bl,rd;varying vec3 p;void main(){vec2 u=gl_FragCoord.xy/vec2(${W}.,${H}.);vec3 c=vec3(0.);float s=0.;for(int i=-3;i<=3;i++)for(int j=-1;j<=1;j++){float w=1./(1.+float(i*i)*.25+float(j*j));c+=texture2D(t,u+vec2(float(j)*.004,float(i)*.0045)).rgb*w;s+=w;}
        float d=length(p.xz);vec3 a=vec3(.004,.005,.009)+bl*vec3(.006,.018,.075)*exp(-pow(length(p.xz-vec2(-5.,-3.))*.16,2.))+rd*vec3(.075,.006,.01)*exp(-pow(length(p.xz-vec2(5.,-3.))*.16,2.));gl_FragColor=vec4(mix(a+c/s*.3,vec3(.001,.0015,.004),smoothstep(9.,34.,d)),1.);}`});
    this.floor = new THREE.Mesh(new THREE.PlaneGeometry(120, 120).rotateX(-Math.PI / 2), this.floorMat);
    this.qHalf = pass({t: {value: this.main.texture}, d: {value: this.main.depthTexture}, f: {value: 18}, k: {value: 1}}, `uniform sampler2D t,d;uniform float f,k;varying vec2 v;float L(float z){return 90./(90.-z*89.);}
      void main(){vec2 e=vec2(.5/${W}.,.5/${H}.);vec3 c=vec3(0.);float a=0.;for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.)*e;c+=min(texture2D(t,v+o).rgb,vec3(14.));}float z=L(texture2D(d,v).r);float dd=texture2D(d,v).r;a=dd>.99999?.3:clamp(k*(z-f)/z,-1.,1.);gl_FragColor=vec4(c*.25,a);}`);
    this.qDof = pass({t: {value: this.half.texture}}, `uniform sampler2D t;varying vec2 v;void main(){vec4 c=texture2D(t,v);vec3 s=c.rgb;float n=1.,m=abs(c.a);float mx=abs(c.a);
      for(int i=1;i<40;i++){float r=sqrt(float(i)/40.);float a=float(i)*2.39996;vec2 o=vec2(cos(a),sin(a))*r;vec4 q=texture2D(t,v+o*vec2(15./${W / 2}.,15./${H / 2}.));float cq=abs(q.a);float w=smoothstep(r-.12,r+.02,q.a<c.a-.05?cq:min(cq,max(abs(c.a),.0)));s+=q.rgb*w;n+=w;if(q.a<0.)mx=max(mx,cq*w);}gl_FragColor=vec4(s/n,mx);}`);
    this.qBright = pass({t: {value: this.half.texture}}, 'uniform sampler2D t;varying vec2 v;void main(){vec3 c=min(texture2D(t,v).rgb,vec3(8.));float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.75,1.6,l),1.);}');
    this.qBlur = pass({t: {value: null}, s: {value: new THREE.Vector2()}}, 'uniform sampler2D t;uniform vec2 s;varying vec2 v;void main(){vec3 c=vec3(0.);float n=0.;for(int i=-6;i<=6;i++){float w=exp(-float(i*i)/14.);c+=texture2D(t,v+s*float(i)).rgb*w;n+=w;}gl_FragColor=vec4(c/n,1.);}');
    this.qFinal = pass({t: {value: this.main.texture}, d: {value: this.dof.texture}, b: {value: this.b1.texture}, c: {value: this.c1.texture}, e: {value: 1}, bl: {value: 1}, fd: {value: 1}, fl: {value: 0}}, `uniform sampler2D t,d,b,c;uniform float e,bl,fd,fl;varying vec2 v;void main(){vec3 s=texture2D(t,v).rgb;vec4 q=texture2D(d,v);vec3 x=mix(s,q.rgb,smoothstep(.03,.14,q.a));x+=bl*(texture2D(b,v).rgb*.22+texture2D(c,v).rgb*.3);vec2 u=(v-vec2(.45,.57))*vec2(1.,1.15);x*=mix(1.,.16,smoothstep(.36,.82,length(u)));x*=e*fd*(1.+fl*3.);
      x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=clamp(x,0.,1.);x=mix(x*12.92,1.055*pow(max(x,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,x));x*=1.-.82*smoothstep(.34,.17,v.y);gl_FragColor=vec4(x,1.);}`);
    this.qAA = pass({t: {value: this.ldr.texture}, sd: {value: 0}}, `uniform sampler2D t;uniform float sd;varying vec2 v;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+sd)*43758.5453);}float l(vec3 c){return dot(c,vec3(.35,.5,.15));}
      void main(){vec2 e=1./vec2(${W}.,${H}.);vec3 m=texture2D(t,v).rgb;float a=l(texture2D(t,v+vec2(-1.,-1.)*e).rgb),b=l(texture2D(t,v+vec2(1.,-1.)*e).rgb),c=l(texture2D(t,v+vec2(-1.,1.)*e).rgb),d=l(texture2D(t,v+vec2(1.,1.)*e).rgb),lm=l(m);float mn=min(lm,min(min(a,b),min(c,d))),mx=max(lm,max(max(a,b),max(c,d)));vec3 o=m;
      if(mx-mn>.06){vec2 r=vec2(-((a+b)-(c+d)),(a+c)-(b+d));float k=1./(min(abs(r.x),abs(r.y))+max((a+b+c+d)*.03125,.0078));r=clamp(r*k,-8.,8.)*e;vec3 A=.5*(texture2D(t,v+r*(-.1667)).rgb+texture2D(t,v+r*.1667).rgb),B=A*.5+.25*(texture2D(t,v-r*.5).rgb+texture2D(t,v+r*.5).rgb);float lb=l(B);o=(lb<mn||lb>mx)?A:B;}
      o+=(h(v*vec2(${W}.,${H}.))-.5)*.026;gl_FragColor=vec4(o,1.);}`);
  }
  private quad(q: FullScreenQuad, to: THREE.WebGLRenderTarget | null) { this.r.setRenderTarget(to); q.render(this.r); }
  private blur(a: THREE.WebGLRenderTarget, b: THREE.WebGLRenderTarget) { const m = this.qBlur.material as THREE.ShaderMaterial; m.uniforms.t.value = a.texture; m.uniforms.s.value.set(1.3 / a.width, 0); this.quad(this.qBlur, b); m.uniforms.t.value = b.texture; m.uniforms.s.value.set(0, 1.3 / a.height); this.quad(this.qBlur, a); }
  render(set: Set3, t: number) {
    const {r, cam} = this, o = set.update(t), eye = v(o.eye), at = v(o.at), [px, py] = o.px ?? [475, 790];
    const f = o.focus ?? eye.distanceTo(at); cam.fov = o.fov ?? 36; cam.position.copy(eye); cam.up.set(Math.sin(o.roll ?? 0), Math.cos(o.roll ?? 0), 0); cam.lookAt(at); cam.setViewOffset(W, H, W / 2 - px, H / 2 - py, W, H); cam.updateProjectionMatrix();
    set.rig.blue.intensity = 420 * (o.blue ?? 1); set.rig.red.intensity = 420 * (o.red ?? 1); set.rig.key.intensity = 170 * (o.key ?? 1);
    // luces de fondo a la deriva
    const p = set.rig.bokeh.geometry.attributes.position as THREE.BufferAttribute; for (let i = 0; i < p.count; i++) p.setXYZ(i, set.rig.b0[i * 3] + Math.sin(t * 0.35 + i) * 0.5, set.rig.b0[i * 3 + 1] + Math.sin(t * 0.27 + i * 1.7) * 0.4, set.rig.b0[i * 3 + 2]); p.needsUpdate = true;
    (set.rig.bokeh.material as THREE.PointsMaterial).opacity = 0.5;
    set.scene.environment = this.env; r.setClearColor(0x010103, 1);
    if (set.floor) {
      const w = set.world; w.scale.y = -1; w.position.y = 2 * FLOOR; r.shadowMap.autoUpdate = false; this.floor.removeFromParent(); r.setRenderTarget(this.refl); r.clear(); r.render(set.scene, cam);
      w.scale.y = 1; w.position.y = 0; r.shadowMap.autoUpdate = true; this.floorMat.uniforms.bl.value = o.blue ?? 1; this.floorMat.uniforms.rd.value = o.red ?? 1; this.floor.position.y = FLOOR; set.scene.add(this.floor);
    } else this.floor.removeFromParent();
    r.setRenderTarget(this.main); r.clear(); r.render(set.scene, cam);
    const h = (this.qHalf.material as THREE.ShaderMaterial).uniforms; h.f.value = f; h.k.value = 2.2 * (o.blur ?? 1);
    this.quad(this.qHalf, this.half); this.quad(this.qDof, this.dof); this.quad(this.qBright, this.b1); this.blur(this.b1, this.b2);
    const m = this.qBlur.material as THREE.ShaderMaterial; m.uniforms.t.value = this.b1.texture; m.uniforms.s.value.set(1 / this.b1.width, 0); this.quad(this.qBlur, this.c1); this.blur(this.c1, this.c2); this.blur(this.c1, this.c2);
    const q = (this.qFinal.material as THREE.ShaderMaterial).uniforms; q.e.value = o.exposure ?? 1; q.bl.value = o.bloom ?? 1; q.fd.value = o.fade ?? 1; q.fl.value = o.flash ?? 0; this.quad(this.qFinal, this.ldr); (this.qAA.material as THREE.ShaderMaterial).uniforms.sd.value = (t * 30) % 97; this.quad(this.qAA, null);
    const g = r.getContext(), b = new Uint8Array(4); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, b); // espera a que termine de pintar
  }
}
let disc: THREE.Texture | null = null;
/** Escena base con las mismas luces azul/roja y el mismo fondo de luces desenfocadas en todo el vídeo. */
export const base = (seed: number, n = 60) => {
  const scene = new THREE.Scene(), world = new THREE.Group(); scene.add(world); scene.fog = new THREE.Fog('#02030a', 20, 46);
  const spot = (c: string, p: V3, ang: number, sh: boolean) => { const l = new THREE.SpotLight(c, 1, 0, ang, 0.7, 1.6); l.position.set(...p); l.target.position.set(0, -0.5, 0); l.castShadow = sh; l.shadow.mapSize.set(1024, 1024); l.shadow.camera.near = 2; l.shadow.camera.far = 40; l.shadow.bias = -0.0006; l.shadow.normalBias = 0.03; scene.add(l, l.target); return l; };
  const blue = spot('#2f6bff', [-9, 4, -1.5], 0.6, false), red = spot('#ff1a2c', [9, 3.5, -1], 0.6, false), key = spot('#fff1e0', [3.5, 10, 7], 0.5, true);
  if (!disc) { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d')!; const q = g.createRadialGradient(64, 64, 0, 64, 64, 62); q.addColorStop(0, 'rgba(255,255,255,.72)'); q.addColorStop(0.8, 'rgba(255,255,255,.85)'); q.addColorStop(0.93, 'rgba(255,255,255,1)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); disc = new THREE.CanvasTexture(c); }
  const R = rng(seed), pos = new Float32Array(n * 3), col = new Float32Array(n * 3), cols = ['#ff2436', '#2c66ff', '#ff5a3a', '#4a80ff', '#ff2050', '#ffd2a0'];
  for (let i = 0; i < n; i++) { pos.set([(R() - 0.5) * 24, -2.5 + R() * 13, -13 - R() * 12], i * 3); const c = new THREE.Color(cols[i % 6]).multiplyScalar(0.25 + R() * 0.9); col.set([c.r, c.g, c.b], i * 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const bokeh = new THREE.Points(g, new THREE.PointsMaterial({size: 1.35, map: disc, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false})); bokeh.frustumCulled = false; world.add(bokeh);
  return {scene, world, rig: {blue, red, key, bokeh, b0: pos.slice()} as Rig};
};
