# k10d-web

The front page of the Penth4x K10D projects on GitHub Pages, and the X-ray memory-map diagrams. Each project
publishes its own site from its own repo; this one links to them. Film Lab is at
https://penth4x.github.io/k10d-film-lab/ (built by [Penth4x/k10d-film-lab](https://github.com/Penth4x/k10d-film-lab)).
Nothing here is built by hand: `.github/workflows/pages.yml` builds the site and deploys it.

| path | built from |
|------|------------|
| `/` | `site/index.html` |
| `/emulator/` | *not published for now.* `build_site.sh` adds it when `QEMU_DIR` points at a [Penth4x/qemu](https://github.com/Penth4x/qemu) `frn-publish` checkout with `build-wasm/` built (`contrib/k10d-web/build-deps.sh` + `build.sh`) |
| `/diagrams/` | [Penth4x/xray](https://github.com/Penth4x/xray), via `scripts/build_diagrams.py` |

The workflow runs on every push to `main` and on demand (Actions → pages → Run workflow); run it by hand to
pick up new commits in the source repos.

**No Pentax firmware is published.** The emulator asks for the visitor's own `FWDC162B.BIN` and keeps it in the
browser; `build_site.sh` refuses to deploy if a firmware image ends up in the site.

**Cross-origin isolation.** The emulator uses wasm threads, which need COOP/COEP headers that Pages cannot send.
[coi-serviceworker](https://github.com/gzuidhof/coi-serviceworker) (MIT, pinned by version and SHA-256 in the
workflow) adds them from a service worker scoped to `/emulator/`; the page reloads once on the first visit. The
rest of the site is not isolated, so the front page can embed YouTube.

**Front-page video.** Set the repository variable `SIZZLE_REEL_ID` (Settings → Secrets and variables → Actions →
Variables) to a YouTube video id and re-run the workflow.

## Local build

With an xray checkout (and, for the emulator, a qemu checkout with `build-wasm/` built and coi-serviceworker.js):

```sh
XRAY_DIR=../xray scripts/build_site.sh _site      # add QEMU_DIR=... COI_JS=... for /emulator/
python3 -m http.server 8099 --directory _site
```
