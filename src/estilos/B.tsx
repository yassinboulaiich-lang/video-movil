import React from 'react';
import {AbsoluteFill} from 'remotion';
import '@fontsource-variable/archivo/standard.css';
// B) Motion design limpio: la app de avisos convertida en rodillos.
const F = "'Archivo Variable', sans-serif", ink = '#17130F', hot = '#FF4B24';
const Ic: React.FC<{k: string; s: number}> = ({k, s}) => <svg width={s} height={s} viewBox="0 0 24 24" fill="#fff" style={{filter: 'drop-shadow(0 2px 3px rgba(0,0,0,.18))'}}>
  {{heart: <path d="M12 20.6 3.9 12.7a5.1 5.1 0 0 1 0-7.3 5.2 5.2 0 0 1 7.3 0l.8.8.8-.8a5.2 5.2 0 0 1 7.3 0 5.1 5.1 0 0 1 0 7.3Z" />,
    chat: <path d="M12 3.2c-5.2 0-9.2 3.5-9.2 8 0 2.5 1.2 4.6 3.2 6.1-.1 1.2-.6 2.4-1.5 3.4 1.900 0 3.700-.7 5-1.800.8.2 1.600.3 2.500.3 5.200 0 9.200-3.500 9.200-8s-4-8-9.200-8Z" />,
    bell: <path d="M12 2.400a1.500 1.500 0 0 0-1.500 1.500v.5C7.700 5.100 6 7.500 6 10.400v3.800l-1.700 2.300c-.4.600 0 1.400.7 1.400h14c.7 0 1.100-.8.7-1.400L18 14.200v-3.800c0-2.900-1.700-5.300-4.500-6v-.5A1.500 1.500 0 0 0 12 2.400ZM9.600 19.300a2.500 2.500 0 0 0 4.800 0Z" />,
    play: <path d="M7.500 4.300c0-.9 1-1.500 1.800-1l11 6.900c.8.500.8 1.600 0 2.100l-11 6.900c-.8.500-1.800-.1-1.800-1Z" transform="translate(-1 .8)" />,
    seven: <path d="M5 3.500h14.500v3.300c-3.400 4-5.200 8.300-5.600 13.700H8.700c.5-5 2.400-9 5.400-12.400H5Z" />}[k]}
</svg>;
const G: Record<string, string> = {heart: 'linear-gradient(160deg,#FF8A9B,#F0264E)', chat: 'linear-gradient(160deg,#6CC4FF,#1C6EF2)', bell: 'linear-gradient(160deg,#FFD166,#F79A0E)', play: 'linear-gradient(160deg,#4A4550,#17131B)', seven: 'linear-gradient(160deg,#FF8A4C,#F23A12)'};
const Tile: React.FC<{k: string; win?: boolean}> = ({k, win}) => (
  <div style={{width: 164, height: 164, borderRadius: 44, background: G[k], display: 'grid', placeItems: 'center', boxShadow: win ? 'inset 0 2px 1px rgba(255,255,255,.55), 0 16px 26px -8px rgba(60,20,0,.38)' : 'inset 0 2px 1px rgba(255,255,255,.4), 0 8px 16px -8px rgba(60,20,0,.3)'}}><Ic k={k} s={98} /></div>
);
const Reel: React.FC<{ks: string[]; off: number; blur: number}> = ({ks, off, blur}) => (
  <div style={{position: 'relative', width: 196, height: 470, borderRadius: 38, overflow: 'hidden', background: 'linear-gradient(#CFC7BD 0%,#F4EFE8 22%,#FFFFFF 50%,#F4EFE8 78%,#CFC7BD 100%)', boxShadow: 'inset 0 0 0 1px rgba(60,40,20,.08)'}}>
    <div style={{position: 'absolute', left: 16, top: -41 + off, display: 'grid', gap: 30, filter: blur ? `url(#mb${blur})` : undefined}}>{ks.map((k, i) => <Tile key={i} k={k} win={i === 1 && !blur} />)}</div>
    <div style={{position: 'absolute', inset: 0, borderRadius: 38, background: 'linear-gradient(rgba(80,60,45,.42),rgba(255,255,255,0) 30%,rgba(255,255,255,0) 70%,rgba(80,60,45,.42))'}} />
  </div>
);
const Coin: React.FC<{x: number; y: number; s: number; r: number; k: string; b?: number}> = ({x, y, s, r, k, b = 0}) => (
  <div style={{position: 'absolute', left: x, top: y, width: s, height: s, transform: `rotate(${r}deg) scaleX(.86)`, filter: b ? `blur(${b}px)` : undefined}}>
    <div style={{position: 'absolute', inset: 0, borderRadius: '50%', background: '#C06A08', transform: `translate(${s * 0.07}px, ${s * 0.02}px)`, boxShadow: `0 ${s * 0.25}px ${s * 0.4}px -${s * 0.08}px rgba(120,40,0,.45)`}} />
    <div style={{position: 'absolute', inset: 0, borderRadius: '50%', background: 'linear-gradient(145deg,#FFE9A8,#FDBB3A 45%,#EE9412)', boxShadow: `inset 0 0 0 ${s * 0.07}px rgba(255,240,190,.55), inset 0 0 0 ${s * 0.085}px rgba(190,100,0,.35)`, display: 'grid', placeItems: 'center'}}><Ic k={k} s={s * 0.5} /></div>
  </div>
);
export const EstiloB: React.FC = () => (
  <AbsoluteFill style={{background: 'linear-gradient(168deg,#FFF6EA 0%,#FFE3C8 38%,#FFB98A 72%,#FF8E5E 100%)', fontFamily: F, color: ink, overflow: 'hidden'}}>
    <svg width={0} height={0} style={{position: 'absolute'}}><filter id="mb1" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="0 22" /></filter></svg>
    <div style={{position: 'absolute', left: -180, top: 500, width: 1240, height: 1240, borderRadius: '50%', background: 'radial-gradient(circle at 38% 30%,rgba(255,255,255,.85),rgba(255,214,180,.25) 60%,rgba(255,255,255,0) 72%)'}} />
    {/* tipografía */}
    <div style={{position: 'absolute', left: 64, top: 196, fontSize: 66, fontWeight: 560, letterSpacing: '-.03em', fontStretch: '100%'}}>Es como una máquina</div>
    <div style={{position: 'absolute', left: 58, top: 256, fontSize: 205, lineHeight: 0.86, fontWeight: 860, letterSpacing: '-.045em', fontStretch: '88%'}}>traga<br />monedas</div>
    {/* palanca */}
    <div style={{position: 'absolute', left: 786, top: 972, width: 62, height: 150, borderRadius: '0 30px 30px 0', background: 'linear-gradient(90deg,#8C857E,#F6F2EC 45%,#A39B92)', boxShadow: '0 24px 40px -10px rgba(120,40,0,.4)'}} />
    <div style={{position: 'absolute', left: 834, top: 800, width: 26, height: 270, borderRadius: 13, transformOrigin: '50% 100%', transform: 'rotate(5deg)', background: 'linear-gradient(90deg,#8C857E,#FFFFFF 40%,#8F877E)'}} />
    <div style={{position: 'absolute', left: 806, top: 710, width: 108, height: 108, borderRadius: '50%', background: 'radial-gradient(circle at 34% 28%,#FFC3B0 0,#FF5A34 26%,#E22C08 62%,#9E1900 100%)', boxShadow: '0 26px 36px -8px rgba(150,30,0,.5)'}} />
    {/* celular */}
    <div style={{position: 'absolute', left: 106, top: 652, width: 690, height: 872, borderRadius: 104, background: 'linear-gradient(135deg,#6A635C,#1C1815 18%,#1C1815 80%,#7C746B)', boxShadow: '0 70px 90px -30px rgba(130,40,0,.55), 0 16px 30px rgba(120,40,0,.2)'}}>
      <div style={{position: 'absolute', inset: 7, borderRadius: 97, background: '#0B0908'}} />
      <div style={{position: 'absolute', inset: 20, borderRadius: 84, overflow: 'hidden', background: 'linear-gradient(#FFFDFA,#F6EFE7)'}}>
        <div style={{position: 'absolute', left: 54, top: 27, fontSize: 30, fontWeight: 700}}>23:47</div>
        <svg style={{position: 'absolute', right: 46, top: 30}} width={92} height={28} viewBox="0 0 92 28" fill={ink}><rect x={0} y={17} width={6} height={9} rx={2} /><rect x={9} y={12} width={6} height={14} rx={2} /><rect x={18} y={7} width={6} height={19} rx={2} /><rect x={27} y={2} width={6} height={24} rx={2} /><rect x={45} y={4} width={40} height={21} rx={7} fill="none" stroke={ink} strokeWidth={2.4} /><rect x={49} y={8} width={12} height={13} rx={3.500} fill={hot} /><rect x={87} y={11} width={4} height={8} rx={2} /></svg>
        <div style={{position: 'absolute', left: 235, top: 20, width: 180, height: 48, borderRadius: 24, background: '#0B0908'}} />
        <div style={{position: 'absolute', left: 38, right: 38, top: 100, display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
          <div><div style={{fontSize: 27, fontWeight: 560, color: '#8D8278'}}>Desbloqueos de hoy</div><div style={{fontSize: 74, fontWeight: 800, letterSpacing: '-.045em', lineHeight: 1}}>96 <span style={{fontSize: 30, letterSpacing: '-.02em', fontWeight: 650, color: hot}}>y contando</span></div></div>
          <svg width={150} height={74} viewBox="0 0 150 74">{[22, 34, 28, 46, 40, 58, 72].map((h, i) => <rect key={i} x={i * 22} y={74 - h} width={14} height={h} rx={7} fill={i === 6 ? hot : '#E6DACD'} />)}</svg>
        </div>
        <div style={{position: 'absolute', left: 14, top: 232, width: 622, height: 494, borderRadius: 52, background: 'linear-gradient(#2A241F,#14100D)', boxShadow: 'inset 0 6px 16px rgba(0,0,0,.6), 0 20px 34px -14px rgba(90,40,10,.5)'}}>
          <div style={{position: 'absolute', left: 12, top: 12, display: 'flex', gap: 5}}>
            <Reel ks={['chat', 'seven', 'play']} off={0} blur={0} /><Reel ks={['heart', 'seven', 'bell']} off={0} blur={0} /><Reel ks={['bell', 'heart', 'chat', 'play']} off={-84} blur={1} />
          </div>
          <div style={{position: 'absolute', left: 4, right: 4, top: 145, height: 204, borderRadius: 50, border: `7px solid ${hot}`, boxShadow: '0 0 34px rgba(255,75,36,.55), inset 0 0 22px rgba(255,75,36,.25)'}} />
        </div>
        <div style={{position: 'absolute', left: 38, right: 38, top: 746, height: 66, borderRadius: 33, background: 'linear-gradient(#FF7046,#F23A12)', color: '#fff', fontSize: 32, fontWeight: 720, letterSpacing: '-.01em', display: 'grid', placeItems: 'center', boxShadow: 'inset 0 2px 1px rgba(255,255,255,.5), 0 16px 24px -10px rgba(240,60,20,.7)'}}>Volver a probar</div>
      </div>
    </div>
    <Coin x={18} y={1236} s={168} r={-18} k="heart" /><Coin x={738} y={1310} s={148} r={16} k="bell" /><Coin x={620} y={300} s={128} r={18} k="chat" /><Coin x={36} y={824} s={66} r={-30} k="chat" b={2} /><Coin x={-70} y={1690} s={250} r={-24} k="bell" b={14} /><Coin x={870} y={1700} s={290} r={20} k="heart" b={18} />
    {/* tarjeta de aviso */}
    <div style={{position: 'absolute', left: 176, top: 1502, width: 560, height: 126, borderRadius: 40, background: '#FFFFFF', boxShadow: '0 34px 54px -16px rgba(130,40,0,.5), inset 0 0 0 1px #fff', display: 'flex', alignItems: 'center', gap: 22, padding: '0 24px', boxSizing: 'border-box'}}>
      <div style={{width: 82, height: 82, borderRadius: 24, background: G.heart, display: 'grid', placeItems: 'center', flex: 'none'}}><Ic k="heart" s={50} /></div>
      <div style={{flex: 1}}><div style={{fontSize: 33, fontWeight: 740, letterSpacing: '-.02em'}}>Le gustó tu foto</div><div style={{fontSize: 27, fontWeight: 480, color: '#83776C'}}>¿Y si hay algo más?</div></div><div style={{fontSize: 24, color: '#A3978B', alignSelf: 'flex-start', marginTop: 28}}>ahora</div>
    </div>
  </AbsoluteFill>
);
