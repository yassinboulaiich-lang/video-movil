import React, {useEffect, useRef, useState} from 'react';
import {AbsoluteFill, continueRender, delayRender} from 'remotion';
import '@fontsource/abril-fatface/400.css'; import '@fontsource/special-elite/400.css'; import '@fontsource/anton/400.css'; import '@fontsource/inter/600.css'; import '@fontsource/inter/400.css';
import * as THREE from 'three';
import {buildPhone, coinGeo, makeRenderer, rng, shoot, studio} from './slot3d';
// C) Collage editorial: "fotos" en trama de semitono, papel rasgado, grano y siluetas.
const W = 1080, H = 1920, INK = '#16130f', RED = '#d8321f', BLUE = '#1f3f8f', PAPER = '#e9dfca', MUST = '#e2a22b';
type Ctx = CanvasRenderingContext2D;
const mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const g2 = (c: HTMLCanvasElement) => c.getContext('2d', {willReadFrequently: true})!;
const lights = (s: THREE.Scene, r: THREE.WebGLRenderer) => {
  s.environment = studio(r, [['#fff', 6, [-6, 5, 5], [5, 8]], ['#fff', 2, [7, 1, 3], [2, 9]]], '#1b1b1b'); s.environmentIntensity = 0.8;
  const l = new THREE.DirectionalLight('#fff', 2.6); l.position.set(-5, 8, 8); s.add(l); return [l];
};
const photo = (build: (s: THREE.Scene) => void, w: number, h: number, eye: THREE.Vector3, fov: number, exposure = 1) => {
  const el = mk(w, h), r = makeRenderer(el, w, h), s = new THREE.Scene(), ls = lights(s, r); build(s);
  shoot(r, s, w, h, {eye, at: new THREE.Vector3(), fov, aperture: 0, focus: new THREE.Vector3(), samples: 16, exposure, alpha: true, lights: ls});
  const out = mk(w, h); g2(out).drawImage(el, 0, 0); r.dispose(); r.forceContextLoss(); return out;
};
/** Trama de semitono en un color sobre papel, conservando la silueta. */
const halftone = (src: HTMLCanvasElement, ink: string, paper: string, cell = 7, ang = 0.6, contrast = 1.25, bright = 0.06, spot?: string) => {
  const w = src.width, h = src.height, d = g2(src).getImageData(0, 0, w, h).data, out = mk(w, h), c = g2(out);
  c.fillStyle = paper; c.fillRect(0, 0, w, h); c.fillStyle = ink; const co = Math.cos(ang), si = Math.sin(ang), n = Math.ceil(Math.hypot(w, h) / cell);
  const dots = (plate: 0 | 1, co: number, si: number) => { c.beginPath();
  for (let i = -n; i < n; i++) for (let j = -n; j < n; j++) { const x = (i * co - j * si) * cell, y = (i * si + j * co) * cell; if (x < 0 || y < 0 || x >= w || y >= h) continue;
    const k = ((y | 0) * w + (x | 0)) * 4; if (d[k + 3] < 60) continue; const sat = Math.max(0, Math.min(1, ((d[k] - d[k + 1]) / 255 - 0.12) * 2.2)); if (plate && sat < 0.05) continue; let v = plate ? 1 - sat : (d[k] * 0.35 + d[k + 1] * 0.5 + d[k + 2] * 0.15) / 255; if (!plate && spot) v = Math.min(1, v + sat * 0.75); v = Math.min(1, Math.max(0, (v - 0.5) * contrast + 0.5 + bright)); const q = Math.sqrt(1 - v) * cell * 0.76; if (q > 0.6) { c.moveTo(x + q, y); c.arc(x, y, q, 0, 7); } }
  c.fill(); }; if (spot) { c.fillStyle = spot; dots(1, Math.cos(ang + 0.5), Math.sin(ang + 0.5)); c.fillStyle = ink; c.globalCompositeOperation = 'multiply'; } dots(0, co, si);
  c.globalCompositeOperation = 'destination-in'; c.drawImage(src, 0, 0); return out;
};
/** Recorte de tijera: borde de papel blanco irregular + sombra. */
const cut = (c: Ctx, img: HTMLCanvasElement, x: number, y: number, rot = 0, edge = 11, col = '#f4eee1') => {
  const p = edge + 6, e = mk(img.width + p * 2, img.height + p * 2), q = g2(e); for (let a = 0; a < 40; a++) { const t = (a / 40) * 6.283, z = edge * (0.8 + 0.35 * Math.sin(a * 2.1)); q.drawImage(img, p + Math.cos(t) * z, p + Math.sin(t) * z); }
  q.globalCompositeOperation = 'source-in'; q.fillStyle = col; q.fillRect(0, 0, e.width, e.height); q.globalCompositeOperation = 'source-over'; q.drawImage(img, p, p);
  c.save(); c.translate(x, y); c.rotate(rot); c.shadowColor = 'rgba(20,12,5,.55)'; c.shadowBlur = 26; c.shadowOffsetX = 9; c.shadowOffsetY = 16; c.drawImage(e, -e.width / 2, -e.height / 2); c.shadowBlur = 4; c.shadowOffsetX = 2; c.shadowOffsetY = 3; c.drawImage(e, -e.width / 2, -e.height / 2); c.restore();
};
/** Contorno rasgado entre puntos. */
const torn = (pts: [number, number][], amp: number, seed: number) => { const r = rng(seed), o: [number, number][] = []; pts.forEach((a, i) => { const b = pts[(i + 1) % pts.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.round(L / 7)); let v = 0; for (let k = 0; k < n; k++) { v = v * 0.8 + (r() - 0.5) * amp; const nx = -(b[1] - a[1]) / L, ny = (b[0] - a[0]) / L; o.push([a[0] + ((b[0] - a[0]) * k) / n + nx * v, a[1] + ((b[1] - a[1]) * k) / n + ny * v]); } }); return o; };
const trace = (c: Ctx, p: [number, number][]) => { c.beginPath(); p.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); };
const sheet = (c: Ctx, pts: [number, number][], fill: string, seed: number, amp = 9, inner?: (c: Ctx) => void) => {
  const p = torn(pts, amp, seed), q = torn(pts, amp, seed + 9); c.save(); c.shadowColor = 'rgba(20,12,5,.5)'; c.shadowBlur = 24; c.shadowOffsetY = 12; c.shadowOffsetX = 5; c.fillStyle = '#f7f1e4'; c.lineJoin = 'round'; trace(c, p); c.fill(); c.shadowColor = 'transparent'; c.lineWidth = 12; c.strokeStyle = '#f7f1e4'; c.stroke(); trace(c, q); c.fillStyle = fill; c.fill(); c.clip(); inner?.(c); c.restore();
};
const news = (c: Ctx, x: number, y: number, w: number, h: number, size = 19, a = 0.75) => {
  const T = 'La recompensa llega cuando menos se espera y por eso la mano vuelve al bolsillo una vez y otra. Nadie sabe cuándo va a tocar. A veces hay un mensaje, a veces una foto, casi siempre nada. El gesto se repite sin pensarlo: mirar, deslizar, guardar, mirar. '.repeat(9).split(' ');
  c.save(); c.globalAlpha = a; c.fillStyle = INK; c.font = `${size}px "Special Elite"`; let i = 0; for (let yy = y; yy < y + h; yy += size * 1.32) { let l = ''; while (c.measureText(l + T[i % T.length]).width < w) l += T[i++ % T.length] + ' '; c.fillText(l, x, yy); } c.restore();
};
/** Perfil humano (cabeza, cuello y hombros) mirando a la derecha. */
const profile = () => new Path2D('M130 900 C140 800 190 748 262 716 C300 698 306 660 296 612 C246 566 214 498 214 408 C214 238 326 128 486 128 C626 128 716 214 728 330 C731 360 726 384 734 406 C744 436 772 470 786 500 C794 518 782 530 760 534 C750 536 750 546 756 556 C764 568 762 578 750 584 C760 592 762 604 752 614 C740 624 744 636 746 652 C748 688 722 708 680 706 C640 704 606 696 584 712 C566 726 566 752 578 782 C604 818 700 834 770 900 Z');

const draw = async (el: HTMLCanvasElement) => {
  const c = g2(el), R = rng(42);
  // --- fotos ---
  const phone = photo((s) => { const p = buildPhone('foto'); p.rotation.set(0.04, -0.34, 0); s.add(p); p.position.x = -0.3; }, 640, 904, new THREE.Vector3(0, 0.4, 19), 25, 1);
  const {geo, mats} = coinGeo();
  const coin = (rx: number, ry: number, k: number, px = 230) => photo((s) => { const m = new THREE.Mesh(geo, mats[k]); m.rotation.set(rx, ry, 0.3); s.add(m); }, px, px, new THREE.Vector3(0, 0, 5), 13, 1.1);
  // --- fondo ---
  c.fillStyle = PAPER; c.fillRect(0, 0, W, H); news(c, 40, 40, 1000, 1900, 21, 0.13);
  sheet(c, [[-40, -40], [1120, -40], [1120, 700], [620, 790], [-40, 730]], RED, 3, 12);
  // sol de semitono
  c.save(); c.fillStyle = 'rgba(22,19,15,.9)'; c.beginPath(); for (let i = 0; i < 60; i++) for (let j = 0; j < 46; j++) { const x = i * 18 + (j % 2) * 9, y = j * 16, d = y / 720, q = 7.500 * (1 - d) - 1.500; if (q > 0.5) { c.moveTo(x + q, y); c.arc(x, y, q, 0, 7); } } c.globalAlpha = 0.28; c.fill(); c.restore();
  sheet(c, [[560, 930], [1120, 860], [1120, 1500], [600, 1540]], BLUE, 15, 10, (q) => { q.globalAlpha = 0.25; q.strokeStyle = '#fff'; q.lineWidth = 2; for (let y = 840; y < 1560; y += 24) { q.beginPath(); q.moveTo(540, y); q.lineTo(1100, y); q.stroke(); } });
  sheet(c, [[-40, 880], [330, 900], [310, 1420], [-40, 1450]], '#efe6d2', 21, 9, (q) => news(q, 14, 930, 290, 480, 23));
  // --- silueta ---
  const sil = mk(1080, 1200), sc = g2(sil); sc.setTransform(1.42, 0, 0, 1.42, -187, -157); const pf = profile(); sc.fillStyle = INK; sc.fill(pf); sc.clip(pf); sc.setTransform(1, 0, 0, 1, 0, 0); for (let i = 0; i < 26000; i++) { sc.fillStyle = `rgba(255,245,225,${R() * 0.09})`; sc.fillRect(R() * 1080, R() * 1200, 1.500, 1.500); }
  cut(c, sil, 500, 800, 0, 9);
  // --- celular, palanca, mano, monedas ---
  cut(c, halftone(phone, INK, '#f3e9d4', 4.2, 0.6, 1.5, 0.14, RED), 392, 770, -0.07, 11);
  ([[140, 1200, 1.2, 0.3, 0, -0.2], [800, 1225, 1.25, 0.2, 1, 0.2], [285, 1285, 1.45, 0.1, 0, 0.1], [655, 1290, 1.05, -0.2, 0, -0.1]] as const).forEach(([x, y, rx, ry, k, rot]) => cut(c, halftone(coin(rx, ry, k), INK, MUST, 5, 0.3, 1.300, 0.2), x, y, rot, 7));
  // --- titulares ---
  c.save(); c.translate(480, 1400); c.rotate(-0.025); sheet(c, [[-330, -56], [190, -56], [190, 40], [-330, 40]], '#f3ead7', 33, 5); c.fillStyle = INK; c.textAlign = 'center'; c.font = '60px "Special Elite"'; c.fillText('es como una', -70, 14); c.restore();
  // letras recortadas de revista
  const word = 'TRAGAMONEDAS', fonts = ['"Abril Fatface"', 'Anton', '"Special Elite"'], sty = [[INK, '#f3ead7'], [RED, '#fff8ea'], ['#fff8ea', INK], [MUST, INK], ['#f3ead7', RED], [BLUE, '#fff8ea']]; let x = 46;
  const ws = [...word].map((ch, i) => { const f = fonts[[0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0][i]]; c.font = `112px ${f}`; return {ch, f, w: c.measureText(ch).width + 20}; }), sum = ws.reduce((a, b) => a + b.w - 5, 0), k = 850 / sum;
  ws.forEach(({ch, f, w}, i) => { const ww = w * k, [bg, fg] = sty[[0, 1, 4, 2, 3, 0, 5, 1, 4, 0, 3, 1][i]]; c.save(); c.translate(x + ww / 2, 1536 + [0, -8, 6, -4, 8, -2, 4, -8, 5, -3, 6, 0][i]); c.rotate([-0.05, 0.03, -0.02, 0.05, -0.04, 0.02, 0.05, -0.03, 0.03, -0.05, 0.02, 0.04][i]); const h = 158; c.shadowColor = 'rgba(20,12,5,.5)'; c.shadowBlur = 10; c.shadowOffsetY = 6; c.fillStyle = bg; c.beginPath(); c.moveTo(-ww / 2, -h / 2 + 5); c.lineTo(ww / 2 - 3, -h / 2); c.lineTo(ww / 2, h / 2 - 4); c.lineTo(-ww / 2 + 4, h / 2); c.closePath(); c.fill(); c.shadowColor = 'transparent'; c.fillStyle = fg; c.textAlign = 'center'; c.font = `${112 * k}px ${f}`; const m = c.measureText(ch); c.fillText(ch, 0, (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2); c.restore(); x += (w - 5) * k; });
  // cinta adhesiva
  ([[196, 395, -0.72], [700, 1368, 0.12]] as const).forEach(([tx, ty, a]) => { c.save(); c.translate(tx, ty); c.rotate(a); c.fillStyle = 'rgba(238,222,170,.72)'; c.shadowColor = 'rgba(0,0,0,.3)'; c.shadowBlur = 8; c.shadowOffsetY = 3; trace(c, [[-90, -24], [90, -24], [84, -12], [90, 0], [84, 12], [90, 24], [-90, 24], [-84, 12], [-90, 0], [-84, -12]]); c.fill(); c.restore(); });
  // --- textura de papel: fibras, pliegues y grano ---
  const im = c.getImageData(0, 0, W, H), d = im.data, low = mk(68, 120), lc = g2(low), li = lc.createImageData(68, 120); for (let i = 0; i < li.data.length; i += 4) { const v = 118 + R() * 22; li.data[i] = li.data[i + 1] = li.data[i + 2] = v; li.data[i + 3] = 255; } lc.putImageData(li, 0, 0); const up = mk(), uc = g2(up); uc.imageSmoothingQuality = 'high'; uc.drawImage(low, 0, 0, W, H); const ud = uc.getImageData(0, 0, W, H).data;
  let pr = 0; for (let i = 0; i < d.length; i += 4) { const n = (R() - 0.5) * 34; pr = pr * 0.5 + n * 0.5; const v = n * 0.55 + pr * 0.7 + (ud[i] - 129) * 0.9; d[i] += v; d[i + 1] += v; d[i + 2] += v * 0.9; } c.putImageData(im, 0, 0);
  c.save(); c.globalCompositeOperation = 'soft-light'; [[0, 640, W, 652], [545, 0, 538, H]].forEach(([x0, y0, x1, y1]) => { const v = x1 - x0 < 50; const gr = v ? c.createLinearGradient(x0 - 26, 0, x0 + 26, 0) : c.createLinearGradient(0, y0 - 26, 0, y0 + 26); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(0.46, 'rgba(0,0,0,.5)'); gr.addColorStop(0.52, 'rgba(255,255,255,.75)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = gr; c.fillRect(0, 0, W, H); }); c.restore();
};
export const EstiloC: React.FC = () => {
  const ref = useRef<HTMLCanvasElement>(null), [h] = useState(() => delayRender('collage', {timeoutInMilliseconds: 280000}));
  useEffect(() => { Promise.all(['100px "Abril Fatface"', '60px "Special Elite"', '100px Anton', '600 50px Inter', '400 50px Inter'].map((f) => document.fonts.load(f))).then(() => draw(ref.current!)).then(() => continueRender(h)).catch((e) => { console.log('ERR ' + e.stack); }); }, [h]);
  return <AbsoluteFill><canvas ref={ref} width={W} height={H} /></AbsoluteFill>;
};
