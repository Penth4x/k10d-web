# k10d-web

The GitHub Pages site for the Penth4x K10D projects: the emulator running in the browser, Film Lab, and the X-ray
memory-map diagrams. Nothing here is built by hand: `.github/workflows/pages.yml` builds everything from the
source repos and deploys it.

| path | built from |
|------|------------|
| `/` | `site/index.html` |
| `/emulator/` | [Penth4x/qemu](https://github.com/Penth4x/qemu) `frn-publish`: `contrib/k10d-web/build-deps.sh` + `build.sh` (Emscripten wasm64), the page `contrib/k10d-web/index.html` |
| `/filmlab/` | [Penth4x/k10d-film-lab](https://github.com/Penth4x/k10d-film-lab): `make` → `web/` (a placeholder page until it builds) |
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

With a qemu checkout whose `build-wasm/` is built, an xray checkout, and coi-serviceworker.js:

```sh
QEMU_DIR=../qemu-frn XRAY_DIR=../xray COI_JS=path/to/coi-serviceworker.js scripts/build_site.sh _site
python3 -m http.server 8099 --directory _site    # then http://127.0.0.1:8099/emulator/
```
