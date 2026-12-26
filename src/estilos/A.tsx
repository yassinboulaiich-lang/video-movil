import React, {useEffect, useRef, useState} from 'react';
import {AbsoluteFill, continueRender, delayRender} from 'remotion';
import '@fontsource/anton/400.css'; import '@fontsource/inter/400.css'; import '@fontsource/inter/600.css';
import * as THREE from 'three';
import {buildPhone, coinGeo, makeRenderer, rng, shoot, studio} from './slot3d';

const build = (el: HTMLCanvasElement) => {
  const w = 1080, h = 1920, r = makeRenderer(el, w, h), s = new THREE.Scene();
  s.background = new THREE.Color('#010103'); s.fog = new THREE.Fog('#02030a', 16, 42);
  s.environment = studio(r, [['#2a63ff', 9, [-9, 2, 2], [3, 14]], ['#ff1626', 9, [9, 1, 1], [3, 14]], ['#ffffff', 3, [-2.5, 10, 4], [5, 1.6]], ['#dfe6ff', 1.3, [3, 3, 11], [1.2, 9]], ['#3050ff', 3, [0, 5, -10], [12, 2]], ['#ffc27a', 2.6, [5, 7, 9], [5, 4]], ['#ffb060', 1.6, [-6, -4, 9], [6, 3]]]);
  const world = new THREE.Group(); s.add(world);
  const phone = buildPhone('cine'); phone.rotation.set(-0.05, -0.42, 0.045); phone.position.set(-0.22, 0.15, 0); world.add(phone);
  const floorY = -3.72, {geo, mats} = coinGeo(), R = rng(77);
  const coin = (x: number, y: number, z: number, rot: [number, number, number], k: number) => { const m = new THREE.Mesh(geo, mats[k % 3]); m.position.set(x, y, z); m.rotation.set(...rot); m.castShadow = m.receiveShadow = true; world.add(m); };
  // montón de monedas en el suelo, apiladas al azar sin atravesarse demasiado
  const placed: [number, number, number][] = [];
  for (let i = 0; i < 95; i++) { const a = R() * 6.28, d = Math.pow(R(), 0.7) * 5.2, x = Math.cos(a) * d * 0.95, z = 1.5 + Math.sin(a) * d * 0.8; const n = placed.filter((p) => Math.hypot(p[0] - x, p[2] - z) < 0.62).length; if (n > 3) continue; const y = floorY + 0.05 + n * 0.1; placed.push([x, y, z]); coin(x, y, z, [n ? (R() - 0.5) * 0.5 : 0, R() * 6, n ? (R() - 0.5) * 0.5 : 0], i); }
  // monedas en el aire
  ([[-2.3, 2.6, 1.6], [2.2, -1.6, 2.2], [-2.15, -1.3, 2.4], [1.5, 3.7, -1.5], [-1.4, 4.1, -2.5], [2.5, 1.5, -3], [-2.9, 0.4, -2.6], [1.15, -2.6, 3.4], [-1.0, -2.9, 3.7]] as const).forEach(([x, y, z], i) => coin(x, y, z, [1.1 + R() * 1.2, R() * 6, R() * 2], i));
  coin(-1.45, -2.35, 9.2, [1.1, 0.4, 0.5], 0); // desenfocadas en primer plano
  // luces
  const spot = (c: string, i: number, p: [number, number, number], ang = 0.5) => { const l = new THREE.SpotLight(c, i, 0, ang, 0.7, 1.6); l.position.set(...p); l.target.position.set(0, -0.5, 0); l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.0004; l.shadow.normalBias = 0.02; s.add(l, l.target); return l; };
  const lights = [spot('#2f6bff', 420, [-9, 4, -1.5]), spot('#ff1a2c', 420, [9, 3.5, -1]), spot('#fff1e0', 150, [3.5, 10, 6], 0.42)];
  // suelo pulido: escena reflejada bajo una lámina oscura
  const mirror = world.clone(); const holder = new THREE.Group(); holder.scale.y = -1; holder.position.y = 2 * floorY; holder.add(mirror); s.add(holder); mirror.traverse((o) => { o.castShadow = false; });
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshPhysicalMaterial({color: '#07080d', roughness: 0.4, metalness: 0.3, transparent: true, opacity: 0.86})); floor.rotation.x = -Math.PI / 2; floor.position.y = floorY; floor.receiveShadow = true; s.add(floor);
  // luces lejanas de sala de juego (bokeh)
  const cols = ['#ff2436', '#2c66ff', '#ff7a3a', '#5a8cff', '#ff2050', '#ffd2a0'];
  for (let i = 0; i < 70; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.2 + R() * 0.08, 16, 12), new THREE.MeshBasicMaterial({color: new THREE.Color(cols[i % 6]).multiplyScalar(0.7 + R() * 2), fog: false})); m.position.set((R() - 0.5) * 22, -3 + R() * 13, -13 - R() * 12); s.add(m); }
  const eye = new THREE.Vector3(0.5, 0.7, 18.5), focus = new THREE.Vector3(0, 0.2, 0.5);
  shoot(r, s, w, h, {eye, at: new THREE.Vector3(0.12, -0.95, 0), fov: 36, aperture: 0.36, focus, samples: 128, bloom: [0.13, 0.6, 1], exposure: 1.1, lights});
};
export const EstiloA: React.FC = () => {
  const ref = useRef<HTMLCanvasElement>(null), [h] = useState(() => delayRender('three', {timeoutInMilliseconds: 280000}));
  useEffect(() => { Promise.all(['300px Anton', '600 50px Inter', '400 50px Inter'].map((f) => document.fonts.load(f))).then(() => { const t = performance.now(); build(ref.current!); console.log('ms', performance.now() - t); continueRender(h); }); }, [h]);
  return <AbsoluteFill style={{background: '#000'}}>
    <canvas ref={ref} width={1080} height={1920} style={{width: 1080, height: 1920}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 75% 60% at 48% 44%, transparent 55%, rgba(0,0,0,.62) 100%), linear-gradient(transparent 66%, rgba(0,0,0,.72) 82%)'}} />
    <div style={{position: 'absolute', left: 60, width: 830, top: 1392, textAlign: 'center', color: '#fff', textTransform: 'uppercase', textShadow: '0 6px 30px rgba(0,0,0,.9)'}}>
      <div style={{fontFamily: 'Inter', fontWeight: 600, fontSize: 50, letterSpacing: '.16em'}}>una máquina</div>
      <div style={{fontFamily: 'Anton', fontSize: 138, lineHeight: 1.25, letterSpacing: '.01em'}}>tragamonedas</div>
    </div>
  </AbsoluteFill>;
};
