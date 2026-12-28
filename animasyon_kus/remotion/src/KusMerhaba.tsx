import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring, staticFile, Easing} from 'remotion';

// Güneşli bir gün: adam yürür, kuşu görür, "Merhaba!" der.
const fontCss = `@font-face{font-family:'PoppinsB';src:url('${staticFile('Poppins-Bold.ttf')}') format('truetype');}`;

const Cloud: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => (
  <g transform={`translate(${x},${y}) scale(${s})`} fill="#ffffff">
    <ellipse cx={0} cy={0} rx={90} ry={45} />
    <ellipse cx={-70} cy={15} rx={60} ry={35} />
    <ellipse cx={75} cy={18} rx={65} ry={33} />
    <ellipse cx={10} cy={-30} rx={55} ry={40} />
  </g>
);

const Man: React.FC<{x: number; t: number; walking: boolean; wave: number}> = ({x, t, walking, wave}) => {
  const ph = Math.sin(t * Math.PI * 4);
  const leg = walking ? ph * 28 : 0;
  const arm = walking ? -ph * 24 : 0;
  const bob = walking ? Math.abs(ph) * -8 : 0;
  const waveAng = -120 + Math.sin(t * 14) * 15;           // el sallama
  const rArm = wave > 0 ? arm * (1 - wave) + waveAng * wave : arm;
  return (
    <g transform={`translate(${x},${1440 + bob})`}>
      <ellipse cx={0} cy={0} rx={70} ry={14} fill="rgba(0,0,0,0.18)" />
      <g transform={`translate(0,-170)`}>
        <g transform={`rotate(${leg})`}><rect x={-14} y={0} width={28} height={170} rx={14} fill="#2f4a8a" /><ellipse cx={14} cy={168} rx={30} ry={14} fill="#3a2a20" /></g>
        <g transform={`rotate(${-leg})`}><rect x={-14} y={0} width={28} height={170} rx={14} fill="#36549a" /><ellipse cx={14} cy={168} rx={30} ry={14} fill="#3a2a20" /></g>
      </g>
      <g transform={`translate(0,-330)`}>
        <g transform={`translate(0,15) rotate(${-arm})`}><rect x={-12} y={0} width={24} height={130} rx={12} fill="#e8553a" /><circle cx={0} cy={136} r={16} fill="#f2c299" /></g>
        <rect x={-55} y={0} width={110} height={180} rx={40} fill="#ff6b4a" />
        <g transform={`translate(0,15) rotate(${rArm})`}><rect x={-12} y={0} width={24} height={130} rx={12} fill="#ff7d5e" /><circle cx={0} cy={136} r={16} fill="#f8cfa8" /></g>
      </g>
      <g transform={`translate(8,-395)`}>
        <circle cx={0} cy={0} r={62} fill="#f8cfa8" />
        <path d="M -62 -8 Q -55 -75 5 -70 Q 62 -66 62 -12 Q 30 -40 -10 -30 Q -40 -25 -62 -8 Z" fill="#4a2e1c" />
        <circle cx={28} cy={-5} r={7} fill="#2b2b2b" />
        <path d="M 22 25 Q 38 36 52 22" stroke="#7a3b2a" strokeWidth={6} fill="none" strokeLinecap="round" />
        <circle cx={44} cy={14} r={9} fill="#ff9b8a" opacity={0.6} />
      </g>
    </g>
  );
};

const Bird: React.FC<{x: number; y: number; flap: number; s?: number}> = ({x, y, flap, s = 1}) => (
  <g transform={`translate(${x},${y}) scale(${-s},${s})`}>
    <ellipse cx={0} cy={0} rx={48} ry={36} fill="#3aa0ff" />
    <ellipse cx={-6} cy={10} rx={30} ry={20} fill="#bfe4ff" />
    <circle cx={38} cy={-24} r={26} fill="#3aa0ff" />
    <circle cx={46} cy={-30} r={6} fill="#1d1d1d" />
    <path d="M 62 -24 L 84 -18 L 62 -12 Z" fill="#ffb02e" />
    <path d="M -44 -6 L -80 -20 L -70 8 Z" fill="#2a86e0" />
    <g transform={`rotate(${flap})`}><path d="M -5 -10 Q -40 -80 -70 -50 Q -40 -20 -5 -10 Z" fill="#2a86e0" /></g>
    <path d="M -6 34 L -6 52 M 10 34 L 10 52" stroke="#ffb02e" strokeWidth={5} strokeLinecap="round" />
  </g>
);

export const KusMerhaba: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const manX = interpolate(t, [0, 3.2], [-160, 400], {extrapolateRight: 'clamp', easing: Easing.out(Easing.quad)});
  const walking = t < 3.15;
  // kuş: sağ üstten süzülüp çit direğine konar (t=3.0)
  const bt = interpolate(t, [1.2, 3.0], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
  const birdX = interpolate(bt, [0, 1], [1250, 760]);
  const birdY = interpolate(bt, [0, 1], [620, 1195]) - Math.sin(bt * Math.PI) * 160;
  const landed = t >= 3.0;
  const hop = landed ? Math.max(0, Math.sin((t - 3.0) * 9)) * (t > 4.6 && t < 5.4 ? 18 : 0) : 0;
  const flap = landed ? (t > 4.6 && t < 5.4 ? Math.sin(t * 40) * 25 : 0) : Math.sin(t * 30) * 35;
  const wave = interpolate(t, [3.5, 3.8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const pop = spring({frame: f - Math.round(3.7 * fps), fps, config: {damping: 9, stiffness: 140}});
  const notesA = interpolate(t, [4.7, 6.3], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const sunRot = t * 12;
  return (
    <AbsoluteFill>
      <style>{fontCss}</style>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <defs>
          <linearGradient id="gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4fbaff" /><stop offset="0.65" stopColor="#bfeaff" /></linearGradient>
          <radialGradient id="isik"><stop offset="0" stopColor="#fff6b0" stopOpacity={0.9} /><stop offset="1" stopColor="#fff6b0" stopOpacity={0} /></radialGradient>
        </defs>
        <rect width={1080} height={1920} fill="url(#gok)" />
        <circle cx={820} cy={330} r={260} fill="url(#isik)" />
        <g transform={`translate(820,330) rotate(${sunRot})`}>
          {Array.from({length: 12}).map((_, i) => (
            <rect key={i} x={-8} y={-200} width={16} height={60} rx={8} fill="#ffd23b" transform={`rotate(${i * 30})`} />
          ))}
          <circle r={115} fill="#ffd93b" /><circle r={95} fill="#ffe46b" />
        </g>
        <Cloud x={((300 - t * 25) % 1400 + 1400) % 1400 - 200} y={470} s={1.1} />
        <Cloud x={((900 - t * 15) % 1400 + 1400) % 1400 - 200} y={640} s={0.8} />
        <path d="M 0 1180 Q 260 1020 540 1150 T 1080 1110 L 1080 1920 L 0 1920 Z" fill="#5fae47" />
        <path d="M 0 1260 Q 300 1180 640 1250 T 1080 1240 L 1080 1920 L 0 1920 Z" fill="#78c95a" />
        <rect x={0} y={1380} width={1080} height={110} fill="#f1d9a4" />
        <rect x={0} y={1376} width={1080} height={8} fill="#e2c389" />
        {/* ağaç */}
        <rect x={135} y={980} width={50} height={300} rx={10} fill="#8a5a36" />
        <circle cx={160} cy={930} r={130} fill="#3f9a3a" /><circle cx={90} cy={1000} r={80} fill="#4aad42" /><circle cx={235} cy={990} r={85} fill="#4aad42" />
        {/* çit */}
        {[620, 760, 900, 1040].map((px) => (<rect key={px} x={px - 14} y={1230} width={28} height={140} rx={6} fill="#c98b52" />))}
        <rect x={580} y={1265} width={500} height={18} rx={6} fill="#b97a44" />
        <rect x={580} y={1320} width={500} height={18} rx={6} fill="#b97a44" />
        {/* çiçekler */}
        {[[80, 1560], [300, 1640], [520, 1590], [760, 1680], [960, 1580], [180, 1780], [640, 1810], [880, 1790]].map(([cx, cy], i) => (
          <g key={i} transform={`translate(${cx},${cy})`}>
            {[0, 72, 144, 216, 288].map((a) => (<circle key={a} cx={Math.cos((a * Math.PI) / 180) * 14} cy={Math.sin((a * Math.PI) / 180) * 14} r={11} fill={i % 2 ? '#ff7eb6' : '#fff'} />))}
            <circle r={9} fill="#ffcf3b" />
          </g>
        ))}
        <Bird x={birdX} y={birdY - hop} flap={flap} s={landed ? 1.35 : 1.4} />
        <Man x={manX} t={t} walking={walking} wave={wave} />
        {/* konuşma balonu */}
        {pop > 0.01 && (
          <g transform={`translate(${manX + 250},${850}) scale(${pop})`}>
            <path d="M -40 70 L -120 160 L 10 80 Z" fill="#ffffff" stroke="#2b2b2b" strokeWidth={8} strokeLinejoin="round" />
            <rect x={-230} y={-90} width={460} height={170} rx={60} fill="#ffffff" stroke="#2b2b2b" strokeWidth={8} />
            <rect x={-50} y={66} width={70} height={20} fill="#ffffff" />
            <text x={0} y={22} textAnchor="middle" fontFamily="PoppinsB" fontSize={84} fill="#ff6b4a">Merhaba!</text>
          </g>
        )}
        {/* kuşun cevabı: notalar */}
        {notesA > 0 && [0, 1, 2].map((i) => {
          const a = Math.max(0, Math.min(1, notesA * 1.6 - i * 0.3));
          return a > 0 ? (
            <text key={i} x={birdX - 20 + i * 45} y={birdY - 90 - a * 160} fontSize={70} fill="#2a86e0" opacity={1 - a * 0.8} fontFamily="PoppinsB">♪</text>
          ) : null;
        })}
      </svg>
    </AbsoluteFill>
  );
};
