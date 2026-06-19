export type PriceSection = 'under-20' | '20-40' | 'splurge';

export interface Product {
  id: string;
  name: string;
  section: PriceSection;
  price: string;
  blurb: string;
  type: string;
  details: string[];
  rating: string;
  image: string;
  amazonUrl: string;
}

export const SECTIONS: { id: PriceSection; title: string; subtitle: string }[] = [
  {
    id: 'under-20',
    title: 'Under $20',
    subtitle: 'Compact picks that prove pink does not need a big budget.',
  },
  {
    id: '20-40',
    title: '$20–$40',
    subtitle: 'The sweet spot — better build, still purse-friendly.',
  },
  {
    id: 'splurge',
    title: 'Splurge',
    subtitle: 'When the forecast calls for something extra.',
  },
];
