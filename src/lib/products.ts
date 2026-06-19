import type { Product, PriceSection } from '../types/product';

import mr_pen_rose from '../data/products/mr-pen-rose.json';
import pumi_geous_light_pink from '../data/products/pumi-geous-light-pink.json';
import shinok_compact from '../data/products/shinok-compact.json';
import gorilla_grip_pink from '../data/products/gorilla-grip-pink.json';
import fdjasgy_compact from '../data/products/fdjasgy-compact.json';
import roniare_cat_pink from '../data/products/roniare-cat-pink.json';
import totes_pink_bubble from '../data/products/totes-pink-bubble.json';
import viddvoom_duck from '../data/products/viddvoom-duck.json';
import kungfu_cherry_blossom from '../data/products/kungfu-cherry-blossom.json';
import umiriko_automatic from '../data/products/umiriko-automatic.json';
import loudy_floral from '../data/products/loudy-floral.json';
import kaffe_fassett from '../data/products/kaffe-fassett.json';
import totes_very_berry from '../data/products/totes-very-berry.json';
import blunt_metro_candy from '../data/products/blunt-metro-candy.json';
import pasotti_bee from '../data/products/pasotti-bee.json';

const products: Product[] = [
  mr_pen_rose,
  pumi_geous_light_pink,
  shinok_compact,
  gorilla_grip_pink,
  fdjasgy_compact,
  roniare_cat_pink,
  totes_pink_bubble,
  viddvoom_duck,
  kungfu_cherry_blossom,
  umiriko_automatic,
  loudy_floral,
  kaffe_fassett,
  totes_very_berry,
  blunt_metro_candy,
  pasotti_bee,
];

export function getProducts(): Product[] {
  return products;
}

export function getProductsBySection(section: PriceSection): Product[] {
  return products.filter((product) => product.section === section);
}
