// node scripts/estilo.mjs EstiloA salida.png
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import path from 'path';
const [id, output] = process.argv.slice(2);
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public'), enableCaching: false});
const o = {serveUrl, id, browserExecutable: process.env.CHROME, chromeMode: 'headless-shell', chromiumOptions: {gl: 'swangle'}, timeoutInMilliseconds: 300000, onBrowserLog: (l) => console.log(l.text.slice(0, 4000))};
await renderStill({...o, composition: await selectComposition(o), output});
