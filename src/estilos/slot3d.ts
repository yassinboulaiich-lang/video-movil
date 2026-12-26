// Celular-tragamonedas en Three.js, compartido por el estilo A (cine) y las "fotos" del C (collage).
import * as THREE from 'three';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {TexturePass} from 'three/examples/jsm/postprocessing/TexturePass.js';
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
import {FullScreenQuad} from 'three/examples/jsm/postprocessing/Pass.js';

export type Look = 'cine' | 'foto';
export const rng = (seed: number) => () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
export const canvas = (w: number, h: number, draw: (c: CanvasRenderingContext2D) => void, srgb = true) => {
  const el = document.createElement('canvas'); el.width = w; el.height = h; draw(el.getContext('2d')!);
  const t = new THREE.CanvasTexture(el); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t;
};
// ---------- símbolos ----------
export type Sym = '7' | 'heart' | 'bell' | 'chat' | 'play';
export const drawSym = (c: CanvasRenderingContext2D, s: Sym, x: number, y: number, r: number) => {
  c.save(); c.translate(x, y); c.scale(r / 100, r / 100); c.lineJoin = 'round';
  const g = (a: string, b: string, d = b) => { const q = c.createLinearGradient(-30, -90, 40, 90); q.addColorStop(0, a); q.addColorStop(0.55, b); q.addColorStop(1, d); return q; };
  c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 14; c.shadowOffsetY = 6;
  if (s === '7') {
    c.beginPath(); c.moveTo(-72, -88); c.lineTo(76, -88); c.lineTo(76, -46); c.bezierCurveTo(34, -4, 10, 40, 4, 92); c.lineTo(-52, 92); c.bezierCurveTo(-44, 34, -14, -14, 18, -40); c.lineTo(-38, -40); c.quadraticCurveTo(-54, -40, -58, -20); c.lineTo(-76, -20); c.closePath();
    c.strokeStyle = g('#fff0c0', '#c98a1e', '#7a4a08'); c.lineWidth = 16; c.stroke(); c.shadowColor = 'transparent'; c.fillStyle = g('#ff4a3c', '#d30f1c', '#8c0010'); c.fill();
  } else if (s === 'heart') {
    c.beginPath(); c.moveTo(0, 82); c.bezierCurveTo(-120, 4, -96, -86, -44, -82); c.bezierCurveTo(-18, -80, -4, -62, 0, -46); c.bezierCurveTo(4, -62, 18, -80, 44, -82); c.bezierCurveTo(96, -86, 120, 4, 0, 82); c.fillStyle = g('#ff6b7d', '#ee1d3f', '#a0062a'); c.fill();
    c.shadowColor = 'transparent'; c.beginPath(); c.ellipse(-46, -46, 20, 11, -0.7, 0, 7); c.fillStyle = 'rgba(255,255,255,.55)'; c.fill();
  } else if (s === 'bell') {
    c.beginPath(); c.arc(0, 66, 18, 0, 7); c.fillStyle = '#8a5a0c'; c.fill();
    c.beginPath(); c.moveTo(-82, 58); c.bezierCurveTo(-56, 34, -60, 6, -56, -22); c.bezierCurveTo(-50, -70, -22, -78, -10, -80); c.arc(0, -84, 11, Math.PI, 0); c.bezierCurveTo(22, -78, 50, -70, 56, -22); c.bezierCurveTo(60, 6, 56, 34, 82, 58); c.closePath(); c.fillStyle = g('#ffe9a0', '#f0ae22', '#a8690a'); c.fill();
  } else if (s === 'chat') {
    c.beginPath(); c.roundRect(-84, -72, 168, 122, 44); c.fillStyle = g('#66b8ff', '#1d78f2', '#0a48b8'); c.fill();
    c.beginPath(); c.moveTo(-50, 40); c.lineTo(-58, 84); c.lineTo(-8, 46); c.fill(); c.shadowColor = 'transparent';
    c.fillStyle = '#fff'; [-38, 0, 38].forEach((q) => { c.beginPath(); c.arc(q, -10, 12, 0, 7); c.fill(); });
  } else {
    c.beginPath(); c.roundRect(-86, -64, 172, 128, 34); c.fillStyle = g('#4a4a55', '#1b1b22', '#050507'); c.fill(); c.shadowColor = 'transparent';
    c.beginPath(); c.moveTo(-22, -36); c.lineTo(40, 0); c.lineTo(-22, 36); c.closePath(); c.fillStyle = '#fff'; c.fill();
  }
  c.restore();
};
export const rr = (w: number, h: number, r: number, P: typeof THREE.Shape | typeof THREE.Path = THREE.Shape, cy = 0) => {
  const s = new P(), x = -w / 2, y = cy - h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0, false); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2, false);
  s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI, false); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5, false);
  return s as THREE.Shape;
};
const W = 3.5, H = 7.2, D = 0.42, SW = 3.26, SH = 6.96, WY = 0.1, WW = 2.92, WH = 2.5; // medidas del celular y de la ventana de rodillos

export const buildPhone = (look: Look) => {
  const g = new THREE.Group(), cine = look === 'cine';
  const add = (geo: THREE.BufferGeometry, mat: THREE.Material, x = 0, y = 0, z = 0, shadow = true) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = shadow; g.add(m); return m; };
  const brushed = canvas(256, 256, (c) => { const r = rng(5); for (let i = 0; i < 256; i++) { const v = 150 + r() * 60; c.fillStyle = `rgb(${v},${v},${v})`; c.fillRect(0, i, 256, 1); } }, false);
  brushed.wrapS = brushed.wrapT = THREE.RepeatWrapping;
  const titan = new THREE.MeshPhysicalMaterial({color: cine ? '#8d9099' : '#d8d8d8', metalness: 1, roughness: 0.42, roughnessMap: brushed});
  const chrome = new THREE.MeshPhysicalMaterial({color: '#f4f4f6', metalness: 1, roughness: 0.07});
  const gold = new THREE.MeshPhysicalMaterial({color: '#f0b44c', metalness: 1, roughness: 0.2});
  const black = new THREE.MeshPhysicalMaterial({color: '#050506', roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.03});
  const red = new THREE.MeshPhysicalMaterial({color: '#c4040f', roughness: 0.16, clearcoat: 1, clearcoatRoughness: 0.02});
  const ex = (s: THREE.Shape, depth: number, b: number, seg = 5) => new THREE.ExtrudeGeometry(s, {depth, bevelEnabled: true, bevelSize: b, bevelThickness: b, bevelSegments: seg, curveSegments: 28});
  // marco de titanio, botones, frente negro
  const frame = rr(W - 0.12, H - 0.12, 0.56); frame.holes.push(rr(W - 0.26, H - 0.26, 0.5, THREE.Path));
  add(ex(frame, D - 0.12, 0.06), titan, 0, 0, -D / 2 + 0.06);
  add(new THREE.ShapeGeometry(rr(W - 0.1, H - 0.1, 0.56), 24).rotateY(Math.PI), black, 0, 0, -D / 2 + 0.02);
  [[-W / 2 - 0.01, 1.9, 0.34], [-W / 2 - 0.01, 1.15, 0.62], [-W / 2 - 0.01, 0.35, 0.62]].forEach(([x, y, h]) => add(ex(rr(0.1, h, 0.05), 0.05, 0.02), titan, x, y, -0.04));
  const face = rr(W - 0.2, H - 0.2, 0.52); face.holes.push(rr(WW, WH, 0.16, THREE.Path, WY));
  add(new THREE.ShapeGeometry(face, 32), black, 0, 0, D / 2 - 0.03);
  // pantalla (con hueco para los rodillos)
  const ui = canvas(1304, 2784, (c) => {
    const dk = cine, fg = dk ? '#fff' : '#15110d', fg2 = dk ? 'rgba(255,255,255,.55)' : 'rgba(20,16,12,.75)'; const bg = c.createLinearGradient(0, 0, 0, 2784); bg.addColorStop(0, '#1a0308'); bg.addColorStop(0.45, '#3a0410'); bg.addColorStop(1, '#080104'); c.fillStyle = dk ? bg : '#d6d0c4'; c.fillRect(0, 0, 1304, 2784);
    const glow = c.createRadialGradient(652, 560, 40, 652, 560, 760); glow.addColorStop(0, 'rgba(255,40,50,.6)'); glow.addColorStop(1, 'rgba(255,0,30,0)'); if (dk) { c.fillStyle = glow; c.fillRect(0, 0, 1304, 1400); }
    c.fillStyle = fg; c.font = '600 62px Inter'; c.textAlign = 'left'; c.fillText('23:47', 130, 128);
    c.strokeStyle = fg; c.lineWidth = 6; c.beginPath(); c.roundRect(1064, 82, 92, 46, 13); c.stroke(); c.fillRect(1074, 92, 34, 26); [0, 1, 2, 3].forEach((i) => c.fillRect(950 + i * 22, 120 - i * 11, 13, 10 + i * 11));
    c.textAlign = 'center'; c.font = '400 330px Anton'; c.shadowColor = '#ff2030'; c.shadowBlur = dk ? 70 : 0; c.fillStyle = dk ? '#ffd9d0' : '#d00f1c'; c.fillText('JACKPOT', 652, 640); c.shadowBlur = dk ? 24 : 0; c.fillText('JACKPOT', 652, 640); c.shadowBlur = 0;
    c.font = '600 58px Inter'; c.fillStyle = dk ? 'rgba(255,220,210,.8)' : fg; c.fillText('Desliza para volver a probar', 652, 770);
    for (let i = 0; i < 21; i++) { const x = 92 + i * 56; [262, 2030].forEach((y, k) => { const on = (i + k) % 2; c.beginPath(); c.arc(x, y, 13, 0, 7); c.fillStyle = on ? (dk ? '#ffe3a0' : '#15110d') : dk ? '#8a4a18' : '#8f887c'; c.shadowColor = '#ffb040'; c.shadowBlur = on && dk ? 34 : 0; c.fill(); }); } c.shadowBlur = 0;
    // notificaciones bajo los rodillos
    [['heart', 'A alguien le gustó tu foto', 'ahora'], ['chat', 'Tienes 1 mensaje nuevo', 'hace 1 min']].forEach(([s, a, b], i) => {
      const y = 2110 + i * 212; c.fillStyle = dk ? 'rgba(255,255,255,.12)' : '#f6f2ea'; c.beginPath(); c.roundRect(92, y, 1120, 184, 48); c.fill(); drawSym(c, s as Sym, 196, y + 92, 52);
      c.textAlign = 'left'; c.fillStyle = fg; c.font = '600 54px Inter'; c.fillText(a, 300, y + 86); c.fillStyle = fg2; c.font = '400 44px Inter'; c.fillText(b, 300, y + 146);
    });
    c.fillStyle = fg; c.beginPath(); c.roundRect(452, 2720, 400, 14, 7); c.fill();
  });
  const sg = rr(SW, SH, 0.44); sg.holes.push(rr(WW + 0.02, WH + 0.02, 0.16, THREE.Path, WY));
  const sgeo = new THREE.ShapeGeometry(sg, 32), pos = sgeo.attributes.position, uv = sgeo.attributes.uv;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, pos.getX(i) / SW + 0.5, pos.getY(i) / SH + 0.5);
  add(sgeo, new THREE.MeshBasicMaterial({map: ui, color: new THREE.Color(1, 1, 1).multiplyScalar(cine ? 0.95 : 1)}), 0, 0, D / 2 - 0.02, false);
  add(new THREE.CapsuleGeometry(0.115, 0.62, 8, 24).rotateZ(Math.PI / 2).scale(1, 1, 0.1), black, 0, H / 2 - 0.42, D / 2 - 0.01);
  // hueco, rodillos metálicos y marco cromado
  add(new THREE.PlaneGeometry(WW, WH), new THREE.MeshStandardMaterial({color: '#050506'}), 0, WY, -0.18);
  const strips: Sym[][] = [['bell', '7', 'heart'], ['chat', '7', 'play'], ['7', 'heart', 'bell']], rw = 0.92;
  strips.forEach((st, i) => {
    const map: THREE.CanvasTexture = canvas(512, 1966, (c) => {
      const q = c.createLinearGradient(0, 0, 512, 0); q.addColorStop(0, '#cfc6b8'); q.addColorStop(0.5, '#fffaf0'); q.addColorStop(1, '#cfc6b8'); c.fillStyle = q; c.fillRect(0, 0, 512, 1966);
      c.fillStyle = '#b8923f'; [655, 1311].forEach((y) => c.fillRect(0, y - 3, 512, 6)); st.forEach((s, k) => drawSym(c, s, 256, 328 + k * 655, 205));
    });
    const R = 1.35, arc = 2.6, geo = new THREE.CylinderGeometry(R, R, rw, 80, 1, true, Math.PI / 2 - arc / 2, arc);
    // el cilindro se tumba: su generatriz pasa a X y el arco mira a +Z
    geo.rotateZ(Math.PI / 2); const p = geo.attributes.position, u = geo.attributes.uv, nn = geo.attributes.normal;
    for (let k = 0; k <= 80; k++) for (let row = 0; row < 2; row++) {
      const id = row * 81 + k, a = (k / 80 - 0.5) * arc, x = row ? rw / 2 : -rw / 2;
      p.setXYZ(id, x, Math.sin(a) * R, Math.cos(a) * R * 0.3); const n = new THREE.Vector3(0, Math.sin(a) * 0.55, Math.cos(a)).normalize(); nn.setXYZ(id, 0, n.y, n.z); u.setXY(id, row, k / 80);
    }
    geo.setIndex(Array.from({length: 80}, (_, k) => [k, k + 81, k + 1, k + 81, k + 82, k + 1]).flat());
    add(geo, new THREE.MeshPhysicalMaterial({map, color: cine ? '#b9b3aa' : '#fff', roughness: 0.42, metalness: 0.1, clearcoat: 0.25, clearcoatRoughness: 0.3, envMapIntensity: cine ? 0.5 : 1, emissiveMap: map, emissive: '#ffffff', emissiveIntensity: cine ? 0.2 : 0.12}), (i - 1) * 0.965, WY, -0.24);
    map.wrapT = THREE.RepeatWrapping; (g.userData.reels ??= []).push(map);
    if (i) add(new THREE.CylinderGeometry(0.028, 0.028, WH, 20), gold, (i - 1.5) * 0.965, WY, 0.17);
  });
  const trim = rr(WW + 0.12, WH + 0.12, 0.2, THREE.Shape, WY); trim.holes.push(rr(WW - 0.04, WH - 0.04, 0.13, THREE.Path, WY));
  add(ex(trim, 0.05, 0.035, 6), gold, 0, 0, D / 2 - 0.02);
  // línea de premio
  [-1, 1].forEach((k) => add(new THREE.ConeGeometry(0.1, 0.18, 4).rotateZ(k * Math.PI / 2), red, k * (WW / 2 - 0.05), WY, D / 2 + 0.05));
  // cristal: solo aporta reflejos
  const glass = new THREE.MeshPhysicalMaterial({color: '#000', roughness: 0.02, metalness: 0, clearcoat: 1, clearcoatRoughness: 0, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, envMapIntensity: cine ? 1.1 : 0.2});
  add(new THREE.ShapeGeometry(rr(W - 0.22, H - 0.22, 0.5), 32), glass, 0, 0, D / 2 + 0.075, false);
  // palanca
  const lv = new THREE.Group(); lv.position.set(W / 2 + 0.02, WY - 0.35, 0); g.add(lv);
  const L = (geo: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z = 0) => { const q = new THREE.Mesh(geo, m); q.position.set(x, y, z); q.castShadow = q.receiveShadow = true; lv.add(q); return q; };
  L(new THREE.CylinderGeometry(0.34, 0.38, 0.14, 48).rotateZ(-Math.PI / 2), chrome, 0.08, 0); L(new THREE.CylinderGeometry(0.22, 0.22, 0.3, 48).rotateZ(-Math.PI / 2), chrome, 0.24, 0); L(new THREE.SphereGeometry(0.24, 40, 24), chrome, 0.42, 0);
  const arm = new THREE.Group(); arm.position.set(0.42, 0, 0); arm.rotation.set(0.35, 0, -0.16); lv.add(arm); g.userData.arm = arm; g.userData.lever = lv;
  const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.1, 2.1, 32), chrome); sh.position.y = 1.1; const col = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.12, 0.14, 32), gold); col.position.y = 2.1; const ball = new THREE.Mesh(new THREE.SphereGeometry(0.36, 64, 40), red); ball.position.y = 2.45;
  [sh, col, ball].forEach((m) => { m.castShadow = true; arm.add(m); });
  return g;
};

export const coinGeo = () => {
  const bump = (s: Sym) => canvas(512, 512, (c) => { c.fillStyle = '#777'; c.fillRect(0, 0, 512, 512); c.strokeStyle = '#fff'; c.lineWidth = 34; c.beginPath(); c.arc(256, 256, 232, 0, 7); c.stroke(); c.lineWidth = 6; c.beginPath(); c.arc(256, 256, 190, 0, 7); c.stroke(); c.filter = 'grayscale(1) brightness(3) blur(1px)'; drawSym(c, s, 256, 256, 128); }, false);
  const mats = (['heart', '7', 'heart'] as Sym[]).map((s) => { const b = bump(s);
    return [new THREE.MeshPhysicalMaterial({color: '#e0a03c', metalness: 1, roughness: 0.3}), ...[0, 1].map(() => new THREE.MeshPhysicalMaterial({color: '#ffc04a', metalness: 1, roughness: 0.3, bumpMap: b, bumpScale: 3}))]; });
  const geo = new THREE.CylinderGeometry(0.5, 0.5, 0.09, 96, 1); const p = geo.attributes.position; // canto estriado
  for (let i = 0; i < 97 * 2; i++) if (i % 2) { p.setX(i, p.getX(i) * 0.975); p.setZ(i, p.getZ(i) * 0.975); }
  geo.computeVertexNormals();
  return {geo, mats};
};
/** Entorno de estudio con paneles de luz para los reflejos. */
export const studio = (r: THREE.WebGLRenderer, panels: [string, number, [number, number, number], [number, number]][], base = '#020204') => {
  const s = new THREE.Scene(); s.background = new THREE.Color(base);
  panels.forEach(([c, i, p, [w, h]]) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide})); m.position.set(...p); m.lookAt(0, 0, 0); s.add(m); });
  const g = new THREE.PMREMGenerator(r), t = g.fromScene(s, 0.012).texture; g.dispose(); return t;
};
export type Shot = {eye: THREE.Vector3; at: THREE.Vector3; fov: number; aperture: number; focus: THREE.Vector3; samples: number; bloom?: [number, number, number]; exposure?: number; alpha?: boolean; lights?: THREE.Object3D[]};
/** Profundidad de campo real: promedia muchas tomas desde puntos distintos del diafragma (también suaviza bordes y sombras). */
export const shoot = (r: THREE.WebGLRenderer, scene: THREE.Scene, w: number, h: number, o: Shot) => {
  const f = {type: THREE.HalfFloatType}, rt = new THREE.WebGLRenderTarget(w, h, f), acc = new THREE.WebGLRenderTarget(w, h, {type: THREE.FloatType});
  const cam = new THREE.PerspectiveCamera(o.fov, w / h, 0.1, 200), dir = o.at.clone().sub(o.eye).normalize(), right = dir.clone().cross(new THREE.Vector3(0, 1, 0)).normalize(), up = right.clone().cross(dir);
  const fd = o.focus.clone().sub(o.eye).dot(dir), base = o.lights?.map((l) => l.position.clone());
  const q = new FullScreenQuad(new THREE.ShaderMaterial({uniforms: {t: {value: rt.texture}, k: {value: 1 / o.samples}}, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'uniform sampler2D t;uniform float k;varying vec2 v;void main(){gl_FragColor=min(texture2D(t,v),vec4(24.))*k;}', blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneFactor, depthTest: false, depthWrite: false, transparent: true}));
  r.setClearColor(0, 0); r.setRenderTarget(acc); r.clear(); r.autoClear = true;
  for (let i = 0; i < o.samples; i++) {
    const a = i * 2.39996, d = Math.sqrt((i + 0.5) / o.samples) * o.aperture, ox = Math.cos(a) * d, oy = Math.sin(a) * d;
    cam.position.copy(o.eye).addScaledVector(right, ox).addScaledVector(up, oy); cam.up.copy(up); cam.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(right, up, dir.clone().negate()));
    cam.setViewOffset(w, h, ((i * 0.618) % 1) - 0.5, ((i * 0.382) % 1) - 0.5, w, h); cam.updateProjectionMatrix();
    cam.projectionMatrix.elements[8] -= (ox / fd) * cam.projectionMatrix.elements[0]; cam.projectionMatrix.elements[9] -= (oy / fd) * cam.projectionMatrix.elements[5]; cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
    o.lights?.forEach((l, k) => l.position.copy(base![k]).add(new THREE.Vector3(Math.cos(a * 1.7 + k), Math.sin(a * 2.3 + k), Math.cos(a * 3.1)).multiplyScalar(0.5)));
    r.autoClear = true; r.setRenderTarget(rt); r.clear(); r.render(scene, cam); r.autoClear = false; r.setRenderTarget(acc); q.render(r);
  }
  r.autoClear = true; r.setRenderTarget(null); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = o.exposure ?? 1;
  if (o.alpha) { // salida directa con transparencia
    const out = new FullScreenQuad(new THREE.ShaderMaterial({uniforms: {t: {value: acc.texture}}, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'uniform sampler2D t;varying vec2 v;void main(){vec4 c=texture2D(t,v);gl_FragColor=vec4(c.rgb/max(c.a,.001),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\ngl_FragColor=vec4(gl_FragColor.rgb*min(c.a,1.),min(c.a,1.));}', blending: THREE.NoBlending, depthTest: false}));
    out.render(r);
  } else {
    const c = new EffectComposer(r); c.setPixelRatio(1); c.setSize(w, h); const tp = new TexturePass(acc.texture); (tp as unknown as {material: THREE.ShaderMaterial}).material.blending = THREE.NoBlending; c.addPass(tp);
    if (o.bloom) c.addPass(new UnrealBloomPass(new THREE.Vector2(w, h), ...o.bloom)); c.addPass(new OutputPass()); c.render();
  }
};
export const makeRenderer = (el: HTMLCanvasElement, w: number, h: number) => {
  const r = new THREE.WebGLRenderer({canvas: el, alpha: true, antialias: false, preserveDrawingBuffer: true}); r.setPixelRatio(1); r.setSize(w, h, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; return r;
};
