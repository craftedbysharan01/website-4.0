# Revolte website 4.0

Static, multi-page marketing site for revolte.ai. No build step: open `index.html` in a browser or serve the folder with any static server (`python3 -m http.server`).

## Layout
- `index.html` – homepage
- `css/home.css` – homepage and shared styles (fonts embedded)
- `css/mobile.css` – phone layout (max-width 760px)
- `css/inner.css` + `js/inner.js` – inner pages, system v3 (x- prefix). A page opts in with `css:` in its `src/` header; pages not yet moved keep `page.css`, `parts.css`, `look.css`
- `js/menu.js` – phone menu shared by every page
- `src/*.html` + `tools/build_pages.py` – inner page sources and the build that adds the shared header and footer
- `js/home.js` – homepage interactions (GSAP + ScrollTrigger)
- `js/mobile.js` – phone-only behaviours
- `js/vendor/` – GSAP 3.15.1 and ScrollTrigger

## Content rules
- Page copy comes from the approved page artifacts. Their internal "notes" tabs are for approval only and never ship on the site.
- Claims must match the Directory Listing Master Kit (only stat: up to 8x faster release cycles).
- Customer logos beyond Fiserv, Kaseya, DCB Bank, Mohawk and Lucid are placeholders to replace before launch.
