// @ts-check
import { defineConfig, fontProviders } from 'astro/config';
import sitemap from '@astrojs/sitemap';

const jost = './node_modules/@fontsource-variable/jost/files/jost-latin-wght-normal.woff2';
const hanken = './node_modules/@fontsource-variable/hanken-grotesk/files/hanken-grotesk-latin-wght-normal.woff2';

export default defineConfig({
  // Replace with the live domain: canonicals, Open Graph URLs, the sitemap and robots.txt all read it.
  site: process.env.SITE_URL ?? 'https://groundline.example',
  trailingSlash: 'always',
  integrations: [sitemap()],
  build: { inlineStylesheets: 'auto' },
  image: {
    service: {
      entrypoint: 'astro/assets/services/sharp',
      config: { avif: { quality: 58, effort: 4 }, webp: { quality: 76, effort: 5 } },
    },
  },
  fonts: [
    {
      provider: fontProviders.local(),
      name: 'Jost',
      cssVariable: '--font-jost',
      fallbacks: ['Futura', 'Century Gothic', 'sans-serif'],
      options: { variants: [{ src: [jost], weight: '100 900', style: 'normal' }] },
    },
    {
      provider: fontProviders.local(),
      name: 'Hanken Grotesk',
      cssVariable: '--font-hanken',
      fallbacks: ['Helvetica Neue', 'Arial', 'sans-serif'],
      options: { variants: [{ src: [hanken], weight: '100 900', style: 'normal' }] },
    },
  ],
});
