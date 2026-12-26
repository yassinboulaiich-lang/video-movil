import raw from './words.json';
type W = {w: string; s: number; t: number};
const words = raw as W[];
export const DUR = 43.911837;
/** Instante en que empieza la palabra n (desde 0) de la escena s. */
export const at = (s: number, n: number) => words.filter((w) => w.s === s)[n].t;

// Subtitulos de 2 a 4 palabras; "|" separa bloques.
const SUBS = [
  'Miraste el celular... | y no había sonado.',
  'Ni mensaje, | ni llamada, | ni nada. | Entonces, ¿por qué | lo agarraste?',
  'Porque a veces, | cuando lo miras, | hay premio.',
  'Alguien te escribió. | Le dieron like | a tu foto. | Te sale | un video buenísimo.',
  'Otras veces | no hay nada. | Y ahí está | la trampa.',
  'Como nunca sabes | cuándo va a tocar, | vuelves a probar. | Una vez. | Y otra. | Y otra.',
  'Es como | una máquina tragamonedas, | pero la llevas | en el bolsillo.',
  'Lo miras | en la cama. | En el baño. | En la mesa.',
  'Hasta cuando | estás viendo | otra pantalla. | Y muchas veces | ni te das cuenta.',
  'No es solo que | te falte voluntad: | muchas aplicaciones | están hechas | para que vuelvas.',
  'La buena noticia | es que puedes | ponérselo difícil. | Hoy apaga | los avisos | de la app | que más tiempo | te quita.',
  'Y esta noche, | deja el celular | lejos de la cama.',
  'Ahora dime: | ¿qué app | vas a apagar? | Te leo.',
];
// "la trampa" (escena 5) no lleva subtítulo: ya está el título grande.
export type Chunk = {start: number; end: number; hidden: boolean; words: {w: string; t: number}[]};
export const chunks: Chunk[] = [];
SUBS.forEach((line, i) => {
  let n = 0;
  line.split('|').forEach((c) => {
    const ws = c.trim().split(/\s+/).map((w) => ({w, t: at(i + 1, n++)}));
    if (ws.length < 2 || ws.length > 4) throw new Error('Subtítulo fuera de 2-4 palabras: ' + c);
    chunks.push({start: ws[0].t, end: DUR + 1, hidden: i === 4 && ws[0].w === 'la', words: ws});
  });
  if (n !== words.filter((w) => w.s === i + 1).length) throw new Error('Palabras descuadradas en escena ' + (i + 1));
});
chunks.forEach((c, i) => { if (chunks[i + 1]) c.end = chunks[i + 1].start; });
/** Inicio de cada escena. */
export const starts = SUBS.map((_, i) => at(i + 1, 0));
