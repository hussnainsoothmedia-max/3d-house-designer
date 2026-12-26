/**
 * Everything about the studio lives here. Change it once, the whole site follows.
 * Values marked PLACEHOLDER must be replaced before launch.
 */
interface Site {
  name: string; descriptor: string; title: string; description: string;
  email: string; phone: string; location: string;
  socials: { label: string; url: string }[];
  showTestimonials: boolean;
}

export const site: Site = {
  name: 'Groundline', // PLACEHOLDER studio name
  descriptor: '3D house design and architectural visualization',
  title: 'Groundline | 3D house design and architectural visualization',
  description:
    'Groundline designs houses in 3D and renders them before they are built. Exteriors, interiors and full house concepts for homeowners, architects and developers.',
  email: 'hello@groundline.example', // PLACEHOLDER
  phone: '', // e.g. '+92 300 0000000'. Hidden while empty.
  location: '', // e.g. 'Lahore, Pakistan'. Hidden while empty.
  /** Only entries with a URL are shown, so there are never dead links in the footer. */
  socials: [
    { label: 'Instagram', url: '' },
    { label: 'Behance', url: '' },
    { label: 'LinkedIn', url: '' },
  ],
  /** Switch off to hide the section until real client quotes exist. */
  showTestimonials: true,
};

export const nav = [
  { label: 'Home', href: '/', section: 'home' },
  { label: 'About', href: '/#about', section: 'about' },
  { label: 'Projects', href: '/#projects', section: 'projects' },
  { label: 'Services', href: '/#services', section: 'services' },
  { label: 'Process', href: '/#process', section: 'process' },
  { label: 'Contact', href: '/contact/', section: 'contact' },
] as const;

export const cta = { label: 'Start your project', href: '/contact/' } as const;
