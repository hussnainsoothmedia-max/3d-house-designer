import gsap from 'gsap';

/** Storage can be blocked by privacy settings; then the intro simply plays each time. */
const seenIntro = () => { try { return sessionStorage.getItem('hero-seen') === '1'; } catch { return false; } };
const rememberIntro = () => { try { sessionStorage.setItem('hero-seen', '1'); } catch { /* nothing to do */ } };

/**
 * The studio's argument in three seconds: the house as a line drawing ("Architecture, imagined."),
 * then the finished render is developed across it ("Spaces, designed.").
 */
export function playHero() {
  const hero = document.querySelector<HTMLElement>('[data-hero]');
  if (!hero) return;
  const q = gsap.utils.selector(hero);
  const lines = q('[data-hero-lines]'), media = q('[data-hero-media]'), rows = q('[data-hero-row]'), side = q('[data-hero-side]'), edge = q('[data-hero-edge]');
  // Take over from the CSS safety net.
  gsap.set([...lines, ...rows, ...side], { animation: 'none' });

  gsap.to(q('[data-hero-media] img'), { yPercent: 9, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });

  if (seenIntro() || scrollY > innerHeight * 0.4) {
    gsap.set(lines, { autoAlpha: 0 });
    gsap.fromTo(rows, { yPercent: 115, y: 0 }, { yPercent: 0, stagger: 0.1 });
    gsap.to(side, { autoAlpha: 1, delay: 0.3 });
    return;
  }

  const tl = gsap.timeline({ paused: true, onComplete: () => { gsap.set(lines, { autoAlpha: 0 }); rememberIntro(); } });
  tl.fromTo(q('[data-hero-lines] img'), { opacity: 0 }, { opacity: 1, duration: 0.7, ease: 'none' }, 0)
    .fromTo(rows[0]!, { yPercent: 115, y: 0 }, { yPercent: 0, duration: 1.1 }, 0.1)
    .to(side, { autoAlpha: 1, duration: 0.8 }, 0.7)
    .set(edge, { opacity: 1 }, 1.15)
    .fromTo(lines, { clipPath: 'inset(0% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 100%)', duration: 2, ease: 'power2.inOut' }, 1.15)
    .fromTo(edge, { left: '0%' }, { left: '100%', duration: 2, ease: 'power2.inOut' }, 1.15)
    .fromTo(media[0]!, { scale: 1.05 }, { scale: 1, duration: 3, ease: 'power2.out' }, 1.15)
    .fromTo(rows[1]!, { yPercent: 115, y: 0 }, { yPercent: 0, duration: 1.1 }, 1.7)
    .set(edge, { opacity: 0 }, 3.15);

  const ready = Promise.all(Array.from(hero.querySelectorAll('img'), (i) => i.decode().catch(() => undefined)));
  const patience = new Promise((r) => setTimeout(r, 1600));
  Promise.race([ready, patience]).then(() => tl.play());
}
