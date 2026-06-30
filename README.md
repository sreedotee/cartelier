# Cartelier Experiences — Full Site

The complete site the brand primer specifies: quiet-luxury, navy + greys,
Cinzel / Open Sans, *The Journey is You*, consultation-led (no "book now"),
mobile-first. Self-contained and fast — no frameworks.

## Run
Open `index.html`, or serve locally:
```
python -m http.server 8000
```

## Pages (11)
- `index.html` — homepage spine (Hero → Who We Are → Journeys Around You → Compass → The Cartelier Standard → Reflections → The Cartelier Way → Network → Connect → Footer).
- `who-we-are.html` — philosophy + four anchors + the Cartelier Compass.
- `founders-note.html` — Varun's note (editorial column).
- `the-cartelier-way.html` — the seven-step process, in full.
- **Offering pages (one shared template):** `personal-journeys.html`, `signature-milestones.html`, `the-inner-circle.html`, `the-live-pursuit.html` — each with hero, "how we shape" grid, journey worlds / signature settings, trust strip, and its own inquiry form.
- **Utility:** `faq.html`, `privacy-and-discretion.html`, `policies.html`.

## Assets
- `styles.css` — core design system (palette, type, rhythm, homepage components).
- `pages.css` — inner-page components (sub-hero, shape grid, journey worlds, signature settings, trust strips, live calendar, featured pursuits, nav dropdown).
- `main.js` — nav transparency→solid, mobile drawer, scroll reveals, stat count-up, multi-form handling.
- `build.py` — **static generator.** All sub-pages are generated from here so the nav/footer/components stay consistent. Edit content in `build.py`, then run `python build.py` to rebuild. (`index.html` is hand-maintained.)

## Notes for the team / build hand-off
- **Photography:** imagery is rendered as cinematic CSS panels (`.cine` classes). Each is a marked slot — drop the real cinematic photography in by giving each `.cine--*` a `background-image` (or swap for `<img>`/`<video>` in the hero reel). Per the primer: no tourist/cliché stock.
- **Fonts:** Cinzel + Open Sans are loaded from Google Fonts. `Allura` stands in for the licensed **Amsterdam Three** script (used only for the single "The Journey is You" signature). Swap in the real font file when licensed.
- **Forms:** the inquiry + newsletter forms are front-end only. Wire `#intentForm` to the CRM/endpoint at build. WhatsApp links (`wa.me/`) need the real number.
- **Offering pages:** the four "Journeys Around You" cards link to `#connect` as placeholders — they map to the four offering pages (one shared template) detailed in the primer.
- Respects `prefers-reduced-motion`. No heavy libraries; everything is vanilla.
