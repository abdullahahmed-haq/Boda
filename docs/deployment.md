# Cloudflare Pages deployment setup

## Current architecture

- `index.html` is the complete static site; no build command is needed and the output directory is `.`.
- The existing Cloudflare Pages project `boda` uses Direct Upload. Cloudflare does not convert a Direct Upload project to Git integration.
- Keep `boda.abdo-ahmed.online` on the current project until the Git-connected preview has passed its checks.

## Connect GitHub

1. In Cloudflare, open **Workers & Pages** and create a Pages project from the `abdullahahmed-haq/Boda` GitHub repository.
2. If the Cloudflare Workers & Pages GitHub App is missing or reports an installation error, install or repair that app for the `abdullahahmed-haq` account and grant it access only to the `Boda` repository.
3. Name the project `boda-web`, use `main` as the production branch, enable previews for other branches, leave the build command empty, and set the output directory to `.`.
4. Confirm the generated `pages.dev` production deployment and a branch preview both return HTTP 200 and display the Boda page title.
5. Open the preview from the same browser and network that reported the timeout. Do not move the production domain if that preview also times out.

## Domain cutover and rollback

After the preview works from the user's browser, move `boda.abdo-ahmed.online` from project `boda` to `boda-web`. Keep its CNAME DNS-only and point it to the new project's `pages.dev` host. Confirm the Pages domain and TLS status are active, then check HTTP 200 and the page title on the custom domain.

Keep project `boda` and its latest successful production deployment as the rollback target. If the custom domain fails after cutover, detach it from `boda-web`, restore it on `boda`, and point the CNAME back to `boda-a3h.pages.dev`.
