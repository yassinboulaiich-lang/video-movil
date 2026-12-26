// node scripts/cine-stills.mjs carpeta t1,t2,... [escala]
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition, openBrowser} from '@remotion/renderer';
import path from 'path'; import fs from 'fs';
const [out, ts, sc = '1'] = process.argv.slice(2); fs.mkdirSync(out, {recursive: true});
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public'), enableCaching: false});
const o = {serveUrl, id: 'Cine', browserExecutable: process.env.CHROME, chromeMode: 'headless-shell', chromiumOptions: {gl: 'swangle'}, timeoutInMilliseconds: 60000, logLevel: 'error', onBrowserLog: (l) => /err/i.test(l.type + l.text) && console.log(l.text.slice(0, 500))};
const br = await openBrowser('chrome', {...o}); const composition = await selectComposition({...o, puppeteerInstance: br}); const jobs = ts.split(',').map(Number);
await Promise.all([1, 2].map(async () => { let t; while ((t = jobs.shift()) !== undefined) { try { await renderStill({...o, composition, puppeteerInstance: br, scale: Number(sc), frame: Math.round(t * 30), output: `${out}/${t.toFixed(2).padStart(5, '0')}.png`}); } catch (e) { console.log('FALLO', t, String(e.stack ?? e).slice(0, 500)); } } }));
await br.close({silent: true});
