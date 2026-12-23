import { useEffect, useRef } from 'react';
import type { SceneAir } from './look';
import styles from './Reader.module.css';

interface Speck { x: number; y: number; size: number; speed: number; sway: number; phase: number; glow: number }
const counts: Record<SceneAir, number> = { dust: 26, rain: 90, lights: 16, leaves: 9 };

const scatter = (count: number): Speck[] => Array.from({ length: count }, () => ({
  x: Math.random(), y: Math.random(), size: Math.random(), speed: 0.5 + Math.random(),
  sway: Math.random(), phase: Math.random() * Math.PI * 2, glow: 0.35 + Math.random() * 0.65,
}));

function paint(context: CanvasRenderingContext2D, air: SceneAir, specks: Speck[], time: number, width: number, height: number) {
  context.clearRect(0, 0, width, height);
  if (air === 'rain') {
    context.strokeStyle = 'rgb(214 228 240 / 34%)'; context.lineWidth = 1; context.beginPath();
    for (const speck of specks) {
      const length = 12 + speck.size * 16;
      const y = ((speck.y + time * 1.15 * speck.speed) % 1.1) * height - length;
      const x = speck.x * (width + 60) - y * 0.08;
      context.moveTo(x, y); context.lineTo(x - length * 0.09, y + length);
    }
    context.stroke();
    return;
  }
  for (const speck of specks) {
    const twinkle = 0.55 + 0.45 * Math.sin(time * (0.5 + speck.speed) + speck.phase);
    if (air === 'leaves') {
      const y = ((speck.y + time * 0.035 * speck.speed) % 1.1) * height - 10;
      const x = (speck.x + 0.035 * Math.sin(time * 0.6 * speck.speed + speck.phase)) * width;
      context.save(); context.translate(x, y); context.rotate(speck.phase + Math.sin(time * speck.speed + speck.phase) * 1.1);
      context.fillStyle = speck.sway > 0.5 ? 'rgb(206 214 122 / 62%)' : 'rgb(240 206 118 / 58%)';
      context.beginPath(); context.ellipse(0, 0, 3 + speck.size * 3, 1.4 + speck.size * 1.2, 0, 0, Math.PI * 2); context.fill();
      context.restore();
      continue;
    }
    const lights = air === 'lights';
    const radius = lights ? 7 + speck.size * 17 : 0.8 + speck.size * 1.5;
    const drift = lights ? 0.006 : 0.014;
    const y = (1 - ((speck.y + time * drift * speck.speed) % 1)) * height * (lights ? 0.62 : 1);
    const x = (speck.x + 0.018 * Math.sin(time * 0.35 * speck.speed + speck.phase)) * width;
    context.fillStyle = `rgb(255 ${lights ? 205 : 236} ${lights ? 142 : 196} / ${(lights ? 0.11 : 0.5) * twinkle * speck.glow})`;
    context.beginPath(); context.arc(x, y, radius, 0, Math.PI * 2); context.fill();
  }
}

/** Dust in the light, rain, falling leaves or distant lamps. Decorative, and never drawn when motion is reduced. */
export function Air({ air, paused }: { readonly air: SceneAir; readonly paused: boolean }) {
  const ref = useRef<HTMLCanvasElement>(null);
  const specks = useRef<Speck[]>([]);
  const clock = useRef(0);
  useEffect(() => { specks.current = scatter(counts[air]); }, [air]);
  useEffect(() => {
    const canvas = ref.current;
    const context = canvas?.getContext('2d');
    if (!canvas || !context || paused) return;
    let frame = 0, last = performance.now();
    const draw = (now: number) => {
      frame = requestAnimationFrame(draw);
      if (now - last < 32) return; // About 30 frames a second is enough for something this slow.
      clock.current += Math.min(100, now - last) / 1000; last = now;
      const width = canvas.clientWidth, height = canvas.clientHeight;
      if (canvas.width !== width || canvas.height !== height) { canvas.width = width; canvas.height = height; }
      if (width && height) paint(context, air, specks.current, clock.current, width, height);
    };
    frame = requestAnimationFrame(draw);
    return () => cancelAnimationFrame(frame);
  }, [air, paused]);
  return <canvas ref={ref} className={styles.air} aria-hidden="true" />;
}
