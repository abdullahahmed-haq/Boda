# Boda

An Arabic-first landing page for Boda's online personal training and nutrition plans.

## Local preview

Run a local static server from the repository root:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Publishing

The current production site is served from Cloudflare Pages. The repository checks HTML on pushes and pull requests, and monitors the production URL every 15 minutes.

To enable automatic Pages deployments and pull-request previews, connect this repository to a Git-integrated Pages project. The existing `boda` project uses Direct Upload and cannot be converted; see [deployment setup](docs/deployment.md) for the safe migration and rollback sequence.

The root document is `index.html`; there is no build step or runtime dependency.
