// node scripts/stills.mjs [carpeta] [escala] [t1,t2,...]  -> capturas PNG
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition, openBrowser} from '@remotion/renderer';
import path from 'path'; import fs from 'fs'; import {execFileSync} from 'child_process';
const out = process.argv[2] ?? 'capturas', scale = Number(process.argv[3] ?? 1);
const DEF = [1.95, 5.35, 8.35, 11.95, 14.45, 18.95, 20.95, 25.05, 28.5, 31.95, 37.6, 40.85, 43.75];
const custom = process.argv[4]?.split(',').map(Number);
const times = custom ?? DEF;
fs.mkdirSync(out, {recursive: true});
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
const browserExecutable = process.env.CHROME || undefined;
const opts = {serveUrl, browserExecutable, chromeMode: process.env.CHROME ? 'headless-shell' : undefined};
const browser = await openBrowser('chrome', opts);
const composition = await selectComposition({...opts, id: 'Video', puppeteerInstance: browser});
const jobs = times.map((t, i) => [t, i]);
await Promise.all([1, 2, 3, 4].map(async () => { let j; while ((j = jobs.shift())) {
  const [t, i] = j, n = String(i + 1).padStart(2, '0');
  const file = `${out}/${custom ? `t${n}_${t}` : `escena-${n}`}.png`, big = file.replace('.png', '.2x.png');
  // se dibuja al doble y se reduce (igual que el render final) para que las líneas queden nítidas
  await renderStill({...opts, composition, puppeteerInstance: browser, scale: scale * 2, frame: Math.round(t * 30), output: big});
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', big, '-vf', 'scale=iw/2:-1:flags=lanczos', file]); fs.unlinkSync(big);
}}));
await browser.close({silent: true});
