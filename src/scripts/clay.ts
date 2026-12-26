/** Lens that shows the clay model under a project image. Touch and keyboard get a button instead. */
import gsap from 'gsap';
import { $$, finePointer, motionAllowed } from './env';

$$('[data-project]').forEach((project) => {
  const clay = project.querySelector<HTMLElement>('[data-clay]')!;
  const frame = project.querySelector<HTMLElement>('.frame')!;
  const button = project.querySelector<HTMLButtonElement>('[data-clay-toggle]')!;
  const label = project.querySelector<HTMLElement>('[data-clay-label]')!;
  let loading: Promise<void> | undefined;
  const load = () => (loading ??= new Promise((done) => {
    const img = new Image();
    img.onload = () => { clay.style.backgroundImage = `url("${img.src}")`; clay.style.backgroundPosition = clay.dataset.focus!; done(); };
    img.src = clay.dataset.clay!;
  }));

  button.addEventListener('click', async () => {
    const on = button.getAttribute('aria-pressed') !== 'true';
    button.setAttribute('aria-pressed', String(on));
    label.textContent = on ? 'Show render' : 'Show model';
    await load();
    clay.classList.toggle('is-full', on);
  });

  if (!finePointer) return;
  let inside = false;
  const radius = (px: number) => gsap.to(clay, { '--r': `${px}px`, duration: motionAllowed ? 0.7 : 0, ease: 'power3.out', overwrite: 'auto' });
  project.addEventListener('pointerenter', load, { once: true });
  project.addEventListener('pointermove', (e) => {
    const f = frame.getBoundingClientRect();
    const now = e.clientX > f.left && e.clientX < f.right && e.clientY > f.top && e.clientY < f.bottom;
    if (now) {
      const c = clay.getBoundingClientRect();
      clay.style.setProperty('--mx', `${((e.clientX - c.left) / c.width) * 100}%`);
      clay.style.setProperty('--my', `${((e.clientY - c.top) / c.height) * 100}%`);
    }
    if (now === inside) return;
    inside = now;
    if (now) { clay.classList.add('is-on'); radius(Math.max(110, f.width * 0.15)); } else radius(0);
  });
  project.addEventListener('pointerleave', () => { inside = false; radius(0); });
});
