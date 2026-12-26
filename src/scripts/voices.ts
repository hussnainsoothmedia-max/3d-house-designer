import { $$ } from './env';

const root = document.querySelector<HTMLElement>('[data-voices]')!;
const voices = $$('[data-voice]', root);
let index = 0;
const go = (step: number) => {
  index = (index + step + voices.length) % voices.length;
  voices.forEach((v, i) => { v.classList.toggle('is-active', i === index); v.inert = i !== index; });
};
root.querySelector('[data-voice-prev]')?.addEventListener('click', () => go(-1));
root.querySelector('[data-voice-next]')?.addEventListener('click', () => go(1));
