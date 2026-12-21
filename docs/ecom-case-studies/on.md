# on.com

The first e-commerce study, and the opposite of the agency set: **everything in `rem`, bounded `clamp()` everywhere, one main breakpoint.** A fluid type ladder where each heading also moves up one step at the breakpoint.

Pages studied: a collection page (`/en-us/shop/womens/apparel`) and a product page. Measured 21 Dec 2026, viewport swept 320 → 2560px in 20px steps.

| Layer | What they use |
| --- | --- |
| Framework | **Nuxt 3 / Vue** — the HTML response is an empty shell (`<div id="__nuxt">`), rendered client-side |
| Styling | **CSS Modules** (`_button_sfcvn_29`) — one CSS file per component, 63 files for the two pages |
| Tokens | **None in the shipped CSS** — values are compiled in from SCSS |
| Root font | 16px (default), never changed |
| Type sizing | **`clamp()` ladder** — 9 fluid steps, 360 → 1920px |
| Spacing | `rem` on a 4px grid + 4 fluid values for gutter, grid gap and section gap |
| Responsive | **One main breakpoint (1024px)**; 768 for a few layouts; 1200 / 1440 / 1800 rare |
| Layout | 12-column grid, **no max-width** — gutters grow with the viewport instead |

## CSS management — component CSS, tokens compiled away

- **CSS Modules**: 1,376 of 1,510 class names have the `_name_hash_line` form. No BEM, no utilities, no global classes beyond `.srOnly`, `.truncate`, `.desktopOnly`, `.mobileOnly`.
- **No design-token custom properties.** There is no `--color-*`, `--space-*` or `--font-*` anywhere. The 146 custom properties that exist are all **component switches** (`--field-border-color`, `--chip-height`, `--product-information-label-color`) — a variant class sets them, the base rule reads them.
- The tokens live in **SCSS**. Two pieces of evidence: the same value strings repeat hundreds of times, and a leftover `:export` block ships the breakpoint map:

```css
:export{mobile:360;mobileLarge:412;tablet:768;tabletLarge:1024;
        desktop:1200;desktopLarge:1440;desktopHuge:1800;desktopGigantic:2500}
```

!!! note "Verified vs inferred"
    Verified: the class-name counts, the custom-property list, the `:export` block. Inferred: that the source is SCSS with a typography mixin — I only see the compiled output.

## Typography — a `clamp()` ladder

Every text style is emitted as the same five-property bundle, always in this order — a composite [text style](../typography/text-styles.md), written by a mixin:

```css
letter-spacing: -.01em;
font-family: On, Noto Sans JP, Noto Sans KR, system-ui, …;
font-size: clamp(1.625rem, 1.52rem + .45vw, 2.0625rem);
font-weight: 700;
line-height: 1.2;
```

The sizes form a ladder. **Each step's maximum is the next step's minimum**:

| Step | 360px → 1920px | `font-size` | Uses |
| --- | --- | --- | --- |
| 1 | 12 → 14 | `clamp(.75rem, .72rem + .13vw, .875rem)` | 13 |
| 2 | 14 → 16 | `clamp(.875rem, .84rem + .13vw, 1rem)` | 52 |
| 3 | 16 → 20 | `clamp(1rem, .94rem + .26vw, 1.25rem)` | 55 |
| 4 | 20 → 26 | `clamp(1.25rem, 1.16rem + .39vw, 1.625rem)` | 30 |
| 5 | 26 → 33 | `clamp(1.625rem, 1.52rem + .45vw, 2.0625rem)` | 25 |
| 6 | 33 → 42 | `clamp(2.0625rem, 1.93rem + .58vw, 2.625rem)` | 26 |
| 7 | 42 → 53 | `clamp(2.625rem, 2.46rem + .71vw, 3.3125rem)` | 14 |
| 8 | 53 → 68 | `clamp(3.3125rem, 3.08rem + .97vw, 4.25rem)` | 7 |
| display | 53 → 86 | `clamp(3.3125rem, 2.81rem + 2.14vw, 5.375rem)` | 4 |

- Ratio between steps is about **1.27** from 16px up.
- Small UI text stays **fixed**: `.75rem`, `.875rem`, `1rem` (78 uses) — chips, buttons, labels, footer links.
- Line-height is **unitless**: `1.5` body (most uses), `1.1` / `1.2` headings.
- Letter-spacing in `em` for headings (`-.01em` from step 5, `-.02em` / `-.03em` at the top); in `rem` for the uppercase mono labels (`.045rem` – `.105rem`).
- Three families: **On** (custom Diatype, 400 / 500 / 700), **On Mono** for labels, breadcrumbs and the ticker, and one serif accent (Suisse Works).

## The star — fluid inside a step, one step up at the breakpoint

Headings are fluid *and* stepped. Below 1024px a heading uses step N; at 1024px the same heading switches to step N+1. Verified live on the collection page:

| Viewport | Page title (h1) | Section h2 | Card title | Card price |
| --- | --- | --- | --- | --- |
| 360 | 42 | 33 | 14 | 12 |
| 768 | 44.8 | 35.3 | 14.4 | 12.5 |
| 1020 | 46.6 | 36.8 | 14.8 | 12.8 |
| **1024** | **59.2** | **46.6** | 14.8 | 12.9 |
| 1440 | 63.2 | 49.6 | 15.3 | 13.4 |
| 1920 | 67.9 | 53 | 15.9 | 14 |
| 2560 | 68 | 53 | 16 | 14 |

So a step only ever grows about 26% across the whole range — **gentle fluid, never dramatic** — and the big change in hierarchy happens once, at the breakpoint. Above 1920px everything stops.

The product page shows the same tool used the other way: the product title is step 6 on mobile (33px), drops to **step 5 on desktop** (28.9px at 1024) because the buy box is a narrow column, then goes back to step 6 at 1800px.

## Spacing — rem grid plus four fluid values

Fixed spacing is `rem` on a 4px grid: `1rem` (152 uses), `.5rem` (106), `.25rem` (85), `1.5rem` (82), `.75rem` (70), `2rem` (48), `2.5rem` (37).

Only four spacings are fluid, and they are pinned to a **375px** and a **1440px** design:

| Role | Declaration | 375 | 768 | 1024 | 1440 | 1920 | 2560 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Page gutter, mobile | `clamp(1rem, 4.2667vw, 2rem)` | 16 | 32 | — | — | — | — |
| Page gutter, desktop | `max(2rem, 3.33vw)` | — | — | 34 | 48 | 64 | 85 |
| Grid gap, desktop | `clamp(1rem, 1.6667vw, 2rem)` | — | — | 17 | 24 | 32 | 32 |
| Section gap | `clamp(3rem, 2.27rem + 3.11vw, 6rem)` | 48 | 60 | 68 | 81 | 96 | 96 |

The gutter and grid-gap rows are measured live. The section-gap row is measured at 375 and 768 and calculated from the declaration above that; the product page overrides it to a fixed `6rem` from 1024px.

`4.2667vw × 375 = 16px` and `3.33vw × 1440 = 48px` — the Figma value divided by the frame width, the same formula as [REF](../case-studies/ref.md) and [Exo Ape](../case-studies/exoape.md), but wrapped in `clamp` / `max` so it has a floor.

!!! note "No container max-width"
    The page never gets a centred fixed-width container. The desktop gutter is `max(2rem, 3.33vw)` with **no upper bound**, so at 2560px it is 85px and a product card is 791px wide. Type stops growing at 1920, layout does not.

## Responsiveness — one breakpoint does the work

| Breakpoint | Uses in `@media` | What changes |
| --- | --- | --- |
| **1024** | 309 of 393 | Nearly everything: nav, grid columns, heading step, gutter formula |
| 768 | 53 | A few layouts (footer 1 → 12 columns, 2-up content) |
| 1200 / 1440 | 20 | Small tweaks |
| 1800 | 10 | Buy box narrows, product title up a step |

Range syntax throughout (`@media (width>=1024px)`). Mobile-first: 263 `width>=1024px` against 20 `width<=1023px`. Hover styles sit inside `@media (hover:hover)`.

## The e-commerce parts

**Collection grid** (verified live):

| | < 1024 | ≥ 1024 |
| --- | --- | --- |
| Columns | 2 | 3 (up to 2560) |
| Gap between cards | 4px | 4px |
| Image ratio | 1:1 | 1:1 |
| Grid edge | full bleed (cards touch the screen edge) | inside the gutter |
| Card text padding | 12px | 12px |

Card text: label 12px mono uppercase (fixed), title step 2 bold, colour and price step 1.

**Product page** — below 1024px it is one column with a sticky "Add to bag" bar at the bottom. From 1024px:

- The buy box is an absolutely positioned right column, **35.3vw** wide (28vw from 1800px), padding `94px 28px 28px`.
- The gallery height comes from the **viewport height**, not the width: `height: calc(100svh - var(--viewport-height-subtract) - 5.625rem)`. Images are 4:5, so their width follows. Verified: at a 1440px-wide window the image is 506 / 706 / 906px tall at window heights 700 / 900 / 1100.
- Result: gallery and buy box always fit in one screen, whatever the window size.

**Controls** — all fixed, none fluid:

| Control | Size |
| --- | --- |
| Primary button | 48px tall, `border-radius: 2.5rem`, 16px / 700, padding `0 1.5rem` |
| Small button (used in the buy box) | 40px tall |
| Filter chip | 48px tall |
| Icon button / favourite | 48 × 48 / 40 × 40 |
| Text input | 64px tall, label inside the field |
| Colour swatch | 56px (64px from 1800px) |
| Accordion header | 56px mobile, 72px desktop |
| Focus ring | `box-shadow: 0 0 0 .25rem #2f7efe` — 155 `:focus-visible` rules |

Mobile navigation is a **bottom tab bar** (search, bag, assistant, account, menu), not a top hamburger.

## Colour

Hex only, no colour functions. Black, white and five greys (`#333`, `#4d4d4d`, `#666`, `#ccc`, `#e5e5e5`) carry the whole UI. Accents are functional: `#2f7efe` focus, `#ed0000` error, `#995c00` product label.

For the three e-commerce sites side by side, see the table at the end of [Zara](zara.md).

## The spectrum — agency vs e-commerce

|  | Type sizing | Layout sizing | Breakpoints | `clamp()` |
| --- | --- | --- | --- | --- |
| **Exo Ape** | `vw` text-style tokens | mostly conventional | one (600) | none |
| **Watson** | `vw` | everything `vw` | 3 + aspect-ratio | none |
| **Locomotive** | px + rem, stepped root | rem | many | none |
| **On** | `clamp()` ladder in rem | rem + 4 fluid values | **one main (1024)** | **305 uses** |

Units in On's CSS: 2,818 `rem`, 486 `px`, 398 `vw` (almost all inside `clamp` / `max`).

!!! note "Why it earns its place"
    The agency sites let type scale without limits for impact. On does the reverse: **every fluid value has a floor and a ceiling**, the root stays 16px so user zoom works, controls are fixed sizes that meet touch targets, and one breakpoint handles the real layout change. It is the closest real example of the [Utopia](../utopia/type.md) approach in these notes — and the first of seven studied sites to use `clamp()` at all.
