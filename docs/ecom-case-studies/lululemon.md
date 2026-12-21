# lululemon.com

The textbook token system. A full semantic token layer, **three fixed type sets instead of fluid type**, and a product grid that adds a column every 490px instead of at named breakpoints.

Pages studied: one collection page (`/c/we-made-too-much`) and one product page, read from a normal browser tab on 21 Dec 2026 — the site refuses automated clients.

| Layer | What they use |
| --- | --- |
| Framework | **Next.js / React**, split into several apps (`layout`, `cdp-app`, `pdp-app`) |
| Styling | **CSS Modules** (`product-tile_productTile__Ldbjw`) inside `@layer`, plus a few global classes (`zest-type-*`) |
| Tokens | **302 root custom properties** — two sets, `--lll-*` and `--zest-*` (Zest is used far more, so it looks like the newer one) |
| Root font | 16px (default) |
| Type sizing | **Fixed `rem`**, three token sets: mobile / tablet / desktop. One `clamp()` in 1.37 MB of CSS |
| Spacing | 20-step `--zest-spacing-*` scale |
| Responsive | **Two breakpoints, in rem**: `48rem` (768) and `62rem` (992) |
| Layout | Full-bleed product grid, container queries on the tile |

## CSS management — modules, layers, tokens

- **CSS Modules**: 4,586 of 6,525 class names have the `name__hash` form.
- **`@layer`** — 172 uses: `zest.components` (165) and `zest.utilities` (6). Component CSS sits in a named cascade layer, so page-level CSS always wins without specificity fights. See [Cascade layers](../modern-css/cascade-layers.md).
- **Tokens** by family:

| Family | Count | Example |
| --- | --- | --- |
| `--zest-color-*` | 106 | `--zest-color-text-subdued: #757575` |
| `--zest-type-*` | 37 | `--zest-type-body-small` |
| `--zest-layer-*` | 28 | `--zest-layer-region-modal: 70000` |
| `--zest-spacing-*` | 20 | `--zest-spacing-200: 1rem` |
| `--zest-grid-*` | 10 | `--zest-grid-max-width: 85rem` |
| `--zest-radius-*` | 7 | `--zest-radius-1000: 62.5rem` |
| `--lll-*` (second set) | 86 | `--lll-color-text-default: #000` |

Colour tokens are **semantic only** — role and state (`text` / `surface` / `border` / `icon` / `interactive` × `default` / `subdued` / `disabled` / `hover` / `error`…). No primitive palette (`grey-500`) is shipped. Compare [Color primitives](../css-architecture/color-primitives.md).

## The star — a whole text style in one custom property

Each text style is a single token holding the `font` shorthand:

```css
--zest-type-heading-large: 400 4rem/1.1 "Saans", "Helvetica Neue", Helvetica, Roboto, sans-serif;
--zest-type-body-small:    400 0.875rem/1.4 "Saans", …;
```

and a component applies it with one declaration:

```css
.tabs_heading { font: var(--zest-type-heading-mobile-large); letter-spacing: -4%; }
@media (min-width: 48rem) { .tabs_heading { font: var(--zest-type-heading-tablet-large); } }
@media (min-width: 62rem) { .tabs_heading { font: var(--zest-type-heading-large); } }
```

There are 944 `font: var(--…-type-…)` uses and only 58 `font-size` declarations in the whole CSS. Letter-spacing cannot go in the `font` shorthand, so it is written next to it — as a **percentage** (`-2%`, `-4%`).

Headings have three tokens each. Resolved values, verified live (English):

| Heading token | Mobile | Tablet | Desktop | Line-height |
| --- | --- | --- | --- | --- |
| extra-extra-large | 56 | 80 | 100 | 1.1 |
| extra-large | 50 | 64 | 72 | 1.1 |
| large | 36 | 56 | 64 | 1.1 |
| medium | 28 | 32 | 40 | 1.2 |
| small | 24 | 24 | 28 | 1.3 |
| extra-small | 20 | 20 | 24 | 1.3 |

Body and label styles do **not** change with the viewport: 10 / 12 / 14 / 16 / 18 / 20 / 26px, line-height 1.4, weight 400 (body) or 500 (label). The most used are `body-small` 14px (155 uses) and `body-medium` 16px (87).

!!! note "Tokens per language"
    The same tokens are redefined under `:root:lang(de-DE)` and `:root:lang(ko-KR)`. German gets smaller headings (`heading-large` is `2.5rem`, not `4rem`) because the words are longer; Korean gets Noto Sans KR and a 1.5 line-height. The components do not change at all.

## Spacing, radius, layers

**Spacing** — the token number is the pixel value × 12.5, so `100` = 8px:

| Token | 25 | 50 | 100 | 150 | 200 | 250 | 300 | 400 | 500 | 600 | 800 | 1000 | 1200 | 1600 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| px | 2 | 4 | 8 | 12 | 16 | 20 | 24 | 32 | 40 | 48 | 64 | 80 | 96 | 128 |

Most used: `200` (535 uses), `100` (505), `150` (497), `300` (485), `50` (432). Nothing in the spacing scale is fluid.

**Radius** — two values do nearly all the work: `--zest-radius-1000` (pill, 126 uses) and `--zest-radius-50` (about 5px, 92 uses).

**Layers** — `z-index` is tokenised in three tiers: regions (`sticky: 10000`, `navigation: 20000`, `overlay: 30000`, `popover: 40000`, `toast: 50000`, `drawer: 60000`, `modal: 70000`), areas (1000 – 9000) and points (100 – 900). Inside a component the common value is `var(--zest-layer-point-1)`.

## Responsiveness — three fixed ranges

| Range | Query | Uses |
| --- | --- | --- |
| Mobile | `max-width: 47.938rem` | 487 |
| Tablet | `min-width: 48rem` (and `max-width: 61.938rem`) | 729 |
| Desktop | `min-width: 62rem` | 764 |

Breakpoints are in **rem**, so they follow the user's browser font size. Hover styles sit in `(hover:hover) and (pointer:fine)` (191 uses); touch-only styles in `(hover:none) and (pointer:coarse)` (145).

Page gutter, measured: 12px mobile, 20px tablet, 40px desktop. No fluid values — 56 `vw` uses against 5,469 `rem`.

## The e-commerce parts

**Product grid** — one column per 490px of viewport, written as media queries on a custom property:

```css
.productGrid { --grid-columns: 2; grid-template-columns: repeat(var(--grid-columns), minmax(0, 1fr)); gap: var(--zest-spacing-1); }
@media (min-width: 48rem) { .productGrid[data-layout=default] { --grid-columns: 3; } }
@media (min-width: 62rem) and (min-width: calc(490px * 3 + 1px)) { .productGrid[data-layout=default] { --grid-columns: 4; } }
@media (min-width: 62rem) and (min-width: calc(490px * 4 + 1px)) { .productGrid[data-layout=default] { --grid-columns: 5; } }
/* …continues to 12 columns */
```

| Viewport | < 768 | 768 – 1470 | 1471 – 1960 | 1961 – 2450 | 2451+ |
| --- | --- | --- | --- | --- | --- |
| Columns | 2 | 3 | 4 | 5 | 6 |

Verified live at 600, 1200, 1500, 2000 and 2500px. The result: **a tile is never wider than 490px**, on any screen, with no max-width container. The gap is 1px and the grid runs edge to edge.

A view switch sets `data-layout`: `default`, `minimal` (3 columns mobile, 6 from 768) or `expanded` (1 column).

**Product tile** — a container, so it adapts to its own width as the column count changes (class names shortened here):

```css
.productTile { container: product-tile / inline-size; }
@container product-tile (width >= 300px) { .productAttributes { flex-direction: row; justify-content: space-between; } }
@container product-tile (width <= 200px) { .price { display: flex; flex-direction: column; } }
```

See [Container queries](../modern-css/container-queries.md). Tile measurements: image 5:6, text padding 16px top / 12px (mobile) or 20px sides / 32px bottom, name 16px weight 500, colour and price 14px, swatch 24px. None of the text sizes change with the viewport.

**Product page** — measured live on one product page.

From 992px the page is a two-column grid with a **fixed-width buy box**:

```css
.pdpAboveTheFold { grid-template-columns: 1fr var(--pdp-aside-width); }   /* --pdp-aside-width: 440px */
.carouselContainer { height: min(100svh - var(--header-offset), (100vw - var(--pdp-aside-width, 0px)) * 6/5); }
```

- The buy box is 440px at every desktop width (verified 992 → 2400), with 24px side padding, so its content is always 392px. Only the gallery grows.
- The gallery height is the **viewport height minus the header**, capped so one 5:6 image still fits the gallery width. Measured in a 900px-tall window: images 683 × 820 from 1200 to 2400px wide. The gallery is `position: sticky`.
- Below 992px it is one column; buy box padding 12px (mobile) or 20px (tablet).

| Buy box part | Size |
| --- | --- |
| Gap between sections | 32px |
| Product title | 28px mobile, 32px tablet, **28px desktop** (smaller again, because the column is narrow) |
| Price | 14px |
| Colour swatch | 48px round, 4px gap |
| Size grid | `repeat(auto-fill, minmax(5rem, 1fr))`, gap 12px — 3 columns at 375, 4 in the desktop buy box |
| Size tile | 44px tall, min-width 80px, radius about 5px, text 14px |
| Add to bag | 44px tall, full width, pill, 14px weight 500 |

**Controls** — button `min-height: 2.75rem` (44px), pill radius, label 14px weight 500, padding 12px 20px. Filter button 40px mobile, 44px desktop. Header 56px mobile, 80px desktop.

!!! note "One thing driven by JavaScript"
    The page title's size class (`zest-type-heading-small` / `-medium` / `-large`) is chosen in JavaScript, not CSS. At tablet width I measured 24px when arriving from a mobile width and 32px when arriving from desktop. Mobile (24px) and desktop (64px) were stable.

## Where it sits

|  | Type sizing | Fluid values | Breakpoints | Tokens in CSS |
| --- | --- | --- | --- | --- |
| **On** | `clamp()` ladder | type + 4 spacings | one main (1024) | none (compiled away) |
| **lululemon** | 3 fixed sets per heading | **none** | two, in rem (768 / 992) | **302, semantic** |

!!! note "Why it earns its place"
    The cleanest real example in these notes of [design tokens](../css-architecture/design-tokens.md) done fully: semantic colour roles, a spacing scale, a `z-index` scale, and a text style held in a single `font` token. It also shows the non-fluid answer to responsive type — **three fixed sets, swapped at two breakpoints** — and three modern features in production: `@layer`, named container queries, and column counts derived from a maximum tile width.
