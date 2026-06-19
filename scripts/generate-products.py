#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data" / "products"

PRODUCTS = [
    {
        "file": "mr-pen-rose",
        "id": "mr-pen-rose",
        "name": "Mr. Pen Windproof Travel Umbrella, Rosé Whisper",
        "section": "under-20",
        "price": "$10",
        "blurb": "Soft rosé pink in a no-frills automatic compact. Small enough for any bag, pink enough to matter.",
        "type": "Compact",
        "details": ["Auto open/close", "Windproof", "11\" folded"],
        "rating": "4.4★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/61mnr1-pcqL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0DDH4BLXT",
    },
    {
        "file": "pumi-geous-light-pink",
        "id": "pumi-geous-light-pink",
        "name": "Pumi-geous Automatic Travel Umbrella, Light Pink",
        "section": "under-20",
        "price": "$12",
        "blurb": "A pale pink automatic with a wooden-handle option that feels nicer than the price tag suggests.",
        "type": "Compact",
        "details": ["Auto open/close", "UV blocking", "Windproof"],
        "rating": "4.4★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/615ADz1qYIL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0CGHBFZQ7",
    },
    {
        "file": "shinok-compact",
        "id": "shinok-compact",
        "name": "Shinok Compact Folding Travel Umbrella",
        "section": "under-20",
        "price": "$12",
        "blurb": "Lightweight pink parasol that doubles as a rain umbrella. Folds to 11 inches and blocks 95% of UV rays.",
        "type": "Compact",
        "details": ["Auto open/close", "UV protection", "Fiberglass ribs"],
        "rating": "4.5★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/61cS1TXeiWL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B07R6Q3Z2L",
    },
    {
        "file": "gorilla-grip-pink",
        "id": "gorilla-grip-pink",
        "name": "GORILLA GRIP Compact Travel Umbrella, Pink",
        "section": "under-20",
        "price": "$14",
        "blurb": "Tear-resistant canopy, one-click open, and a pink finish that holds up to daily commutes.",
        "type": "Compact",
        "details": ["One-click open", "Wind-resistant", "Under 1 lb"],
        "rating": "4.5★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/618TnWL2UIL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0BXQWJT73",
    },
    {
        "file": "fdjasgy-compact",
        "id": "fdjasgy-compact",
        "name": "FDJASGY UV Compact Travel Umbrella",
        "section": "under-20",
        "price": "$19",
        "blurb": "A no-nonsense compact that blocks UV and folds down to 11.5 inches. Pink, practical, and easy to toss in any bag.",
        "type": "Compact",
        "details": ["Auto open/close", "UV protection", "11.5\" folded"],
        "rating": "4.4★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/51RWjGmW-VL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B082TT73LZ",
    },
    {
        "file": "roniare-cat-pink",
        "id": "roniare-cat-pink",
        "name": "RONIARE Kids Clear Bubble Umbrella, Cat Pink",
        "section": "under-20",
        "price": "$20",
        "blurb": "A transparent dome with pink cat accents — playful enough for kids, cute enough for anyone who owns it unironically.",
        "type": "Bubble",
        "details": ["Clear dome", "Pinch-proof", "Cat Pink"],
        "rating": "4.5★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/81x8ABvh+mL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0BTMJLRK2",
    },
    {
        "file": "totes-pink-bubble",
        "id": "totes-pink-bubble",
        "name": "totes Bubble Umbrella, Pink",
        "section": "20-40",
        "price": "$23",
        "blurb": "Classic dome bubble in solid pink. See-through enough to navigate busy sidewalks, pink enough to make a point.",
        "type": "Bubble",
        "details": ["Dome canopy", "Auto open", "Windproof"],
        "rating": "4.6★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/71Yz52mmy+L._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B017Y0YKMC",
    },
    {
        "file": "viddvoom-duck",
        "id": "viddvoom-duck",
        "name": "ViddVoom Duck Handle Travel Umbrella",
        "section": "20-40",
        "price": "$22",
        "blurb": "For when you want your umbrella to have a personality. Handmade wooden duck handle, auto-pink canopy, and enough whimsy to brighten any downpour.",
        "type": "Compact",
        "details": ["Duck handle", "Auto open", "17.3\" folded"],
        "rating": "4.5★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/615FdxjRAqL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0D3QGQ7BS",
    },
    {
        "file": "kungfu-cherry-blossom",
        "id": "kungfu-cherry-blossom",
        "name": "Kung Fu Smith Pink Cherry Blossom Bubble Umbrella",
        "section": "20-40",
        "price": "$25",
        "blurb": "Clear dome printed with cherry blossoms and trimmed in pink. Auto-open, J-handle, and unapologetically floral.",
        "type": "Bubble",
        "details": ["Cherry blossom print", "Auto open", "J-handle"],
        "rating": "4.4★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/61HVhgi6cXS._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B017GYAHO6",
    },
    {
        "file": "umiriko-automatic",
        "id": "umiriko-automatic",
        "name": "UMIRIKO Automatic Windproof Umbrella",
        "section": "20-40",
        "price": "$30",
        "blurb": "Lightweight, wind-resistant, and unapologetically pink. A solid everyday umbrella that does not take itself too seriously.",
        "type": "Compact",
        "details": ["Auto open", "Windproof", "UV protection"],
        "rating": "5.0★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/71E+MsOmkEL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0DFVXT3C5",
    },
    {
        "file": "loudy-floral",
        "id": "loudy-floral",
        "name": "Loudy ZDZ Double-Sided Floral Travel Umbrella",
        "section": "20-40",
        "price": "$30",
        "blurb": "Oil-painting florals on a pink canopy, with a matching carry bag. Dual-use for rain and sun at UPF 50+.",
        "type": "Compact",
        "details": ["Double-sided print", "UPF 50+", "Includes bag"],
        "rating": "4.0★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/51lrJBxEHNL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0CCW4BWZP",
    },
    {
        "file": "kaffe-fassett",
        "id": "kaffe-fassett",
        "name": "Kaffe Fassett Umbrella, Magenta Notion",
        "section": "20-40",
        "price": "$34",
        "blurb": "Row Flowers on top, shiny magenta underneath. A quilter's umbrella that happens to be thoroughly pink.",
        "type": "Compact",
        "details": ["Floral print", "Magenta interior", "Auto open"],
        "rating": "5.0★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/51J-g0bXMAL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0C2DHWNT8",
    },
    {
        "file": "totes-very-berry",
        "id": "totes-very-berry",
        "name": "totes Adult Bubble Umbrella, Very Berry",
        "section": "20-40",
        "price": "$34",
        "blurb": "A grown-up bubble dome in deep berry pink. Clear enough to see where you're going, bold enough to be seen.",
        "type": "Bubble",
        "details": ["Dome canopy", "Lightweight", "Auto open"],
        "rating": "4.6★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/61F6D4QCByL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B09SS3FZ6G",
    },
    {
        "file": "blunt-metro-candy",
        "id": "blunt-metro-candy",
        "name": "BLUNT Metro Windproof Travel Umbrella, Candy",
        "section": "splurge",
        "price": "$124",
        "blurb": "Engineered in New Zealand with patented blunt tips and a 360° spinning canopy. Candy pink for people who take rain seriously.",
        "type": "Compact",
        "details": ["Wind-tested", "Auto open", "39\" canopy"],
        "rating": "4.3★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/61UD1vQDtdL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0GNTRQSG6",
    },
    {
        "file": "pasotti-bee",
        "id": "pasotti-bee",
        "name": "Pasotti Luxury Bee Umbrella",
        "section": "splurge",
        "price": "$580",
        "blurb": "Handmade in Italy with a Swarovski bee handle and pink canopy. The umbrella equivalent of a little black dress — except pink.",
        "type": "Stick",
        "details": ["Made in Italy", "Swarovski detail", "Auto open"],
        "rating": "4.4★ on Amazon",
        "image": "https://m.media-amazon.com/images/I/61gJ1YAxGZL._AC_SX679_.jpg",
        "amazonUrl": "https://www.amazon.com/dp/B0869K29H8",
    },
]

for product in PRODUCTS:
    path = DATA / f"{product['file']}.json"
    payload = {k: v for k, v in product.items() if k != "file"}
    path.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Wrote {path.name}")

imports = []
registry = []
for product in PRODUCTS:
    var = product["file"].replace("-", "_")
    imports.append(f"import {var} from '../data/products/{product['file']}.json';")
    registry.append(f"  {var},")

products_ts = ROOT / "src" / "lib" / "products.ts"
products_ts.write_text(
    """import type { Product, PriceSection } from '../types/product';

"""
    + "\n".join(imports)
    + """

const products: Product[] = [
"""
    + "\n".join(registry)
    + """
];

export function getProducts(): Product[] {
  return products;
}

export function getProductsBySection(section: PriceSection): Product[] {
  return products.filter((product) => product.section === section);
}
"""
)

print(f"Wrote {products_ts}")
print(f"Total products: {len(PRODUCTS)}")
