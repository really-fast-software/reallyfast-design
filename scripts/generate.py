#!/usr/bin/env python3
"""Deterministic token generator for Really Fast Software Design System ("Craft").

Reads `tokens/tokens.json` and emits:
  - `blood/rf_design/src/tokens.blood` (Pure-Blood `rf_design` package)
  - `web/tokens.css` (CSS Custom Properties for reallyfastsoftware.com & product sites)

Pass `--check` to verify all generated files match `tokens/tokens.json` byte-for-byte.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS_JSON = ROOT / "tokens" / "tokens.json"
BLOOD_OUT = ROOT / "blood" / "rf_design" / "src" / "tokens.blood"
CSS_OUT = ROOT / "web" / "tokens.css"


def rgba_blood(v: list) -> str:
    r, g, b, a = v
    return f"ui.Color.srgb({int(r)}u8, {int(g)}u8, {int(b)}u8, {float(a):.2f}f32)"


def rgba_css(v: list) -> str:
    r, g, b, a = v
    if abs(float(a) - 1.0) < 1e-6:
        return f"#{int(r):02x}{int(g):02x}{int(b):02x}"
    a_str = f"{float(a):.2f}".rstrip("0").rstrip(".")
    return f"rgba({int(r)}, {int(g)}, {int(b)}, {a_str})"


def camel_to_snake(name: str) -> str:
    out = []
    for ch in name:
        if ch.isupper():
            out.append("_")
            out.append(ch.lower())
        else:
            out.append(ch)
    return "".join(out)


def camel_to_kebab(name: str) -> str:
    return camel_to_snake(name).replace("_", "-")


def render_blood(data: dict) -> str:
    lines: list[str] = [
        "// GENERATED FROM tokens/tokens.json BY scripts/generate.py — DO NOT EDIT BY HAND.",
        "// Really Fast Software Unified Design System (\"Craft\") v" + data["version"],
        "namespace rf_design;",
        "",
        "pub const DESIGN_SYSTEM_VERSION: str = \"" + data["version"] + "\"",
        f"pub const SPACE_GRID: f32 = {data['spacingPt']['grid']}.0f32",
        f"pub const SPACE_XS: f32 = {data['spacingPt']['xs']}.0f32",
        f"pub const SPACE_SM: f32 = {data['spacingPt']['sm']}.0f32",
        f"pub const SPACE_MD: f32 = {data['spacingPt']['md']}.0f32",
        f"pub const SPACE_LG: f32 = {data['spacingPt']['lg']}.0f32",
        f"pub const SPACE_XL: f32 = {data['spacingPt']['xl']}.0f32",
        f"pub const RADIUS_PAPER: f32 = {data['radiiPt']['paper']}.0f32",
        f"pub const RADIUS_CHIP: f32 = {data['radiiPt']['chip']}.0f32",
        f"pub const RADIUS_CONTROL: f32 = {data['radiiPt']['control']}.0f32",
        f"pub const RADIUS_CARD: f32 = {data['radiiPt']['card']}.0f32",
        f"pub const RADIUS_MODAL: f32 = {data['radiiPt']['modal']}.0f32",
        "",
        "@derive(Copy, Eq)",
        "pub enum ThemeMode {",
        "    Dark",
        "    Light",
        "    Sepia",
        "    Night",
        "}",
        "",
        "pub fn ThemeMode.is_dark(m: ThemeMode) -> bool {",
        "    match m {",
        "        .Dark | .Night => true,",
        "        .Light | .Sepia => false,",
        "    }",
        "}",
        "",
        "pub fn ThemeMode.label(m: ThemeMode) -> str {",
        "    match m {",
        "        .Dark => \"Darkroom\",",
        "        .Light => \"Light Booth\",",
        "        .Sepia => \"Sepia\",",
        "        .Night => \"Night\",",
        "    }",
        "}",
        "",
        "@derive(Copy, Eq)",
        "pub enum AppAccent {",
        "    Cobalt",
        "    SignalOrange",
        "    Neutral",
        "}",
        "",
        "@derive(Copy)",
        "pub struct AccentTokens {",
        "    pub accent: ui.Color",
        "    pub accent_fill: ui.Color",
        "    pub accent_hover: ui.Color",
        "    pub accent_pressed: ui.Color",
        "    pub accent_ink: ui.Color",
        "    pub accent_tint: ui.Color",
        "    pub accent_border: ui.Color",
        "    pub on_accent: ui.Color",
        "    pub selection: ui.Color",
        "    pub hit_now: ui.Color",
        "}",
        "",
        "@derive(Copy)",
        "pub struct DesignTokens {",
        "    pub mode: ThemeMode",
        "    pub app_accent: AppAccent",
        "    // Monotonic surface ladder (stage < sidebar < chrome < control; input recessed below chrome)",
        "    pub stage: ui.Color",
        "    pub sidebar: ui.Color",
        "    pub chrome: ui.Color",
        "    pub control: ui.Color",
        "    pub input: ui.Color",
        "    pub panel: ui.Color",
        "    pub panel_alt: ui.Color",
        "    // Neutral selection & chip states (never saturated error/warning fills)",
        "    pub sel_bg: ui.Color",
        "    pub sel_hover: ui.Color",
        "    pub sel_border: ui.Color",
        "    pub chip_bg: ui.Color",
        "    pub chip_hover: ui.Color",
        "    pub chip_pressed: ui.Color",
        "    // 1pt hairline borders",
        "    pub hairline: ui.Color",
        "    pub strong: ui.Color",
        "    // Typography inks",
        "    pub ink: ui.Color",
        "    pub ink2: ui.Color",
        "    pub ink3: ui.Color",
        "    // Registered product accent",
        "    pub accent: ui.Color",
        "    pub accent_fill: ui.Color",
        "    pub accent_hover: ui.Color",
        "    pub accent_pressed: ui.Color",
        "    pub accent_ink: ui.Color",
        "    pub accent_tint: ui.Color",
        "    pub accent_border: ui.Color",
        "    pub on_accent: ui.Color",
        "    pub selection: ui.Color",
        "    pub hit: ui.Color",
        "    pub hit_now: ui.Color",
        "    // Semantic status colors",
        "    pub ok: ui.Color",
        "    pub warn: ui.Color",
        "    pub err: ui.Color",
        "    pub info: ui.Color",
        "    // Document & modal elevation",
        "    pub paper: ui.Color",
        "    pub paper_edge: ui.Color",
        "    pub lift_blur: f32",
        "    pub lift_dy: f32",
        "    pub lift_alpha: f32",
        "    pub scrim: ui.Color",
        "}",
        "",
        "pub fn AccentTokens.of(acc: AppAccent, m: ThemeMode) -> AccentTokens {",
        "    match acc {",
    ]

    accent_enum = {
        "cobalt": ".Cobalt",
        "signalOrange": ".SignalOrange",
        "neutral": ".Neutral",
    }
    mode_enum = {
        "dark": ".Dark",
        "light": ".Light",
        "sepia": ".Sepia",
        "night": ".Night",
    }

    for a_key, a_var in accent_enum.items():
        lines.append(f"        {a_var} => match m {{")
        for m_key, m_var in mode_enum.items():
            a = data["accents"][a_key][m_key]
            lines.append(f"            {m_var} => AccentTokens {{")
            for f_key in ["accent", "accentFill", "accentHover", "accentPressed", "accentInk", "accentTint", "accentBorder", "onAccent", "selection", "hitNow"]:
                lines.append(f"                {camel_to_snake(f_key)}: {rgba_blood(a[f_key])},")
            lines.append("            },")
        lines.append("        },")
    lines.extend([
        "    }",
        "}",
        "",
        "pub fn DesignTokens.of(m: ThemeMode, acc: AppAccent) -> DesignTokens {",
        "    let a = AccentTokens.of(acc, m)",
        "    match m {",
    ])

    for m_key, m_var in mode_enum.items():
        md = data["modes"][m_key]
        s = md["surfaces"]
        b = md["borders"]
        ik = md["inks"]
        sem = md["semantic"]
        doc = md["document"]
        lines.append(f"        {m_var} => DesignTokens {{")
        lines.append(f"            mode: {m_var},")
        lines.append("            app_accent: acc,")
        for f_key in ["stage", "sidebar", "chrome", "control", "input", "panel", "panelAlt", "selBg", "selHover", "selBorder", "chipBg", "chipHover", "chipPressed"]:
            lines.append(f"            {camel_to_snake(f_key)}: {rgba_blood(s[f_key])},")
        lines.append(f"            hairline: {rgba_blood(b['hairline'])},")
        lines.append(f"            strong: {rgba_blood(b['strong'])},")
        lines.append(f"            ink: {rgba_blood(ik['ink'])},")
        lines.append(f"            ink2: {rgba_blood(ik['ink2'])},")
        lines.append(f"            ink3: {rgba_blood(ik['ink3'])},")
        lines.append("            accent: a.accent,")
        lines.append("            accent_fill: a.accent_fill,")
        lines.append("            accent_hover: a.accent_hover,")
        lines.append("            accent_pressed: a.accent_pressed,")
        lines.append("            accent_ink: a.accent_ink,")
        lines.append("            accent_tint: a.accent_tint,")
        lines.append("            accent_border: a.accent_border,")
        lines.append("            on_accent: a.on_accent,")
        lines.append("            selection: a.selection,")
        lines.append(f"            hit: {rgba_blood(doc['hit'])},")
        lines.append("            hit_now: a.hit_now,")
        for f_key in ["ok", "warn", "err", "info"]:
            lines.append(f"            {f_key}: {rgba_blood(sem[f_key])},")
        lines.append(f"            paper: {rgba_blood(doc['paper'])},")
        lines.append(f"            paper_edge: {rgba_blood(doc['paperEdge'])},")
        lines.append(f"            lift_blur: {float(doc['liftBlur']):.1f}f32,")
        lines.append(f"            lift_dy: {float(doc['liftDy']):.1f}f32,")
        lines.append(f"            lift_alpha: {float(doc['liftAlpha']):.2f}f32,")
        lines.append(f"            scrim: {rgba_blood(doc['scrim'])},")
        lines.append("        },")

    lines.extend([
        "    }",
        "}",
        "",
        "pub fn DesignTokens.hover_on(k: DesignTokens, base: ui.Color) -> ui.Color {",
        "    ui.Color.over_srgb(base, k.ink, 0.065f32)",
        "}",
        "",
        "pub fn DesignTokens.active_on(k: DesignTokens, base: ui.Color) -> ui.Color {",
        "    ui.Color.over_srgb(base, k.ink, 0.11f32)",
        "}",
        "",
        "pub fn DesignTokens.pressed_on(k: DesignTokens, base: ui.Color) -> ui.Color {",
        "    ui.Color.over_srgb(base, k.ink, 0.16f32)",
        "}",
        "",
        "pub fn DesignTokens.tint_on(k: DesignTokens, base: ui.Color, tint: ui.Color, a: f32) -> ui.Color {",
        "    let _ = k",
        "    ui.Color.over_srgb(base, tint, a)",
        "}",
        "",
        "pub fn DesignTokens.accent_wash(k: DesignTokens, base: ui.Color) -> ui.Color {",
        "    let a = match k.mode { .Dark => 0.16f32, .Light => 0.10f32, .Sepia => 0.12f32, .Night => 0.15f32 }",
        "    ui.Color.over_srgb(base, k.accent, a)",
        "}",
        "",
        "pub fn DesignTokens.err_wash(k: DesignTokens, base: ui.Color) -> ui.Color {",
        "    ui.Color.over_srgb(base, k.err, 0.08f32)",
        "}",
        "",
        "pub fn DesignTokens.err_hover(k: DesignTokens, base: ui.Color) -> ui.Color {",
        "    ui.Color.over_srgb(base, k.err, 0.14f32)",
        "}",
        "",
        "pub fn DesignTokens.ui_theme(k: DesignTokens) -> ui.Theme {",
        "    ui.Theme {",
        "        bg: k.chrome,",
        "        surface: k.control,",
        "        border: k.hairline,",
        "        text: k.ink,",
        "        muted: k.ink2,",
        "        subtle: k.ink3,",
        "        accent: k.accent,",
        "    }",
        "}",
        "",
        "pub fn font_regular(pt: f32) -> ui.Font { ui.Font.sized(pt, ui.FACE_REGULAR) }",
        "pub fn font_medium(pt: f32) -> ui.Font { ui.Font.sized(pt, ui.FACE_MEDIUM) }",
        "pub fn font_semibold(pt: f32) -> ui.Font { ui.Font.sized(pt, ui.FACE_SEMIBOLD) }",
        "pub fn font_mono(pt: f32) -> ui.Font { ui.Font.sized(pt, ui.FACE_TABULAR_MONO) }",
        "",
    ])
    return "\n".join(lines)


def emit_css_mode_vars(lines: list[str], data: dict, mode: str) -> None:
    md = data["modes"][mode]
    for group in ["surfaces", "borders", "inks", "semantic"]:
        for k, v in md[group].items():
            lines.append(f"  --rf-{camel_to_kebab(k)}: {rgba_css(v)};")
    doc = md["document"]
    lines.append(f"  --rf-paper: {rgba_css(doc['paper'])};")
    lines.append(f"  --rf-paper-edge: {rgba_css(doc['paperEdge'])};")
    lines.append(f"  --rf-scrim: {rgba_css(doc['scrim'])};")
    lines.append(f"  --rf-hit: {rgba_css(doc['hit'])};")
    # Default umbrella accent is Neutral; per-product accent vars are always available side-by-side.
    for prefix, a_key in [("", "neutral"), ("pdf-", "signalOrange"), ("layout-", "cobalt")]:
        a = data["accents"][a_key][mode]
        for k in ["accent", "accentFill", "accentHover", "accentPressed", "accentInk", "accentTint", "accentBorder", "onAccent"]:
            suffix = camel_to_kebab(k)
            if prefix:
                name = f"--rf-{prefix}{suffix}"
            else:
                name = f"--rf-{suffix}"
            lines.append(f"  {name}: {rgba_css(a[k])};")


def render_css(data: dict) -> str:
    lines: list[str] = [
        "/* GENERATED FROM tokens/tokens.json BY scripts/generate.py — DO NOT EDIT BY HAND. */",
        "/* Really Fast Software Unified Design System (\"Craft\") v" + data["version"] + " */",
        "",
        ":root {",
        f"  --rf-font-sans: {data['typography']['sans']};",
        f"  --rf-font-mono: {data['typography']['mono']};",
        f"  --rf-space-grid: {data['spacingPt']['grid']}px;",
        f"  --rf-space-xs: {data['spacingPt']['xs']}px;",
        f"  --rf-space-sm: {data['spacingPt']['sm']}px;",
        f"  --rf-space-md: {data['spacingPt']['md']}px;",
        f"  --rf-space-lg: {data['spacingPt']['lg']}px;",
        f"  --rf-space-xl: {data['spacingPt']['xl']}px;",
        f"  --rf-space-xxl: {data['spacingPt']['xxl']}px;",
        f"  --rf-radius-paper: {data['radiiPt']['paper']}px;",
        f"  --rf-radius-chip: {data['radiiPt']['chip']}px;",
        f"  --rf-radius-control: {data['radiiPt']['control']}px;",
        f"  --rf-radius-card: {data['radiiPt']['card']}px;",
        f"  --rf-radius-modal: {data['radiiPt']['modal']}px;",
        f"  --rf-motion-jump: {data['motionMs']['jump']}ms;",
        f"  --rf-motion-hover: {data['motionMs']['hover']}ms;",
        f"  --rf-motion-scroll: {data['motionMs']['scroll']}ms;",
        "  color-scheme: dark;",
    ]
    emit_css_mode_vars(lines, data, "dark")
    lines.append("}")
    lines.append("")
    for mode in ["dark", "light", "sepia", "night"]:
        scheme = "dark" if data["modes"][mode]["isDark"] else "light"
        lines.append(f":root[data-theme=\"{mode}\"] {{")
        lines.append(f"  color-scheme: {scheme};")
        emit_css_mode_vars(lines, data, mode)
        lines.append("}")
        lines.append("")
    for acc_attr, acc_key in [("cobalt", "cobalt"), ("signal-orange", "signalOrange"), ("neutral", "neutral")]:
        for mode in ["dark", "light", "sepia", "night"]:
            sel = f":root[data-accent=\"{acc_attr}\"]" if mode == "dark" else f":root[data-theme=\"{mode}\"][data-accent=\"{acc_attr}\"]"
            lines.append(f"{sel} {{")
            a = data["accents"][acc_key][mode]
            for k in ["accent", "accentFill", "accentHover", "accentPressed", "accentInk", "accentTint", "accentBorder", "onAccent"]:
                lines.append(f"  --rf-{camel_to_kebab(k)}: {rgba_css(a[k])};")
            lines.append("}")
            lines.append("")
    return "\n".join(lines)


def main() -> int:
    check = "--check" in sys.argv[1:]
    data = json.loads(TOKENS_JSON.read_text(encoding="utf-8"))
    targets = [
        (BLOOD_OUT, render_blood(data)),
        (CSS_OUT, render_css(data)),
    ]
    drift = []
    for path, content in targets:
        if check:
            cur = path.read_text(encoding="utf-8") if path.exists() else ""
            if cur != content:
                drift.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    if check:
        if drift:
            print(f"DRIFT DETECTED: {', '.join(drift)} — run python3 scripts/generate.py", file=sys.stderr)
            return 1
        print("ok: all generated token files match tokens/tokens.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
