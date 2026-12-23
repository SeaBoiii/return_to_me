import { useEffect, useRef, type CSSProperties } from 'react';
import type { InstallAvailability } from '../pwa';
import { story } from '../story';
import landscapeArt from '../assets/title/river-landscape.webp';
import portraitArt from '../assets/title/river-portrait.webp';
import tallArt from '../assets/title/river-tall.webp';
import { Icon } from './Icon';
import type { Panel } from './panels';
import { useStory } from './StoryContext';
import { useMedia, usePortrait } from './usePortrait';
import styles from './TitleScreen.module.css';

/**
 * `waterline` is where the ledge meets the water, as a fraction of the height.
 * The stylesheet keeps it at that same fraction of the screen, so the title can
 * stand on it. `headroom` is how much of the top may be cropped before Aleem's
 * head is, as a fraction of the width: on wide screens the waterline sinks instead.
 */
const pictures = {
  landscape: { url: landscapeArt, width: 1536, height: 1024, waterline: 0.566, headroom: 0.06, focusX: 0.72 },
  portrait: { url: portraitArt, width: 1024, height: 1536, waterline: 0.58, headroom: 0.29, focusX: 0.5 },
  /** The portrait picture with more sky and water, for phones twice as tall as they are wide. */
  tall: { url: tallArt, width: 1024, height: 2216, waterline: 0.53, headroom: 0.55, focusX: 0.5 },
} as const;
type Picture = (typeof pictures)[keyof typeof pictures];

/** Redraws the part of the picture below the waterline in thin strips, each nudged sideways like a ripple. */
function Water({ picture }: { readonly picture: Picture }) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const canvas = ref.current;
    const context = canvas?.getContext('2d');
    if (!canvas || !context) return;
    const image = new Image();
    let frame = 0, last = 0, ready = false;
    image.onload = () => { ready = true; };
    image.src = picture.url;
    const draw = (now: number) => {
      frame = requestAnimationFrame(draw);
      if (!ready || document.hidden || now - last < 40) return;
      last = now;
      const ratio = Math.min(1.5, window.devicePixelRatio || 1);
      const width = canvas.clientWidth, height = canvas.clientHeight;
      const pixelWidth = Math.round(width * ratio), pixelHeight = Math.round(height * ratio);
      if (!pixelWidth || !pixelHeight) return;
      if (canvas.width !== pixelWidth || canvas.height !== pixelHeight) { canvas.width = pixelWidth; canvas.height = pixelHeight; }
      const viewHeight = canvas.parentElement?.clientHeight ?? window.innerHeight;
      const scale = Math.max(width / image.naturalWidth, viewHeight / image.naturalHeight);
      const sourceX = (image.naturalWidth - width / scale) * picture.focusX;
      const sourceY = picture.waterline * image.naturalHeight;
      const time = now / 1000, strip = 3;
      for (let y = 0; y < height; y += strip) {
        const depth = y / height;
        const reach = 0.6 + depth * 5.5;
        const shift = Math.sin(y * 0.09 / (0.35 + depth) + time * 1.25) * reach * 0.6
          + Math.sin(y * 0.031 - time * 0.8) * reach * 0.5;
        const rows = Math.min(strip + 1, height - y);
        context.drawImage(image, sourceX, sourceY + y / scale, width / scale, rows / scale,
          shift * ratio, y * ratio, pixelWidth, rows * ratio);
      }
    };
    frame = requestAnimationFrame(draw);
    return () => { cancelAnimationFrame(frame); image.onload = null; };
  }, [picture]);
  return <canvas ref={ref} className={styles.water} aria-hidden="true" />;
}

interface TitleScreenProps {
  readonly unlockedChapters: readonly string[];
  readonly canContinue: boolean;
  readonly storageMessage?: string;
  readonly installState: InstallAvailability;
  readonly onNewGame: () => void;
  readonly onContinue: () => void;
  readonly onOpenPanel: (panel: Exclude<Panel, null>) => void;
  readonly onInstall: () => void;
  readonly onResumeReplay: () => void;
}

export function TitleScreen({ unlockedChapters, canContinue, storageMessage, installState,
  onNewGame, onContinue, onOpenPanel, onInstall, onResumeReplay }: TitleScreenProps) {
  const { savedProgress, replayProgress, settings } = useStory();
  const portrait = usePortrait();
  const tall = useMedia('(max-aspect-ratio: 1/2)');
  const picture = tall ? pictures.tall : portrait ? pictures.portrait : pictures.landscape;
  const still = settings.reducedMotion || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const savedChapter = savedProgress.status === 'ok' ? story.chapters.find(chapter =>
    story.nodes.some(node => node.id === savedProgress.save.currentNodeId && node.chapterId === chapter.id)) : undefined;
  const canResumeReplay = replayProgress.status === 'ok' && !replayProgress.replay.completed
    && unlockedChapters.includes(replayProgress.replay.chapterId);

  return <main id="main-content" className={styles.screen}
    style={{ '--ratio': picture.height / picture.width, '--line': picture.waterline, '--headroom': picture.headroom,
      '--focus': `${picture.focusX * 100}%` } as CSSProperties}>
    <img className={styles.picture} src={picture.url} alt="" width={picture.width} height={picture.height} />
    {!still && <Water picture={picture} />}
    <div className={styles.wash} />

    <div className={styles.sky}>
      <p className={styles.kicker}>A reflective visual novel</p>
      <h1><span>Return</span> <span><em>to</em> Me</span></h1>
      <p className={styles.reflection} aria-hidden="true" data-first="Return" data-small="to" data-last="Me" />
    </div>

    <div className={styles.shore}>
      <p className={styles.summary}>
        From school corridors to a sunset by the Kallang River. Follow Aleem
        through love, disappointment, faith, and a new beginning with Nurul.
      </p>
      {storageMessage !== undefined && <p className={styles.warning} role="status">
        {storageMessage} Progress will continue for this session.
      </p>}
      <div className={styles.actions}>
        <button className={canContinue ? styles.primary : styles.secondary} type="button"
          onClick={onContinue} disabled={!canContinue} aria-label="Continue">
          <span>Continue</span>{savedChapter && <small>{savedChapter.title}</small>}
        </button>
        <button className={canContinue ? styles.secondary : styles.primary} type="button" onClick={onNewGame}>New Game</button>
        {canResumeReplay && <button className={styles.secondary} type="button" onClick={onResumeReplay}>Resume replay</button>}
      </div>
      <nav className={styles.options} aria-label="Game options">
        <button type="button" onClick={() => onOpenPanel('chapters')} disabled={unlockedChapters.length === 0}>
          <Icon name="chapters" size={20} />Chapters</button>
        <button type="button" onClick={() => onOpenPanel('settings')}><Icon name="settings" size={20} />Settings</button>
        <button type="button" onClick={() => onOpenPanel('offline')}><Icon name="offline" size={20} />Offline &amp; install</button>
        <button type="button" onClick={() => onOpenPanel('credits')}><Icon name="credits" size={20} />Credits</button>
      </nav>
      <p className={styles.footer}>
        <span>Singapore · 2009–2026 <span aria-hidden="true">•</span> No analytics</span>
        {installState === 'available' && <button type="button" onClick={onInstall}>Install app</button>}
        {installState === 'installed' && <span className={styles.installed}>App installed</span>}
      </p>
    </div>
  </main>;
}
