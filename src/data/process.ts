import type { ImageMetadata } from 'astro';
import plot from '~/assets/renders/lw-plot.webp';
import mass from '~/assets/renders/lw-mass.webp';
import clay from '~/assets/renders/lw-clay.webp';
import day from '~/assets/renders/lw-front-day.webp';
import dusk from '~/assets/renders/lw-front-dusk.webp';

export interface Step { title: string; short: string; text: string; image: ImageMetadata; alt: string }

export const steps: Step[] = [
  { title: 'Discovery and requirements', short: 'Discovery', text: 'We start with your plot, your budget and how you live. You leave with a written brief: rooms, heights, orientation, and what matters most.', image: plot, alt: 'Line drawing of an empty plot with the footprint and height poles of a future house' },
  { title: 'Concept development', short: 'Concept', text: 'Plain volumes, no materials. This is where we decide how the house sits, where it overhangs and what it looks at. Big changes are cheap here.', image: mass, alt: 'Plain white massing model of the same house' },
  { title: '3D modeling', short: 'Modeling', text: 'The chosen concept becomes an exact model: wall thicknesses, window frames, stairs, screens. You review it in clay, so form is judged on its own.', image: clay, alt: 'Detailed clay model of the same house with windows, screens and furniture' },
  { title: 'Rendering and visualization', short: 'Rendering', text: 'Concrete, timber, glass, planting and the right sun for your latitude. We send drafts first and refine them with your notes.', image: day, alt: 'The same house rendered in daylight with concrete, timber and a pool' },
  { title: 'Final delivery', short: 'Delivery', text: 'You receive the finished images in print and web sizes, plus the agreed project files. Everything is named, organized and yours to use.', image: dusk, alt: 'The finished render of the same house at dusk with warm light inside' },
];
