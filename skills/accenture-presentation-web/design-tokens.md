# Accenture Design System — Token Reference

Distilled from the official ADS `tokens.css` export. These are already encoded in `template.html`'s `:root`. Use these values; do not invent.

## Colour — brand core (purple ramp)
| Token | Hex | Use |
|---|---|---|
| core-100 | `#E6DCFF` | lightest tint, lavender fills, chips |
| core-200 | `#C2A3FF` | light tint |
| core-300 | `#A100FF` | **signature purple / primary action** |
| core-400 | `#7500C0` | hover / selected / mid gradient |
| core-500 | `#460073` | deepest, gradient base, dark panels |

## Colour — secondary (infographics / emphasis only)
blue `#224BFF` · aqua `#05F2DB` · pink `#FF50A0`

## Colour — neutrals (cool/true grays)
white `#FFFFFF` · 100 `#F1F1EF` · 200 `#CFCFCF` · 300 `#808080` · 400 `#555555` · 500 `#202020` · black `#000000`

## Colour — status
success `#167C61` · warning `#C16B02` · critical `#D50C0C` · info `#224BFF` (each has 100/200/300/400 ramps in the full export)

## Typography
- Family: `"Graphik"` → fallback `Arial`. Serif accent (covers/dividers only): `"GT Sectra Fine"` → fallback `Palatino`.
- Weights: light 300 · regular 400 · medium 500 · semibold 600 · bold 700 (black 800 exists).
- Headings: **negative** letter-spacing (~-0.02 to -0.03em), line-height ~1.0–1.15, weight 600–700.
- Eyebrow/kicker: UPPERCASE, semibold, **positive** tracking (~0.12–0.18em), 12–14px.
- Approx desktop heading sizes from ADS ramp (px): 4xl 136 · 3xl 120 · 2xl 96 · 1xl 80 · xl 64 · lg 56 · md 48 · sm 40. Body: 16–32. The template's type classes interpolate these with `clamp()`.

## Spacing & layout
- Spacing scale: 4px steps (4, 8, 12, 16, 24, 32, 40, 48, 56, 64, 80, 96, 120, 160).
- Corners: **square (0)** by default; pill `999px` only for chips/avatars/step circles.
- Grid: 4 cols (<720px) / 6 (≥720) / 12 (≥1280). Page margins 16 / 24 / 40 / 80. Max content width ~1280px.
- Border widths: 1 / 2 / 4 / 6 / 8.
- Decoline accent: purple bar, 4px tall × 24–32px wide, square.

## Brand marks (real artwork, bundled)
- The exact Accenture **wordmark** and **`>` mark** are inline SVG in `template.html` (and as files in `assets/`: `Acc_Logo_Black_Purple_RGB.svg`, `Acc_Logo_White_Purple_RGB.svg`, `Acc_GT_Solid_P1_RGB.svg`). Wordmark viewBox `0 0 163.2 43`; `>` mark viewBox `0 0 328.0399 360`. Chevron fill `#A100FF`.
- Footer carries the `>` mark + a small copyright line, e.g. `Copyright © 2026 Accenture. All rights reserved.`

## Fonts (bundled)
- Licensed Graphik woff2 files live in `assets/fonts/` (Light/Regular/Medium/Semibold/Bold + italics). `embed-fonts.py` base64-embeds the default set into the page's `<style>` at the `/*__GRAPHIK_FONT_FACES__*/` marker. Edit the `FONTS` list in that script to add weights/italics.

## Authoritative source
The full ADS export (≈3000 lines incl. component-level tokens, dark theme, motion) lives at `design-references/tokens.css` in the project that uses this skill. For dark-theme values, motion curves, or component specifics not covered here, consult that file.
