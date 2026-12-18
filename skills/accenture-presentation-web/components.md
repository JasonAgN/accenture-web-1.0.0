# Component & Pattern Library

All components live, working, in `template.html`. This file documents how to use, vary, and combine them. Copy from the template; adjust copy and structure freely. Keep the tokens and the iron rules in `SKILL.md`.

## Structure it like a website
No fixed order, no "slides", no present/next navigation. Compose sections to fit the story. A common, effective rhythm — but not a rule:
`intro band (light) → overview (two-col) → stat grid → punchline (black) → before/after → cards → CTA → footer`.
Alternate surface and weight; light-first with intentional dark moments (punchline bar, CTA, optional hero). Don't stack many dark sections.

## Logos (real Accenture artwork — already inline in the template)
- **Wordmark** (`.acn-wordmark`) in the header: text is `currentColor` (black on light; add `.on-dark` for white on dark), chevron stays purple. Set height via CSS (~22–26px).
- **`>` mark** (`.acn-gt`) in the footer / as a brand accent: `currentColor` (default purple). Keep the exact SVG; never substitute a text `>` or font glyph for the logo.
- The white wordmark variant exists at `assets/Acc_Logo_White_Purple_RGB.svg` if you need it as a standalone reference.

## Intro band (default opener)
Calm, light page-top: eyebrow → `.h1` → `.lead` → optional `.intro-meta` row (small uppercase key + value, separated by a top rule). Use this instead of a hero when a full cover isn't warranted — which is most of the time.

## Eyebrow (kicker)
```html
<span class="eyebrow">The Problem</span>          <!-- purple decoline bar + tracked uppercase -->
<span class="eyebrow on-dark">Engagement Brief</span> <!-- white, for dark backgrounds -->
```
Always pair with an `.h2`/`.h3` headline. The `::before` is the **decoline** (4px×32px purple bar) — a signature accent.

## Hero / cover (OPTIONAL)
Only when a cover earns it — otherwise use the intro band. Deep purple linear gradient (`core-500→core-400→core-300`) + three thin diagonal light streaks (in `::before`). White headline, lead at 85% white. **Use linear gradients and streaks — never a radial glow.** The `.hero` CSS is in the template; swap it in for the `#intro` section if wanted.

## Two-column + feature list
`.cols` = heading column (eyebrow + `.h2`) beside a wider body column. Use `.feature-list` for benefit bullets: each `<li>` is a monoline `#i-check` icon + text, separated by hairline rules. Good for "what it is" / "what's included" sections.

## Stat grid
Huge **solid** purple numerals + a decoline rule that steps through the ramp across columns (`core-300 → 400 → 500 → 200`). Each cell: `.num`, `.rule`, `<h4>` label, `.small` caption. 2–5 columns auto-fit. Never gradient-clip the number.

## Punchline bar
Full-width **black** band. One oversized purple stat (`.big`) beside a white headline + muted body. Use for the single most important number/claim on the page.

## Before / after & comparison panels
Two square panels: `.panel` (neutral-100) and `.panel.is-after` (deep purple, white text), each with an uppercase `.label`. For neutral comparisons, use two `.panel` blocks without `is-after`.

## Cards
Square `.card` on `neutral-100`, monoline icon, title, body. Top accent bar grows `0→4px` on hover (`::before`). Do **not** add border-radius, drop shadows, or translate-Y lift.

## Process steps
Purple numbered circles (`.step .n`), title, body. Auto-fit columns. For a vertical timeline, stack them and add a left purple rule.

## Buttons
`.btn-primary` (purple), `.btn-secondary` (outline on light), `.btn-ghost` (outline on dark). Add `<span class="arr">→</span>` for the expressive sliding-arrow on hover. Square corners.

## Monoline icon sprite
Defined once near `<body>` top, used via `<svg class="icon"><use href="#id"/></svg>`. Single stroke, `currentColor` (set `color`), `stroke-width:1.75`. Available ids:
`i-target i-growth i-gear i-bulb i-globe i-check i-people i-chart i-doc i-shield i-clock i-network i-search i-rocket`
Need another? Draw it in the same style: 24×24 viewBox, `fill:none`, strokes only, rounded caps/joins, ~1.75 stroke. Never use emoji or filled icons.

## Secondary colours (charts/infographics only)
`--sec-blue #224BFF`, `--sec-aqua #05F2DB`, `--sec-pink #FF50A0`. Use sparingly to differentiate data series; purple ramp remains primary. Body text/UI stays black/neutral + purple.

## Navigation
Default is a normal website: sticky header, anchor-link nav, smooth scroll, and a scroll-spy that highlights the active section (in the template's `<script>`). No slide/present mode — this is a website. For longer sites, sections are the natural unit; for a multi-*page* feel in one file, you can show/hide section groups with a little JS, but keep it sendable as a single file.

## Tables & dense content
Use `neutral-100` zebra rows, no vertical borders, a 2px purple bottom-border on the header row, left-aligned. Keep it airy; this is editorial, not a spreadsheet.

## Quotes / pull-quotes
Large `.h3` weight, black, with a leading purple decoline or a purple `>` mark. Attribution in `.small` `neutral-400`.
