import React from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import '@fontsource/permanent-marker/400.css';
import {C, Th, Theme, pop, clamp} from './kit';
import {chunks, starts} from './time';
import {scenes} from './scenes';

const Y: Theme = {ink: C.k, paper: C.w, bg: C.y}, K: Theme = {ink: C.w, paper: C.k, bg: C.k}, R: Theme = {ink: C.k, paper: C.w, bg: C.r};
const themes = [Y, K, R, Y, K, R, Y, K, R, Y, R, K, Y];

const h = delayRender('fuente');
document.fonts.load('80px "Permanent Marker"', 'ABCáé¿').then(() => continueRender(h));

const SIZE = 122;
let ctx: CanvasRenderingContext2D | null = null;
const width = (ws: string[]) => {
  ctx ??= document.createElement('canvas').getContext('2d')!;
  ctx.font = `${SIZE}px "Permanent Marker"`;
  return ctx.measureText(ws.join(' ')).width - 2.4 * ws.join(' ').length;
};
/** Una línea si cabe; si no, dos lo más equilibradas posible (sin separar "por qué"). */
const wrap = (ws: string[]) => {
  if (width(ws) <= 830) return [ws];
  const cuts = ws.map((_, i) => i).filter((i) => i > 0 && ws[i - 1] !== '¿por');
  const worst = (i: number) => Math.max(width(ws.slice(0, i)), width(ws.slice(i)));
  const best = cuts.reduce((a, b) => (worst(b) < worst(a) ? b : a));
  return [ws.slice(0, best), ws.slice(best)];
};

/** Zona segura TikTok: y 192-1632 (10 % arriba y 15 % abajo libres), x 40-910. Dibujos hasta y=1325; subtítulos debajo. */
const Subs: React.FC<{t: number}> = ({t}) => {
  const c = chunks.find((q) => t >= q.start - 0.02 && t < q.end - 0.02);
  if (!c || c.hidden) return null;
  const cur = c.words.filter((w) => t >= w.t - 0.03).length - 1; // palabra que suena
  const p = clamp(pop(t, c.start - 0.06), 0, 1.15);
  const lines = wrap(c.words.map((w) => w.w));
  let n = 0;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute'}}>
      <g transform={`translate(475 1488) scale(${0.7 + 0.3 * p}) rotate(-1.5)`}>
        {lines.map((l, k) => (
          <text key={k} y={40 + (k - (lines.length - 1) / 2) * 126} textAnchor="middle" fontFamily="Permanent Marker" fontSize={SIZE} letterSpacing={-2.4} stroke={C.k} strokeWidth={26} strokeLinejoin="round" paintOrder="stroke">
            {l.map((w, m) => { const on = n++ === Math.max(0, cur); return <tspan key={m} fill={on ? C.y : C.w}>{(m ? '\u00a0' : '') + w}</tspan>; })}
          </text>
        ))}
      </g>
    </svg>
  );
};

export const Video: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  let i = 0;
  starts.forEach((s, k) => { if (t >= s - 0.04) i = k; });
  const th = themes[i], Scene = scenes[i], lt = t - starts[i] + 0.04;
  const z = 1 + (i ? 0.09 * Math.exp(-14 * lt) : 0); // golpe de zoom en cada corte
  return (
    <AbsoluteFill style={{background: th.bg}}>
      <Audio src={staticFile('voz.mp3')} />
      <Th.Provider value={th}>
        <svg width={1080} height={1920} viewBox="0 0 1080 1920">
          <defs>
            {/* temblor de línea dibujada a mano: cambia cada 4 fotogramas */}
            <filter id="boil" filterUnits="userSpaceOnUse" x={0} y={0} width={1080} height={1920}>
              <feTurbulence type="fractalNoise" baseFrequency={0.016} numOctaves={1} seed={1 + (Math.floor(f / 4) % 5)} result="n" />
              <feDisplacementMap in="SourceGraphic" in2="n" scale={10} xChannelSelector="R" yChannelSelector="G" />
            </filter>
          </defs>
          <g filter="url(#boil)">
            <g transform={`translate(475 805) scale(${0.93 * z}) translate(-490 -750)`}><Scene t={t} /></g>
          </g>
        </svg>
      </Th.Provider>
      <Subs t={t} />
    </AbsoluteFill>
  );
};
