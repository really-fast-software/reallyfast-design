# Really Fast Software — Product Design & Agent Experience Standards

**Applies to:** All Really Fast Software applications (**ReallyFastPDF**, **Really Fast Layout**, **ReallyFastGIS**, and future suite apps).  
**Companion to:** [`DESIGN_SYSTEM.md`](./DESIGN_SYSTEM.md) (Craft visual tokens & WCAG AA contrast tests).

Every Really Fast Software product is built for **two first-class users**: a human sitting at a native screen who hates waiting, and an AI agent driving the exact same Pure-Blood engine headlessly. Both deserve zero friction, zero surprises, and zero bloat.

---

## Part 1 — Human Product & Native Desktop Standards

### 1.1 Complete Native OS Menu Bar (macOS / Windows)
Never ship a desktop app with a skeletal menu bar missing `File → Open…` or `File → Save`. Every native app must register a complete OS menu bar on launch (wired directly to the same command dispatcher as the Command Palette):

- **App Menu (`<AppName>`):** `About <AppName>`, `Send Feedback / Report Bug…`, standard `Hide` (`⌘H`), `Hide Others` (`⌥⌘H`), `Show All`, `Quit` (`⌘Q`).
- **`File` Menu** *(always immediately right of the App menu)*:
  - `New <Document>` (`⌘N`), secondary creation shortcut if applicable (e.g. `New Form` `⇧⌘N`)
  - `New from Template ▸` submenu listing all built-in starter templates
  - `Open…` (`⌘O`), `Open Folder / Workspace…` (`⇧⌘O`)
  - `Close Tab` (`⌘W`)
  - `Save` (`⌘S`), `Save As…` (`⇧⌘S`), `Export…`
- **`Edit` Menu:** Undo (`⌘Z`), Redo (`⇧⌘Z`), Cut / Copy / Paste / Select All, Find (`⌘F`).
- **`View` Menu:** Explicit view modes (`Page View` `⌘9`, `Fit Width` `⌘8`, `Two-Page Spread` `⌘2`), `Zoom In` (`⌘+`), `Zoom Out` (`⌘-`), `Actual Size` (`⌘0`), `Toggle Sidebar` (`⌥⌘S`), `Command Palette…`.
- **`Window` Menu:** Standard minimize, zoom, full screen.

### 1.2 Page View vs. Canvas View (Document Framing)
- **Sheet-based editors & forms open in Page View (`fit_page`), NEVER stretched edge-to-edge.** Opening a blank US Letter form at 100% Fit-Width on a widescreen monitor turns it into a blinding white wall with no visible margins or bottom edge — immediately disorienting.
- **Page View framing:** Fit the entire page/artboard both horizontally and vertically with generous dark/neutral desk margins (`≥ 24–28 pt` on all four sides), centered horizontally and vertically inside the stage, with a subtle paper border and drop shadow so the sheet reads unmistakably as a physical page on a desk.
- **Explicit 1-click switcher:** Provide a calm segmented view switch in the toolbar (`Fit Width` | `Page View` | `Spread / Two-Up`) plus `⌘8` / `⌘9` / `⌘2` and Command Palette entries.
- **Map / infinite-canvas tools (e.g. GIS):** Default to framing the full extent of the loaded dataset/project with clean viewport padding rather than an empty void or extreme zoom.

### 1.3 Zero-State Creation & Built-In Starter Templates
- **Creation-first zero state:** Editor apps never open to a dead "Open File" box. Lead with `New…` / `New Form…` + `Open…` + `Open Folder…`, opening straight into Edit mode.
- **Ship ~8–10 real-world built-in templates:** Every creative/document/form app ships with ~10 genuinely useful starter templates (e.g. Invoice, Mutual NDA, Contractor Agreement, Client Intake, Expense Report, Purchase Order, Job Offer, Meeting Minutes, Rental Application, Waiver in ReallyFastPDF; Book, Magazine, Report, Flyer, Brochure, CV, Newsletter, Zine, Datasheet, Poster in Really Fast Layout; Map layouts / basemap presets in ReallyFastGIS).
- **Zero bundle bloat:** Prefer generating templates dynamically via the native engine's declarative creator (<2 ms, zero megabytes of binary fixtures) and visually verify every rendered template PNG before shipping.
- **Three zero-discovery entry points for templates:**
  1. Zero-state Welcome card ("Start from a Template" grid)
  2. Command Palette (`⌘K` — searchable by template title & category)
  3. Native `File → New from Template ▸` menu + in-editor `Templates` picker button

### 1.4 Zero-Discovery Navigation & Craft Chrome
- **Raycast-style Command Palette (`⌘K`):** Indexes every action, tool, view mode, template, and document structural jump (chapters/outline, pages, layers, artboards) with fuzzy initialism matching and visible shortcuts.
- **Short hover tooltips everywhere:** Every toolbar/strip icon button shows a crisp, non-blocking hover tooltip with its action name and keyboard shortcut.
- **Window chrome discipline:** Always respect macOS traffic-light clearance (`78 pt` windowed inset) and track live fullscreen titlebar reveal insets so chrome never collides with system controls.
- **Shared Craft tokens (`rf_design`):** Consume `DesignTokens.of(mode, accent)` across all 4 modes (`Dark`, `Light`, `Sepia`, `Night`), neutral selection surfaces (`sel_bg` / `sel_border`), single registered product accent, tabular numerals, and `0 ms` instant navigation.
- **Built-in User Feedback:** Every app includes `Send Feedback / Report Bug…` wired to `reallyfast-feedback` (sanitized app state + optional screenshot, zero telemetry when unused).

---

## Part 2 — Agent Experience (AX) Standards

Every Really Fast Software tool must be **the best tool in the world for AI agents** in its domain — not an afterthought wrapper.

### 2.1 Single Pure-Blood Native Binary = CLI + MCP Server
- Ship a standalone, portable, Developer-ID signed & notarized Pure-Blood CLI binary (`rfp`, `rfl`, `rfg`, …) linking only system libraries (zero Python/Node/JVM runtime dependencies).
- Embed a full **JSON-RPC 2.0 MCP server** directly in the binary (`<cli> mcp` over stdio) exposing the exact same capabilities as the CLI.
- Ship a crisp, opinionated **`SKILL.md`** alongside the binary (and inside release archives) teaching agents the fast-path workflow and exact flags.

### 2.2 Visual Grounding First (Agents Must See What They Build)
Agents fail silently when editing visual artifacts blind. Every tool must give agents first-class visual feedback:
- **`render` to PNG** at selectable DPI/resolution and region/page/layer selection.
- **Coordinate Grid & Ruler Overlays (`--grid`, `--overlays`):** Render a semi-transparent measurement grid with tick labels in the exact coordinate system the edit commands accept, plus optional labeled bounding boxes for existing elements (form fields, frames, GIS features) so an agent can read exact target coordinates straight off the image.
- **Visual Diff (`diff`):** Support before/after visual pixel diffing (highlighting changed regions + diff percentage) alongside structural diffing so agents can verify surgical edits touched only what they intended.

### 2.3 Structured Layout, Measurement & State Inspection
- **`probe`:** Instant metadata summary (pages/artboards/layers, dimensions, coordinate system, security/encryption state, counts).
- **`inspect-layout`:** Return exact occupied bounding boxes AND computed **`freeRects` (open whitespace regions)** so agents know where content fits without collisions.
- **`measure`:** Exact text/glyph/object bounding-box measurement with wrapping before placing anything on a page or map.
- **Intuitive Coordinates:** Default to human- and vision-friendly top-left origin (`pt-top-left` / normalized `[0..1]`), with explicit opt-in for native domain coordinate systems (PDF bottom-left `pt-bottom-left`, CRS/EPSG projections in GIS, bleed/trim coordinates in Layout).

### 2.4 Declarative Scratch Creation + Surgical Edits
- **Declarative `create`:** Build complete, styled, multi-page/multi-layer artifacts from a single clean JSON spec (auto-layout, multi-column rows, tables, images, interactive fields/styles, headers/footers) and return a **placement manifest JSON** listing every placed block's exact page and bounding box.
- **Surgical `edit`:** Apply batched, atomic JSON operations against existing files with `--dry-run`, non-destructive layer/OCG support, and lossless preservation of untouched content (e.g. zero-recompression image passthrough, incremental or clean rewrites).

### 2.5 Determinism, Hygiene & Security by Default
- **Deterministic structured JSON output** on stdout (`{ "ok": true, ... }` or `{ "ok": false, "code": "...", "error": "...", "hint": "..." }`) with meaningful non-zero exit codes; zero stray logs on stdout in `mcp` mode.
- **Zero-network local execution** — works 100% offline with zero cloud API keys or telemetry.
- **Real security primitives** where the domain requires them (e.g. ISO 32000-2 AES-256 R=6 encryption, metadata sanitization, irreversible zero-leak redaction verified at the binary/content-stream level).
- **Atomic file writes** (`.tmp` + rename) so interrupted runs never corrupt a user's document.

---

## Ship Gate Checklist (Apply Before Cutting Any Release)
- [ ] Native OS menu bar has `App`, `File` (`New`, `New from Template ▸`, `Open…`, `Close Tab`, `Save`, `Save As…`), `Edit`, `View`, `Window` — and every item dispatches cleanly.
- [ ] New document / form / template opens in **Page View** (centered sheet with visible margins), never an edge-to-edge white canvas.
- [ ] Zero-state starts with creation + ~10 built-in templates accessible from Welcome, `⌘K`, and `File → New from Template ▸`.
- [ ] Every toolbar/strip icon has a short hover tooltip + shortcut, and every feature is searchable in `⌘K`.
- [ ] Standalone Pure-Blood CLI + `mcp` server + `SKILL.md` ships with `probe`, `render --grid`, `inspect-layout`, `measure`, `create`, `edit`, and `diff`.
- [ ] Portable binary check passes (`check-portable.sh`), signed & Apple-notarized (macOS), and all visual templates/views inspected as real PNGs.
