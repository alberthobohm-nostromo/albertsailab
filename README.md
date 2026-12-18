# albertsailab.com

Source and built output for Albert's AI Lab.

- `public/` — the built site. This is what gets deployed.
- `src/` — the build pipeline. `assets.py` cuts the scan crops, `build_data.py` recomputes the
  dictionary ranks, `build.py` assembles the pages from `src/site/src/`.

## Deployment

`.cpanel.yml` copies `public/` into `public_html` on the shared host.
Push to `main`, then in cPanel: Git Version Control -> Manage -> Update from Remote -> Deploy HEAD Commit.

## Build

```
python3 assets.py && python3 build_data.py && python3 build.py
```

## Social previews

Every analysis page uses its own hero image as the Open Graph image: the first
image a visitor sees above the fold, cropped to 1200x630 around its most
important part so it survives a square crop. Images live in `public/og/` and are
referenced by absolute HTTPS URL. The landing page is the site-wide fallback.

Each page head carries canonical, og:type, og:title, og:description, og:url,
og:image with width, height and alt, twitter:card summary_large_image,
twitter:image and link rel=image_src. All server-rendered; crawlers do not run
JavaScript.
