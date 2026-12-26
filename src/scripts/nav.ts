import { $$ } from './env';

const header = document.querySelector<HTMLElement>('[data-header]')!;
const toggle = header.querySelector<HTMLButtonElement>('[data-menu-toggle]')!;
const label = header.querySelector<HTMLElement>('[data-menu-label]')!;
const menu = header.querySelector<HTMLElement>('[data-menu]')!;
const outside = $$('main, footer');

if (!('solid' in header.dataset)) {
  const onScroll = () => header.classList.toggle('is-solid', scrollY > 48);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}

function setMenu(open: boolean) {
  menu.hidden = !open;
  header.classList.toggle('is-open', open);
  toggle.setAttribute('aria-expanded', String(open));
  label.textContent = open ? 'Close menu' : 'Open menu';
  document.documentElement.style.overflow = open ? 'hidden' : '';
  outside.forEach((el) => (el.inert = open));
}
toggle.addEventListener('click', () => setMenu(menu.hidden));
menu.addEventListener('click', (e) => (e.target as HTMLElement).closest('a') && setMenu(false));
addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && !menu.hidden) { setMenu(false); toggle.focus(); }
});
matchMedia('(min-width: 60.01rem)').addEventListener('change', (e) => e.matches && setMenu(false));

// Mark the section being read. Sections without a nav entry clear the mark.
const sections = $$('[data-section]');
if (sections.length) {
  const links = new Map($$<HTMLAnchorElement>('[data-nav]').map((a) => [a.dataset.nav, a]));
  const io = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      links.forEach((a) => a.removeAttribute('aria-current'));
      links.get((entry.target as HTMLElement).dataset.section)?.setAttribute('aria-current', 'true');
    }
  }, { rootMargin: '-45% 0px -54% 0px' });
  sections.forEach((s) => io.observe(s));
}
