import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const projects = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/projects' }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      order: z.number(),
      category: z.string(),
      style: z.string(),
      setting: z.string(),
      year: z.number(),
      /** Be honest about what each project is: "Concept study" or "Client commission". */
      status: z.string(),
      summary: z.string(),
      cover: image(),
      coverAlt: z.string(),
      /** Clay model rendered from the same camera as the cover. */
      model: image(),
      materials: z.array(z.object({ name: z.string(), use: z.string() })),
      gallery: z.array(z.object({ src: image(), alt: z.string(), caption: z.string() })),
      /** Frames the cover inside portrait or panoramic crops. */
      focus: z.string().default('50% 50%'),
    }),
});

export const collections = { projects };
