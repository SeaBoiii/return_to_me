import { memo, useEffect, useRef, useState, type CSSProperties } from 'react';
import type { StagePosition, StoryNode } from '../engine';
import { getAssetEntry } from '../art/manifest';
import { getArtUrl, protectActiveArt } from '../pwa/artContent';
import { story } from '../story';
import { Air } from './Air';
import { frameScene } from './framing';
import { sceneMood } from './look';
import { usePortrait } from './usePortrait';
import common from './App.module.css';
import styles from './Reader.module.css';

const positions = { 'far-left': 14, left: 28, center: 50, right: 72, 'far-right': 86 };
function positionStyle(position: StagePosition, layer = 1, flipped = false, verticalOffset = 0): CSSProperties {
  const point = typeof position === 'string' ? { x: positions[position], y: 100 } : position;
  return { left: `${Math.max(14, Math.min(86, point.x))}%`, bottom: `${100 - point.y + verticalOffset}%`,
    zIndex: layer, transform: `translateX(-50%)${flipped ? ' scaleX(-1)' : ''}` };
}

/** Holds the last picture on screen until the next one has loaded, so scenes and faces never blink. */
function usePrevious(url: string | undefined) {
  const [shown, setShown] = useState<{ current: string | undefined; previous: string | undefined; ready: boolean }>(
    { current: url, previous: undefined, ready: false });
  if (shown.current !== url) setShown({ current: url, previous: shown.ready ? shown.current : shown.previous, ready: false });
  return { previous: shown.previous, ready: shown.ready,
    onReady: () => setShown(state => state.current === url && !state.ready ? { ...state, ready: true } : state) };
}

function Sprite({ sprite, resting, speaking, reducedMotion }: {
  sprite: StoryNode['stage']['sprites'][number]; resting: boolean; speaking: boolean; reducedMotion: boolean;
}) {
  const asset = getAssetEntry(sprite.assetId);
  const url = asset ? getArtUrl(asset.url) : undefined;
  const { previous, ready, onReady } = usePrevious(url);
  if (!asset || !url) return null;
  const facing = sprite.facing ?? 'right';
  const flipped = (facing === 'left') !== (sprite.mirror ?? false);
  const primaryAlya = asset.id.startsWith('alya-') && !asset.id.startsWith('alya-young-');
  const image = {
    alt: '', width: asset.width, height: asset.height, draggable: false,
    style: positionStyle(sprite.position, sprite.layer, flipped, primaryAlya ? -39 : 0),
    'data-family': primaryAlya ? 'alya' : undefined,
  };
  return <div className={styles.person} data-resting={resting} data-speaking={speaking}>
    {!reducedMotion && previous && previous !== url && <img key={previous} {...image} className={`${styles.sprite} ${styles.leaving}`}
      src={previous} data-gone={ready} />}
    <img key={url} {...image} className={styles.sprite} src={url} data-facing={facing} data-mirrored={flipped ? 'true' : 'false'}
      data-ready={ready || reducedMotion} onLoad={onReady} />
  </div>;
}

export const ReadingStage = memo(function ReadingStage({ node, reducedMotion, paused = false }: {
  node: StoryNode; reducedMotion: boolean; paused?: boolean;
}) {
  const portrait = usePortrait();
  const background = getAssetEntry(node.stage.backgroundId);
  const selected = (portrait ? background?.mobile : undefined) ?? background;
  const frameRef = useRef<HTMLElement>(null);
  const [frame, setFrame] = useState({ width: 0, height: 0 });
  const [failedUrl, setFailedUrl] = useState<string>();
  const url = selected ? getArtUrl(selected.url) : undefined;
  const missing = url === undefined || failedUrl === url;
  const mood = sceneMood(node.stage.backgroundId);
  const { previous, ready, onReady } = usePrevious(url);
  const fit = selected ? frameScene(selected, frame) : { width: 1, height: 1, x: 0.5, y: 0.5 };
  const gap = fit.width < 1 ? 'sides' : fit.height < 1 ? 'below' : undefined;

  useEffect(() => {
    const element = frameRef.current;
    if (!element || typeof ResizeObserver === 'undefined') return;
    const observer = new ResizeObserver(([entry]) => {
      if (entry) setFrame({ width: entry.contentRect.width, height: entry.contentRect.height });
    });
    observer.observe(element);
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    protectActiveArt([...(url ? [url] : []), ...node.stage.sprites.flatMap(sprite => {
      const asset = getAssetEntry(sprite.assetId);
      return asset ? [getArtUrl(asset.url)] : [];
    })]);
  }, [url, node.stage.sprites]);

  // Decode the current scene first; warm just the next known scene, never a choice route.
  useEffect(() => {
    const connection = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection;
    if (!url || node.type !== 'line' || connection?.saveData) return;
    let cancelled = false;
    const images: HTMLImageElement[] = [];
    const warmNext = async () => {
      const current = new Image();
      current.src = url;
      try { await current.decode(); } catch { return; }
      if (cancelled) return;
      const next = story.nodes.find(candidate => candidate.id === node.next);
      if (!next || next.type !== 'line') return;
      const nextBackground = getAssetEntry(next.stage.backgroundId);
      const candidate = (portrait ? nextBackground?.mobile : undefined) ?? nextBackground;
      const urls = new Set([...(candidate ? [getArtUrl(candidate.url)] : []),
        ...next.stage.sprites.flatMap(sprite => {
          const asset = getAssetEntry(sprite.assetId);
          return asset ? [getArtUrl(asset.url)] : [];
        })]);
      for (const source of urls) {
        if (cancelled || source === url) continue;
        const image = new Image();
        image.decoding = 'async'; image.src = source; images.push(image);
      }
    };
    void warmNext();
    return () => { cancelled = true; for (const image of images) image.removeAttribute('src'); };
  }, [url, node, portrait]);

  return <figure ref={frameRef} className={styles.stage} data-art-kind={background?.kind} data-light={mood.light}
    data-transition={reducedMotion ? 'none' : node.stage.transition} aria-label={`Scene: ${background?.alt ?? node.stage.mood}`}>
    {selected && <img key={url} className={styles.sceneImage} src={url} alt=""
      width={selected.width} height={selected.height} draggable={false}
      data-testid={background?.kind === 'cg' ? 'cg-composition' : 'scene-background'}
      data-variant={portrait && background?.mobile ? 'mobile' : 'original'} data-ready={ready || reducedMotion}
      data-gap={gap}
      style={{ left: `${(1 - fit.width) * 50}%`, width: `${fit.width * 100}%`, height: `${fit.height * 100}%`,
        objectPosition: `${fit.x * 100}% ${fit.y * 100}%` }}
      onLoad={() => { onReady(); setFailedUrl(failed => failed === url ? undefined : failed); }}
      onError={() => setFailedUrl(url)} />}
    {!reducedMotion && previous && previous !== url && <img key={`last-${previous}`} className={styles.lastScene} src={previous} alt="" draggable={false} />}
    {url && gap && <img className={styles.sceneSurround} src={url} alt="" draggable={false} />}
    {missing && <p className={styles.missingArt} role="status">Artwork is unavailable here. Your story is still ready to read.</p>}
    <div className={styles.spriteLayer} data-count={node.stage.sprites.length} aria-hidden="true">
      {node.stage.sprites.map(sprite => {
        const speaking = node.type === 'line' && node.speakerId === sprite.characterId;
        const active = speaking || node.type !== 'line' || node.speakerId === null || node.speakerId === 'adult-aleem';
        return <Sprite key={sprite.id} sprite={sprite} resting={!active} speaking={speaking} reducedMotion={reducedMotion} />;
      })}
    </div>
    {mood.air && !reducedMotion && <Air air={mood.air} paused={paused} />}
    <div className={styles.shade} />
    {node.stage.overlay && <section
      className={`${common.stageOverlay} ${common[`overlay_${node.stage.overlay.kind}`]} ${styles.sceneOverlay}`}
      aria-label={node.stage.overlay.label} data-overlay-kind={node.stage.overlay.kind} tabIndex={0}>
      {node.stage.overlay.title && <h3>{node.stage.overlay.title}</h3>}
      {node.stage.overlay.lines.map((line, index) => <p key={`${index}-${line}`}>{line}</p>)}
    </section>}
  </figure>;
});
