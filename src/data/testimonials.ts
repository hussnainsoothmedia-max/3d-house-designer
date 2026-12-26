/**
 * No real client quotes were supplied, so these are visible placeholders.
 * Replace the text, set `placeholder: false`, and the "Placeholder" tag disappears.
 */
export interface Testimonial { quote: string; name: string; project: string; placeholder: boolean }
export const testimonials: Testimonial[] = [
  { quote: 'A homeowner explains what changed once they could see the house. Two or three sentences, in their own words.', name: 'Client name', project: 'House design', placeholder: true },
  { quote: 'An architect describes how the renders helped a client approve the scheme.', name: 'Client name', project: 'Exterior visualization', placeholder: true },
  { quote: 'A developer talks about working with the studio: communication, deadlines, revisions.', name: 'Client name', project: 'Residential development', placeholder: true },
];
