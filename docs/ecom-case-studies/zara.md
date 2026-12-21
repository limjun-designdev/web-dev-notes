# zara.com

Tokens that change value, not components that change rules. The same `--spacing-05` or `--font-size-body-m` simply **means a bigger number from 1920px**. Very small type, a 12-column grid, BEM.

Pages studied: the US home page and one product page, read from a normal browser tab on 21 Dec 2026 — the site refuses automated clients. No collection page was opened, so the product grid is **read from the CSS only**.

| Layer | What they use |
| --- | --- |
| Framework | **Custom React app** (`#app-root`, own module loader — no Next / Nuxt markers) |
| Styling | **BEM** (`product-grid-product__figure`, `product-grid--is-zoom3`) with `:where()` scoping |
| Tokens | **1,289 custom properties** in three layers |
| Root font | 16px (default) |
| Type sizing | Fixed `rem` tokens × a global scale factor; **no `clamp()`** |
| Spacing | 17-step `--spacing-00…16` scale, re-valued at 1920px |
| Responsive | 768 is the main one; then 1024, 1367, **1920** and 2560 |
| Layout | 4-column grid on mobile, 12-column from 768 |

## CSS management — BEM plus `:where()`

- **BEM**: 1,562 of 2,270 class names use `__` or `--`.
- **`:where()` — 848 uses.** Scope is added without adding specificity:

```css
.product-grid-product:where(.product-grid-scope--storefront *) { width: … }
```

The rule only applies inside the storefront scope, but its specificity stays one class, so any modifier can still override it. This is their answer to the problem [cascade layers](../modern-css/cascade-layers.md) solve.

- **Three token layers**:

| Layer | Example | Unit |
| --- | --- | --- |
| Foundation | `--spacing-05`, `--font-size-body-m`, `--color-content-high` | rem |
| Layout | `--zds-layout-columns`, `--zds-layout-lateral-margin`, `--grid-column-gutter` | rem |
| Component library | `--mds-button-l-size-height: 40px`, `--mds-typo-body-m-font-size` | px |

The component library (`--mds-*`, under `[data-mds-theme=zara-light]`) is a separate system with its own px breakpoints (768 / 1280 / 1920 / 2560) — which is why the CSS mixes 1,736 `rem` with 1,344 `px`.

## Typography — small, light, one role = six tokens

Each text role has a full set of tokens, and a rule reads all of them:

```css
font-size: var(--font-size-label-m);
line-height: var(--line-height-label-m);
letter-spacing: var(--letter-spacing-label-m);
font-weight: var(--font-weight-label-m);
font-stretch: var(--font-stretch-label-m);
text-transform: var(--text-transform-label-m);
```

The opposite packaging from [lululemon](lululemon.md), which puts the whole style in one `font` token.

Resolved sizes, verified live at ten widths:

| Role | < 1024 | 1024 – 1919 | ≥ 1920 |
| --- | --- | --- | --- |
| body-s | 10 | 10 | 11 |
| body-m | 12 | 12 | 13 |
| body-l | 13 | 13 | 15 |
| label-xs | 10 | 10 | 12 |
| label-s | 11 | 11 | 12 |
| label-m | 12 | 12 | 13 |
| label-l | 13 | 13 | 14 |
| title-m | 13 | 15 | 18 |
| title-l | 16 | 18 | 22 |
| title-alt-l | 20 | 20 | 40 |

- Almost all UI text is **10 – 13px**, weight **300** (Helvetica Now Text). `title-l` tops out at 22px.
- Phones and laptops get exactly the same body sizes. Type only grows on **large monitors**.

## The star — tokens re-valued at 1920px

`:root` is redefined inside one media query, and every component follows:

```css
:root { --spacing-05: 1.25rem; --font-size-body-m: calc(.75rem * var(--zds-theme-scale-factor)); }
@media screen and (min-width: 120rem) {
  :root { --spacing-05: 1.5rem; --font-size-body-m: calc(.8125rem * var(--zds-theme-scale-factor)); }
}
```

The whole spacing scale moves up about one step — verified live:

| Token | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 12 | 14 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| < 1920 | 2 | 4 | 8 | 12 | 16 | 20 | 24 | 32 | 40 | 48 | 56 | 72 | 96 | 120 |
| ≥ 1920 | 4 | 8 | 12 | 16 | 20 | 24 | 32 | 40 | 48 | 56 | 64 | 80 | 112 | 160 |

Most used: `--spacing-02` 8px (222 uses), `03` 12px (195), `05` 20px (179), `06` 24px (135), `04` 16px (126).

It is the token version of [Locomotive](../case-studies/locomotive.md)'s stepped root font-size: one switch for big screens. But the root stays 16px, so user zoom and `rem` breakpoints are untouched, and each token can step by a different amount.

!!! note "The scale factor"
    Every type token is multiplied by `--zds-theme-scale-factor` (179 uses). The only value shipped is `1`, so today it does nothing. It is a single knob that could scale all type at once; what they use it for is not visible in this CSS.

## Layout and grid

Verified live:

| Token | < 768 | 768 – 1366 | 1367 – 1919 | 1920 – 2559 | ≥ 2560 |
| --- | --- | --- | --- | --- | --- |
| `--grid-columns` | 4 | 12 | 12 | 12 | 12 |
| `--grid-column-gutter` | 8 | 20 | 20 | 20 | 20 |
| `--zds-layout-columns` | 1 | 6 | 8 | 8 | 10 |
| `--zds-layout-lateral-margin` | 20 | 32 | 32 | 40 | 40 |
| `--layout-lateral-margin` | 20 | 48 | 112 | 120 | 120 |

The grid has no max-width (`--mds-grid-max-width-base: none`). Wide screens get **more columns and wider margins**, not a centred container. No `vw`-based sizing (48 `vw` uses in 890 KB).

## The e-commerce parts

**Product grid** (from the CSS, not measured live) — a product is sized in grid columns, not in a `grid-template-columns` rule:

```css
--grid-column-width: calc((100% - var(--grid-column-gutter) * 11) / 12);
.product-grid-product { width: calc(var(--grid-column-width) * 2 + var(--grid-column-gutter)); }  /* 2 of 12 columns */
```

The gaps are spacing tokens that change by breakpoint: column gap `--spacing-05` → `--spacing-08` (768) → `--spacing-13` (1920); row gap `--spacing-07` → `--spacing-09` → `--spacing-10`. Modifier classes switch the density — `product-grid--is-zoom1`, `--is-zoom2`, `--is-zoom3` — each with its own gap tokens.

**Product page** — measured live on one product page. It confirms the tokens on real elements:

| | 768 – 1023 | 1024 – 1366 | 1367 – 1919 | ≥ 1920 |
| --- | --- | --- | --- | --- |
| Layout columns | 6 | 6 | 8 | 8 (10 from 2560) |
| Side padding of the content | 32 | 32 | one layout column (186 at 1440) | 252 |
| Buy box width | 31% of content | 32% | 35% (368 at 1440) | 35% (490 at 1920), 30% at 2560 |
| Product title and price | 13 | 15 | 15 | 18 |
| Tag ("NEW") | 10 | 10 | 10 | 12 |
| Colour name, text links | 11 | 11 | 11 | 12 |
| Description | 12 | 12 | 12 | 13 |
| Gap between sections | 24 | 24 | 24 | 32 |
| Add button height | 40 | 40 | 40 | 48 |

- The product title is **15px, uppercase, weight 300** on a laptop — the same size as the price. Hierarchy comes from position and whitespace, not size.
- The main image is **2:3 at every width** (344 × 516 at 375px, 610 × 915 at 1440px).
- The Add button is not full width: it shares the row with a wallet button (`flex-grow: 2` and `1`), `min-width: 10.375rem`.
- Below 768px the page uses different markup; there I measured only the image and the price (13px).

**Controls** — button `min-height: 2.5rem` (40px, `3rem` from 1920), **radius 0**, label 13px. Tap target token `--layout-actionable-size: 2.5rem` (the mobile header icons measure 40 × 40). Mobile header 48px; from 768px the header-height token is 0 (my reading: the header floats over the content).

## Colour

Semantic tokens that point at primitives: `--color-content-high: var(--color-basic-black)`, `--color-content-mid: #757575`, `--color-background-low: #f7f7f7`. Black, white and greys only.

## Where it sits

|  | Type sizing | Big screens | Breakpoints | Class naming |
| --- | --- | --- | --- | --- |
| **On** | `clamp()` ladder | fluid up to 1920, then stops | one main (1024) | CSS Modules |
| **lululemon** | 3 fixed sets | more grid columns | 768 / 992 in rem | CSS Modules + `@layer` |
| **Zara** | fixed tokens, re-valued | **tokens step up at 1920 and 2560** | 768 + large-screen ladder | BEM + `:where()` |

!!! note "Why it earns its place"
    The clearest example of **responsive design done in the token layer**. Components never say "at 1920px use more padding" — they say `var(--spacing-05)` and the token changes underneath. It is also the only site in these notes that treats large monitors as a first-class target (46 rules at `120rem`, 12 at `160rem`) while leaving phone-to-laptop type identical.
