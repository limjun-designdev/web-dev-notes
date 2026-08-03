# Web Dev Notes — docs site

**Live: https://limjun-designdev.github.io/web-dev-notes/**

An MkDocs + Material site. You author in **Markdown** (`docs/`); the generator builds a
searchable, navigable website, hosted free on GitHub Pages.

## View it locally
```bash
./serve.sh          # → http://127.0.0.1:8000  (live-reloads as you edit)
```
or manually:
```bash
.venv/bin/mkdocs serve
```
> Note: the site needs a **server** (search + page links don't work by double-clicking the raw
> HTML over `file://`). `serve.sh` runs a local `http://localhost` server — fully offline, private,
> not "hosted." That's all it needs.

## Build a static copy (into `site/`)
```bash
.venv/bin/mkdocs build
```

## Deploy to GitHub Pages (later, free)
```bash
.venv/bin/mkdocs gh-deploy   # publishes to the gh-pages branch → https://<you>.github.io/<repo>/
```

## Where things live
- `docs/` — the Markdown pages (**edit these** — one small file per topic)
- `mkdocs.yml` — navigation + theme config (add a page = new `.md` + one nav line here)
- `docs/stylesheets/extra.css` — warm-greige palette + custom visuals (e.g. the color swatch bar)
- `convert.py` — the one-time HTML→Markdown porter used to seed the site (reference only)
