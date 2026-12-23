import { describe, expect, it } from 'vitest';
import { artAssets } from '../art/manifest';
import { story } from '../story';
import { chapterAccent, DEFAULT_ACCENT, hasSceneMood, speakerTone } from './look';

const SURFACE = '#1b1225';
const ACCENT_INK = '#24131f';
const luminance = (hex: string) => {
  const [r = 0, g = 0, b = 0] = [1, 3, 5].map(at => parseInt(hex.slice(at, at + 2), 16) / 255)
    .map(value => value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const contrast = (a: string, b: string) => {
  const [low = 0, high = 0] = [luminance(a), luminance(b)].sort((x, y) => x - y);
  return (high + 0.05) / (low + 0.05);
};

describe('the look of each chapter, speaker and place', () => {
  it('gives every chapter its own readable accent', () => {
    const accents = story.chapters.map(chapter => chapterAccent(chapter.id));
    expect(new Set(accents).size).toBe(story.chapters.length);
    for (const accent of [...accents, DEFAULT_ACCENT]) {
      expect(contrast(accent, SURFACE)).toBeGreaterThanOrEqual(7);
      expect(contrast(accent, ACCENT_INK)).toBeGreaterThanOrEqual(7);
    }
  });

  it('gives every character except the narrator a readable colour of their own', () => {
    const characters = story.speakers.filter(speaker => speaker.role === 'character');
    const tones = characters.map(speaker => speakerTone(speaker.id));
    expect(tones).not.toContain(undefined);
    expect(new Set(tones).size).toBe(characters.length);
    for (const tone of tones) expect(contrast(tone!, ACCENT_INK)).toBeGreaterThanOrEqual(7);
    expect(speakerTone('adult-aleem')).toBeUndefined();
  });

  it('describes the light in every background', () => {
    const missing = artAssets.filter(asset => asset.kind === 'background' && !hasSceneMood(asset.id)).map(asset => asset.id);
    expect(missing).toEqual([]);
  });
});
