# Revolte website 4.0

Static, multi-page marketing site for revolte.ai. No build step: open `index.html` in a browser or serve the folder with any static server (`python3 -m http.server`).

## Layout
- `index.html` – homepage
- `css/home.css` – homepage and shared styles (fonts embedded)
- `css/mobile.css` – phone layout (max-width 760px)
- `css/inner.css` + `js/inner.js` – inner pages, system v3 (x- prefix). A page opts in with `css:` in its `src/` header; pages not yet moved keep `page.css`, `parts.css`, `look.css`
- `src/*.html` + `tools/build_pages.py` – inner page sources and the build that adds the shared header and footer
- `js/home.js` – homepage interactions (GSAP + ScrollTrigger)
- `js/mobile.js` – phone-only behaviours, including the menu shared by every page
- `js/vendor/` – GSAP 3.15.1 and ScrollTrigger

## Content rules
- Page copy comes from the approved page artifacts. Their internal "notes" tabs are for approval only and never ship on the site.
- Claims must match the Directory Listing Master Kit (only stat: up to 8x faster release cycles).
- Customer logos beyond Fiserv, Kaseya, DCB Bank, Mohawk and Lucid are placeholders to replace before launch.

## Inner pages (v4)

- `tools/import_artifacts.py <dir>` imports the eight v2 page artifacts into `src/*.html` (notes and flags are dropped; SEO title and meta come from the SEO note) and writes each group's component CSS to `css/parts-<group>.css` (classes prefixed `a-`, scoped under `.ax`, page rules under `.ax:where(#p-<id>)`).
- `tools/build_pages.py` wraps every `src/*.html` in the homepage header and footer and applies the v4 layout: a full-bleed photo hero per page (`assets/img/<name>.jpg`), product UI on photo plates, and photo chapters for dark sections. Styles: `css/x4.css`. Motion: `js/inner.js`. Tabs, Glossary search and Workflow library filters: `js/platform.js`.
- `src/platform.html` (the overview) is hand-built and not overwritten by the importer.
