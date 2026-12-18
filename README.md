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
