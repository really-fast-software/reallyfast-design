# Really Fast Software Design System ("Craft")

Single source of truth for visual design tokens shared across all **Really Fast Software** native Pure-Blood apps (**ReallyFastPDF**, **Really Fast Layout**) and web surfaces (**reallyfastsoftware.com**, **reallyfastpdf.com**).

## Core Principles

1. **The document is the product.** Chrome is monochrome, opaque, separated by 1 pt hairlines, with zero vibrancy blur.
2. **Neutral selection discipline.** Active tabs, toolbar toggles, and selected list rows use calm neutral surface elevation (`sel_bg` / `sel_border`), never saturated red/orange fills that read like error states.
3. **One registered accent per product.** Accents are reserved for primary CTAs, keyboard focus rings, brand marks, and active match/position indicators:
   - **ReallyFastPDF:** `AppAccent.SignalOrange` (`#FF4D00` Dark / `#E84600` Light)
   - **Really Fast Layout:** `AppAccent.Cobalt` (`#3B74E8` Dark / `#2563EB` Light) + 4-swatch CMYK press calibration bar
   - **Really Fast Software (suite shell):** `AppAccent.Neutral` (monochrome graphite/ink)
4. **Tabular numbers & zero-latency motion.** Every dynamic numeric readout uses `SF Mono` / tabular figures. Page jumps and mode switches are `0 ms`; hover fades are `120 ms`.

## Structure

- `tokens/tokens.json` — Canonical token source (4 modes: `dark`, `light`, `sepia`, `night` × 3 accents: `cobalt`, `signalOrange`, `neutral`).
- `scripts/generate.py` — Deterministic generator (`--check` fails CI on any drift).
- `blood/rf_design/` — Pure-Blood package (`rf_design.DesignTokens`, `ThemeMode`, `AppAccent`, WCAG AA contrast & elevation tests).
- `web/tokens.css` — Generated CSS custom properties (`--rf-*`) for `reallyfastsoftware.com` and product sites.
- `docs/DESIGN_SYSTEM.md` — Craft visual tokens, elevation ladder, and WCAG AA contrast contract.
- `docs/DESIGN_STANDARDS.md` — Suite-wide Native Desktop UX (OS menus, Page View vs. Canvas View, zero-state + 10 starter templates, `⌘K` Command Palette) and **Agent Experience (AX) Standards** (Pure-Blood CLI + MCP, visual coordinate grounding, `freeRects` layout inspection, declarative create + surgical edit).

## Commands

```sh
make generate   # Regenerate blood/rf_design/src/tokens.blood and web/tokens.css
make test       # Verify zero token drift + run Pure-Blood WCAG AA contrast & elevation tests
```
