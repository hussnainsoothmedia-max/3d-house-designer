import type { ImageMetadata } from 'astro';
import frontDay from '~/assets/renders/lw-front-day.webp';
import frontDusk from '~/assets/renders/lw-front-dusk.webp';
import rearDay from '~/assets/renders/lw-rear-day.webp';
import rearDusk from '~/assets/renders/lw-rear-dusk.webp';
import sideDay from '~/assets/renders/lw-side-day.webp';
import sideDusk from '~/assets/renders/lw-side-dusk.webp';
import aerialDay from '~/assets/renders/lw-aerial-day.webp';
import aerialDusk from '~/assets/renders/lw-aerial-dusk.webp';
import interiorDay from '~/assets/renders/lw-interior-day.webp';
import interiorDusk from '~/assets/renders/lw-interior-dusk.webp';

export interface View { id: string; label: string; note: string; day: ImageMetadata; dusk: ImageMetadata; alt: string }

export const views: View[] = [
  { id: 'front', label: 'Front', note: 'The view from the garden. Checks proportion, and how far the upper floor can reach over the entrance.', day: frontDay, dusk: frontDusk, alt: 'Front of Long Water House with its floating upper floor, pool and terrace' },
  { id: 'rear', label: 'Rear', note: 'The private side. Timber cladding wraps the bedrooms and the living room opens to a second terrace.', day: rearDay, dusk: rearDusk, alt: 'Rear of Long Water House with timber cladding and a dining terrace' },
  { id: 'side', label: 'Side', note: 'Seen square on. Shows the depth of the roof overhang that keeps summer sun off the glass.', day: sideDay, dusk: sideDusk, alt: 'Side elevation of Long Water House with a glazed living room under a deep roof' },
  { id: 'aerial', label: 'Aerial', note: 'The whole plot at once: approach path, pool, roof terrace and the solar array on the upper roof.', day: aerialDay, dusk: aerialDusk, alt: 'Aerial view of Long Water House, its pool, roof terrace and garden' },
  { id: 'interior', label: 'Interior', note: 'From the back of the living room towards the water. Tests furniture, sightlines and the fireplace wall.', day: interiorDay, dusk: interiorDusk, alt: 'Living room of Long Water House looking over the pool, with a concrete fireplace wall' },
];
