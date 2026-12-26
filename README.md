# Groundline: 3D house design studio website

Astro 7, TypeScript, GSAP, plain CSS with design tokens. Static output, so it runs on any host.

## Run it

Needs Node 22.23.4 or newer.

```bash
npm install
```

```bash
npm run dev
```

`npm run check` type-checks the project and `npm run build` writes the site to `dist/`. The first build takes a few minutes because it creates AVIF and WebP versions of every render. Later builds reuse them.

## Before you go live

1. **Studio details.** Name, email, phone, location and social links are in `src/config/site.ts`. "Groundline" and `hello@groundline.example` are placeholders. Empty fields stay hidden.
2. **Domain.** Copy `.env.example` to `.env` and set `SITE_URL`. Canonical links, the sitemap and social previews use it.
3. **Inquiry form.** Set `PUBLIC_INQUIRY_ENDPOINT` to a URL that accepts a JSON POST, such as an n8n Webhook node or Formspree. Until then the form opens the visitor's email app with the message filled in.
4. **Testimonials.** `src/data/testimonials.ts` holds labeled placeholders. Add real quotes and set `placeholder: false`, or set `showTestimonials: false` in `src/config/site.ts`.
5. **FAQ and services.** Check that `src/data/faq.ts` and `src/data/services.ts` match how you really work.

### Form endpoint

The form sends:

```json
{ "name": "", "email": "", "type": "", "location": "", "message": "", "page": "", "sentAt": "" }
```

The endpoint must answer with a 2xx status and allow your domain through CORS. In n8n, set **Allowed Origins (CORS)** on the Webhook node. The URL is visible in the page source, so validate and rate-limit on the server too. The form's hidden field and time check only stop simple bots.

## Where things are

| Path | Contents |
|---|---|
| `src/content/projects/*.md` | One file per project. Add a file and its page, gallery card and links appear. |
| `src/data/` | Services, process steps, FAQ, showcase views, reasons, testimonials |
| `src/components/sections/` | Homepage sections, in page order in `src/pages/index.astro` |
| `src/scripts/` | Interactions. `motion/` holds the GSAP work and is skipped for visitors who prefer reduced motion. |
| `src/styles/global.css` | Color, type and spacing tokens |
| `src/assets/renders/` | Source images |
| `studio-renders/` | Blender source for every image, plus asset credits |

The gallery layout in `Projects.astro` has six slots and repeats after that.

## About the projects

All six projects are concept studies made for this site, and the site says so. Replace them with your own work as you finish it.
