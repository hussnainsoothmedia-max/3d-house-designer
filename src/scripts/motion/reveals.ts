import gsap from 'gsap';
import { SplitText } from 'gsap/SplitText';
import { $$ } from '../env';

/** Anything already on screen at load stays put: no flashes, no late layout. */
const below = (el: Element) => el.getBoundingClientRect().top > innerHeight * 0.9;

export function reveals() {
  $$('[data-split]').filter(below).forEach((el) => {
    SplitText.create(el, {
      type: 'lines', mask: 'lines', autoSplit: true, linesClass: 'line',
      aria: 'none', // whole lines stay readable text, so no aria-label is needed
      onSplit: (s) => gsap.from(s.lines, { yPercent: 110, duration: 1.1, stagger: 0.09, scrollTrigger: { trigger: el, start: 'top 86%', once: true } }),
    });
  });

  $$('[data-mask]').filter(below).forEach((el) =>
    gsap.fromTo(el, { clipPath: 'inset(0% 0% 100% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.4, ease: 'power3.inOut', clearProps: 'clipPath', scrollTrigger: { trigger: el, start: 'top 88%', once: true } }));

  $$('[data-parallax]').forEach((el) =>
    gsap.fromTo(el, { yPercent: -3.6 }, { yPercent: 3.6, ease: 'none', scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } }));

  $$('[data-fade]').filter(below).forEach((el) =>
    gsap.from(el, { autoAlpha: 0, y: 24, duration: 0.9, scrollTrigger: { trigger: el, start: 'top 90%', once: true } }));

  // The elevation is drawn left to right along the ground line, in the order an architect would.
  const sheet = document.querySelector('[data-elevation]');
  if (sheet) {
    gsap.timeline({ scrollTrigger: { trigger: sheet, start: 'top 92%', end: 'bottom 72%', scrub: 0.6 } })
      .fromTo('[data-ground]', { scaleX: 0 }, { scaleX: 1, ease: 'none', duration: 1 }, 0)
      .fromTo(sheet, { clipPath: 'inset(0% 100% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', ease: 'none', duration: 0.95 }, 0.05);
  }

  const notes = $$('[data-notes] li');
  if (notes.length) gsap.from(notes, { autoAlpha: 0, duration: 0.6, stagger: 0.18, scrollTrigger: { trigger: '[data-notes]', start: 'top 35%', once: true } });
}
