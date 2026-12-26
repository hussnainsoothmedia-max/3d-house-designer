import type { ImageMetadata } from 'astro';
import exterior from '~/assets/renders/salt-b.webp';
import interior from '~/assets/renders/room-b.webp';
import design from '~/assets/renders/lw-rear-day.webp';
import visualization from '~/assets/renders/pavilion-d.webp';
import concepts from '~/assets/renders/court-b.webp';
import photoreal from '~/assets/renders/gables-d.webp';

export interface Service { title: string; text: string; image: ImageMetadata; alt: string }

export const services: Service[] = [
  { title: '3D exterior rendering', text: 'See the house on its plot, in its real light, before a single trench is dug. Useful for approvals, sales and your own peace of mind.', image: exterior, alt: 'White two-story house with a long garden wall, pool and olive trees in hard sunlight' },
  { title: '3D interior visualization', text: 'Walk the room before you order the stone. We test furniture layouts, finishes and lighting while changing them is still free.', image: interior, alt: 'Living room with linen sofa, oak beams and a double-height window onto trees' },
  { title: 'Modern house design', text: 'A full concept from your brief and plot: layout, massing, facade and materials, developed in 3D from the first week.', image: design, alt: 'Rear of a modern concrete and timber house with a terrace and glazed living room' },
  { title: 'Architectural visualization', text: 'You have the drawings. We turn plans, sections and CAD files into images your client or planning officer understands at a glance.', image: visualization, alt: 'Glass pavilion with an oak ceiling standing over still water at blue hour' },
  { title: 'Residential concepts', text: 'Two or three clear directions for the same site, compared side by side, so you choose with your eyes and not from a floor plan.', image: concepts, alt: 'Low brick house wrapped around a gravel courtyard with a single tree' },
  { title: 'Photorealistic rendering', text: 'Final images with true material scale, measured light and planting that belongs to the place. Ready for brochures, billboards and listings.', image: photoreal, alt: 'Two black timber barns joined by a glass link in morning mist' },
];
