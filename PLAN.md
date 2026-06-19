# Pink Umbrella — Build Plan

## Goal
A minimalist, modern curated shop for exclusively pink umbrellas. Visitors browse a single scrollable page and buy via direct Amazon.com links. No affiliate program, no analytics, no on-site checkout.

## Stack
- **Framework:** Astro (static)
- **Content:** JSON product files in `src/data/products/`
- **Hosting:** Vercel (`*.vercel.app`)
- **Marketplace:** Amazon.com (US) only

## Pages
1. **Home** — hero + price-tier product sections + footer
2. **Privacy** — minimal privacy policy (no analytics)
3. **Terms** — terms of use + Amazon link disclaimer

## Product JSON schema
Each file in `src/data/products/`:

```json
{
  "id": "repel-compact",
  "name": "Repel Windproof Travel Umbrella",
  "section": "20-40",
  "price": "$27",
  "blurb": "Your editorial 1-2 sentence take.",
  "type": "Compact",
  "details": ["Auto-open", "Windproof", "11.5\" folded"],
  "rating": "4.5★ on Amazon",
  "image": "https://m.media-amazon.com/images/...",
  "amazonUrl": "https://www.amazon.com/dp/ASIN"
}
```

**Section values:** `under-20` | `20-40` | `splurge`

## Home page structure
1. Header — wordmark "Pink Umbrella"
2. Hero — witty headline, subline, scroll cue
3. Section: **Under $20**
4. Section: **$20–$40**
5. Section: **Splurge**
6. Footer — legal links, Amazon disclaimer

## Product card contents
- Image
- Name
- Price (manual)
- Editorial blurb
- Type + detail tags
- Rating note
- "Buy on Amazon" button (new tab)

## Design tokens
- Background: blush off-white (`#FBF7F6`)
- Text: warm charcoal (`#2C2825`)
- Accent: soft rose (`#D4849A`)
- Heading font: serif (Fraunces or Lora)
- Body font: sans (DM Sans or similar)
- Generous whitespace, no filters/search

## Launch checklist (your curation)
- [ ] Pick 15–25 pink umbrellas on Amazon.com
- [ ] Copy ASIN URLs into product JSON files
- [ ] Add Amazon image URLs and manual prices
- [ ] Write editorial blurbs and assign price tiers
- [ ] Review all links open correct listings
- [ ] Deploy to Vercel

## Build steps
1. `npm create astro@latest` — minimal template, TypeScript
2. Product loader utility + types
3. Base layout + global CSS
4. Home page with sections
5. Legal pages
6. 2–3 example products
7. `npm run build` verify
8. README with curation guide
