# Pentax K10D: the PentH4X firmware

A companion to the [sizzle reel](../): what the PentH4X firmware does on a 2006 Pentax K10D, how it does it, and
what has been measured. Try the [browser Film Lab](https://penth4x.github.io/k10d-film-lab/) with a sample raw file.

The Pentax K10D is a 2006 10.2-megapixel CCD DSLR with a weather-sealed body, a pentaprism viewfinder, two e-dials
and in-body shake reduction that works with any K-mount or adapted M42 lens. Pentax's firmware stopped at version
1.31, with an ISO 1600 ceiling, purple shadow noise above ISO 800, JPEGs at about quality 90 sized for 1 GB cards,
no custom film profiles and a fixed 2006 menu system.

PentH4X is a reversible custom firmware built around the K10D's Fujitsu Milbeaut M-4 image processor, with a user
interface written in Lua 5.4 and LVGL 9. Rather than doing image work in software on the 126 MHz FR60 CPU, it drives
the camera's own imaging hardware directly: the B2Y develop block, the `0x400A` 8×8 DCT engine, the two RESCON
resizers, the hardware JPEG codec and the analog front-end gain tables.

> Release status: version 1.90 is an alpha in private testing. It still contains parts of Pentax's firmware, so no
> firmware files are published until version 1.95, which is planned to contain none.

## Stock K10D 1.31 compared with PentH4X 1.90

| | Stock K10D 1.31 | PentH4X 1.90 alpha |
|---|---|---|
| ISO range | 100 – 1600 | 50 – 12,800: true analog gain from 100 to 12,800; ISO 50 uses the 0 dB analog base with 0.5× digital gain. Auto-ISO up to 6400 |
| High-ISO noise | Heavy blur, chroma blotches, purple shadows | Neutral pedestal (no added processing time), hardware DCT and chroma noise reduction (about 2.7 s), closed-shutter calibration per body |
| Film profiles | Bright and Natural | 55 built-in film stocks on the hardware KAN (Velvia 50, Fortia SP 50, Portra 400, Aerochrome, Acros, Tri-X, HP5+, ...) plus custom `.K10` files |
| JPEG quality | Best: about quality 90, ~3.5 MB | About quality 98 at 4:2:2, up to 15.5 MB, falling back to quality 95 near the buffer limit; playback decodes up to 16 MB |
| Highlights | Single-channel clipping shifts hue | Hue-preserving highlight roll-off in the B2Y hardware |
| Raw development | Fixed conversion after the shot | Film Lab on the camera (10 modules, ~10 ms hardware preview, split view, 1:1 loupe) and in the browser |
| Framing | 3:2 only | Live crop (65:24 XPan, 1:1, 4:5, 16:9) and anamorphic desqueeze from 1.33× to 2.00×, up to 20.1 MP (7744×2592) |
| Manual M42 and K lenses | Focal length for shake reduction only; fast lenses overexpose | Measured metering correction (+1.8 EV at f/1.4), lens list, EXIF lens data |
| USB (UC-E6 cable) | Camera locks on a static PC screen | Live serial console while shooting (`/dev/ttyACM0`), switch to mass storage at any time, photo and recipe sync, screen capture |
| Interface | Menus compiled into the firmware | Lua 5.4 and LVGL 9: layouts and scripts load from the SD card without flashing or rebooting |
| Safety | Stock boot block | Unlock and re-lock from the menu, recovery to stock 1.31 from an SD card; factory calibration and the companion CPU untouched |

![Pentax K10D rear LCD running PentH4X](images/fig01_camera_ui_showcase.jpg)
*Figure 1: The 640×480 rear LCD running PentH4X: the shooting display, the ISO picker reaching 12,800, and Film Lab on the camera.*

## 1. Interface, framing and manual M42 lenses

PentH4X replaces the green-text status screen of 2006 with a high-contrast shooting display, a one-press RAW toggle
(DNG or RAW+JPEG) and a seven-card Fn menu that keeps the K10D's four-way layout and adds manual lenses, film stocks
and framing in the corners.

### Correcting the metering error of fast manual lenses

Fast manual lenses (f/1.4 to f/2.0 M42 and K-mount) overexpose on the K10D by up to 1.8 EV. The focusing screen
scatters the wide light cone of an f/1.4 lens differently from the narrow cone at f/4, and the viewfinder meter reads
too dark.

PentH4X keeps a list of your lenses on the SD card, sets the shake-reduction focal length automatically, writes
`FocalLength`, `FNumber` and `LensModel` into the EXIF data, and applies a measured correction that depends on the
aperture you set (from +1.8 EV at f/1.4 to 0 at f/8) in the metering itself.

![Measured K10D matte-screen exposure error across three M42 lenses](m42/body2_matte_error_curve_all3lenses.png)
*Figure 2: Metering error measured through the K10D viewfinder with three M42 lenses (Super-Takumar 50mm f/1.4, Flektogon 35mm f/2.4, Helios-40 85mm f/1.5; 23 measurements, fit error 0.34 EV). Wide open at f/1.4, the stock meter reads almost two stops dark and the picture comes out overexposed.*

![Stock and PentH4X exposure across an aperture sweep](m42/body2_stock_vs_penth4x_m42_exposure.png)
*Figure 3: The same scene from f/1.4 to f/4.0 on a K10D: stock metering blows out the wide-open shots, PentH4X keeps the exposure even.*

### Framing, crop and anamorphic desqueeze

Press up or down on the shooting display (or open module 9 in Film Lab) to frame in 65:24 XPan, 1:1, 4:5, 16:9 or
4:3, or to desqueeze 1.33×, 1.50×, 1.80× or 2.00× for anamorphic adapters such as a Kowa Prominar 8Z. A 2.00×
desqueeze stretches the frame horizontally in hardware to 20.1 MP (7744×2592) instead of shrinking it vertically, and
the full 3:2 12-bit raw file is kept.

![Kowa Prominar 8Z 2.00x anamorphic desqueeze on the K10D](images/fig15_anamorphic_kowa_8z.jpg)
*Figure 4: A Kowa Prominar 8Z 2× anamorphic capture on the K10D: the squeezed 3:2 raw frame (left) and the 2.00× hardware desqueeze (right), exported as a 7744×2592 JPEG.*

## 2. Film emulation in hardware, and better JPEGs

Real film stocks (Fuji Velvia 50, Fortia SP 50, Kodak Portra 400, Kodachrome 64, Kodak Aerochrome) bend different
regions of colour space independently: yellow-greens move toward emerald, orange petals toward crimson, while greys
stay neutral. The K10D has no 3D lookup-table hardware; the stock firmware only applies 1D curves and one 3×3 matrix.

### A two-layer KAN on the two image resizers

The Milbeaut M-4 has two image resizers, RESCON A and RESCON B. Each holds four 256-entry lookup tables and a 4×4
matrix. Passing an image through RESCON A (mixing RGB onto four learned colour axes) and then through RESCON B
(bending each axis with a curve and mixing back) is a two-layer Kolmogorov-Arnold network (KAN), computed by the
resizer hardware.

The weights are fitted offline to a reference 17×17×17 film LUT; the camera runs no machine learning. Each film stock
is 1,312 bytes of resizer tables (plus 216 bytes for the B2Y 12-sector colour adjustment), and matches its reference
3D LUT to within about 1.5 to 3.5 levels out of 255.

![How the hardware KAN maps to the two RESCON resizers](images/fig10_kan_plain_english.png)
*Figure 5: A single 1D curve and matrix changes hue across the whole image; chaining the two RESCON resizers can change one region of colour space without touching the rest.*

![Fuji Fortia SP 50 through the hardware KAN](images/fig12_fortia_sky_triptych.png)
*Figure 6: A K10D frame developed as Fuji Fortia SP 50: stock Natural (left), the reference 3D LUT (middle) and the hardware KAN (right).*

![Kodak Aerochrome through the hardware KAN](images/fig12_aerochrome_daylily_triptych.png)
*Figure 7: An extreme case, Kodak Aerochrome false-colour infrared: green foliage turns crimson and magenta while orange petals move toward yellow.*

PentH4X has 55 built-in film stocks (51 from t3mujinpack and 4 K10D looks) in a three-column picker (type, family,
ISO), covering slide, negative and monochrome film, including pushed HP5+ with grain made by the DCT hardware, the
classic black-and-white contrast filters (yellow #8, orange #21, red #25, green #11, blue #47), and a quartz date
stamp. Custom `.K10` stocks load from the SD card.

![One K10D raw through nine film stocks](images/slide_film_stocks_grid.png)
*Figure 8: The same 12-bit raw (IMGP1072.DNG) through nine film stocks: K10D Stock Natural, Fuji Fortia SP 50, Kodak Portra 160 NC, Kodak Gold 200, Kodachrome 25, Fuji Pro 400H, Kodak Aerochrome, pushed HP5+ at 12,800, and high-contrast mono with a date stamp.*

### JPEG at quality 98

The stock K10D's best JPEGs use about quality 90 (Annex K tables scaled to 20%, around 3.5 MB), chosen for 1 GB
cards in 2006; fine grain and sky gradients break into 8×8 blocks. PentH4X programs the hardware JPEG encoder with
quality 98 tables (Annex K at 4%, 4:2:2), files up to 15.5 MB, and falls back to quality 95 when a very noisy scene
approaches the buffer limit. Playback decodes files up to 16 MB in hardware. Quantization error drops by half
(RMSE 4.64 to 2.37).

![Hardware JPEG at quality 98 and at stock quality 90](images/slide_jpeg_q98.png)
*Figure 9: 4:2:2 crops and 28× magnified quantization-error maps: stock best quality (about q90, RMSE 4.64) against PentH4X (about q98, RMSE 2.37).*

### Highlight recovery without hue shifts

The B2Y block has a gain table, indexed by brightness, that scales red, green and blue by the same factor. Keeping it
at 1.0 through shadows and midtones and rolling it off smoothly above clipping recovers up to about 1 EV of sky and
petal detail without turning orange petals yellow.

![Highlight recovery on daylily, clouds and Ektar 100](images/fig13_highlight_recovery.jpg)
*Figure 10: Raw frames pushed 1 EV into clipping (left), the live Film Lab hardware preview (middle) and the full 10.2 MP develop (right) with Highlights +8: clipped pixels fall from 4.4% to 0, and the preview matches the full-resolution result within 0.3 levels.*

## 3. Film Lab on the camera and in the browser

### Film Lab on the camera

Film Lab runs on the camera's own Milbeaut hardware, so the preview is the result:

1. Hardware preview in about 10 ms. Opening a raw file (or one of the last six shots, kept in the K10D's SDRAM)
   builds a 672×496 miniature raw once. Changing exposure, white balance, tone, highlights and shadows, colour
   balance, haze removal, grain and vignette, or the film stock runs that miniature through the real B2Y and RESCON
   hardware to the LCD in about 10 ms, within 0.4 levels of the full-resolution export.
2. Split view, 1:1 loupe and live crop. The front dial moves the before/after divider; the rear dial zooms 1×, 2×,
   3× and 1:1 sensor pixels, keeping the split; the crop editor moves and resizes the frame.
3. Full resolution in the background. When the controls rest for about 300 ms, the full 10.2 MP frame develops in
   the background (stopping at once on any button), so saving with OK goes straight to the JPEG encoder.

### Film Lab in the browser

The image-engine arithmetic in the emulator (`hw/frn/prime/` in [Penth4x/qemu](https://github.com/Penth4x/qemu/tree/frn-publish))
and the firmware's effect kernels (`custom/k10d_fx_kernels.c`) are plain C99, so the same code compiles to
WebAssembly. The browser build gives byte-identical results to the native one.

[Open Film Lab](https://penth4x.github.io/k10d-film-lab/), load a K10D `.DNG`, `.PEF` or `.raw` file, or copy the
3.3 MB single-file version onto the camera's SD card and open it on any computer or phone without a server. Stack
modules or pick one of the 55 film stocks (about 35 ms per preview), then export a `.K10` or `.LUA` recipe to
`C:\RECIPES\`. In Chrome-based browsers and Firefox, Film Lab can also talk to the camera over USB: import shots,
send recipes and use a Lua console.

![The browser Film Lab](images/slide_wasm_filmlab.png)
*Figure 11: Film Lab in Chromium (31.8 ms per preview): Kodak Tri-X 400 in split view on the daylily sample, the module stack on the right and recipe export at the bottom left.*

## 4. Beyond ISO 1600: high-ISO hardware and closed-shutter calibration

Pentax's sensor read-out code already contained analog front-end gain settings for ISO 50, 3200, 6400 and 12,800;
the menu and the metering simply stopped at 1600. From ISO 100 to 12,800, PentH4X programs the analog gain directly
(up to +42 dB), so high ISO is real amplifier gain, not a digital multiplication after the shot. ISO 50 uses the
0 dB analog base with 0.5× digital gain.

![Dark frames from ISO 1600 to 12,800](images/fig03_afe_dark_frames.jpg)
*Figure 12: Dark frames on a K10D at ISO 1600, 3200, 6400 and 12,800 (brightened 4×): the noise floor doubles with each stop (16.2, 29.1, 52.1, 100.9 ADU), as analog gain should.*

### Neutral pedestal: no more purple shadows

Under tungsten light, white balance multiplies the blue channel by about 3.4. The stock firmware subtracts a fixed
black level and clips every negative noise value to 0 before white balance, so noise that should average to zero
becomes positive spikes, and the blue gain turns them into a purple veil over the shadows.

PentH4X measures each shot's black level from the CCD's eight optical-black rows (under 2 ms), raises the B2Y black
offset by a neutral pedestal matched to the white balance so that negative noise survives white balance and
demosaicing, and removes the offset again in the hardware gamma table. That adds no processing time and costs
0.06 EV of headroom. At ISO 12,800, the blue fog in a dark test scene drops from 113 to 39.

![ISO 12,800: stock, neutral pedestal, and pedestal with DCT noise reduction](images/slide_pedestal_3col.png)
*Figure 13: ISO 12,800 on Body #1, colour and black-and-white: stock zero-clipping with purple shadows (left), with the neutral pedestal (middle), and with hardware DCT noise reduction added (right).*

![Why high-ISO shadows turn purple, and how the pedestal fixes it](images/slide_pedestal_chart.png)
*Figure 14: Measured histograms of stock zero-clipping and the neutral pedestal, the gamma-table toe, and the drop of the blue channel at ISO 12,800 (113 to 39).*

### Hardware DCT noise reduction

With the pedestal in place, PentH4X runs noise reduction on the Milbeaut M-4's 8×8 DCT engine, in two passes offset by half a block, at (0,0) and (+4,+4), with a frequency mask that damps the CCD's
vertical stripes (to 50%) and the Nyquist checkerboard (to 69%) while keeping edges and natural grain, plus 4×
hardware chroma smoothing against colour blotches. At ISO 12,800 the noise reduction takes about 2.7 s, about 3.1 s
for the whole raw-to-JPEG development (about 2.3 s at low ISO).

![How the hardware DCT noise reduction works](images/slide_fast_dct_explainer.png)
*Figure 15: The steps of the hardware DCT noise reduction, and the half-block offset that hides the 8×8 grid seams of a single pass.*

![ISO 1600: stock JPEG and hardware DCT noise reduction](images/slide_iso1600_stock_vs_fast_hw.png)
*Figure 16: ISO 1600 (IMGP1192), aligned split and 5× crops: the stock JPEG against hardware DCT noise reduction, with cleaner shadows, no colour blotches, and creases and grain kept.*

![ISO 12,800: stock push and pedestal with DCT noise reduction](images/slide_iso12800_split.png)
*Figure 17: ISO 12,800 on Body #1, full frame and 1:1 crops: the purple fog and vertical stripes disappear while the wood grain stays sharp.*

### Calibration per camera, behind the closed shutter

Every K10D's CCD has its own amplifier-glow pattern and hundreds of hot pixels; two bodies share none of their 461
persistent hot pixels. PentH4X reads the CCD behind the closed mechanical shutter (no shutter actuation, no lens cap
needed) and builds a 16×12 dark-field map and a hot-pixel map tied to that camera's hardware ID. Noise reduction
before demosaicing repairs only the calibrated hot pixels, so stars are not mistaken for them. Corner amplifier glow
falls from 14.0 to 3.8 ADU, and the dark-sky floor at ISO 12,800 (brightened 2.5×) falls eightfold, from 45.3 to 5.7
levels.

![Calibration on two K10D bodies](images/slide_astro_per_body_cal.png)
*Figure 18: The closed-shutter calibration and the measured differences between Body #1 and Body #2 (none of 461 hot pixels shared).*

![Dark calibration and raw noise reduction on Body #2](images/slide_astro_kdc2_proof.png)
*Figure 19: An ISO 12,800 dark frame from Body #2, not used in the calibration fit: uncalibrated (left) and with the 16×12 calibration and raw noise reduction (right).*

## 5. Lua interface, USB, safety and plans

### An interface written in Lua

PentH4X embeds Lua 5.4. Menus, dial handling, display layouts and Film Lab are Lua scripts calling native C and
hardware functions, so home-screen themes and workflow scripts can run straight from the SD card
(`cam.run_sd_script('C:\\ASTRO.LUA')`) without recompiling, flashing or rebooting. Holding GREEN at power-on starts a
safe mode that skips all SD-card scripts.

![Three home-screen layouts swapped live in the emulator](images/slide_lua_hotpatch_demo.png)
*Figure 20: Three home-screen layouts switched during one boot of the emulator, without flashing or rebooting: the default PentH4X display, `C:\ASTRO.LUA` and `C:\STREET.LUA`.*

### USB over the UC-E6 cable

The stock firmware locks the camera on a static PC screen whenever USB is connected. PentH4X runs a driverless USB
serial port (CDC-ACM, `/dev/ttyACM0` on Linux) in its own task, so the camera keeps shooting while connected: copy
DNG and JPEG files, send `.K10` recipes, upload and reload `.LUA` scripts, capture the 640×480 screen, or switch to
standard SD mass storage without rebooting.

![USB console, sync and tethering](images/slide_usb_improvements.png)
*Figure 21: USB over the UC-E6 cable: the live serial console while shooting, and switching to mass storage.*

### Reversible unlock and SD-card recovery

The K10D keeps its 64 KB boot block in its own NOR flash sector, apart from the main firmware, the factory
calibration and the companion CPU's firmware. Unlocking happens in the set-up menu, which first saves the stock boot
block to the SD card, and the camera can be re-locked to stock 1.31 at any time. If a firmware flash ever fails to
boot, a 2 GB recovery SD card restores stock 1.31, with no JTAG and no disassembly.

![Unlock, recovery and the 8 MB NOR flash layout](images/slide_bootloader_safety.png)
*Figure 22: Unlock and re-lock from the menu, the recovery card, the untouched calibration and companion CPU, safe mode, and the 8 MB NOR flash map.*

### Status and plans

The K10D's firmware ended at 1.31, so PentH4X counts on from 1.90 toward 2.0:

- 1.90 alpha (now): everything above, running on K10D bodies in private testing. No public firmware files while
  any of Pentax's code remains.
- 1.95 beta (planned): the first public release, with none of Pentax's code; improved 11-point SAFOX VIII autofocus
  and AF micro-adjustment; metering and AF calibration per lens; and `.cube` LUTs turned into hardware KAN weights in
  the browser Film Lab.
- 2.0 (planned): fixes, interface polish, clean-up and testing on more bodies.

![Status and plans](images/slide_roadmap.png)
*Figure 23: From the 1.90 alpha to a 1.95 beta without Pentax code, and 2.0.*

---

*The photos, noise measurements, metering sweeps and calibration maps in this guide come from Pentax K10D bodies
(Sony ICX493AQA 10.2 MP CCD, Fujitsu Milbeaut M-4) and were cross-checked in the qemu-frn emulator.*
