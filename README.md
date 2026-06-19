# Pink Umbrella

A minimalist curated shop for exclusively pink umbrellas. Visitors browse a single scrollable page and buy via direct Amazon.com links.

## Quick start

```bash
npm install
npm run dev
```

Open [http://localhost:4321](http://localhost:4321).

## Deploy to Vercel

1. Push this repo to GitHub.
2. Import the project at [vercel.com](https://vercel.com).
3. Vercel auto-detects Astro — no extra config needed.
4. Your site will be live at `your-project.vercel.app`.

## Add products

Each product is a JSON file in `src/data/products/`. Copy an existing file, rename it, and fill in the fields:

| Field | Description |
|-------|-------------|
| `id` | Unique slug, e.g. `repel-compact` |
| `name` | Product title |
| `section` | `under-20`, `20-40`, or `splurge` |
| `price` | Manual price note, e.g. `"$24"` |
| `blurb` | Your 1–2 sentence editorial take |
| `type` | Umbrella type, e.g. `Compact`, `Bubble`, `Golf` |
| `details` | Array of feature tags |
| `rating` | e.g. `"4.5★ on Amazon"` |
| `image` | Amazon product image URL |
| `amazonUrl` | `https://www.amazon.com/dp/ASIN` |

Then import the new file in `src/lib/products.ts` and add it to the `products` array.

## Curation checklist

- [ ] Pick 15–25 pink umbrellas on [Amazon.com](https://www.amazon.com)
- [ ] Create a JSON file for each product
- [ ] Register each file in `src/lib/products.ts`
- [ ] Verify every Buy link opens the correct listing
- [ ] Confirm images load (use image URL from the Amazon listing)
- [ ] Assign each product to a price tier section
- [ ] Deploy to Vercel

## Project structure

```
src/
  components/     # Header, Hero, ProductCard, etc.
  data/products/  # One JSON file per umbrella
  layouts/        # Base HTML layout
  lib/            # Product loader
  pages/          # Home, Privacy, Terms
  styles/         # Global CSS tokens
```

See [PLAN.md](./PLAN.md) for the full design decisions.
