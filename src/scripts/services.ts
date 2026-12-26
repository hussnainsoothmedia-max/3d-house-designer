import { $$, loadAhead } from './env';

const root = document.querySelector<HTMLElement>('[data-services]')!;
const rows = $$('[data-service]', root);
const images = $$('[data-service-image]', root);
function activate(i: number) {
  rows.forEach((r, n) => r.classList.toggle('is-active', n === i));
  images.forEach((r, n) => r.classList.toggle('is-active', n === i));
}
// Reading position drives the image; pointing at a row overrides it.
const io = new IntersectionObserver((entries) => entries.forEach((e) => e.isIntersecting && activate(rows.indexOf(e.target as HTMLElement))), { rootMargin: '-45% 0px -50% 0px' });
loadAhead(root);
rows.forEach((row, i) => { io.observe(row); row.addEventListener('pointerenter', () => activate(i)); });
