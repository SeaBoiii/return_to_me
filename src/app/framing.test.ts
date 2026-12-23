import { describe, expect, it } from 'vitest';
import { artAssets } from '../art/manifest';
import { frameScene } from './framing';

type Picture = Parameters<typeof frameScene>[0];
type Panel = Parameters<typeof frameScene>[1];

/** Where the subjects end up, in panel pixels relative to the picture's own box. */
function subject(image: Picture, panel: Panel) {
  const frame = frameScene(image, panel);
  const box = { width: panel.width * frame.width, height: panel.height * frame.height };
  const scale = Math.max(box.width / image.width, box.height / image.height);
  const safe = image.protectedBounds ?? { x: 0, y: 0, width: 1, height: 1 };
  const left = (box.width - image.width * scale) * frame.x + safe.x * image.width * scale;
  const top = (box.height - image.height * scale) * frame.y + safe.y * image.height * scale;
  return { box, left, top, right: left + safe.width * image.width * scale, bottom: top + safe.height * image.height * scale };
}

describe('protected scene framing', () => {
  const portrait = { width: 960, height: 1200, focalPoint: { x: 0.5, y: 0.5 },
    protectedBounds: { x: 0.08, y: 0.2, width: 0.84, height: 0.6 } };
  const wide = { width: 1600, height: 900, focalPoint: { x: 0, y: 0.5 },
    protectedBounds: { x: 0, y: 0.1, width: 0.2, height: 0.7 } };

  it('fills portrait and compact 4:3 panels when every subject is protected', () => {
    expect(frameScene(portrait, { width: 390, height: 480 })).toMatchObject({ width: 1, height: 1 });
    expect(frameScene(portrait, { width: 400, height: 300 })).toMatchObject({ width: 1, height: 1 });
  });
  it('shrinks the picture only as far as the faces need in an unusually short panel', () => {
    const panel = { width: 390, height: 150 };
    const frame = frameScene(portrait, panel);
    expect(frame.width).toBeLessThan(1);
    expect(frame.height).toBe(1);
    const { top, bottom } = subject(portrait, panel);
    expect(bottom - top).toBeCloseTo(150);
  });
  it('starts from the focal point and slides just far enough to keep the subject', () => {
    const panel = { width: 300, height: 500 };
    expect(frameScene(wide, panel)).toEqual({ width: 1, height: 1, x: 0, y: 0.5 });
    const slid = frameScene({ ...wide, focalPoint: { x: 1, y: 0.5 } }, panel);
    expect(slid).toMatchObject({ width: 1, height: 1 });
    expect(slid.x).toBeCloseTo(0);
  });
  it('keeps the subjects of every scene in view on every shape of screen', () => {
    const panels = [[320, 250], [360, 290], [375, 310], [390, 467], [412, 512], [430, 522], [820, 650], [307, 319], [388, 334],
      [429, 374], [1024, 768], [1280, 720], [1440, 900], [1920, 900], [2560, 1080]] as const;
    for (const asset of artAssets) for (const image of [asset, asset.mobile]) {
      if (!image?.protectedBounds) continue;
      for (const [width, height] of panels) {
        const { box, left, top, right, bottom } = subject(image, { width, height });
        const seen = left >= -1.5 && top >= -1.5 && right <= box.width + 1.5 && bottom <= box.height + 1.5;
        expect(seen, `${asset.id} at ${width} by ${height}`).toBe(true);
      }
    }
  });
});
