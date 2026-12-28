// Makes the plugin's icons in plugin/assets/ and brand/card.png from the drawings in this folder. The README shows icon.svg itself.
// To make them again: in a folder outside this repository, run `npm install sharp@0.35.6`, then `node <this repository>/brand/build.mjs`.
// icon.svg: large sizes. small.svg: 32 and 48 pixels. tab.svg: 16. card.svg: GitHub's preview picture; its text is shapes, so no font is needed.
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
import path from 'node:path';

const sharp = createRequire(path.join(process.cwd(), 'x.js'))('sharp');
const root = path.resolve(import.meta.dirname, '..');

// density makes the drawing render at the final size, so nothing is scaled afterwards.
for (const [name, base, width, file] of [
  ['icon', 64, 512, 'plugin/assets/icon.png'],
  ['small', 64, 96, 'plugin/assets/icon-small.png'],
  ['card', 1280, 1280, 'brand/card.png'],
]) {
  const target = path.join(root, file);
  mkdirSync(path.dirname(target), { recursive: true });
  await sharp(path.join(import.meta.dirname, `${name}.svg`), { density: (72 * width) / base }).flatten().png().toFile(target);
}
