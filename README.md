# Boda

An Arabic-first landing page for Boda's online personal training and nutrition plans.

## Local preview

Run a local static server from the repository root:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Publishing

The production site is served from Cloudflare Pages. Changes merged to `main` are published automatically. Pull requests receive a Pages preview URL for review before production.

The root document is `index.html`; there is no build step or runtime dependency.
