// Render por partes reanudable: node scripts/cine-render.mjs [trabajadores=2] [solo=a-b carpeta]
// Cada parte acabada queda en out/partes; al volver a lanzarlo se saltan las ya hechas.
import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
import path from 'path'; import fs from 'fs';
const n = Number(process.argv[2] ?? 2), only = process.argv[3], dir = process.argv[4] ?? 'out/partes', LEN = 48; fs.mkdirSync(dir, {recursive: true});
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
const o = {serveUrl, id: 'Cine', browserExecutable: process.env.CHROME, chromeMode: 'headless-shell', chromiumOptions: {gl: 'swangle'}, timeoutInMilliseconds: 120000, logLevel: 'error'};
const composition = await selectComposition(o), T = composition.durationInFrames, jobs = [];
if (only) only.split(',').forEach((r) => jobs.push(r.split('-').map(Number))); else for (let a = 0; a < T; a += LEN) jobs.push([a, Math.min(T, a + LEN) - 1]);
const t0 = Date.now(); let bad = 0;
await Promise.all(Array.from({length: n}, async () => { let j; while ((j = jobs.shift())) { const f = `${dir}/p${String(j[0]).padStart(4, '0')}.mp4`; if (fs.existsSync(f)) continue; const tmp = f.replace('.mp4', '.tmp.mp4');
  for (let k = 0; k < 3; k++) try { await renderMedia({...o, composition, codec: 'h264', crf: 18, x264Preset: 'medium', pixelFormat: 'yuv420p', colorSpace: 'bt709', imageFormat: 'jpeg', jpegQuality: 97, muted: true, concurrency: 1, frameRange: j, outputLocation: tmp}); fs.renameSync(tmp, f); console.log(f, j.join('-'), Math.round((Date.now() - t0) / 1000) + ' s'); break; } catch (e) { console.log('reintento', f, String(e).slice(0, 200)); if (k === 2) bad++; } } }));
console.log('FIN', bad, Math.round((Date.now() - t0) / 1000) + ' s'); process.exit(bad ? 1 : 0);
