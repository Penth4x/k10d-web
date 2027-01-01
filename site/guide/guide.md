# Pentax K10D — PentH4X v1.90 Alpha Guide

What PentH4X brings to a 2006 Pentax K10D, how it works, and what has been measured on real cameras. Try the [browser Film Lab](https://penth4x.github.io/k10d-film-lab/) with a sample raw file.

The Pentax K10D is a 2006 10.2-megapixel CCD DSLR with a weather-sealed body, pentaprism viewfinder, dual e-dials, and in-body Shake Reduction for any K-mount or adapted M42 lens. Stock Pentax firmware stopped at `v1.31` with an ISO 1600 ceiling, purple shadow noise above ISO 800, heavily compressed JPEGs sized for 1 GB SD cards, no custom film looks, and a fixed 2006 menu system.

**PentH4X** is a custom, reversible firmware replacement that unlocks the K10D's built-in imaging hardware and adds a modern, customizable interface. Instead of bogging down the camera's 126 MHz processor with slow software, it drives the K10D's own dedicated imaging engines directly — giving a 20-year-old DSLR true 3D film stocks, usable ISO 50–12,800, in-camera RAW editing, anamorphic desqueeze, accurate vintage-lens metering, and a modern phone & computer companion app.

> **Release status (`v1.90 Alpha`):** PentH4X is in private testing today on physical K10D cameras (with stock 11-point autofocus working out of the box via the untouched companion processor). No public firmware binaries are published while any stock Pentax code remains; public releases begin at 100% Pentax-free **`v1.95 Beta`**.

---

## Stock Pentax K10D (`v1.31`) vs. PentH4X (`v1.90 Alpha`)

| Capability | Stock Pentax K10D (`v1.31`) | PentH4X (`v1.90 Alpha`) |
|---|---|---|
| **ISO Range** | ISO 100 – 1600 | True analog **ISO 50 – 12,800** (Auto-ISO up to 100–6400) |
| **High-ISO Noise Reduction** | Heavy blur, color blotches, purple shadows | **Hardware Black-Level Offset** + **`~2.7 s` Hardware DCT NR** + **0-click closed-shutter Astro calibration** |
| **Film Profiles** | Bright / Natural only | **58+ Built-In 3D Film Stocks** (Velvia 50, Fortia SP 50, Portra 400, Aerochrome, Acros, Tri-X, HP5+) + custom looks |
| **JPEG Quality** | `*** Best` heavily compressed (~3.5 MB) | **Ultra-low compression 4:2:2 JPEGs** up to **15.5 MB** (`2×` cleaner skies & fine film grain) |
| **Highlight Recovery & Haze** | Single-channel clipping shifts hue | **Filmic Highlight Rolloff** (hue-preserving) + **In-Camera Haze Removal** for vintage & backlit lenses |
| **RAW Darkroom** | Static post-capture conversion | **On-Camera 10-Module Film Lab** (instant split wipe, 1:1 loupe, live crop) + **Phone & Browser Companion App** |
| **Framing & Anamorphic** | Fixed 3:2 | Live **Move/Resize Crop** (65:24 XPan, 1:1, 4:5, 16:9) + **20.1 MP (`7744×2592`)** `1.33×–2.00×` anamorphic desqueeze |
| **Vintage M42 & K Lenses** | Focal length for SR only; fast glass underexposes | **Spot-on live metering** (fixes `-1.4` to `-2.4 EV` wide-open error), lens catalog, Shake Reduction & real EXIF |
| **USB Companion (I-USB17 Cable)** | Locks camera on a frozen `PC` screen | **Keep shooting while plugged in** — pull RAWs on phone or laptop, dial your look, save it straight back to camera, or switch to USB drive anytime |
| **Menus & Interface** | Fixed ROM menus | **Dynamic, User-Configurable UIs & Menus** — swap night-vision astro or daylight street layouts straight off SD with no reflashing |
| **Safety & Reversibility** | Stock boot block | In-menu unlock/re-lock, 2 GB SD recovery back to stock `1.31`, factory sensor calibration & companion CPU untouched |

![Pentax K10D Core Rear LCD Interface](images/fig01_camera_ui_showcase.jpg)
*Figure 1: Real K10D 640×480 rear LCD running PentH4X — modern high-contrast shooting HUD, unlocked ISO 50–12,800 picker, and the 10-module on-camera Film Lab.*

---

## 1. Modern UI, Anamorphic CinemaScope & Vintage M42 Glass

PentH4X replaces the 2006 green-text status screen with a high-contrast shooting HUD, a one-press `RAW` format toggle (`DNG` / `RAW+JPEG`), and an **8-card `Fn` Quick Compass** keeping the classic 4-way K10D layout while adding instant corner access to Manual Lenses, Film Stocks, Framing/Crop, and tools.

### Framing, Crop & Instant Unsqueezed Anamorphic Feedback

Shooting an anamorphic adapter on a DSLR normally forces you to guess your composition on a squished 3:2 screen until you get home. PentH4X lets you pick **65:24 XPan**, **1:1 Square**, **4:5 Portrait**, **16:9 Cinema**, or **1.33× / 1.50× / 1.80× / 2.00× Anamorphic De-Squeeze** right from the camera, preview your shot unsqueezed on the LCD (including full-screen 1:1 zoomed focus checks), and export full-resolution **20.1 MP (`7744×2592`)** CinemaScope JPEGs in hardware — while keeping the untouched 3:2 12-bit RAW file on your SD card.

![On-Camera Crop, Anamorphic Desqueeze, 2.00x Playback and 1:1 Unsqueezed Zoom](images/fig_emu_framing_anamorphic.jpg)
*Figure 2: Live K10D emulator captures — Crop & Anamorphic Desqueeze picker (`2.00x Cinema`), automatic unsqueezed 2.00× playback of a real Kowa 8Z DNG with live histogram, and full-screen 1:1 unsqueezed focus inspection.*

![Real Kowa Prominar 8Z 2.00x Anamorphic De-Squeeze on K10D](images/fig15_anamorphic_kowa_8z.jpg)
*Figure 3: Real Kowa Prominar 8Z 2× anamorphic + Yashica Auto Yashinon-DS 50mm f/1.4 shots on a Pentax K10D — squeezed 3:2 RAW frames (left) and in-camera hardware 2.00× desqueeze at full 20.1 MP (`7744×2592`) with Haze Removal (right), keeping the full 12-bit RAW intact.*

### Spot-On Exposure on Fast Manual M42 & K-Mount Lenses

Pentax's bright focusing screen (Natural-Bright-Matte II) has a steep optical cutoff wide open and relies on lens contacts to calibrate metering at wide apertures. When you mount a manual M42 or vintage K-mount lens without electrical contacts, the K10D turns that compensation off — causing wide-open `f/1.4`–`f/2.8` shots to **underexpose by `-1.4` to `-2.4 EV`** (dark, muddy images), while stopped-down `f/8` shots meter accurately. Even fast K-mount and third-party autofocus lenses can drift off the camera's generic body curve.

With PentH4X, you pick your vintage lens once from the SD catalog (setting Shake Reduction focal length and real EXIF tags automatically), then simply click your matching aperture on the **Rear E-Dial** (`f/1.4` to `f/22`). PentH4X injects the exact focusing-screen compensation live into the camera's meter on every click — delivering flat, consistent exposure across the entire aperture range with zero mental EV math. (Automatic per-lens calibration for K-mount & AF zoom lenses is planned for `v1.95 Beta`.)

![Fn Quick Compass, Manual M42 Lens Catalog and Live Rear-Dial Metering](images/fig_emu_m42_metering.jpg)
*Figure 4: Live K10D emulator captures — 8-card `Fn` Quick Compass, Manual Lens catalog with per-lens Shake Reduction & EXIF metadata, and the Shooting HUD updating live focusing-screen compensation (`M1.8` at `f/1.4`) on every rear-dial click.*

![Stock vs PentH4X M42 Exposure Consistency](m42/body2_stock_vs_penth4x_m42_exposure.png)
*Figure 5: Real K10D exposure sweeps across three vintage optical designs (`Super-Takumar 50mm f/1.4`, `CZJ Flektogon 35mm f/2.4`, `Helios-40 85mm f/1.5`) — stock K10D underexposes up to `-2.46 EV` wide open (left), while PentH4X holds flat, consistent exposure across every f-stop without swapping the focusing screen (right).*

---

## 2. 58+ Built-In 3D Film Stocks & Higher-Quality JPEGs

Real film stocks (Fuji Velvia 50, Fortia SP 50, Kodak Portra 400, Kodachrome 25, Kodak Aerochrome IR) shift specific colors independently — deepening emerald greens or warm reds without tinting neutral grays or skin tones. Stock K10D curves can only adjust Red, Green, or Blue globally across the entire photo, which is why stock "color filters" wash a uniform cast over everything.

![Stock K10D Color Curves and Their Limit](images/slide_stock_1d_luts.png)
*Figure 6: Stock K10D color controls (Bright contrast curve and global warm/color filters) adjust Red, Green, or Blue across the whole frame — they cannot shift one color region without tinting everything else.*

### True 3D Film Color on 2006 Hardware

Although the 2006 K10D has no 3D-LUT chip, its image processor contains two hardware resizers — each equipped with four 1D lookup tables and a 4×4 color matrix — plus a 12-sector hue matrix. By rotating the color axes, crossing two 1D stripes, and clipping away the wings, PentH4X chains those built-in 1D-LUT blocks into a two-layer **Kolmogorov-Arnold Network (KAN)** that isolates 3D color pockets directly in 2006 hardware with no slow software loops.

![How 1D-LUT Hardware Builds a 3D Color Spot](images/slide_kan_how_4step.png)
*Figure 7: Rotating color axes, crossing two 1D curves, clipping the wings, and pairing with 12-zone selective hue control lets 2006 1D-LUT hardware reproduce real 3D film looks.*

![Real K10D Fuji Fortia SP 50 Hardware Comparison](images/fig12_fortia_sky_triptych.png)
*Figure 8: Real K10D frame developed as Fuji Fortia SP 50 — stock Natural (left), reference 3D film look (middle), and PentH4X in-camera hardware output (right).*

![Extreme Color Fold: Kodak Aerochrome Infrared on K10D Hardware](images/fig12_aerochrome_daylily_triptych.png)
*Figure 9: Even an extreme false-color infrared stock (Kodak Aerochrome) runs right in camera — turning green foliage crimson while keeping orange petals and neutral tones clean.*

PentH4X ships with **58+ built-in film stocks** organized in a fast 3-column picker (`Type -> Family -> ISO`), covering color slide, color negative, monochrome (including pushed HP5+ with organic film grain and **Yellow #8 / Orange #21 / Red #25 / Green #11 / Blue #47** contrast filters), and a classic `'YY MM DD` Quartz Date stamp.

![3-Column Film Stock Picker and Instant Full-Frame Review on K10D LCD](images/fig_emu_film_picker_review.jpg)
*Figure 10: Live K10D emulator captures — browsing 58+ film stocks by Type, Family, and ISO on the 3-column picker (left), and full-frame instant review with Velvia 50 applied and a live histogram right after shutter release (right).*

![Same K10D RAW Developed Through 9 Distinct Hardware Film Stocks](images/slide_film_stocks_grid.png)
*Figure 11: One 12-bit K10D RAW (`IMGP1072.DNG`) developed into nine distinct film looks straight in camera — from Fuji Fortia SP 50 and Kodak Portra 160 NC to Kodak Aerochrome IR and Pushed HP5+ 12,800.*

### Higher-Quality JPEGs Straight Out of Camera

Stock K10D `*** Best` JPEGs were heavily compressed (~3.5 MB) for 2006 1 GB SD cards, crushing sky gradients and fine film grain into blocky 8×8 artifacts. PentH4X unlocks ultra-low-compression 4:2:2 hardware JPEGs up to **15.5 MB** (with automatic fallback if a busy frame nears the buffer ceiling, plus full on-camera playback), cutting compression artifacts in half.

![Higher-Quality JPEGs Straight Out of Camera](images/slide_jpeg_q98.png)
*Figure 12: Real K10D crops and 28× compression-error maps comparing Stock `*** Best` (~3.5 MB) against PentH4X `*** Best` (up to 15.5 MB) — 2× less compression artifacting with smooth skies and crisp grain.*

### Filmic Highlight Recovery & In-Camera Haze Removal

PentH4X drives the K10D's luminance-indexed highlight curve to roll off bright skies and flower petals smoothly without shifting hues, and adds **Dark Channel Prior Haze Removal** right in camera and in the companion app — cutting milky veiling glare on vintage glass and backlit projector-lens anamorphics.

![Filmic Highlight Recovery and Haze Removal](images/slide_highlight_recovery.png)
*Figure 13: Real K10D RAW frames — hue-preserving highlight recovery saving overexposed petals (top) and in-camera Haze Removal restoring contrast on backlit vintage glass (bottom).*

---

## 3. On-Camera Darkroom & Modern Phone / Computer Companion App

### On-Camera 10-Module Film Lab

PentH4X puts a non-destructive 10-module RAW darkroom right on the back of the camera, powered by **seven built-in K10D imaging engines** so previews are fast and match your final saved JPEG:

1. **Instant Hardware Preview:** Adjust Exposure, White Balance, Filmic Tone, Highlights & Shadows, Color Balance RGB, Haze Removal, Grain & Vignette, Crop/Desqueeze, or switch between all 58+ film stocks directly on a 12-bit RAW without touching a computer.
2. **Split Wipe, 1:1 Sensor Loupe & Interactive Crop:** Sweep a live Before | After divider with the front dial, step 1× → 2× → 3× → 1:1 native sensor pixels with the rear dial (split retained) to check sharpness and film grain, or move and resize custom aspect crops right on screen.
3. **Background Full-Res Processing:** Pause slider adjustments and the camera silently finishes developing the full 10.2 MP frame in the background (yielding instantly on any button press) so saving is immediate.

![On-Camera Film Lab Split Wipes, 1:1 Sensor Loupe and Interactive Crop Editor](images/fig_emu_filmlab_workflow.jpg)
*Figure 14: Live K10D emulator captures of the on-camera Film Lab — Before | After split wipes on Velvia 50 and Kodak Tri-X 400 with film grain, 1:1 native sensor zoom with the split divider retained, and the interactive Move/Resize Crop editor.*

![Seven On-Camera Imaging Engines Unlocked](images/slide_hw_accelerators.png)
*Figure 15: Seven real imaging engines inside the 2006 K10D unlocked by PentH4X — and mirrored 1:1 inside the phone and browser Film Lab companion app.*

### K10D Film Lab: Runs Anywhere in Any Browser

K10D Film Lab is a companion app that runs directly in any modern browser on your **phone, laptop, or tablet** — online or completely offline off your SD card with zero app stores or drivers. It models all of the K10D's real hardware and software imaging kernels **for one practical reason**: **what you dial in on your phone or computer matches what the K10D shoots and saves 1:1**.

Imagine shooting on location where you want to deliver great-looking JPEGs quickly, or check how an edited shot will look before you get home. You'll still keep the untouched 12-bit RAW for deep computer edits later, but you get massively faster visual feedback on set.

![K10D Film Lab Companion App on Computer and Phone](images/slide_wasm_filmlab.png)
*Figure 16: K10D Film Lab running in a desktop browser and on a phone browser — dial in the exact look you want with a 1:1 camera preview and save it straight to your K10D.*

### Connect Your K10D Over USB — Right in Film Lab

Stock K10D firmware freezes on a static `PC` lock screen the moment you plug in a USB cable. PentH4X keeps the camera completely live while plugged into your phone or laptop over a single USB cable (the K10D's own I-USB17 cable):

- **Take a test shot on location** while tethered — the camera never locks up, and your 12-bit RAW stays safe on SD.
- **Pull RAWs straight into Film Lab** on your phone or laptop with live thumbnails and no card reader.
- **Dial in your exact look on your phone's much better OLED display**, then tap **Send Look → K10D** to save that mode straight back to the camera and keep shooting with it.
- **Switch to standard USB storage mode anytime** with one click and zero rebooting.

![Connect Your K10D Over USB Right in Film Lab](images/slide_usb_improvements.png)
*Figure 17: K10D Film Lab's live USB Camera Link on computer and phone — browse SD photos, pull 12-bit RAWs without locking up the camera, dial your look on your phone, and push that mode straight back to the K10D.*

---

## 4. Usable ISO 50 to 12,800 & Astro Hot-Pixel Healing

Pentax's factory sensor-readout code already included genuine analog amplifier gain settings for **ISO 50, 3200, 6400, and 12,800** — the menu simply stopped at ISO 1600. Driving those analog gain stages directly produces real high-ISO exposures rather than post-capture digital brightening.

![Real K10D ISO 1600 to 12,800 Analog Dark Frame Verification](images/fig03_afe_dark_frames.jpg)
*Figure 18: Real K10D dark frames at ISO 1600, 3200, 6400, and 12,800 (4× lifted) — confirming genuine analog amplifier gain three stops beyond stock ISO 1600.*

### Black-Level Offset: Fixing Purple High-ISO Shadows

Under warm indoor light, white balance boosts the blue channel by ~3.4×. Stock firmware clips every negative noise swing to `0` before white balance, turning symmetric dark noise into one-sided positive spikes that 3.4× blue gain washes into a purple veil across the shadows.

PentH4X reads each frame's true black floor from the CCD's sealed dark border, lifts the hardware black level before white balance so noise stays symmetric and averages to neutral gray, and subtracts the offset back inside the tone curve — killing ~90% of purple shadow fog in-pipeline with zero CPU slowdown.

![Black-Level Offset: Fixing Purple Shadows](images/slide_pedestal_3col.png)
*Figure 19: Live Pentax K10D ISO 12,800 shots (Color and B&W) — Stock clipped blacks with purple shadows (left), + Black-Level Offset restoring neutral shadows (middle), and + `~2.7 s` Hardware DCT Noise Reduction (right).*

![Why High-ISO Shadows Turn Purple](images/slide_pedestal_chart.png)
*Figure 20: Measured shadow distributions showing stock black-level clipping vs. raised black-level offset, the shifted tone toe, and the ~90% drop in purple shadow fog at ISO 12,800.*

### `~2.7 s` Hardware DCT Noise Reduction

Paired with Black-Level Offset, PentH4X drives the K10D's dormant 8×8 hardware DCT block across **two half-tile shifted passes** (canceling the 8×8 grid seams of a single pass) to damp vertical CCD readout banding and fine noise while keeping edges and organic film-like grain intact, plus 4× hardware chroma smoothing to eliminate color blotches without smearing detail.

![Hardware DCT Noise Reduction](images/slide_fast_dct_explainer.png)
*Figure 21: The four-step `~2.7 s` Hardware DCT Noise Reduction pipeline and half-tile diagonal shift that keeps detail crisp while killing vertical banding and color blotches.*

![ISO 12,800 Full-Frame Split: Stock Push vs Black Offset + DCT NR](images/slide_iso12800_split.png)
*Figure 22: Real K10D ISO 12,800 full-frame split and 1:1 native crops — purple fog and vertical stripes vanish while fluted woodwork stays sharp.*

### Per-Camera Sensor Calibration & Reliable Hot-Pixel Healing

Every 20-year-old K10D CCD ages differently, with its own unique corner amp glow and completely distinct stuck hot pixels (two real K10Ds measured side by side shared **zero** hot pixels). PentH4X reads the sensor directly behind the **closed mechanical shutter** right from the menu (`0` shutter clicks, no lens cap needed) and saves a calibration map locked to that specific camera on your SD card.

Astro Denoise subtracts your camera's corner amp glow and heals only its calibrated stuck pixels — killing glowing hot pixels reliably without blurring stars or fine shadow detail, and dropping the lifted dark sky floor **8×**.

![Per-Camera Sensor Calibration Across Two Real K10Ds](images/slide_astro_per_body_cal.png)
*Figure 23: Closed-shutter calibration workflow and two real K10D sensors measured at matched gain — completely distinct amp-glow patterns and individual hot-pixel maps with zero overlap.*

![Astro Denoise: Corner Amp-Glow Heatmap and 2.5x Boosted Full-Frame Dark](images/slide_astro_ampglow_proof.png)
*Figure 24: Unseen real K10D ISO 12,800 dark frame — corner amp-glow heatmap and 2.5× boosted full-frame dark before (left) vs. PentH4X Astro Denoise (right), flattening corner glow and dropping dark noise 8×.*

![Killing Hot Pixels Reliably Without Blurring Detail](images/slide_astro_kdc2_proof.png)
*Figure 25: Real K10D 3× zoomed crops — unhealed dark frame and stuck pixel in a real ISO 12,800 photo (left) vs. PentH4X Hot-Pixel Healing + Astro Denoise (right), removing stuck pixels cleanly while leaving grain and detail untouched.*

---

## 5. Customizable UIs, Reversible Safety & Roadmap

### Dynamic, User-Configurable UIs & Menus

Because PentH4X's interface is built with embedded Lua scripts, menus and shooting screens aren't frozen in factory ROM. Drop in a **red night-vision HUD** for astronomy, a **high-contrast daylight HUD** for bright sun, or your own tailored camera layout straight off your SD card — switching live with **no reflashing and no reboot**. Hold **`GREEN`** at power-on for Safe Mode to boot straight into the built-in interface.

![Dynamic User-Configurable K10D UIs and Menus](images/slide_lua_hotpatch_demo.png)
*Figure 26: Three live camera interfaces switched on the fly without reflashing or rebooting — Default PentH4X HUD, red Night-Vision Astro HUD, and high-contrast Daylight Street HUD.*

### Reversible Bootloader Unlock & SD Recovery

The K10D stores its 64 KB boot block in an isolated NOR flash sector completely separate from main firmware, factory per-body sensor calibration, and the companion metering processor. Unlocking happens inside the camera's own Set-up menu (backing up your stock boot block to SD first) and can be re-locked to stock Pentax `1.31` anytime. If a main firmware flash ever fails to boot, inserting a 2 GB recovery SD card automatically restores stock `1.31` — no JTAG, no teardown.

![Reversible Bootloader Unlock and SD Recovery](images/slide_bootloader_safety.png)
*Figure 27: Reversible in-menu unlock/re-lock, 2 GB SD recovery net, untouched factory sensor calibration & companion processor, Hold GREEN safe mode, and 8 MB NOR flash layout.*

### Current Status & Roadmap (`v1.31 -> v2.0`)

Because stock Pentax K10D firmware ended at `v1.31`, PentH4X starts at **`v1.90 Alpha`** on the path to **`v2.0`**:

- **`v1.90 Alpha` (Private Testing):** Running today on physical K10D cameras with everything above, and stock 11-point autofocus working out of the box via the untouched companion processor. No public firmware binaries while any stock Pentax code remains.
- **`v1.95 Beta` (First Public Releases):** 100% Pentax-free clean-room firmware, Enhanced Autofocus (new AF modes & per-lens micro-adjust), Automatic Lens Calibration (per-lens AF & zoom metering curves), and custom `.cube` LUT film-stock import in Film Lab.
- **`v2.0` (Release):** **More Pentax Bodies (`K100D, K-7, 645D & K-1` — sharing the same PentH4X core)**, **Remote Phone Monitor** (live phone display & touch control), UI polish, and multi-body field testing.

![PentH4X Current Status and Roadmap](images/slide_roadmap.png)
*Figure 28: PentH4X roadmap from private `v1.90 Alpha` to Pentax-free `v1.95 Beta` and multi-body `v2.0`.*

---

*All sample photos, noise measurements, metering sweeps, and calibration maps in this guide were captured on physical Pentax K10D cameras.*
