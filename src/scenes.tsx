import React from 'react';
import {at} from './time';
import {Bell, Box, Bubble, C, clamp, Cross, Dot, ease, Finger, G, Handset, Heart, L, MiniPhone, mix, Phone, pop, Rays, shake, sin, Stick, Tube, Txt} from './kit';

type S = React.FC<{t: number}>;
type P = [number, number];

// 1 ─ La mano desbloquea un celular vacío
const S1: S = ({t}) => {
  const un = at(1, 2) + 0.05, empty = at(1, 4);
  const up = ease(t, un, 0.28), sad = t > empty;
  const thumbY = mix(120, -110, up) + ease(t, un + 0.4, 0.25) * 170, thX = mix(-40, -135, ease(t, un + 0.4, 0.25));
  return <>
    <Stick t={t} x={490} y={335} s={1.15} body={false} look={[0, 1]} eyes={sad ? 'open' : 'wide'} brow={sad ? [-22, 22, -4] : [10, -10, 22 + sin(t, 2) * 5]} mouth={sad ? 'sad' : 'o'} />
    <G x={490 + shake(t, empty, 10)} y={870} r={sin(t, 0.7) * 1.5 - 3} s={1.2}>
      <Tube w={130} d="M-60 170 Q-150 215 -235 245" /><G x={-262} y={256} r={-20}><Box w={62} h={190} rx={16} f={C.r} /></G>
      {[-120, -30, 60, 145].map((y, i) => <Tube key={i} w={50} d={`M60 ${y + 20} L172 ${y}`} />)}
      <Phone id="p1" screen={up > 0.95 ? C.w : C.w}>
        <G y={60} o={ease(t, empty, 0.15)}>
          <G y={-100} s={0.75 * pop(t, empty)}><Bell r={sin(t, 1) * 6} f={C.g} /></G>
          <G y={60} s={pop(t, empty + 0.2)}><Txt size={104} f={C.r}>0</Txt></G>
          <G y={118} s={pop(t, empty + 0.4)}><Txt size={44}>NADA</Txt></G>
        </G>
        <G y={-up * 480}>
          <rect x={-126} y={-236} width={252} height={452} fill={C.k} />
          <Txt y={-110} size={74} f={C.w}>3:07</Txt>
          <G y={20}><L c={C.w} w={11} d={`M-26 0 V-26 A26 26 0 0 1 26 -26 V${up > 0.1 ? -14 : 0}`} /><rect x={-40} y={0} width={80} height={62} rx={10} fill={C.y} /></G>
          <L c={C.w} w={10} d={`M-22 ${150 + sin(t, 2) * 8} l22 -20 l22 20 M-22 ${178 + sin(t, 2) * 8} l22 -20 l22 20`} />
        </G>
      </Phone>
      <Tube w={64} d={`M-196 235 Q-205 ${thumbY + 70} ${thX} ${thumbY}`} />
      <L w={8} d={`M${thX - 18} ${thumbY - 8} Q${thX} ${thumbY - 26} ${thX + 16} ${thumbY - 6}`} />
    </G>
  </>;
};

// 2 ─ Tres iconos tachados y "¿POR QUÉ?"
const S2: S = ({t}) => {
  const q = at(2, 6), why = at(2, 7), grab = at(2, 9), m = ease(t, q - 0.05, 0.3);
  const ts = [at(2, 0), at(2, 2), at(2, 4)];
  const icons = [<Bubble f={C.k} />, <Handset />, <Bell r={t < ts[2] + 0.3 ? sin(t, 5) * 14 : 0} />];
  const up = ease(t, grab, 0.3);
  return <>
    {icons.map((ic, i) => (
      <G key={i} x={mix([260, 700, 480][i], [220, 480, 740][i], m)} y={mix([400, 640, 980][i], 250, m) + sin(t, 0.8, i / 3) * 8} s={pop(t, ts[i]) * mix(1.6, 0.85, m)} r={shake(t, ts[i] + 0.3, 12)}>
        {ic}<Cross p={clamp((t - ts[i] - 0.22) / 0.25)} />
      </G>
    ))}
    <G x={490 + shake(t, why, 26)} y={560} s={pop(t, why)} r={-4 + sin(t, 1.1) * 2}>
      <Txt size={158} f={C.y}>¿POR QUÉ?</Txt>
      <L c={C.r} w={16} d="M-380 48 Q-100 20 370 44" />
    </G>
    <G x={440} y={1050} s={pop(t, q)}><G x={-440} y={-1050}>
      <Stick t={t} x={440} y={790} s={0.9} look={up > 0.5 ? [0.9, 0.5] : [0, -0.8]} brow={[mix(4, 16, up), mix(-20, -28, up), 18 + sin(t, 1.5) * 6]} mouth={up > 0.5 ? 'o' : 'wavy'}
        ra={[[mix(110, 190, up), mix(260, 260, up)], [mix(120, 235, up), mix(340, 110, up)]]} la={[[-140, 230], [mix(-70, -120, up), mix(330, 300, up)]]}>
        <MiniPhone x={mix(120, 245, up)} y={mix(350, 70, up)} r={mix(-20, 12, up) + sin(t, 3) * 4 * up} s={1.35} />
      </Stick>
    </G></G>
  </>;
};

// 3 ─ Un regalo sale del celular
const Gift: React.FC = () => <>
  <Box w={230} h={190} y={40} rx={14} f={C.y} /><Box w={270} h={64} y={-70} rx={12} f={C.y} />
  <L w={34} c={C.k} d="M0 -98 V132" /><L w={14} c={C.w} d="M0 -98 V130" />
  <path d="M0 -104 C-40 -190 -130 -170 -104 -122 C-90 -98 -40 -98 0 -104 C40 -190 130 -170 104 -122 C90 -98 40 -98 0 -104Z" fill={C.w} stroke={C.k} strokeWidth={12} strokeLinejoin="round" />
</>;
const S3: S = ({t}) => {
  const look = at(3, 4), win = at(3, 6), w = t >= win, p = pop(t, win), j = w ? Math.abs(sin(t - win, 1.6)) * 46 : 0;
  const buzz = t > look && !w ? sin(t, 14) * 9 : 0;
  return <>
    {w && <G x={620} y={470}><Rays t={t} r0={190} r1={300 * Math.min(p, 1.1)} n={14} c={C.y} w={18} /></G>}
    <Stick t={t} x={215} y={610 - j} s={0.98} look={w ? [0.9, -0.7] : [0.9, 0.8]} eyes={t > look ? 'wide' : 'open'} brow={w ? [6, -6, 34] : [-4 + sin(t, 1.5) * 8, -18, 10]} mouth={w ? 'grin' : t > look ? 'o' : 'flat'}
      la={w ? [[-110, 90], [-130, -60 + sin(t, 4) * 18]] : [[-90, 250], [-100, 330]]} ra={w ? [[150, 110], [190, -30 + sin(t, 4, 0.4) * 18]] : [[110, 250], [180, 230 + sin(t, 1.4) * 14]]} />
    <G x={620 + buzz} y={930} r={buzz * 0.6 + shake(t, win, 8)} s={1.12}>
      <Phone id="p3" screen={w ? C.y : C.w}>
        {w ? <Rays t={t} r0={30} r1={340} n={16} w={14} c={C.w} /> : <G y={-20} s={1 + sin(t, 1.8) * 0.16} r={sin(t, 0.9) * 16}><Txt y={64} size={190} f={C.r}>?</Txt></G>}
      </Phone>
      {t > look && !w && <L c={C.y} w={14} d="M-200 -120 Q-240 0 -200 120 M200 -120 Q240 0 200 120" />}
    </G>
    {w && <G x={620} y={mix(900, 470, Math.min(p, 1.15))} s={clamp(p, 0, 1.2) * 1.25} r={sin(t, 1.2) * 7}><Gift /></G>}
    {w && Array.from({length: 16}, (_, i) => {
      const q = t - win, a = -Math.PI / 2 + (i - 7.5) * 0.17, v = 620 + (i * 137) % 330;
      return <G key={i} x={620 + Math.cos(a) * v * q} y={760 + Math.sin(a) * v * q * 1.3 + 700 * q * q} r={q * 400 + i * 40} s={clamp(2.4 - q * 3)}><rect x={-14} y={-8} width={28} height={16} fill={[C.y, C.w, C.k][i % 3]} /></G>;
    })}
  </>;
};

// 4 ─ Mensaje, corazón y video
const S4: S = ({t}) => {
  const a = at(4, 0), b = at(4, 3), c = at(4, 9), wr = at(4, 2), lk = at(4, 5), v = at(4, 12);
  const big = (t0: number, t1: number) => mix(1.02, 0.94, ease(t, t1, 0.25)) * pop(t, t0);
  return <>
    <G x={430} y={300} s={big(a, b)} r={-3 + sin(t, 0.7) * 2}>
      <path d="M-300 -130 Q0 -150 310 -126 Q330 0 304 110 Q100 128 -130 118 L-230 190 L-218 114 Q-280 112 -306 100 Q-326 0 -300 -130Z" fill={C.w} stroke={C.k} strokeWidth={13} strokeLinejoin="round" />
      <Dot x={-205} y={-10} r={62} f={C.r} /><L w={9} d={`M-226 -20 v4 M-184 -20 v4 M-232 ${10} Q-205 ${36} -178 10`} />
      {t < wr ? [0, 1, 2].map((i) => <circle key={i} cx={-40 + i * 80} cy={-8 - Math.max(0, sin(t, 2, -i * 0.15)) * 26} r={20} fill={C.k} />)
        : <G x={85} y={24} s={pop(t, wr)}><Txt size={104}>¡HOLA!</Txt></G>}
      <G x={300} y={-126} s={pop(t, wr)}><Dot r={46} f={C.r} /><Txt y={22} size={64} f={C.w}>1</Txt></G>
    </G>
    <G x={600} y={660} s={big(b, c)} r={4}>
      <Box w={420} h={300} rx={20} />
      <Box x={-70} y={-10} w={210} h={220} rx={10} f={C.k} />
      <G x={-70} y={-22} s={0.42}><Stick t={t} x={0} y={0} body={false} mouth="grin" brow={[0, 0, 14]} /></G>
      <Txt x={122} y={-20} size={78} f={C.r}>{Math.max(1, Math.floor(ease(t, lk, 1.6) * 99))}</Txt>
      <G x={122} y={62} s={0.5 + shake(t, lk, 0.2)}><Heart /></G>
      {t > lk && Array.from({length: 7}, (_, i) => { const q = ((t - lk) * 0.9 + i / 7) % 1; return <G key={i} x={-190 + ((i * 97) % 380) + sin(q, 1.5) * 20} y={-120 - q * 220} s={0.42 * Math.sin(q * Math.PI)}><Heart /></G>; })}
    </G>
    <G x={400} y={1060} s={pop(t, c) * 1.05} r={-2 + shake(t, v, 5)}>
      <Box w={640} h={370} rx={26} f={C.k} />
      {t < v ? <G s={1 + sin(t, 2) * 0.06}><Dot r={86} f={C.r} c={C.w} /><path d="M-26 -42 L46 0 L-26 42Z" fill={C.w} stroke={C.w} strokeWidth={10} strokeLinejoin="round" /></G>
        : <>
          <Rays t={t * 2} r0={130} r1={165} n={12} c={C.y} />
          <Txt x={-215} y={0} size={62} f={C.y}>¡JA!</Txt><Txt x={215} y={-60 + sin(t, 3) * 12} size={62} f={C.r}>¡JA!</Txt>
          <G y={-54 - Math.abs(sin(t, 2)) * 26} s={0.36} r={sin(t, 2) * 14}><Stick t={t} x={0} y={0} mouth="grin" brow={[8, -8, 26]} la={[[-140, 130], [-190, sin(t, 4) * 60]]} ra={[[140, 130], [190, sin(t, 4, 0.5) * 60]]} ll={[[-90, 380], [-60 + sin(t, 2) * 60, 470]]} rl={[[90, 380], [60 + sin(t, 2) * 60, 470]]} /></G>
        </>}
      <L c={C.g} w={14} d="M-270 148 H270" /><L c={C.r} w={14} d={`M-270 148 H${mix(-265, 270, clamp((t - c) / 1.6))}`} />
    </G>
  </>;
};

// 5 ─ Celular gris y "LA TRAMPA"
const S5: S = ({t}) => {
  const no = at(5, 2), trap = at(5, 8), y = at(5, 5), sh = ease(t, trap, 0.1), op = mix(0, 1, ease(t, y, 0.25));
  const jaw = (k: number) => {
    const a = mix(60, 28, sh);
    const teeth = Array.from({length: 6}, (_, i) => { const q = i / 6, q2 = (i + 0.5) / 6, q3 = (i + 1) / 6, R = 370;
      const f = (u: number, r: number) => { const an = ((-90 + 0) + u * 90) * Math.PI / 180; return `${Math.sin(an) * r} ${-Math.cos(an) * r}`; };
      return `${i ? 'L' : 'M'}${f(q, R)} L${f(q2, R - 74)} L${f(q3, R)}`; }).join(' ');
    return <g transform={`scale(${k} 1) rotate(${28 - a})`}><path d={`${teeth} A370 370 0 0 0 -370 0Z`} fill={C.g} stroke={C.w} strokeWidth={12} strokeLinejoin="round" /></g>;
  };
  return <>
    <G x={490 + shake(t, trap, 34)} y={330} s={pop(t, trap) * 1.05} r={-5}>
      <Txt size={138} f={C.r} c={C.w} sw={20}>LA TRAMPA</Txt>
    </G>
    <Stick t={t} x={185} y={690} s={0.86} look={[0.9, 0.3]} eyes={sh > 0 ? 'wide' : 'open'} brow={sh > 0 ? [-24, 24, 24] : [-20, 20, 0]} mouth={sh > 0 ? 'o' : 'sad'} sweat={sh > 0}
      ra={sh > 0 ? [[90, 100], [120, 20]] : [[100, 260], [170, 300 + sin(t, 1) * 14]]} la={sh > 0 ? [[-90, 100], [-120, 20]] : undefined} />
    <G x={615 + shake(t, trap, 18)} y={835}>
      <G s={1.02} r={sin(t, 0.6) * 2 * (1 - sh)}>
        <Phone id="p5" body="#6d6d6d" screen={t > no ? '#3d3d3d' : C.g}>
          <G y={-120} s={pop(t, no)}><Txt size={78} f={C.w}>NADA</Txt></G>
          <L c={C.w} w={9} d={`M-60 ${70 + sin(t, 1) * 5} H60 M-40 ${105 + sin(t, 1, 0.3) * 5} H40`} />
        </Phone>
        {t < trap && <G x={sin(t, 0.7) * 190} y={-330 + sin(t, 1.9) * 40}><circle r={9} fill={C.w} /><L w={6} d={`M-6 -6 L-24 ${-20 + sin(t, 12) * 10} M6 -6 L24 ${-20 + sin(t, 12) * 10}`} /></G>}
      </G>
      <G y={330} s={0.8} o={op}>{jaw(1)}{jaw(-1)}<Box w={520} h={50} rx={20} f="#6d6d6d" /><Dot r={30} f={C.r} /></G>
    </G>
  </>;
};

// 6 ─ El dedo desliza cada vez más rápido
const swipes = [at(6, 0) + 0.15, at(6, 2), at(6, 4), at(6, 7), at(6, 9), at(6, 10), at(6, 12), at(6, 12) + 0.32, at(6, 14), at(6, 14) + 0.17, at(6, 14) + 0.32, at(6, 14) + 0.46, at(6, 14) + 0.58];
const S6: S = ({t}) => {
  const n = swipes.filter((s) => t >= s).length;
  const dur = (i: number) => Math.min(0.26, ((swipes[i + 1] ?? 99) - swipes[i]) * 0.75);
  const scroll = swipes.reduce((a, s, i) => a + ease(t, s, dur(i)), 0);
  const i = Math.max(0, n - 1), prog = ease(t, swipes[i], dur(i)), next = swipes[n] ?? t + 1;
  const back = ease(t, next - Math.min(0.2, (next - swipes[i]) * 0.25), Math.min(0.2, (next - swipes[i]) * 0.25));
  const fy = n ? mix(mix(95, -170, prog), 95, back) : 95;
  const fast = n > 7, cards = ['?', '♥', '...', '?', '!', '?'];
  return <>
    <Stick t={t} x={330} y={fast ? 330 : 350} s={1.12} body={false} look={[0.4, 1 - prog * 0.8]} eyes={fast ? 'spiral' : n > 4 ? 'wide' : 'open'} brow={fast ? [18, -18, 26 + sin(t, 6) * 8] : [8, -14, 6 + prog * 14]} mouth={fast ? 'wavy' : n > 4 ? 'o' : 'flat'} sweat={fast} />
    <G x={720} y={330} s={1 + shake(t, swipes[i], 0.25)} r={8}><Dot r={118} f={C.y} /><Txt y={44} size={n > 9 ? 118 : 132}>{`x${Math.max(1, n)}`}</Txt></G>
    <G x={430 + (fast ? sin(t, 11) * 8 : 0)} y={850} s={1.25} r={-2}>
      <Phone id="p6">
        {Array.from({length: 16}, (_, k) => {
          const y = (k - scroll) * 340 - 10;
          return Math.abs(y) < 460 && <G key={k} y={y}><Box w={214} h={310} rx={18} sw={8} f={[C.y, C.w, C.r][k % 3]} />
            {cards[k % 6] === '♥' ? <G s={0.75}><Heart f={C.r} /></G> : <Txt y={56} size={160}>{cards[k % 6]}</Txt>}<L w={8} d="M-74 118 H40" /></G>;
        })}
      </Phone>
      {fast && <L c={C.w} w={12} d={`M-190 ${-200 + (t * 900) % 120} v110 M200 ${-160 + (t * 1100) % 120} v130 M-215 ${40 + (t * 1000) % 100} v120`} />}
    </G>
    <G x={520} y={850 + fy * 1.25} r={-6 + prog * 6} s={0.8}><Finger /></G>
  </>;
};

// 7 ─ El celular se vuelve tragamonedas y va al bolsillo
const Sym: React.FC<{k: number}> = ({k}) => [
  <Txt y={34} size={96} f={C.r}>7</Txt>, <G s={0.4}><Heart /></G>, <G s={0.42}><Bell f={C.y} /></G>, <G s={0.36}><Bubble f={C.w} /></G>][((k % 4) + 4) % 4];
const S7: S = ({t}) => {
  const m = at(7, 3), pull = at(7, 4), pk = at(7, 5), drop = at(7, 7), end = at(7, 10);
  const lev = t < pull ? 0 : Math.sin(clamp((t - pull) / 0.6) * Math.PI), go = ease(t, pk - 0.05, 0.3), dn = ease(t, drop, 0.4), p = pop(t, m);
  const stop = (i: number) => pull + 0.45 + i * 0.13;
  const reel = (i: number) => (t < pull ? 0 : t < stop(i) ? (t - pull) * 22 : Math.ceil((stop(i) - pull) * 22 / 4) * 4);
  const machine = <>
    <G x={150} y={0} s={p}><L w={24} d="M0 40 H46" /><L w={18} d={`M46 40 L${76} ${mix(-140, 170, lev)}`} /><Dot x={76} y={mix(-150, 180, lev)} r={36} f={C.r} /></G>
    <G y={-300} s={p}><path d="M-150 34 Q-140 -84 0 -88 Q140 -84 150 34Z" fill={C.r} stroke={C.k} strokeWidth={12} strokeLinejoin="round" /><Txt y={14} size={66} f={C.w}>¿Y HOY?</Txt>
      {[-110, -58, 0, 58, 110].map((x, i) => <circle key={i} cx={x} cy={-96 + Math.abs(x) * 0.34} r={14} fill={Math.floor(t * 8 + i) % 2 ? C.y : C.w} stroke={C.k} strokeWidth={7} />)}</G>
    <Phone id="p7" body={t > m ? C.r : C.w}>
      {t < m ? <Txt y={50} size={170}>?</Txt> : <>
        <rect x={-126} y={-236} width={252} height={452} fill={C.w} />
        {[0, 1, 2].map((i) => { const v = reel(i), f = v % 1; return <G key={i} x={-82 + i * 82} y={-60}>{[-2, -1, 0, 1].map((k) => <G key={k} y={(k + f) * 130}><Sym k={Math.floor(v) - k + (t < stop(i) ? i : 0)} /></G>)}</G>; })}
        <L w={8} d="M-41 -236 V100 M41 -236 V100" /><rect x={-130} y={100} width={260} height={130} fill={C.y} stroke={C.k} strokeWidth={9} /><Txt y={184} size={56}>OTRA</Txt>
      </>}
    </Phone>
  </>;
  const coins = (t0: number, x: number, y: number) => t > t0 && Array.from({length: 9}, (_, i) => { const q = (t - t0) - i * 0.05; return q > 0 && <G key={i} x={x + (i - 4) * 95 * q * 2} y={y - 760 * q + 1500 * q * q} s={clamp(3 - q * 4)}><Dot r={30} f={C.w} sw={10} /><Txt y={17} size={46}>$</Txt></G>; });
  return <>
    {go < 1 && <G x={455 - go * 900} y={740} r={-3 + shake(t, m, 9)} s={1.55 - go * 0.6}>{machine}</G>}
    {go < 1 && coins(stop(2), 455, 1000)}
    {go > 0 && <G x={(1 - go) * 1100}>
      <Stick t={t} x={490} y={330} s={1.12} body={false} look={[0.1, 1]} brow={t > end ? [16, -16, 16] : [-8, 8, 20]} mouth={t > end ? 'grin' : 'flat'} eyes={t > end ? 'half' : 'open'} />
      <path d="M210 640 Q300 500 490 490 Q690 500 780 640 L820 1290 H170Z" fill={C.w} stroke={C.k} strokeWidth={14} strokeLinejoin="round" />
      <Box x={490} y={760} w={600} h={58} rx={10} f={C.k} /><Box x={490} y={760} w={90} h={76} rx={10} f={C.y} />
      <G x={490 + shake(t, end, 8)} y={mix(700, 990, dn)} s={0.86} r={sin(t, 2) * 3}>{machine}</G>
      <G x={490} y={1080 + shake(t, end, 14)}>
        <path d="M-240 -60 Q0 -30 240 -60 L226 170 Q0 260 -226 170Z" fill={C.r} stroke={C.k} strokeWidth={14} strokeLinejoin="round" />
        <L c={C.w} w={7} dash="22 18" d="M-212 -28 Q0 0 212 -28 M-214 -20 L-202 152 Q0 230 202 152 L214 -20" />
      </G>
      {coins(end, 490, 960)}
    </G>}
  </>;
};

// 8 ─ Tres viñetas rápidas
const S8: S = ({t}) => {
  const ts = [at(8, 2), at(8, 5), at(8, 8)], T = ['CAMA', 'BAÑO', 'MESA'];
  const glow = (i: number) => (Math.floor(t * 7 + i) % 3 ? C.y : C.w);
  const art = [
    <>
      <L w={12} d="M-330 -70 V130 M-330 60 H330 V130" /><Box x={-245} y={16} w={130} h={66} rx={26} />
      <Stick t={t} x={-190} y={-30} s={0.55} r={-8} body={false} look={[0.7, -0.6]} eyes="wide" brow={[0, -10, 12]} />
      <path d={`M-120 58 Q-90 -20 0 -8 Q140 ${-20 + sin(t, 1) * 8} 262 -14 Q318 0 322 58Z`} fill={C.r} stroke={C.w} strokeWidth={12} strokeLinejoin="round" />
      <L d={`M-40 0 Q-10 -80 -44 ${-104 + sin(t, 2) * 5}`} /><MiniPhone x={-52} y={-112 + sin(t, 2) * 5} r={-24} s={0.82} f={glow(0)} />
      <G x={-130}><path d="M250 -132 A44 44 0 1 0 296 -72 A38 38 0 0 1 250 -132Z" fill={C.y} stroke={C.w} strokeWidth={8} /></G>
    </>,
    <>
      <L w={8} d="M-370 128 H370" />
      <Box x={150} y={-8} w={74} h={124} rx={12} f="#555" /><Box x={150} y={-74} w={96} h={24} rx={8} f="#555" />
      <path d="M-34 50 H122 Q120 92 74 100 L84 126 H4 L14 100 Q-30 92 -34 50Z" fill="#555" stroke={C.w} strokeWidth={12} strokeLinejoin="round" /><Box x={42} y={46} w={176} h={20} rx={10} f={C.w} sw={6} />
      <L w={14} c={C.k} d="M30 30 H-88" /><L d="M34 -36 Q50 0 48 34 H-84 V122 H-116 M48 34 L-58 40 V122 H-88" />
      <G x={22} y={-88} s={0.46}><Stick t={t} x={0} y={0} body={false} look={[-1, 0.8]} brow={[-6, 12, 8]} mouth="smile" /></G>
      <L d={`M42 -14 Q-10 30 -96 ${-6 + sin(t, 2) * 4}`} /><MiniPhone x={-112} y={-32 + sin(t, 2) * 4} r={-12} s={0.95} f={glow(1)} />
      <G x={-280} y={-60}><Dot r={46} /><Dot r={14} sw={8} /><L w={9} d={`M46 0 V${90 + sin(t, 1.5) * 12} H4 V46`} /></G>
    </>,
    <>
      <Stick t={t} x={-40} y={-66} s={0.56} look={[0.8, 0.8]} brow={[-4, -16, 12]} mouth="smile" ll={[[0, 340], [0, 340]]} rl={[[0, 340], [0, 340]]} la={[[-150, 230], [-190, 200 + sin(t, 1.4) * 16]]} ra={[[120, 260], [180, 130]]} />
      <MiniPhone x={70} y={-6 + sin(t, 2) * 4} r={14} s={0.78} f={glow(2)} />
      <rect x={-340} y={70} width={680} height={36} rx={12} fill={C.r} stroke={C.w} strokeWidth={12} /><L d="M-290 106 V145 M290 106 V145" />
      <path d="M-290 58 Q-200 96 -110 58Z" fill={C.k} stroke={C.w} strokeWidth={11} strokeLinejoin="round" /><path d="M-262 54 Q-200 -10 -138 54Z" fill={C.y} stroke={C.w} strokeWidth={9} />
      <L w={7} d={`M-220 ${0 + sin(t, 1) * 6} q12 -16 0 -30 q-12 -14 0 -28 M-180 ${0 + sin(t, 1, 0.4) * 6} q12 -16 0 -30 q-12 -14 0 -28`} /><Box x={230} y={30} w={64} h={72} rx={8} />
    </>];
  return <>{art.map((a, i) => (
    <G key={i} x={mix(i % 2 ? 1500 : -500, 480, Math.min(1.03, pop(t, ts[i] - 0.05)))} y={300 + i * 366} r={[-1.5, 1.5, -1][i] + shake(t, ts[i], 3)}>
      <Box w={800} h={336} rx={18} sw={14} f={C.k} /><G y={24}>{a}</G>
      <G x={300} y={-128} r={5} s={pop(t, ts[i] + 0.15)}><Box w={190} h={76} rx={10} f={[C.y, C.r, C.y][i]} /><Txt y={21} size={58} f={i === 1 ? C.w : C.k}>{T[i]}</Txt></G>
    </G>))}
    {t < ts[0] + 0.1 && <G x={480} y={760} s={2.2 * pop(t, at(8, 0) - 0.05)}><MiniPhone s={2.2} r={sin(t, 5) * 10} /></G>}
  </>;
};

// 9 ─ La tele encendida y él mirando el celular
const S9: S = ({t}) => {
  const hey = at(9, 4), un = at(9, 6), wave = t > hey;
  return <>
    <G x={490} y={455} s={0.94} r={shake(t, hey, 3)}>
      <L d="M0 -232 L-90 -340 M0 -232 L90 -340" /><Dot x={-90} y={-342} r={16} f={C.r} /><Dot x={90} y={-342} r={16} f={C.r} /><path d="M-60 -232 Q0 -290 60 -232Z" fill={C.k} stroke={C.k} strokeWidth={12} /><Box w={760} h={470} rx={40} f={C.k} />
      <rect x={-335} y={-195} width={670} height={390} rx={24} fill={t > un && Math.floor(t * 6) % 7 === 0 ? C.w : C.y} stroke={C.k} strokeWidth={10} />
      <clipPath id="tv"><rect x={-335} y={-195} width={670} height={390} rx={24} /></clipPath>
      <g clipPath="url(#tv)">
        <G x={-190} y={-60}><Rays t={t} r0={64} r1={104} n={10} c={C.r} /><Dot r={46} f={C.r} /></G>
        <L d="M-340 130 H340" />
        <G x={wave ? 60 : mix(-120, 60, clamp((t - at(9, 0)) / 0.9))} y={-60 - Math.abs(sin(t, wave ? 2.2 : 3)) * 34} s={0.42}>
          <Stick t={t} x={0} y={0} look={[0, 1]} eyes="wide" mouth={wave ? 'grin' : 'smile'} brow={[-6, 6, 20]} la={[[-120, 100], [-170, -20 + sin(t, 4) * 70]]} ra={[[120, 100], [170, -20 + sin(t, 4, 0.5) * 70]]} />
        </G>
        <G x={225} y={-70} s={pop(t, hey)} r={8}><Txt size={104} f={C.r} c={C.w} sw={14}>¡EH!</Txt></G>
      </g>
    </G>
    <path d="M110 1010 Q110 890 220 890 H760 Q870 890 870 1010 V1270 H110Z" fill={C.y} stroke={C.k} strokeWidth={14} strokeLinejoin="round" />
    <path d="M430 1130 L290 860 H690 L550 1130Z" fill={C.w} opacity={Math.floor(t * 6) % 3 ? 0.75 : 0.4} />
    <Stick t={t} x={490} y={905} s={0.98} look={[0, 1]} eyes="half" brow={[mix(0, -8, ease(t, un, 0.2)), mix(0, 8, ease(t, un, 0.2)), 6 + sin(t, 0.8) * 5]} mouth="smile"
      hip={[0, 300]} la={[[-160, 260], [-40, 250]]} ra={[[160, 260], [40, 250]]} ll={[[-150, 290], [-140, 400]]} rl={[[150, 290], [140, 400]]} />
    <path d="M70 1050 Q70 1000 130 1000 Q190 1000 190 1050 V1280 H70Z M790 1050 Q790 1000 850 1000 Q910 1000 910 1050 V1280 H790Z" fill={C.y} stroke={C.k} strokeWidth={14} strokeLinejoin="round" />
    <G x={490} y={1140 + sin(t, 2) * 5}><MiniPhone s={1.75} f={C.r} /><Dot x={-62} y={14} r={22} sw={10} /><Dot x={62} y={14 - Math.max(0, sin(t, 2.5)) * 26} r={22} sw={10} />
      {t > un && [0, 1, 2].map((i) => { const k = ((t - un) * 0.9 + i / 3) % 1; return <G key={i} x={(i % 2 ? 1 : -1) * (100 + k * 60)} y={-10 - k * 130} s={0.36 * Math.sin(k * Math.PI)}><Heart /></G>; })}
    </G>
  </>;
};

// 10 ─ Un imán con forma de app tira del muñeco
const Magnet: React.FC = () => {
  const u = 'M-135 -105 H10 A105 105 0 0 1 10 105 H-135';
  return <>
    <path d="M-149 -105 H10 A105 105 0 0 1 10 105 H-149" fill="none" stroke={C.k} strokeWidth={106} />
    <path d={u} fill="none" stroke={C.r} strokeWidth={78} />
    <path d="M-135 -105 H-72 M-135 105 H-72" stroke={C.w} strokeWidth={78} /><path d="M-66 -148 V-62 M-66 62 V148" stroke={C.k} strokeWidth={13} />
  </>;
};
const S10: S = ({t}) => {
  const vol = at(10, 5), app = at(10, 7), pull = at(10, 9), end = at(10, 13), mg = app + 0.25;
  const p = pop(t, app), m = pop(t, mg), g = ease(t, pull - 0.2, end - pull + 0.35), hit = ease(t, end, 0.18), on = t > mg + 0.15;
  const x = mix(mix(330, 180, ease(t, app, 0.3)), 300, g) + hit * 30, slip = on ? sin(t, 9) * 5 : 0;
  const strong = t > vol && !on, up = sin(t, 1.8) * 14, jit = on ? sin(t, 7) * 5 : 0;
  const la: [P, P] = strong ? [[-150, 200], [-130, 60 + up]] : on ? [[60, 180], [170, 150]] : [[-100, 250], [-120, 340]];
  const ra: [P, P] = strong ? [[150, 200], [130, 60 + up]] : on ? [[110, 220], [175, 190]] : [[100, 250], [120, 340]];
  return <>
    <L d="M70 1255 H890" />
    {/* icono de la app, arriba, sujetando el imán con sus brazos */}
    <G x={690} y={340 + sin(t, 1.3) * 10} s={p} r={sin(t, 1) * 3}>
      <Box w={290} h={290} rx={74} f={C.y} sw={14} />
      <L w={18} d="M-88 -76 L-22 -48 M88 -76 L22 -48" /><Dot x={-48} y={-14} r={30} f={C.w} /><Dot x={48} y={-14} r={30} f={C.w} /><circle cx={-60} cy={-6} r={13} fill={C.k} /><circle cx={36} cy={-6} r={13} fill={C.k} />
      <path d="M-72 44 Q0 68 72 40 Q56 108 0 108 Q-56 108 -72 44Z" fill={C.w} stroke={C.k} strokeWidth={11} strokeLinejoin="round" /><L w={8} d="M-30 56 V97 M6 60 V106 M40 54 V97" />
      <G x={122} y={-128} s={1 + shake(t, pull, 0.4)}><Dot r={46} f={C.r} /><Txt y={22} size={62} f={C.w}>9</Txt></G>
    </G>
    {on && <L w={14} d={`M640 490 Q620 600 700 ${690 + jit} M760 490 Q850 600 800 ${690 + jit}`} />}
    <G x={715} y={840 + jit} s={m * (1 + Math.abs(sin(t, 2.5)) * 0.04)}><Magnet /></G>
    {on && [0, 1, 2].map((i) => { const q = (t * 2.2 + i / 3) % 1, X = mix(555, x + 250, q); return x < 290 && <L key={i} w={13} c={C.r} d={`M${X} ${740 + q * 30} Q${X - 40} 840 ${X} ${940 - q * 30}`} />; })}
    <Stick t={t} x={x + slip} y={mix(680, 700, g)} s={1.02} r={on ? mix(-14, 12, g) : 0} look={on ? [0.9, 0.2] : [0, 0]} eyes={on ? 'wide' : 'open'} mouth={strong ? 'flat' : on ? (hit ? 'o' : 'wavy') : 'sad'} sweat={t > vol}
      brow={strong ? [20, -20, -8] : on ? [-26, 26, 16] : [-14, 14, 2]} la={la} ra={ra} ll={on ? [[20, 430], [90, 545]] : undefined} rl={on ? [[80, 420], [150, 530]] : undefined}>
      {on && <MiniPhone x={195} y={150} r={10} s={1.35} f={C.w} />}
      {strong && t < app - 0.05 && <L w={12} d="M-196 40 l-34 -20 M-190 96 l-40 4 M196 40 l34 -20 M190 96 l40 4" />}
    </Stick>
  </>;
};

// 11 ─ El interruptor se apaga
const S11: S = ({t}) => {
  const idea = at(11, 1), hard = at(11, 6), hoy = at(11, 8), off = at(11, 9) + 0.12, app = at(11, 14), clk = at(11, 16), end = at(11, 18);
  const o = ease(t, off, 0.16), g = ease(t, hoy - 0.05, 0.25);
  const tap = t < off ? ease(t, hoy, off - hoy) : 1 - ease(t, off + 0.25, 0.35), lock = pop(t, hard);
  return <>
    {g < 1 && <G y={-g * 1500}>
      <G x={300} y={330} s={pop(t, idea)}><Rays t={t} r0={130} r1={190} c={C.y} n={12} w={16} /><path d="M-40 70 Q-46 40 -70 14 Q-104 -50 -46 -88 Q0 -112 46 -88 Q104 -50 70 14 Q46 40 40 70Z" fill={C.y} stroke={C.k} strokeWidth={12} strokeLinejoin="round" /><L d="M-34 92 H34 M-22 114 H22" /></G>
      <Stick t={t} x={300} y={700 - Math.abs(sin(t, 1.4)) * 20} s={1.02} look={t > hard ? [0.9, 0.3] : [0.2, -0.6]} brow={t > hard ? [18, -18, 4] : [6, -6, 28]} mouth="grin" la={[[-130, 240], [-60, 320]]}
        ra={t > hard ? [[150, 230], [230, 170]] : [[130, 130], [150, 0 + sin(t, 2) * 14]]} />
      <G x={690} y={870} s={pop(t, at(11, 3)) * 1.05} r={t > hard ? sin(t, 9) * 3 : sin(t, 1) * 4}>
        <Phone id="p11"><G y={-20} s={1.1}><Bell f={C.r} r={sin(t, t > hard ? 1 : 5) * 14} /></G></Phone>
        {lock > 0 && <><L w={40} d={`M-190 -190 L${mix(-190, 190, clamp(lock))} ${mix(-190, 190, clamp(lock))} M190 -190 L${mix(190, -190, clamp(lock))} ${mix(-190, 190, clamp(lock))}`} /><L c={C.g} w={22} dash="30 16" d="M-190 -190 L190 190 M190 -190 L-190 190" />
          <G s={lock} r={shake(t, hard, 14)}><L w={26} d="M-46 -20 V-60 A46 46 0 0 1 46 -60 V-20" /><Box y={36} w={170} h={130} rx={18} f={C.y} /><circle cy={26} r={15} fill={C.k} /><L w={14} d="M0 30 V62" /></G></>}
      </G>
    </G>}
    {g > 0 && <G x={(1 - g) * 1100}>
      <G x={485} y={350} s={1 + shake(t, app, 0.12)}>
        <Box w={800} h={330} rx={40} />
        <G x={-250} y={0} r={o ? 0 : sin(t, 7) * 6}><Box w={210} h={210} rx={52} f={o > 0.5 ? C.g : C.y} sw={14} />
          {o > 0.5 ? <><L d="M-64 -14 Q-42 6 -20 -14 M20 -14 Q42 6 64 -14 M-24 52 Q0 36 24 52" /><G x={96} y={-96}>{[0, 1].map((i) => { const q = (t * 0.8 + i / 2) % 1; return <G key={i} x={q * 34} y={-q * 60} o={1 - q}><Txt size={64}>z</Txt></G>; })}</G></>
            : <><circle cx={-42} cy={-20} r={15} /><circle cx={42} cy={-20} r={15} /><L d="M-50 28 Q0 80 50 28" /></>}</G>
        <Txt x={125} y={-34} size={92}>AVISOS</Txt>
        <G x={125} y={62}><G s={pop(t, hoy)}><Txt size={o > 0.5 ? 76 : 66} f={o > 0.5 ? C.r : C.gr}>{o > 0.5 ? 'APAGADOS' : 'ENCENDIDOS'}</Txt></G></G>
      </G>
      {t > clk && <G x={760} y={1080} s={pop(t, clk) * 0.95}><Dot r={118} /><L w={16} d={`M0 0 L${Math.sin(t * 9) * 78} ${-Math.cos(t * 9) * 78}`} /><L w={18} d={`M0 0 L${Math.sin(t * 1.6) * 50} ${-Math.cos(t * 1.6) * 50}`} /><circle r={12} /><L w={10} d="M0 -98 v14 M0 98 v-14 M-98 0 h14 M98 0 h-14" /></G>}
      <G x={480 + shake(t, off, 14)} y={770}>
        <rect x={-300} y={-150} width={600} height={300} rx={150} fill={o > 0.5 ? C.g : C.gr} stroke={C.k} strokeWidth={16} />
        <Txt x={mix(-110, 120, o)} y={36} size={104} f={C.w} c={C.k} sw={12}>{o > 0.5 ? 'OFF' : 'ON'}</Txt>
        <Dot x={mix(150, -150, o)} r={118} sw={16} />
        {t > off && t < off + 0.4 && <Rays t={0} r0={330} r1={330 + (t - off) * 300} n={16} c={C.y} w={16} />}
      </G>
      {t > app && <Stick t={t} x={270} y={1115} s={0.95 * pop(t, app)} body={false} look={[0.4, -0.8]} brow={[8, -8, 24]} mouth="grin" />}
      {tap > 0 && <G x={mix(730, 640, tap)} y={mix(900, 800, tap)} r={-4} s={clamp(tap * 3)}><Finger /></G>}
    </G>}
  </>;
};

// 12 ─ El celular en otra habitación, el muñeco duerme
const S12: S = ({t}) => {
  const mv = at(12, 3) + 0.05, land = mv + 0.6, slp = at(12, 6), z = t > slp, p = clamp((t - mv) / 0.6);
  const px = mix(400, 640, p) + Math.sin(p * Math.PI) * 330, py = mix(610, 1080, p) - Math.sin(p * Math.PI) * 120;
  return <>
    {[[110, 230], [230, 120], [860, 330], [700, 130], [70, 420]].map(([x, y], i) => <L key={i} w={8} c={C.y} d={`M${x - 14 * (1 + sin(t, 0.8, i * 0.2) * 0.5)} ${y} h28 M${x} ${y - 14} v28`} />)}
    <path d="M845 110 A70 70 0 1 0 905 215 A58 58 0 0 1 845 110Z" fill={C.y} stroke={C.w} strokeWidth={10} />
    <rect x={110} y={420} width={760} height={840} fill={z ? '#1b1b1b' : C.k} /><rect x={110} y={860} width={760} height={400} fill={C.r} opacity={ease(t, mv + 0.3, 0.3)} />
    <L w={16} d="M60 440 L490 170 L920 440 M110 420 V1262 H870 V420 M110 855 H870" />
    <L w={12} d="M210 800 V640 M210 760 H790 V820 M210 760 V820" /><Box x={300} y={712} w={150} h={76} rx={30} />
    <Stick t={z ? t * 0.5 : t} x={350} y={655} s={0.66} r={z ? -52 : -14} body={false} eyes={z ? 'closed' : t > mv ? 'open' : 'wide'} look={[0.7, t > mv ? 0.9 : 0.1]} mouth={z ? 'smile' : 'flat'} brow={z ? [0, 0, 4] : [-4, -16, 14]} />
    <path d={`M415 756 Q430 ${z ? 650 : 676} 520 ${680 + sin(t, 0.5) * 9} Q640 ${660 + sin(t, 0.5) * 9} 740 688 Q790 700 788 756Z`} fill={C.y} stroke={C.w} strokeWidth={12} strokeLinejoin="round" />
    {t < mv + 0.1 && <L d="M400 700 Q470 660 440 610" />}
    {z && [0, 1, 2].map((i) => { const q = (t * 0.55 + i / 3) % 1; return <G key={i} x={420 + q * 190 + sin(q, 1) * 16} y={600 - q * 150} s={0.5 + q * 0.7} o={Math.sin(q * Math.PI)}><Txt size={110} f={C.w}>Z</Txt></G>; })}
    <G x={680} y={440}><L w={8} d="M0 -10 V40" /><path d="M-44 84 L-20 40 H20 L44 84Z" fill={z ? C.k : C.y} stroke={C.w} strokeWidth={9} strokeLinejoin="round" /></G>
    <L w={12} d="M500 1140 H790 M540 1140 V1250 M750 1140 V1250" />
    <G x={250} y={1130}><Box y={70} w={110} h={90} rx={10} f={C.k} /><path d={`M0 20 Q-80 -40 ${-70 + sin(t, 0.7) * 6} -110 Q-10 -80 0 20 Q10 -120 ${70 + sin(t, 0.7) * 6} -130 Q80 -30 0 20Z`} fill={C.k} stroke={C.w} strokeWidth={10} strokeLinejoin="round" /></G>
    <G x={mv > t ? 445 + sin(t, 2) * 4 : px} y={mv > t ? 590 : py} r={p * 360 + (p === 1 ? shake(t, land, 14) : 12 * (1 - p))} s={p === 1 ? 1.05 : 0.95}><MiniPhone f={z ? C.g : C.y} /></G>
    {t > land && t < land + 0.35 && <G x={640} y={1080}><Rays t={0} r0={80} r1={80 + (t - land) * 200} n={10} /></G>}
    {t > land + 0.35 && <G x={760} y={985} s={pop(t, land + 0.35)} r={6}><Txt size={84} f={C.w} c={C.k} sw={14}>¡CHAU!</Txt></G>}
  </>;
};

// 13 ─ "¿CUÁL APAGAS?" y los comentarios subiendo
const COM = ['¡EL JUEGO!', 'LAS FOTOS', '¡TODAS!', 'EL CHAT'];
const S13: S = ({t}) => {
  const q = at(13, 2), leo = at(13, 7), up = ease(t, leo, 0.2);
  const ts = [at(13, 4), at(13, 6), leo, leo + 0.32], n = ts.reduce((a, s) => a + ease(t, s, 0.18), 0); // cada comentario empuja a los demás hacia arriba
  return <>
    <G x={490 + shake(t, q, 22)} y={350} s={t < q ? 0 : pop(t, q)} r={-3 + sin(t, 0.9) * 1.5}>
      <Txt y={-46} size={164} f={C.r} c={C.k} sw={26}>¿CUÁL</Txt><Txt y={104} size={164} f={C.r} c={C.k} sw={26}>APAGAS?</Txt>
    </G>
    {COM.map((c, i) => t > ts[i] && <G key={i} x={590 + sin(t, 0.7, i * 0.2) * 6} y={1195 - (n - 1 - i) * 186} s={pop(t, ts[i])}>
      <Dot x={-248} r={58} f={[C.r, C.w, C.k, C.r][i]} /><L c={i === 2 ? C.w : C.k} w={9} d="M-268 -12 v3 M-228 -12 v3 M-274 16 Q-248 40 -222 16" />
      <path d="M-160 -76 H284 Q308 -76 308 -52 V52 Q308 76 284 76 H-140 L-190 98 L-172 44 V-56 Q-172 -76 -160 -76Z" fill={C.w} stroke={C.k} strokeWidth={13} strokeLinejoin="round" />
      <Txt x={70} y={26} size={74}>{c}</Txt>
    </G>)}
    <Stick t={t} x={mix(420, 150, ease(t, q - 0.05, 0.25))} y={mix(720, 830, ease(t, q - 0.05, 0.25))} s={mix(1, 0.68, ease(t, q - 0.05, 0.25))} look={t < q ? [0, 0] : [0.9, sin(t, 1) * 0.5]} eyes={up ? 'wide' : 'open'} brow={up ? [6, -6, 32] : [2, -20, 14 + sin(t, 1.6) * 8]} mouth={up ? 'grin' : t % 0.36 < 0.18 ? 'o' : 'smile'}
      ra={t < q ? [[100, 220], [140, 110 + sin(t, 3) * 14]] : [[80, 240], [100, 330]]} la={up ? [[-80, 260], [30, 260]] : [[-110, 240], [-80, 330]]}>
      {up > 0 && <MiniPhone x={60} y={250} s={1.1} f={C.r} />}
    </Stick>
  </>;
};
export const scenes: S[] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13];
