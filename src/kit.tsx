import React, {createContext, useContext} from 'react';

export const C = {y: '#FFD21F', k: '#111111', r: '#E8352B', w: '#FFFFFF', g: '#9A9A9A', gr: '#39B54A'};
export type Theme = {ink: string; paper: string; bg: string};
export const Th = createContext<Theme>({ink: C.k, paper: C.w, bg: C.y});
export const useT = () => useContext(Th);

// ---------- tiempo ----------
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
/** Progreso suave 0-1 desde t0 durante d segundos. */
export const ease = (t: number, t0: number, d = 0.3) => { const x = clamp((t - t0) / d); return x * x * (3 - 2 * x); };
/** Aparición elástica 0-1 (se pasa un poco y vuelve). */
export const pop = (t: number, t0: number) => (t < t0 ? 0 : 1 - Math.exp(-11 * (t - t0)) * Math.cos(17 * (t - t0)));
export const mix = (a: number, b: number, p: number) => a + (b - a) * p;
export const sin = (t: number, hz = 1, ph = 0) => Math.sin((t * hz + ph) * Math.PI * 2);
/** Sacudida que se apaga tras un golpe en t0. */
export const shake = (t: number, t0: number, amp = 14) => (t < t0 ? 0 : amp * Math.exp(-7 * (t - t0)) * Math.sin(60 * (t - t0)));

// ---------- básicos ----------
export const G: React.FC<{x?: number; y?: number; s?: number; r?: number; o?: number; children?: React.ReactNode}> = ({x = 0, y = 0, s = 1, r = 0, o = 1, children}) =>
  s <= 0.001 || o <= 0 ? null : <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`} opacity={o}>{children}</g>;

export const L: React.FC<{d: string; c?: string; w?: number; f?: string; dash?: string}> = ({d, c, w = 12, f = 'none', dash}) => {
  const {ink} = useT();
  return <path d={d} stroke={c ?? ink} strokeWidth={w} fill={f} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={dash} />;
};
export const Box: React.FC<{x?: number; y?: number; w: number; h: number; rx?: number; f?: string; c?: string; sw?: number}> = ({x = 0, y = 0, w, h, rx = 24, f, c, sw = 12}) => {
  const {ink, paper} = useT();
  return <rect x={x - w / 2} y={y - h / 2} width={w} height={h} rx={rx} fill={f ?? paper} stroke={c ?? ink} strokeWidth={sw} strokeLinejoin="round" />;
};
export const Dot: React.FC<{x?: number; y?: number; r: number; f?: string; c?: string; sw?: number}> = ({x = 0, y = 0, r, f, c, sw = 12}) => {
  const {ink, paper} = useT();
  return <circle cx={x} cy={y} r={r} fill={f ?? paper} stroke={c ?? ink} strokeWidth={sw} />;
};
export const Txt: React.FC<{x?: number; y?: number; size: number; f?: string; c?: string; sw?: number; children: React.ReactNode; anchor?: 'middle' | 'start'}> = ({x = 0, y = 0, size, f, c = 'none', sw = 0, children, anchor = 'middle'}) => {
  const {ink} = useT();
  return <text x={x} y={y} fontSize={size} fontFamily="Permanent Marker" textAnchor={anchor} fill={f ?? ink} stroke={c} strokeWidth={sw} strokeLinejoin="round" paintOrder="stroke">{children}</text>;
};
/** Tubo con contorno: dedos y brazos gordos. */
export const Tube: React.FC<{d: string; w: number; f?: string}> = ({d, w, f}) => {
  const {ink, paper} = useT();
  return <><L d={d} w={w + 22} c={ink} /><L d={d} w={w} c={f ?? paper} /></>;
};

// ---------- muñeco ----------
type P = [number, number];
export type StickProps = {
  t: number; x: number; y: number; s?: number; r?: number;
  look?: P; brow?: [number, number, number]; // giro izq, giro der, altura
  mouth?: 'flat' | 'smile' | 'sad' | 'grin' | 'o' | 'wavy';
  eyes?: 'open' | 'wide' | 'closed' | 'spiral' | 'half';
  la?: [P, P]; ra?: [P, P]; ll?: [P, P]; rl?: [P, P]; hip?: P; body?: boolean; children?: React.ReactNode; sweat?: boolean;
};
const spiral = (cx: number, cy: number, r: number, a0: number) =>
  Array.from({length: 26}, (_, i) => { const a = a0 + i * 0.55, q = (r * i) / 25; return `${i ? 'L' : 'M'}${cx + Math.cos(a) * q} ${cy + Math.sin(a) * q}`; }).join(' ');
export const Stick: React.FC<StickProps> = ({t, x, y, s = 1, r = 0, look = [0, 0], brow = [0, 0, 0], mouth = 'flat', eyes = 'open',
  la = [[-85, 250], [-110, 340]], ra = [[85, 250], [110, 340]], ll = [[-45, 430], [-65, 540]], rl = [[45, 430], [65, 540]], hip = [0, 335], body = true, children, sweat}) => {
  const {ink, paper} = useT();
  const w = 13 / Math.sqrt(s);
  const blink = eyes === 'open' && t % 2.3 > 2.18;
  const R = eyes === 'wide' ? 38 : 30;
  const limb = (a: P, [e, h]: [P, P]) => <L w={w} d={`M${a[0]} ${a[1]} Q${e[0]} ${e[1]} ${h[0]} ${h[1]}`} />;
  const M: Record<string, React.ReactNode> = {
    flat: <L w={w} d="M-34 74 L36 70" />,
    smile: <L w={w} d="M-46 58 Q0 108 48 56" />,
    sad: <L w={w} d="M-40 86 Q0 46 42 84" />,
    grin: <path d="M-58 48 Q0 60 60 46 Q50 112 0 112 Q-50 112 -58 48Z" fill={C.r === paper ? C.w : C.r} stroke={ink} strokeWidth={w * 0.8} strokeLinejoin="round" />,
    o: <ellipse cx={0} cy={78} rx={20} ry={26} fill={ink} />,
    wavy: <L w={w} d="M-46 76 Q-30 56 -14 76 T18 76 T50 74" />,
  };
  const eye = (cx: number) => {
    if (eyes === 'closed' || blink) return <L w={w * 0.85} d={`M${cx - 26} 0 Q${cx} 20 ${cx + 26} 0`} />;
    if (eyes === 'spiral') return <><Dot x={cx} r={40} sw={w * 0.7} f={C.w} /><L w={6} c={C.k} d={spiral(cx, 0, 34, -t * 14)} /></>;
    return <>
      <circle cx={cx} cy={0} r={R} fill={C.w} stroke={ink} strokeWidth={w * 0.7} />
      <circle cx={cx + look[0] * (R - 15)} cy={look[1] * (R - 15)} r={14} fill={C.k} />
      {eyes === 'half' && <path d={`M${cx - R} 0 A${R} ${R} 0 0 1 ${cx + R} 0Z`} fill={paper} stroke={ink} strokeWidth={w * 0.7} />}
    </>;
  };
  const breathe = 1 + sin(t, 0.9) * 0.012;
  return (
    <G x={x} y={y} s={s} r={r}>
      {body && <>
        <L w={w} d={`M0 120 Q${hip[0] * 0.3} 230 ${hip[0]} ${hip[1]}`} />
        {limb(hip, ll)}{limb(hip, rl)}{limb([0, 180], la)}{limb([0, 180], ra)}
      </>}
      <g transform={`rotate(${sin(t, 0.6) * 1.8}) scale(${breathe} ${2 - breathe})`}>
        <path d="M-132 4 C-138 -92 -70 -134 4 -133 C84 -132 137 -76 133 6 C130 88 74 133 -2 131 C-82 130 -128 80 -132 4Z" fill={paper} stroke={ink} strokeWidth={w} />
        <L w={w * 0.85} d={`M-26 -132 Q-40 -172 ${-62 + sin(t, 1.3) * 6} -178 M4 -134 Q4 -182 ${-8 + sin(t, 1.3) * 7} -198 M32 -130 Q48 -168 ${64 + sin(t, 1.3) * 6} -170`} />
        <g transform={`translate(${look[0] * 12} ${look[1] * 10 - 8})`}>
          {eye(-48)}{eye(48)}
          <g transform={`translate(-50 ${-58 - brow[2]}) rotate(${brow[0]})`}><L w={w * 1.45} d="M-32 5 Q0 -9 32 3" /></g>
          <g transform={`translate(50 ${-58 - brow[2]}) rotate(${brow[1]})`}><L w={w * 1.45} d="M-32 3 Q0 -9 32 5" /></g>
          {M[mouth]}
        </g>
        {sweat && [0, 0.5].map((p) => { const q = (t * 1.4 + p) % 1; return <path key={p} transform={`translate(${p ? 150 : -152} ${-70 + q * 90})`} opacity={1 - q} d="M0 -22 Q18 6 0 14 Q-18 6 0 -22Z" fill={C.w} stroke={ink} strokeWidth={7} />; })}
      </g>
      {children}
    </G>
  );
};

// ---------- objetos ----------
/** Celular centrado de 300x560; la pantalla recorta a sus hijos. */
export const Phone: React.FC<{id: string; screen?: string; body?: string; children?: React.ReactNode}> = ({id, screen, body, children}) => {
  const {ink, paper} = useT();
  return <>
    <Box w={300} h={560} rx={46} f={body ?? paper} />
    <clipPath id={id}><rect x={-126} y={-236} width={252} height={452} rx={22} /></clipPath>
    <rect x={-126} y={-236} width={252} height={452} rx={22} fill={screen ?? paper} />
    <g clipPath={`url(#${id})`}>{children}</g>
    <rect x={-126} y={-236} width={252} height={452} rx={22} fill="none" stroke={ink} strokeWidth={8} />
    <L w={9} d="M-26 -258 L26 -258" /><circle cx={0} cy={247} r={12} fill="none" stroke={ink} strokeWidth={7} />
  </>;
};
export const MiniPhone: React.FC<{x?: number; y?: number; s?: number; r?: number; f?: string}> = ({f = C.y, ...p}) => (
  <G {...p}><Box w={64} h={108} rx={14} sw={10} f={f} /><L w={6} d="M-10 38 L10 38" /></G>
);
export const Bubble: React.FC<{f?: string}> = ({f}) => {
  const {ink, paper} = useT();
  return <path d="M-100 -72 Q0 -92 100 -70 Q124 -10 98 48 Q30 66 -20 60 L-72 104 L-62 56 Q-92 54 -104 40 Q-120 -20 -100 -72Z" fill={f ?? paper} stroke={ink} strokeWidth={12} strokeLinejoin="round" />;
};
export const Handset: React.FC<{f?: string}> = ({f}) => {
  const {ink, paper} = useT();
  return <path d="M-84 -66 Q-60 -100 -36 -80 L-14 -44 Q-10 -28 -34 -14 Q-20 24 18 42 Q32 16 48 22 L84 44 Q100 66 68 88 Q30 104 -30 56 Q-96 -6 -84 -66Z" fill={f ?? paper} stroke={ink} strokeWidth={12} strokeLinejoin="round" />;
};
export const Bell: React.FC<{f?: string; r?: number}> = ({f, r = 0}) => {
  const {ink, paper} = useT();
  return <g transform={`rotate(${r} 0 -90)`}><Dot x={0} y={72} r={18} f={ink} sw={4} /><path d="M-88 58 Q-60 34 -60 -14 Q-58 -80 0 -84 Q58 -80 60 -14 Q60 34 88 58Z" fill={f ?? paper} stroke={ink} strokeWidth={12} strokeLinejoin="round" /><L d="M0 -84 L0 -102" /></g>;
};
export const Heart: React.FC<{f?: string}> = ({f = C.r}) => {
  const {ink} = useT();
  return <path d="M0 84 C-60 40 -104 0 -98 -44 C-90 -92 -26 -96 0 -44 C24 -96 92 -92 98 -44 C104 2 58 42 0 84Z" fill={f} stroke={ink} strokeWidth={12} strokeLinejoin="round" />;
};
export const Cross: React.FC<{p: number; c?: string}> = ({p, c = C.r}) => <>
  {p > 0 && <L w={26} c={c} d={`M-105 -100 L${mix(-105, 105, clamp(p * 2))} ${mix(-100, 100, clamp(p * 2))}`} />}
  {p > 0.5 && <L w={26} c={c} d={`M105 -100 L${mix(105, -105, clamp(p * 2 - 1))} ${mix(-100, 100, clamp(p * 2 - 1))}`} />}
</>;
/** Rayos giratorios de fondo. */
export const Rays: React.FC<{t: number; r0: number; r1: number; n?: number; c?: string; w?: number}> = ({t, r0, r1, n = 12, c, w = 12}) => (
  <L w={w} c={c} d={Array.from({length: n}, (_, i) => { const a = (i / n) * Math.PI * 2 + t * 0.8, k = i % 2 ? 1 : 0.8; return `M${Math.cos(a) * r0} ${Math.sin(a) * r0} L${Math.cos(a) * r1 * k} ${Math.sin(a) * r1 * k}`; }).join(' ')} />
);
/** Mano que apunta: la yema del índice queda en (0,0). */
export const Finger: React.FC = () => {
  const {ink, paper} = useT();
  return <>
    <Tube w={80} d="M95 250 L122 372" /><g transform="translate(128 392) rotate(-12)"><Box w={132} h={56} rx={16} f={C.y} /></g>
    <Tube w={56} d="M6 26 L34 200" />
    <path d="M10 170 Q60 130 110 150 Q176 160 176 230 Q176 330 110 336 Q30 330 10 260Z" fill={paper} stroke={ink} strokeWidth={11} strokeLinejoin="round" />
    <path d="M20 176 L50 172 L60 210 L22 220Z" fill={paper} />
    <L w={10} d="M84 168 Q78 200 88 226 M126 170 Q122 200 130 226" /><L w={9} d="M-10 18 Q4 0 20 14" />
  </>;
};
