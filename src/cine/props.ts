// Objetos 3D compartidos por todas las escenas.
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {canvas, drawSym, rng, rr, Sym} from '../estilos/slot3d';
import {clone as cloneSkinned} from 'three/examples/jsm/utils/SkeletonUtils.js';
import type {V3} from './engine';
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const mix = (a: number, b: number, p: number) => a + (b - a) * p;
export const mix3 = (a: V3, b: V3, p: number): V3 => [mix(a[0], b[0], p), mix(a[1], b[1], p), mix(a[2], b[2], p)];
export const ease = (t: number, t0: number, d = 0.35) => { const x = clamp((t - t0) / d); return x * x * (3 - 2 * x); };
export const out = (t: number, t0: number, d = 0.5) => 1 - Math.pow(1 - clamp((t - t0) / d), 4);
export const pop = (t: number, t0: number) => (t <= t0 ? 0 : 1 - Math.exp(-10 * (t - t0)) * Math.cos(13 * (t - t0)));
export const kick = (t: number, t0: number, k = 6) => (t < t0 ? 0 : Math.exp(-k * (t - t0)));
export const M = (color: string, roughness = 0.35, metalness = 0, o: THREE.MeshPhysicalMaterialParameters = {}) => new THREE.MeshPhysicalMaterial({color, roughness, metalness, ...o});
export const glow = (color: string, k = 1) => new THREE.MeshBasicMaterial({color: new THREE.Color(color).multiplyScalar(k)});
export const mat = {
  chrome: M('#f4f4f6', 0.08, 1), gold: M('#ffbe48', 0.24, 1), titan: M('#9a9da6', 0.36, 1), steel: M('#8b9099', 0.3, 1), black: M('#07080a', 0.18, 0, {clearcoat: 1, clearcoatRoughness: 0.05}), red: M('#c4040f', 0.18, 0, {clearcoat: 1, clearcoatRoughness: 0.03}), blue: M('#0f4be0', 0.18, 0, {clearcoat: 1, clearcoatRoughness: 0.03}), white: M('#d8d8dc', 0.4, 0, {clearcoat: 0.6}),
};
export const mesh = (g: THREE.BufferGeometry, m: THREE.Material | THREE.Material[], p: V3 = [0, 0, 0], r: V3 = [0, 0, 0], s: number | V3 = 1) => { const q = new THREE.Mesh(g, m); q.position.set(...p); q.rotation.set(...r); if (typeof s === 'number') q.scale.setScalar(s); else q.scale.set(...s); q.castShadow = q.receiveShadow = true; return q; };
export const group = (...c: THREE.Object3D[]) => { const g = new THREE.Group(); if (c.length) g.add(...c); return g; };
export const rbox = (w: number, h: number, d: number, r = 0.1, s = 4) => new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
export const extr = (s: THREE.Shape, depth: number, b = 0.05, seg = 5) => new THREE.ExtrudeGeometry(s, {depth, bevelEnabled: true, bevelSize: b, bevelThickness: b, bevelSegments: seg, curveSegments: 28}).translate(0, 0, -depth / 2);
export const scl = (o: THREE.Object3D, s: number) => { o.visible = s > 0.002; o.scale.setScalar(Math.max(s, 0.002)); };

// ---------- pantallas dibujadas ----------
export type Ctx = CanvasRenderingContext2D;
export class Screen {
  tex: THREE.CanvasTexture; c: Ctx; private key = '';
  constructor(public w = 652, public h = 1392) { const el = document.createElement('canvas'); el.width = w; el.height = h; this.c = el.getContext('2d')!; this.tex = new THREE.CanvasTexture(el); this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 8; }
  draw(key: string, f: (c: Ctx, w: number, h: number) => void) { if (key === this.key) return; this.key = key; const {c, w, h} = this; c.save(); c.clearRect(0, 0, w, h); f(c, w, h); c.restore(); this.tex.needsUpdate = true; }
}
export const T = (c: Ctx, s: string, x: number, y: number, px: number, f = '#fff', font = '600 Inter', al: CanvasTextAlign = 'center') => { const [w, n] = font.split(' '); c.font = `${w} ${px}px ${n}`; c.textAlign = al; c.fillStyle = f; c.fillText(s, x, y); };
export const R = (c: Ctx, x: number, y: number, w: number, h: number, r: number, f: string | CanvasGradient) => { c.beginPath(); c.roundRect(x, y, w, h, r); c.fillStyle = f; c.fill(); };
export const grad = (c: Ctx, h: number, ...s: string[]) => { const g = c.createLinearGradient(0, 0, 0, h); s.forEach((q, i) => g.addColorStop(i / (s.length - 1), q)); return g; };
export const status = (c: Ctx, w: number, time = '23:47', f = '#fff') => { T(c, time, 66, 66, 32, f, '600 Inter', 'left'); [0, 1, 2, 3].forEach((i) => R(c, w - 176 + i * 11, 60 - i * 6, 7, 6 + i * 6, 2, f)); c.strokeStyle = f; c.lineWidth = 3; c.beginPath(); c.roundRect(w - 118, 42, 48, 24, 7); c.stroke(); R(c, w - 113, 47, 18, 14, 3, f); };
export const drawPadlock = (c: Ctx, x: number, y: number, s: number, f = '#fff') => { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = f; c.lineWidth = 7; c.beginPath(); c.moveTo(-15, 0); c.lineTo(-15, -14); c.arc(0, -14, 15, Math.PI, 0); c.lineTo(15, 0); c.stroke(); R(c, -25, 0, 50, 38, 8, f); c.restore(); };

// ---------- celular ----------
export type Phone = {g: THREE.Group; s: Screen; mat: THREE.MeshBasicMaterial};
export const phone = (bright = 0.95): Phone => {
  const g = new THREE.Group(), PW = 3.5, PH = 7.2, D = 0.42;
  const frame = rr(PW - 0.12, PH - 0.12, 0.56); frame.holes.push(rr(PW - 0.26, PH - 0.26, 0.5, THREE.Path));
  g.add(mesh(extr(frame, D - 0.12, 0.06), mat.titan)); g.add(mesh(new THREE.ShapeGeometry(rr(PW - 0.1, PH - 0.1, 0.56), 20).rotateY(Math.PI), mat.black, [0, 0, -D / 2 + 0.02]));
  g.add(mesh(new THREE.ShapeGeometry(rr(PW - 0.2, PH - 0.2, 0.52), 24), mat.black, [0, 0, D / 2 - 0.03]));
  [[1.9, 0.34], [1.15, 0.62], [0.35, 0.62]].forEach(([y, h]) => g.add(mesh(rbox(0.09, h, 0.16, 0.04), mat.titan, [-PW / 2 - 0.02, y, 0]))); g.add(mesh(rbox(0.09, 0.95, 0.16, 0.04), mat.titan, [PW / 2 + 0.02, 0.9, 0]));
  [[-0.95, 2.75], [-0.95, 1.75]].forEach(([x, y]) => g.add(mesh(new THREE.CylinderGeometry(0.4, 0.42, 0.14, 40).rotateX(Math.PI / 2), mat.black, [x, y, -D / 2 - 0.05])));
  const s = new Screen(), sg = new THREE.ShapeGeometry(rr(3.26, 6.96, 0.44), 24), p = sg.attributes.position, u = sg.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / 3.26 + 0.5, p.getY(i) / 6.96 + 0.5);
  const m = new THREE.MeshBasicMaterial({map: s.tex}); m.color.setScalar(bright); const sm = mesh(sg, m, [0, 0, D / 2 - 0.02]); sm.castShadow = false; g.add(sm);
  g.add(mesh(new THREE.CapsuleGeometry(0.115, 0.62, 8, 20).rotateZ(Math.PI / 2).scale(1, 1, 0.1), mat.black, [0, PH / 2 - 0.42, D / 2]));
  const gl = mesh(new THREE.ShapeGeometry(rr(PW - 0.22, PH - 0.22, 0.5), 20), M('#000', 0.03, 0, {blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, envMapIntensity: 0.9}), [0, 0, D / 2 + 0.03]); gl.castShadow = false; g.add(gl);
  return {g, s, mat: m};
};
/** Tarjeta de vidrio con interfaz dibujada. */
export const card = (w: number, h: number, r = 0.28, px = 200) => {
  const s = new Screen(Math.round(w * px), Math.round(h * px)), g = new THREE.Group(); g.add(mesh(extr(rr(w - 0.08, h - 0.08, r), 0.1, 0.04, 4), M('#1a1d26', 0.15, 0.6)));
  const geo = new THREE.ShapeGeometry(rr(w - 0.06, h - 0.06, r - 0.01), 16), p = geo.attributes.position, u = geo.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5);
  const f = mesh(geo, new THREE.MeshBasicMaterial({map: s.tex, transparent: true}), [0, 0, 0.1]); f.castShadow = false; g.add(f);
  return {g, s};
};
// ---------- símbolos en volumen ----------
const heartShape = () => { const s = new THREE.Shape(); s.moveTo(0, -0.82); s.bezierCurveTo(-1.2, -0.04, -0.96, 0.86, -0.44, 0.82); s.bezierCurveTo(-0.18, 0.8, -0.04, 0.62, 0, 0.46); s.bezierCurveTo(0.04, 0.62, 0.18, 0.8, 0.44, 0.82); s.bezierCurveTo(0.96, 0.86, 1.2, -0.04, 0, -0.82); return s; };
export const heart3 = (m: THREE.Material = mat.red) => mesh(extr(heartShape(), 0.16, 0.2, 10), m);
export const bubble3 = () => { const s = rr(2, 1.36, 0.6), g = group(mesh(extr(s, 0.2, 0.14, 8), mat.blue)); const q = new THREE.Shape(); q.moveTo(-0.62, -0.5); q.lineTo(-0.72, -1.15); q.lineTo(0.02, -0.6); g.add(mesh(extr(q, 0.12, 0.1, 5), mat.blue)); [-0.48, 0, 0.48].forEach((x) => g.add(mesh(new THREE.SphereGeometry(0.17, 28, 18), mat.white, [x, 0, 0.24]))); return g; };
export const handset3 = () => { const c = new THREE.QuadraticBezierCurve3(new THREE.Vector3(-0.95, 0, 0), new THREE.Vector3(0, 0.95, 0), new THREE.Vector3(0.95, 0, 0)), m = M('#1fae5a', 0.18, 0, {clearcoat: 1}); m.color.set('#e8e9ee'); const g = group(mesh(new THREE.TubeGeometry(c, 40, 0.22, 20), m)); [-1, 1].forEach((k) => { g.add(mesh(new THREE.CapsuleGeometry(0.33, 0.28, 10, 24), m, [k * 0.98, -0.12, 0], [0, 0, k * 0.75 + Math.PI / 2 * 0])); g.add(mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.06, 28), mat.black, [k * 0.78, -0.42, 0], [0, 0, k * 0.75])); }); const o = group(g); g.rotation.z = 0.75; return o; };
export const bell3 = (m: THREE.Material = mat.gold) => group(mesh(new THREE.LatheGeometry([[0, 0.95], [0.16, 0.94], [0.36, 0.84], [0.55, 0.6], [0.62, 0.2], [0.66, -0.2], [0.76, -0.45], [0.98, -0.62], [1, -0.7], [0.92, -0.74], [0.7, -0.68], [0, -0.66]].map(([x, y]) => new THREE.Vector2(x, y)), 56), m), mesh(new THREE.SphereGeometry(0.23, 28, 18), m, [0, -0.82, 0]), mesh(new THREE.TorusGeometry(0.17, 0.06, 14, 32), m, [0, 1.08, 0]));
export const cross3 = () => { const m = glow('#ff1626', 2.6), a = mesh(rbox(3.3, 0.2, 0.2, 0.1), m), b = mesh(rbox(3.3, 0.2, 0.2, 0.1), m); a.rotation.z = -0.78; b.rotation.z = 0.78; a.castShadow = b.castShadow = false; const g = group(a, b); return {g, set: (p: number) => { g.visible = p > 0; a.scale.x = Math.max(0.01, clamp(p * 2)); b.scale.x = Math.max(0.01, clamp(p * 2 - 1)); b.visible = p > 0.5; }}; };
export const gift3 = () => { const box = M('#a5030e', 0.28, 0.25, {clearcoat: 1}), g = group(mesh(rbox(2.2, 1.7, 2.2, 0.08), box, [0, -0.3, 0]), mesh(rbox(2.4, 0.5, 2.4, 0.08), box, [0, 0.72, 0])); [[0.42, 1.74, 2.24, -0.3], [0.42, 0.54, 2.44, 0.72]].forEach(([w, h, d, y]) => { g.add(mesh(rbox(w, h, d, 0.03), mat.gold, [0, y, 0]), mesh(rbox(d, h, w, 0.03), mat.gold, [0, y, 0])); }); [0, 1, 2, 3, 4, 5].forEach((i) => { const a = (i / 6) * Math.PI * 2, l = group(mesh(new THREE.TorusGeometry(0.4, 0.11, 14, 36), mat.gold, [0.46, 0.16, 0], [0, 0, 0.5], [1.2, 0.62, 1.7])); l.position.y = 1.02; l.rotation.y = a; g.add(l); }); g.add(mesh(new THREE.SphereGeometry(0.22, 24, 16), mat.gold, [0, 1.12, 0])); return g; };
export const padlock3 = () => { const sh = new THREE.Group(); sh.add(mesh(new THREE.TorusGeometry(0.62, 0.16, 20, 48, Math.PI), mat.chrome, [0, 0.55, 0]), mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.75, 24), mat.chrome, [-0.62, 0.2, 0]), mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.75, 24), mat.chrome, [0.62, 0.2, 0])); const body = mesh(rbox(2.1, 1.7, 0.75, 0.22, 6), mat.gold, [0, -0.95, 0]); return {g: group(sh, body, mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.1, 30).rotateX(Math.PI / 2), mat.black, [0, -0.82, 0.36]), mesh(rbox(0.16, 0.5, 0.1, 0.05), mat.black, [0, -1.08, 0.36])), sh}; };
const icons = new Map<string, THREE.Texture>();
export const appIcon = (s: Sym, a: string, b: string, size = 1.5) => { const k = s + a; if (!icons.has(k)) icons.set(k, canvas(256, 256, (c) => { const g = c.createLinearGradient(0, 0, 80, 256); g.addColorStop(0, a); g.addColorStop(1, b); c.fillStyle = g; c.fillRect(0, 0, 256, 256); if (s === 'play') { c.fillStyle = '#fff'; c.beginPath(); c.moveTo(94, 66); c.lineTo(194, 128); c.lineTo(94, 190); c.closePath(); c.fill(); } else drawSym(c, s, 128, 128, 80); })); 
  const sh = rr(size, size, size * 0.24), geo = new THREE.ShapeGeometry(sh, 14), p = geo.attributes.position, u = geo.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / size + 0.5, p.getY(i) / size + 0.5);
  return group(mesh(extr(rr(size - 0.1, size - 0.1, size * 0.24), size * 0.16, 0.05, 5), M(b, 0.25, 0, {clearcoat: 1})), mesh(geo, M('#fff', 0.3, 0, {map: icons.get(k), clearcoat: 1, clearcoatRoughness: 0.05, emissive: '#fff', emissiveMap: icons.get(k), emissiveIntensity: 0.35}), [0, 0, size * 0.08 + 0.056])); };
export const badge = (n: string, r = 0.36) => { const tx = canvas(128, 128, (c) => { c.fillStyle = '#f0101f'; c.fillRect(0, 0, 128, 128); T(c, n, 64, 92, 78, '#fff', '600 Inter'); }); return group(mesh(new THREE.CylinderGeometry(r, r, 0.16, 40).rotateX(Math.PI / 2), mat.red), mesh(new THREE.CircleGeometry(r * 0.94, 36), new THREE.MeshBasicMaterial({map: tx}), [0, 0, 0.085])); };
// ---------- monedas ----------
export const coins = (n: number, s = 0.42) => { const bump = canvas(256, 256, (c) => { c.fillStyle = '#777'; c.fillRect(0, 0, 256, 256); c.strokeStyle = '#fff'; c.lineWidth = 18; c.beginPath(); c.arc(128, 128, 115, 0, 7); c.stroke(); c.filter = 'grayscale(1) brightness(3)'; drawSym(c, 'heart', 128, 132, 62); }, false);
  const im = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.5, 0.5, 0.09, 40), [mat.gold, M('#ffc04a', 0.28, 1, {bumpMap: bump, bumpScale: 3}), M('#ffc04a', 0.28, 1, {bumpMap: bump, bumpScale: 3})], n); im.castShadow = true; im.frustumCulled = false; const o = new THREE.Object3D(), seeds = Array.from({length: n}, (_, i) => { const r = rng(i * 7919 + 13); r(); return [r(), r(), r(), r(), r(), r()]; });
  return {im, seeds, set: (i: number, p: V3, r: V3, k = 1) => { o.position.set(...p); o.rotation.set(...r); o.scale.setScalar(Math.max(0.0001, s * 2 * k)); o.updateMatrix(); im.setMatrixAt(i, o.matrix); im.instanceMatrix.needsUpdate = true; }}; };
// ---------- mano ----------
let handSrc: THREE.Object3D | null = null;
export const setHand = (o: THREE.Object3D) => { handSrc = o; };
export const handRef = () => handSrc;
/** Mano: el origen del grupo es la yema del índice. F = hacia dónde apuntan los dedos; P = hacia dónde mira la palma. */
export const hand = (F: V3, P: V3, curl: 'point' | 'grip' = 'point', size = 30) => {
  const h = cloneSkinned(handSrc!) as THREE.Object3D, b = (n: string) => h.getObjectByName(n);
  // los huesos del modelo no están encadenados: se dobla cada falange y se arrastran las siguientes
  h.updateMatrixWorld(true);
  const bend = (names: string[], axis: THREE.Vector3, ang: number[]) => { const B = names.map((n) => b(n)!), P0 = B.map((o) => o.getWorldPosition(new THREE.Vector3())), Q0 = B.map((o) => o.getWorldQuaternion(new THREE.Quaternion()));
    ang.forEach((a, k) => { const q = new THREE.Quaternion().setFromAxisAngle(axis, a), o = P0[k].clone(); for (let n = k; n < B.length; n++) { P0[n].sub(o).applyQuaternion(q).add(o); Q0[n].premultiply(q); } });
    B.forEach((o, k) => { const pq = o.parent!.getWorldQuaternion(new THREE.Quaternion()).invert(); o.position.copy(o.parent!.worldToLocal(P0[k].clone())); o.quaternion.copy(pq.multiply(Q0[k])); o.updateMatrixWorld(true); }); };
  const Z1 = new THREE.Vector3(0, 0, 1), J = (f: string) => ['phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip'].map((j) => `${f}-finger-${j}`);
  if (curl === 'point') { bend(J('index'), Z1, [-0.12, -0.2, -0.1]); ['middle', 'ring', 'pinky'].forEach((f, i) => bend(J(f), Z1, [-1.25 - i * 0.05, -1.55, -0.85])); bend(['thumb-phalanx-proximal', 'thumb-phalanx-distal', 'thumb-tip'], new THREE.Vector3(0.75, -0.65, 0).normalize(), [-0.55, -0.6]); }
  else { ['index', 'middle', 'ring', 'pinky'].forEach((f) => bend(J(f), Z1, [-0.1, -0.2, -0.15])); }
  h.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) { m.material = M('#b07a5c', 0.48, 0, {clearcoat: 0.15, clearcoatRoughness: 0.5}); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; } });
  const cloth = M('#27304d', 0.85), sl = mesh(new THREE.LatheGeometry([[0.036, 0.062], [0.04, 0.06], [0.043, 0.07], [0.043, 0.09], [0.047, 0.1], [0.05, 0.2], [0.06, 0.6]].map(([x, y]) => new THREE.Vector2(x, y)), 40), cloth, [0.036, 0, 0.008], [0, 0, 0], [0.86, 1, 1]); (cloth as THREE.Material).side = THREE.DoubleSide;
  const inner = group(h, sl); inner.scale.setScalar(size); const f = new THREE.Vector3(...F).normalize(), X = new THREE.Vector3(...P).negate(); X.addScaledVector(f, -X.dot(f)).normalize(); const Y = f.clone().negate(), Z = X.clone().cross(Y); inner.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z));
  inner.updateMatrixWorld(true); const tip = b(curl === 'point' ? 'index-finger-tip' : 'middle-finger-phalanx-proximal')!.getWorldPosition(new THREE.Vector3()); inner.position.sub(tip); return group(inner);
};
