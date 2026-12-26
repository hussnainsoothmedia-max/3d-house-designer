/** Before/after divider. A native range input does the work, so it is draggable, tappable and keyboard-ready. */
import { $$ } from './env';

$$('[data-compare]').forEach((root) => {
  const input = root.querySelector<HTMLInputElement>('input[type="range"]')!;
  const sync = () => root.style.setProperty('--split', `${input.value}%`);
  input.addEventListener('input', sync);
  sync();
});
