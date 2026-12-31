# Muhammad Zain — Portfolio Website

A quiet, editorial portfolio with a animated aurora-gradient design with deep indigo base and glass cards, serif
typography and lively motion, glow effects and gradient animation — crafted to feel personal, not templated.

## Pages
- `index.html` — Home (intro, numbered work list, about, stats, contact)
- `graphics.html` — Graphic Design (3 yrs) — branding, social, print, motion
- `video.html` — Video Editing (4+ yrs) — reels & shorts grid
- `photography.html` — Photography (3+ yrs) — wedding, portrait, street, content
- `web.html` — Web Development (2+ yrs) — apnakarobar.org, biobridgeeacademy.com
- `healthcare.html` \u2014 Healthcare Consultancy (PHC) \u2014 documentation, training, standards guidance

## Contact (already wired in)
- WhatsApp: 0303 9459240 (`https://wa.me/923039459240`)
- Email: melissawmoore70@gmail.com

## Assets
- `assets/zain-portrait.webp` — your portrait (home hero + about)
- `assets/graphic-sample.webp` — your own graphic piece (graphics page)
- `assets/work/g1–g6.webp` — generated design-work visuals
- `assets/work/v1–v6.webp` — generated reel stills
- `assets/work/p1–p6.webp` — generated photography visuals
- `assets/work/w1–w2.webp` — generated website project visuals

## Swapping in your real work
Replace any image file in `assets/work/` with your own photo/video still
(keep the same filename, or update the `src` in the HTML). For real reels,
embed a `<video>` or YouTube/Instagram iframe inside the `.reel` blocks on
`video.html`.

## Colors & fonts
Edit the variables at the top of `css/style.css`:
`--paper`, `--ink`, `--accent`, `--grad` (cyan → violet → pink → orange), `--font-display` (Fraunces serif),
`--font-body` (Inter).

## Preview locally
```bash
cd portfolio
python3 -m http.server 8080
# open http://localhost:8080
```

## Deploy
Upload the whole `portfolio/` folder to any static host (Netlify, Vercel,
GitHub Pages, Hostinger). No build step required.

## Backend — Supabase (contact form + gallery CMS)
Primary public backend is **Supabase** (free): database + photo storage, no
server to run. Full Urdu step-by-step guide: `SUPABASE-SETUP.md`
(1. create free project → 2. run `supabase/schema.sql` in SQL Editor →
3. create admin user in Authentication → 4. paste Project URL + anon key
into `supabase-config.js`). Admin panel: `/admin` (Supabase Auth login).

- Until configured, the site runs in WhatsApp fallback mode (the form
  shows the WhatsApp number and gallery sections stay hidden).
- GitHub Pages serves the static frontend; the browser talks to Supabase
  directly. The anon key is safe to publish because Row Level Security
  (see schema.sql) restricts access — never commit the `service_role` key.
- `server.py` (Python/Flask + SQLite) remains as an alternative local
  backend: `pip install -r requirements.txt` then
  `ADMIN_PASSWORD=your-password python3 server.py` (port 5000).
