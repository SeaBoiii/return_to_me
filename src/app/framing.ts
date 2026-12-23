import type { AssetFocalPoint, AssetProtectedBounds } from '../engine';

export interface SceneFrame {
  /** The part of the panel the picture fills, as fractions of it. Less than 1 only when the subjects need it. */
  readonly width: number;
  readonly height: number;
  /** CSS object-position, as fractions. */
  readonly x: number;
  readonly y: number;
}

/** Slide the crop from the focal point just far enough to keep the subject inside it. */
function place(visible: number, focal: number, start: number, length: number) {
  if (visible >= 1) return focal;
  const preferred = (1 - visible) * focal;
  const kept = Math.min(Math.max(preferred, start + length - visible), start);
  return Math.min(1, Math.max(0, kept / (1 - visible)));
}

/**
 * Fill the panel with the picture, keeping every authored subject in view.
 * Where a full crop can't hold them all, the picture shrinks by only as much as
 * it must, and the panel shows its blurred surround in the space left over.
 */
export function frameScene(
  image: { width: number; height: number; focalPoint: AssetFocalPoint; protectedBounds?: AssetProtectedBounds },
  frame: { width: number; height: number },
): SceneFrame {
  const { focalPoint, protectedBounds: safe } = image;
  if (!safe || frame.width <= 0 || frame.height <= 0) return { width: 1, height: 1, ...focalPoint };
  const cover = Math.max(frame.width / image.width, frame.height / image.height);
  const needed = Math.min(frame.width / (safe.width * image.width), frame.height / (safe.height * image.height));
  // A gap of a pixel or two isn't worth showing.
  const scale = needed > cover * 0.998 ? cover : needed;
  const share = (length: number, panel: number) => length * scale > panel * 0.998 ? 1 : length * scale / panel;
  const width = share(image.width, frame.width);
  const height = share(image.height, frame.height);
  return { width, height,
    x: place(width * frame.width / (image.width * scale), focalPoint.x, safe.x, safe.width),
    y: place(height * frame.height / (image.height * scale), focalPoint.y, safe.y, safe.height) };
}
