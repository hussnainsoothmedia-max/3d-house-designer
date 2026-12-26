import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { $$, loadAhead } from '../env';

/** One camera, five states. Scrolling develops the house; CSS sticky holds the stage, so nothing jumps. */
export function process() {
  const root = document.querySelector<HTMLElement>('[data-process]');
  if (!root) return;
  loadAhead(root);
  const images = $$('[data-step-img]', root), texts = $$('[data-step-text]', root), buttons = $$<HTMLButtonElement>('[data-rail-btn]', root);
  const fill = root.querySelector('[data-rail-fill]');
  const n = images.length;
  let active = 0;

  const tl = gsap.timeline({ defaults: { ease: 'none' } });
  tl.fromTo(fill, { scaleX: 0 }, { scaleX: 1 / n, duration: 0.45 }, 0);
  for (let i = 1; i < n; i++) {
    const at = i - 0.55;
    tl.fromTo(images[i]!, { clipPath: 'inset(0% 0% 0% 100%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 0.65, ease: 'power1.inOut' }, at)
      .fromTo(fill, { scaleX: i / n }, { scaleX: (i + 1) / n, duration: 0.65, immediateRender: false }, at);
  }
  tl.to({}, { duration: 0.45 });

  function activate(next: number) {
    if (next === active) return;
    gsap.to(texts[active]!, { autoAlpha: 0, y: next > active ? -18 : 18, duration: 0.3, ease: 'power2.in', overwrite: true });
    gsap.fromTo(texts[next]!, { autoAlpha: 0, y: next > active ? 26 : -26 }, { autoAlpha: 1, y: 0, duration: 0.7, delay: 0.22, overwrite: true });
    active = next;
    buttons.forEach((b, i) => (i === next ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current')));
  }
  buttons[0]?.setAttribute('aria-current', 'step');

  const st = ScrollTrigger.create({
    trigger: root, start: 'top top', end: 'bottom bottom', scrub: 0.5, animation: tl,
    onUpdate: (self) => activate(gsap.utils.clamp(0, n - 1, Math.floor(self.progress * tl.duration() + 0.3))),
  });
  buttons.forEach((b, i) => b.addEventListener('click', () => {
    const progress = Math.min(1, (i === 0 ? 0 : i + 0.12) / tl.duration());
    scrollTo({ top: st.start + (st.end - st.start) * progress, behavior: 'smooth' });
  }));
}
