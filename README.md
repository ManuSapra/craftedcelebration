# Crafted Celebration — Luxury Resort & Adventure Park Near Indore

A production-ready, multi-page static website for **Crafted Celebration**, a 33-acre 5-star luxury resort, adventure park and event destination on AB Road, 5 km from Rau Circle, Indore.

Built with: pure HTML5 + CSS3 + vanilla JavaScript. No build step required. Drop on any static host.

---

## File structure

```
CRAFTED CREATIONS/
│
├── index.html                              ← Home
├── rooms.html                              ← Stay / Accommodations
├── experiences.html                        ← Adventure & Activities
├── celebrations.html                       ← Weddings & Events hub
├── family.html                             ← Family Getaway
├── dining.html                             ← Paheli + Chapter 8
├── gallery.html                            ← Photo gallery
├── contact.html                            ← Contact + booking form
├── 404.html                                ← Branded not-found page
│
├── adventure-park-indore.html              ← SEO LP: Adventure Park in Indore
├── corporate-outing-resort-indore.html     ← SEO LP: Corporate Outing
├── wedding-resort-indore.html              ← SEO LP: Wedding Resort
├── destination-wedding-indore.html         ← SEO LP: Destination Wedding
├── couple-friendly-resort-indore.html      ← SEO LP: Couple-Friendly Resort
├── family-resort-indore.html               ← SEO LP: Family Resort
├── staycation-indore.html                  ← SEO LP: Luxury Staycation
├── 5-star-resort-indore.html               ← SEO LP: 5 Star Resort
├── team-outing-resort-indore.html          ← SEO LP: Team Outing Resort
├── wedding-planner-indore.html             ← SEO LP: Wedding Planner
│
├── robots.txt                              ← Crawler instructions
├── sitemap.xml                             ← XML sitemap (18 URLs)
├── LICENSE                                 ← Brand-owned licence
├── README.md                               ← This file
│
└── assets/
    ├── styles.css                          ← Shared design system (~31 KB)
    └── script.js                           ← Reveal-on-scroll, mobile drawer,
                                              FAQ accordion, form handler
```

**Total: 22 files** (8 main pages + 10 SEO landing pages + 1 home + 1 404 + supporting files + shared assets folder)

---

## Design system

- **Palette:** Forest green (`#182d22`, `#213d2f`), cream (`#f6efde`, `#faf6ec`), brass (`#b08d5b`, `#d4ac6e`)
- **Typography:** Cormorant Garamond (display serif), Inter (body sans), Cinzel (small caps accents)
- **Layout:** Mobile-first responsive, sticky header, mobile drawer, sticky WhatsApp + Call + Book floaters

---

## SEO

Every page includes:

- Unique `<title>`, meta description, canonical URL
- Open Graph + Twitter Card tags
- `lang="en"`, `viewport`, `charset` ✓
- Exactly one `<h1>` per page
- JSON-LD schema markup: Resort, LodgingBusiness, EventVenue, Restaurant, TouristAttraction, AmusementPark, FAQPage, BreadcrumbList, AggregateRating
- Geo tags (`geo.region IN-MP`, `geo.placename Indore`, coordinates 22.6358, 75.7833)

Plus: `sitemap.xml` (18 URLs), `robots.txt`, `max-image-preview:large`.

---

## Real brand content used

- **Address:** Ahead of Toll Plaza, Mumbai-Agra highway, near Rau, Sonway, Indore, Madhya Pradesh 453331
- **Phone:** +91 92015 94249
- **Email:** reservation@craftedcelebration.in, info@craftedcelebration.in
- **Maps:** https://maps.app.goo.gl/eSLQB1GExf8JHZhD6
- **Flagship:** Simcha Island (33-acre adventure park, 60+ activities, 7 banquet halls, 90+ rooms)
- **Wedding packages:** The Love Story (₹11L, 2N/50R) and The Complete Story (₹21L, 2N/100R)
- **Corporate packages:** Silver (₹700–800/pax), Gold (₹950–1,100/pax), Diamond (₹1,200–1,400/pax)
- **Dining:** Paheli Restaurant (100% vegetarian, multi-cuisine), Chapter 8 Bar

All images hot-link to the brand's own CDN at `craftedcelebration.in/wp-content/uploads/`.

---

## Deployment

### Option 1 — Netlify (easiest, recommended for first launch)

1. Go to https://app.netlify.com/drop
2. Drag the entire project folder (or unzipped `cc-site` folder) onto the page
3. Site live in ~10 seconds with a `*.netlify.app` URL
4. Add your custom domain in Netlify dashboard → Domain settings

### Option 2 — Cloudflare Pages

1. Push project to a GitHub repo (see Option 4 below)
2. Connect Cloudflare Pages to the repo
3. Build command: (leave empty) · Build output directory: `/`
4. Add custom domain in Cloudflare Pages settings

### Option 3 — Vercel

```bash
cd "CRAFTED CREATIONS"
npx vercel --prod
```

### Option 4 — GitHub Pages (with auto-deploy)

1. 