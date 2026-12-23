/**
 * Draws the app icons from public/icons/favicon.svg, the one place the mark is
 * designed: a heart standing on the waterline, and the water giving it back.
 */
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import process from 'node:process';
import { chromium } from '@playwright/test';

const folder = resolve(import.meta.dirname, '../public/icons');
const mark = readFileSync(resolve(folder, 'favicon.svg'), 'utf8');

// Phones cut a maskable icon to their own shape and can take its outer tenth. The
// heart is drawn smaller there, while the sky and water still reach the edges.
const heart = '<use href="#heart" fill="#fff3dc"/>';
const reflection = 'matrix(1 0 0 -.84 0 562)';
if (!mark.includes(heart) || !mark.includes(reflection)) throw new Error('favicon.svg changed: update the maskable version here too');
const maskable = mark
  .replace(heart, '<use href="#heart" fill="#fff3dc" transform="matrix(.84 0 0 .84 41 48)"/>')
  .replace(reflection, 'matrix(.84 0 0 -.7 41 520)');

const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
const page = await browser.newPage();
for (const [name, size, svg] of [['icon-192.png', 192, mark], ['icon-512.png', 512, mark], ['icon-maskable-512.png', 512, maskable]]) {
  await page.setViewportSize({ width: size, height: size });
  await page.setContent(`<style>body{margin:0}svg{display:block;width:${size}px;height:${size}px}</style>${svg}`);
  await page.screenshot({ path: resolve(folder, name) });
}
await browser.close();
