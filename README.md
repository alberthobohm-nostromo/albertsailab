# albertsailab.com

Source and built output for Alberts AI Lab.

- `public/` is the built site and what gets deployed.
- `src/build.py` assembles it. `src/pages/` holds the pages, styles and scripts, `src/parts.py` the charts and the source list, `src/mapsvg.py` the map, `src/ogimg.py` the link-preview images.
- `src/assets.py`, `src/build_data.py` and `src/glyphs.py` cut the scan strips and recompute the ranks from the published data.

## Pages

- `/` the front page, with the list of analyses
- `/ramey-memo/` the analysis as a story, with the word test
- `/ramey-memo/working/` method, checks, every result, earlier work, corrections, downloads

## Rules for a page

Every claim taken from somewhere else carries a numbered reference, written as `{{c:key}}` with the source in `parts.py`. Corrections are listed on the page they concern. Charts tell series apart by shape and pattern, never by colour alone. Two grounds only, paper and ink, in the AHP palette and typefaces.

## Fonts

Season Mix and Ronzino are licensed and are not in this repository. They are served from the site only.

## Link previews

Each page names its own 1200 x 630 image in `public/og/`. Give a changed image a new file name, since networks cache the old one.

## Deploying

Push to `main`, then sync `public/` from GitHub to `public_html` through the cPanel file API in the browser. The host cannot clone from an external address.
