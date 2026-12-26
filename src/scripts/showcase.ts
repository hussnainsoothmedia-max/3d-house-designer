import gsap from 'gsap';
import { $$, motionAllowed } from './env';

type Time = 'day' | 'dusk';
const root = document.querySelector<HTMLElement>('[data-showcase]')!;
const tabs = $$<HTMLButtonElement>('[data-tab]', root);
const timeBtns = $$<HTMLButtonElement>('[data-time-btn]', root);
const note = root.querySelector<HTMLElement>('[data-note][aria-live]')!;
const slide = (id: string) => root.querySelector<HTMLElement>(`[data-view="${id}"]`)!;
const layer = (id: string, t: Time) => slide(id).querySelector<HTMLElement>(`[data-time="${t}"]`)!;

let view = tabs[0]!.dataset.tab!;
let time: Time = 'day';
let request = 0;

const preload = (id: string, t: Time) => {
  const img = layer(id, t).querySelector('img')!;
  img.loading = 'eager';
  return img.decode().catch(() => undefined);
};

async function show(nextView: string, nextTime: Time) {
  if (nextView === view && nextTime === time) return;
  const from = { slide: slide(view), layer: layer(view, time) };
  const to = { slide: slide(nextView), layer: layer(nextView, nextTime) };
  const changesView = nextView !== view;
  const id = ++request;
  view = nextView; time = nextTime;

  tabs.forEach((t) => { const on = t.dataset.tab === view; t.setAttribute('aria-selected', String(on)); t.tabIndex = on ? 0 : -1; if (on) note.textContent = t.dataset.note!; });
  timeBtns.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.timeBtn === time)));
  await preload(view, time);
  if (id !== request) return; // a newer choice was made while this image loaded

  const settle = () => {
    $$('[data-view]', root).forEach((s) => { s.hidden = s !== to.slide; s.style.zIndex = ''; });
    $$('[data-time]', to.slide).forEach((l) => { l.hidden = l !== to.layer; l.style.zIndex = ''; });
    gsap.set([to.slide, to.layer, to.layer.querySelector('img')], { clearProps: 'all' });
  };
  gsap.killTweensOf($$('[data-view], [data-time], [data-time] img', root));
  if (!motionAllowed) return settle();

  // Show only the two images involved, then wipe. A new view slides across; dusk falls from the top.
  $$('[data-view]', root).forEach((s) => { s.hidden = s !== to.slide && s !== from.slide; s.style.zIndex = s === to.slide ? '2' : '1'; });
  $$('[data-time]', to.slide).forEach((l) => { l.hidden = l !== to.layer && !(l === from.layer); l.style.zIndex = l === to.layer ? '2' : '1'; });
  const closed = changesView ? 'inset(0% 0% 0% 100%)' : time === 'dusk' ? 'inset(0% 0% 100% 0%)' : 'inset(100% 0% 0% 0%)';
  gsap.timeline({ defaults: { duration: changesView ? 1.1 : 1.3, ease: 'power3.inOut' }, onComplete: settle })
    .fromTo(changesView ? to.slide : to.layer, { clipPath: closed }, { clipPath: 'inset(0% 0% 0% 0%)' }, 0)
    .fromTo(to.layer.querySelector('img'), { scale: changesView ? 1.12 : 1 }, { scale: 1 }, 0);
}

tabs.forEach((tab, i) => {
  const id = tab.dataset.tab!;
  tab.addEventListener('click', () => show(id, time));
  tab.addEventListener('pointerenter', () => preload(id, time));
  tab.addEventListener('keydown', (e) => {
    const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    const target = step ? tabs[(i + step + tabs.length) % tabs.length] : e.key === 'Home' ? tabs[0] : e.key === 'End' ? tabs.at(-1) : undefined;
    if (!target) return;
    e.preventDefault(); target.focus(); show(target.dataset.tab!, time);
  });
});
timeBtns.forEach((b) => {
  b.addEventListener('pointerenter', () => preload(view, b.dataset.timeBtn as Time));
  b.addEventListener('click', () => show(view, b.dataset.timeBtn as Time));
});
