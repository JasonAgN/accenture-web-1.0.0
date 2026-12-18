---
name: accenture-presentation-web
description: Use when building an HTML website, microsite, one-pager, landing page, or web-based presentation/leave-behind that must follow Accenture branding (Accenture Design System / ADS) and ship as a self-contained single HTML file. Triggers include any request to "make a site/page for Accenture", an Accenture pitch/proposal/readout, or styling web content in Accenture's purple brand.
---

# Accenture Presentation Webs

## Overview
Build **self-contained, single-file HTML** sites that look unmistakably **Accenture** — and unmistakably *not* like a generic AI-generated landing page. These are websites that *support presentations* (microsites, one-pagers, multi-page sites, data/dashboard stories), not PowerPoint slides. You have full layout freedom; you do **not** have freedom over the brand system.

**Core principle:** Use the Accenture Design System (ADS) tokens by construction, and start from the provided `template.html`. Do not invent colours, fonts, spacing, or "AI website" tropes.

**Structure it like a WEBSITE, not a slide deck.** If they wanted slides they would use PowerPoint. There is no fixed section order and no "next slide" navigation. A full-bleed hero is *optional* — pages can open with a calm intro band, a two-column overview, or straight into content. Compose sections to fit the story.

## When to Use
- Any HTML site/page/microsite/one-pager/leave-behind branded for **Accenture**
- An Accenture pitch, proposal, capability readout, or data story as a web page
- When the deliverable must be **one HTML file** that renders offline with no network calls

**Not for:** real production web apps with build pipelines; non-Accenture branding; actual PowerPoint/PPTX generation.

## The Iron Rules (these are what make it Accenture, not generic)

1. **Self-contained = EMBED, never omit.** One `.html` file. All CSS, JS, fonts, logos, and icons inline. Zero network requests. "Self-contained" does **not** mean "drop the font and use system fonts" — it means embed the font. This is the #1 trap. Fonts are embedded by running `embed-fonts.py` (see Workflow); logos are already inline SVG in the template.
2. **Font is Graphik (real, bundled), fallback Arial.** Stack: `"Graphik", Arial, sans-serif`. The licensed Graphik woff2 files ship with this skill (`assets/fonts/`); `embed-fonts.py` base64-embeds them. Never replace the stack with a system-font stack (San Francisco/Segoe/Roboto). Before the script runs the page renders Arial (the ADS-sanctioned fallback) — acceptable, but always run the script to ship real Graphik.
3. **Use ADS tokens.** Colours, type, spacing come from `template.html` / `design-tokens.md`. The signature purple is `#A100FF` (core-300). Never substitute Tailwind indigo or invent hexes like `#0A0A0A`.
4. **SQUARE corners by default.** `border-radius: 0`. Rounded only for pills/avatars/numbered-step circles. No rounded shadow-cards.
5. **Light-first.** Predominantly white/neutral surfaces with purple accents; use **dark** intentionally for the cover/hero and for **black punchline bars** — not as a default-dark SaaS theme.
6. **Monoline SVG icons** (single-stroke, `currentColor`, purple). Never emoji, never filled/duotone icon sets, never ✗/✓ glyphs.
7. **Editorial, left-aligned, generous whitespace.** Eyebrow → headline → body. Not centered hero stacks.
8. **Solid numerals.** Big stats are solid purple text with a thin decoline rule — never `background-clip:text` gradient text.
9. **Use the real logo.** The exact Accenture wordmark and `>` mark are inline SVG in the template (header wordmark, footer `>` mark). Keep them; do not redraw the logo as text (`accenture>`), emoji, or a font character. Wordmark text colour = `currentColor` (black on light, add `.on-dark` for white); the chevron stays purple.
10. **`.measure` on text, not on `.wrap`.** Apply the `.measure` width limit to headings/paragraphs. Putting it on `.wrap` overrides the container width and centres the whole block — breaking left alignment.

## Workflow

1. **Copy `template.html`** to your working file. It already encodes every rule above: the ADS token set, the real Accenture logos (inline SVG), the monoline icon sprite, the component library, sticky header + scroll-spy nav, and footer.
2. **Compose the page like a website.** Replace the copy; add/remove/reorder `<section>` blocks to fit the story. The default opens with a calm `.intro` band — swap in the optional `.hero` only if a cover earns its place. See `components.md` for the full pattern library.
3. **Keep it self-contained.** No `<link>`, `<script src>`, `@import`, or external image. Brand visuals = CSS gradients + inline SVG only (no raster photos).
4. **Embed the fonts (final step):** run `python3 embed-fonts.py yourfile.html`. It replaces the `/*__GRAPHIK_FONT_FACES__*/` marker with base64 Graphik and prints a self-contained check. Do **not** paste base64 by hand.
5. **Verify visually.** Render and screenshot before declaring done (see Verification).

## Components (in `template.html`, documented in `components.md`)
| Component | What it is |
|---|---|
| Logos | Real Accenture wordmark (header) and `>` mark (footer), inline SVG |
| Eyebrow / kicker | UPPERCASE, semibold, tracked label with purple **decoline** bar |
| Intro band | Calm light page-top (eyebrow, headline, lead, meta row) — the default opener |
| Hero / cover | *Optional* deep purple gradient + diagonal light streaks, white headline |
| Two-column + feature list | Heading left, body + monoline-check bullet list right |
| Stat grid | Huge **solid** purple numerals, decoline rule stepped through the purple ramp |
| Punchline bar | Full-width **black** band, big purple stat + white headline |
| Before/after panels | Square `neutral-100` panel vs. deep-purple panel, uppercase mini-label |
| Cards | Square, top accent-bar grows 0→4px on hover, monoline icon |
| Process steps | Purple numbered circles |
| CTA band | Purple gradient + diagonal streaks, expressive sliding-arrow button |

## Quick Reference — brand tokens
- Purple ramp: `#E6DCFF` `#C2A3FF` `#A100FF`(signature) `#7500C0` `#460073`
- Neutrals (cool): `#FFFFFF` `#F1F1EF` `#CFCFCF` `#808080` `#555555` `#202020` `#000000`
- Secondary (infographics only): blue `#224BFF`, aqua `#05F2DB`, pink `#FF50A0`
- Weights: 300 / 400 / 500 / 600 / 700. Headings tight (negative tracking); eyebrows tracked +.
- Spacing: 4px scale. Corners: 0 (square). Logos: real inline-SVG Accenture wordmark (header) + `>` mark (footer); tiny copyright in footer.
- Full token values + the authoritative `tokens.css` export: see `design-tokens.md`.

## Anti-Patterns — the "generic AI website" tells to avoid
| ❌ Generic | ✅ Accenture |
|---|---|
| System font stack ("self-contained so no fonts") | Embed Graphik woff2; else Arial — never system stack |
| Tailwind indigo / random hexes / `#0A0A0A` | ADS tokens; `#A100FF` purple, `#000000` black |
| Rounded shadow cards with hover-lift | Square cards, accent-bar grows on hover |
| Centered hero, gradient **text** | Left-aligned editorial; solid purple numerals |
| Radial purple "glow" blobs | Crisp linear gradient + diagonal light streaks |
| Emoji / filled / ✗✓ icons | Monoline single-stroke SVG in purple |
| Default-dark SaaS theme | Light-first; dark only for cover + punchline bars |
| `clamp()` with arbitrary sizes | Type ramp derived from ADS sizes |
| "Get Started" CTA clichés | Plain confident verbs; expressive sliding-arrow button |

## Red Flags — STOP if you catch yourself
- Reaching for `font-family: -apple-system, ...` → embed Graphik or use Arial.
- Writing `border-radius: 8px/12px/1rem` on a card → square it.
- Writing `background-clip: text` on a stat → make it solid.
- Adding an emoji as an icon → use the monoline sprite.
- Linking a Google Font, CDN, or external image → inline everything.

## Verification (before saying "done")
- [ ] Ran `python3 embed-fonts.py file.html` — it printed `self-contained OK` and the file grew (~+250KB of base64 Graphik).
- [ ] Single file opens with no network — everything renders; `grep` finds no `http`, `@import`, or `<link>`.
- [ ] Font stack begins with `"Graphik"`; headings actually render in Graphik (not Arial/system).
- [ ] Real Accenture wordmark shows in the header and the `>` mark in the footer (no text-drawn `accenture>`).
- [ ] Render + screenshot (headless Edge/Chrome: `--headless --screenshot --window-size=1440,N`) and eyeball against the anti-pattern table — left-aligned, square corners, monoline icons, light-first.
