/** All scroll and load choreography. Only loaded when the visitor has not asked for reduced motion. */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { SplitText } from 'gsap/SplitText';
import { playHero } from './hero';
import { reveals } from './reveals';
import { process } from './process';

gsap.registerPlugin(ScrollTrigger, SplitText);
gsap.defaults({ ease: 'power3.out', duration: 1 });
ScrollTrigger.config({ ignoreMobileResize: true });

// Everything created inside is reverted together if the visitor switches reduced motion on mid-visit.
const mm = gsap.matchMedia();
mm.add('(prefers-reduced-motion: no-preference)', () => {
  playHero();
  reveals();
  process();
});
matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change', (e) => {
  if (e.matches) { mm.revert(); document.documentElement.classList.remove('motion'); }
});
document.fonts.ready.then(() => ScrollTrigger.refresh());
