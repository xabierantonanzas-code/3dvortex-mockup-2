# 3D Vortex — Mockup 2 (Vizio-style)

Second landing-page mockup for 3dvortex.ch, built from the Claude-design handoff
(`design_handoff_3dvortex_homepage`) referencing vizio3.com — editorial single page,
Instrument Serif display type, gallery clusters, interactive 360° tour.

## Structure
- `index.html` — page shell + all CSS
- `app.js` — compiled React app (source JSX was compiled with Babel; no build step needed to run)
- `assets/` — optimized project images (stills ~2000px JPEG q85, panos 4096×2048 equirect)
- `vendor/` — self-hosted React 18.3.1, Pannellum 2.5.6 (no CDN dependency)
- `fonts/` — self-hosted Instrument Serif, Inter, JetBrains Mono (latin subsets)

## Features
- Dark theme, monochrome accent, headline "Every pixel, intentional." (the saved design defaults —
  press **T** on desktop to open the live Tweaks panel: theme / accent / headline / stats / tour)
- 360° tour (7 scenes: Silserkugeln ice arena ×3, Residence 01 interiors ×4)
- Fullscreen 360° overlay; on phones a **Motion** button uses the gyroscope
  (iOS asks permission on first tap; requires HTTPS)
- Lightbox with keyboard navigation, mobile burger menu, responsive to 360px

## Deploy
Same flow as mockup-1: upload the folder contents to a GitHub repo (drag & drop the
folders into GitHub's web uploader keeps subfolders) → import in Vercel. Everything is
static and self-contained; no build step.

## Known gaps before a real launch
- Contact form is front-end only (does not send anything yet)
- EN·DE toggle is visual only — no German copy
- Social / legal links are placeholders
- Wettbewerb imagery (KiGa Kreuzgut, Silserkugeln): confirm publication rights with Fuchs Architekten
