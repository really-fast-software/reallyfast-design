# Really Fast Software Design System ("Craft")

**Version:** 1.0.0 · **Source of Truth:** [`tokens/tokens.json`](../tokens/tokens.json)
**Generated Targets:** [`blood/rf_design/src/tokens.blood`](../blood/rf_design/src/tokens.blood) · [`web/tokens.css`](../web/tokens.css)
**Product & Agent Experience Standards:** [`DESIGN_STANDARDS.md`](./DESIGN_STANDARDS.md)

## 1. Philosophy

- **The document is the product.** Chrome is monochrome, opaque, separated by 1 pt hairlines, with zero vibrancy blur or decorative gradients.
- **Neutral selection discipline.** Active mode tabs, selected list rows, and active toolbar pills use neutral surface elevation (`sel_bg` / `sel_border`), never saturated red or orange fills that read as error states.
- **One registered accent per product.** Primary CTAs, focus rings, brand marks, and active match indicators use each application's single registered accent token:
  - **ReallyFastPDF:** `AppAccent.SignalOrange` (`#FF4D00` Dark / `#E84600` Light / `#C23A00` Sepia / `#E8622C` Night)
  - **Really Fast Layout:** `AppAccent.Cobalt` (`#3B74E8` Dark / `#2563EB` Light) + 4-swatch CMYK press bar
  - **Really Fast Software (suite umbrella):** `AppAccent.Neutral` (monochrome graphite/ink)
- **Tabular figures everywhere.** Page counters, zoom percentages, revision digests, ink TAC readouts, and benchmark metrics always use `SF Mono` / tabular numerals so numbers never jitter.
- **Speed is the aesthetic.** `0 ms` on page jumps, spread switches, and zoom steps; `120 ms` ease-out on subtle hover transitions; `0 ms` everywhere under Reduce Motion.

## 2. Surface Elevation Ladder

In Darkroom and Night modes, luminance strictly increases with elevation:

```
stage < sidebar < chrome < control    (input is recessed below chrome)
```

In Light Booth and Sepia modes, `stage` steps gently darker than pure white `control`/`panel` so white document sheets always maintain a crisp, unmistakable edge.

## 3. Contrast & CI Verification

Every token combination is verified mechanically in Pure Blood (`blood/rf_design/src/contrast_tests.blood`):
- Primary `ink` ≥ **7.0:1** on all solid surfaces (`stage`, `sidebar`, `chrome`, `control`, `input`, `panel`, `panel_alt`, `sel_bg`) across all 4 modes.
- Secondary `ink2`, tertiary `ink3`, and all semantic colors (`ok`, `warn`, `err`, `info`) ≥ **4.5:1** WCAG AA on every solid surface across all 4 modes.
- `on_accent` on `accent_fill`, `accent_hover`, and `accent_pressed` ≥ **4.5:1** WCAG AA across all 4 modes × all 3 brand accents.
- `python3 scripts/generate.py --check` guarantees zero drift between `tokens/tokens.json`, `blood/rf_design/src/tokens.blood`, and `web/tokens.css`.

## 4. Adoption

### Pure-Blood Apps (`rfl_app`, `rfp_app`)
```sh
blood pkg add https://github.com/really-fast-software/reallyfast-design \
  --name=rf_design --path=blood/rf_design --branch=main
```
```blood
let k = rf_design.DesignTokens.of(.Dark, .Cobalt)        // Really Fast Layout
let p = rf_design.DesignTokens.of(.Dark, .SignalOrange)  // ReallyFastPDF
```

### Web Surfaces (`reallyfastsoftware.com`, `reallyfastpdf.com`)
```html
<link rel="stylesheet" href="tokens.css">
```
Switch modes via `data-theme="dark" | "light" | "sepia" | "night"` on `<html>`, and product accent via `data-accent="neutral" | "signal-orange" | "cobalt"`.
