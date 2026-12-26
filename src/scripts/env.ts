/** Decided once per page load, in step with the `motion` class set in the document head. */
export const motionAllowed = document.documentElement.classList.contains('motion');
export const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;
export const $$ = <T extends HTMLElement>(sel: string, root: ParentNode = document) => Array.from(root.querySelectorAll<T>(sel));
/**
 * An image behind a closed clip path does not count as visible, so lazy loading would only start once its reveal is running.
 * This loads a section's images when the section is one screen away. Images that are not rendered at all are left alone.
 */
export function loadAhead(section: Element) {
  const io = new IntersectionObserver(([entry]) => {
    if (!entry?.isIntersecting) return;
    io.disconnect();
    $$<HTMLImageElement>('img', section).forEach((img) => { if (img.getClientRects().length) img.loading = 'eager'; });
  }, { rootMargin: '100% 0px' });
  io.observe(section);
}
