# Muhammad Zain — Portfolio Website

A quiet, editorial portfolio with a animated aurora-gradient design with deep indigo base and glass cards, serif
typography and lively motion, glow effects and gradient animation — crafted to feel personal, not templated.

## Pages
- `index.html` — Home (intro, numbered work list, about, stats, contact)
- `graphics.html` — Graphic Design (3 yrs) — branding, social, print, motion
- `video.html` — Video Editing (4+ yrs) — reels & shorts grid
- `photography.html` — Photography (3+ yrs) — wedding, portrait, street, content
- `web.html` — Web Development (2+ yrs) — apnakarobar.org, biobridgeeacademy.com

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

## Backend (optional, for contact form + gallery CMS)
The site also runs with a small Python/Flask backend (`server.py`) and a
SQLite database (`data.db`, auto-created). It adds a working contact form
(messages saved to the database) and an admin panel at `/admin` where you
can read messages and upload gallery photos that appear on the site.

```bash
pip install -r requirements.txt
ADMIN_PASSWORD=your-password python3 server.py   # http://localhost:5000
```

Notes:
- GitHub Pages serves only the static frontend; there the form gracefully
  falls back to WhatsApp. To run the backend publicly, deploy `server.py`
  to a free host (Render/Railway) or connect Supabase/Postgres later.
- `data.db` and uploaded images (`uploads/`) are git-ignored.
- Change the admin password (env var) before any public deployment.
