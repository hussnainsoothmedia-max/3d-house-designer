import './nav';
import { motionAllowed } from './env';

const has = (sel: string) => document.querySelector(sel) !== null;

// Interactions work with or without motion. Each module is only loaded where its markup exists.
if (has('[data-showcase]')) import('./showcase');
if (has('[data-services]')) import('./services');
if (has('[data-voices]')) import('./voices');
if (has('[data-project]')) import('./clay');
if (has('[data-compare]')) import('./compare');
if (has('[data-inquiry]')) import('./inquiry');
// If the motion bundle cannot load, drop the class that holds its starting states and show the static layout.
if (motionAllowed) import('./motion').catch(() => document.documentElement.classList.remove('motion'));
