import React, {useEffect, useLayoutEffect, useRef, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/anton/400.css'; import '@fontsource/inter/400.css'; import '@fontsource/inter/600.css';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {at, chunks} from '../time';
import {Engine, Set3} from './engine';
import {clamp, kick, pop, setHand} from './props';
import {shots, swipes} from './sets';

const F = {fontFamily: 'Anton', textTransform: 'uppercase' as const, color: '#fff'};
const SH = '0 4px 10px rgba(0,0,0,.95), 0 0 34px rgba(0,0,0,.9)';
/** Subtítulos: 2-4 palabras, x 55-895, y 1380-1632 (zona segura de TikTok). */
const Subs: React.FC<{t: number}> = ({t}) => {
  const c = chunks.find((q) => t >= q.start - 0.02 && t < q.end - 0.02); if (!c || c.hidden) return null;
  const cur = Math.max(0, c.words.filter((w) => t >= w.t - 0.03).length - 1), len = c.words.map((w) => w.w).join(' ').length, size = len <= 17 ? 124 : len <= 21 ? 104 : 112, two = len > 21;
  const k = two ? c.words.map((_, i) => i).slice(1).filter((i) => c.words[i - 1].w !== '¿por').reduce((a, b) => { const W = (i: number) => Math.max(c.words.slice(0, i).map((w) => w.w).join(' ').length, c.words.slice(i).map((w) => w.w).join(' ').length); return W(b) < W(a) ? b : a; }) : 99;
  return <div style={{position: 'absolute', left: 40, width: 870, top: 1384, height: 244, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
    <div style={{...F, fontSize: size, lineHeight: 1.1, textAlign: 'center', whiteSpace: 'nowrap', textShadow: SH, transform: `translateY(${(1 - clamp(pop(t, c.start - 0.07))) * 26}px) scale(${0.9 + 0.1 * pop(t, c.start - 0.07)})`}}>
      {c.words.map((w, i) => <React.Fragment key={i}>{i === k ? <br /> : i ? ' ' : ''}<span style={{color: i === cur ? '#FFC04A' : '#fff'}}>{w.w}</span></React.Fragment>)}</div></div>;
};
const Title: React.FC<{t: number; t0: number; end: number; top: number; size: number; children: React.ReactNode; col?: string}> = ({t, t0, end, top, size, children, col = '#ff1f33'}) => t < t0 - 0.03 || t >= end ? null :
  <div style={{...F, position: 'absolute', left: 40, width: 870, top, textAlign: 'center', fontSize: size, lineHeight: 1.12, whiteSpace: 'nowrap', textShadow: `0 0 18px ${col}, 0 0 60px ${col}, 0 6px 14px rgba(0,0,0,.8)`, transform: `scale(${1 + 0.5 * kick(t, t0 - 0.03, 16)}) translateX(${Math.sin(t * 80) * 10 * kick(t, t0, 8)}px)`, opacity: clamp((t - t0 + 0.06) / 0.08)}}>{children}</div>;

export const Cine: React.FC = () => {
  const f = useCurrentFrame(), t = f / 30, ref = useRef<HTMLCanvasElement>(null), eng = useRef<Engine | null>(null), sets = useRef(new Map<number, Set3>()), [ready, setReady] = useState(false), [h] = useState(() => delayRender('carga'));
  useEffect(() => { Promise.all([new GLTFLoader().loadAsync(staticFile('hand.glb')), ...['400 90px Anton', '600 50px Inter', '400 50px Inter'].map((q) => document.fonts.load(q, 'Aá¿'))]).then(([g]) => { setHand((g as unknown as {scene: import("three").Object3D}).scene); eng.current = new Engine(ref.current!); setReady(true); }).catch((e) => { throw e; }); }, []);
  let i = 0; shots.forEach(([s], k) => { if (t >= s) i = k; });
  useLayoutEffect(() => { if (!ready) return; if (!sets.current.has(i)) sets.current.set(i, shots[i][1]()); const s = sets.current.get(i)!;
    eng.current!.render({...s, update: (x) => { const o = s.update(x), p = kick(x, shots[i][0], 9); return {...o, fov: (o.fov ?? 36) * (1 + (i ? 0.07 : 0) * p), exposure: (o.exposure ?? 1) * 1.12}; }}, t); continueRender(h); }, [ready, t, i, h]);
  const n = swipes(t), e6 = at(7, 0) - 0.04;
  return <AbsoluteFill style={{background: '#000'}}>
    <Audio src={staticFile('voz.mp3')} />
    <canvas ref={ref} width={1080} height={1920} style={{width: 1080, height: 1920}} />
    <Title t={t} t0={at(2, 7)} end={at(3, 0) - 0.04} top={508} size={190}>¿Por qué?</Title>
    <Title t={t} t0={at(5, 8)} end={at(6, 0) - 0.04} top={222} size={210}>La trampa</Title>
    <Title t={t} t0={at(13, 2)} end={99} top={200} size={164} col="#2a5cff">¿Cuál<br />apagas?</Title>
    {t >= at(6, 0) - 0.04 && t < e6 && n > 0 && <div style={{...F, position: 'absolute', left: 735, width: 180, top: 200, textAlign: 'center', fontSize: 104, textShadow: '0 0 16px #ff1f33, 0 0 50px #ff1f33, 0 4px 12px #000', transform: `scale(${1 + 0.25 * kick(t, t - 0.0001, 9)}) rotate(6deg)`}}>x{n}</div>}
    <Subs t={t} />
  </AbsoluteFill>;
};
