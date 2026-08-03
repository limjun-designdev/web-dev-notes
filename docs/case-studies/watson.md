# watson.la

An Awwwards **Site of the Month** winner, reverse-engineered live from its stylesheet. The polar opposite of REF: a bespoke, no-framework build where the *entire* layout scales off a single variable.

| Layer | What they use |
| --- | --- |
| Framework | **None** — hand-built; single `d.js` + `d.css` |
| Styling | Bespoke, ultra-terse minified classes (~50 total); no Tailwind / BEM / framework |
| Root font | 16px (default) |
| Sizing | One unit — `--vw` — drives **every** dimension via `calc()` |
| Responsive | 3 width bands + **aspect-ratio** queries (16/9) |
| Extras | Named easing-curve library → bespoke animation engine (WebGL/canvas) |

## Framework — fully bespoke

No React / Vue / Next / Nuxt / Astro / Webflow / WP. Just GTM + a single `/static/js/d.js` and `/static/css/d.css` (custom build output), empty `<html class>`, no framework globals. The CSS ships a full library of named easing curves (`--o1…--o6`, `--io1…--io6`) — the fingerprint of a **custom animation engine**.

## CSS management — terse & minified

Only **~50 classes**, names like `_`, `z-s`, `c0-main-l-t-c-a`. Not Tailwind, BEM, or scoped-hash — a **hand-structured, build-minified** system in one CSS file. The opposite pole from utility-first: hyper-optimized craft over convention.

## The whole layout scales off ONE variable

```css
:root { --vw: 0.026vw; }        /* "one design pixel"  (0.026 ≈ 100 / 3840) */
body  { font-size: calc(var(--vw) * 52); }
```

`--vw` = one pixel of a **3840px (4K) design frame**, expressed in viewport width. Then **every** dimension is `calc(var(--vw) × designPx)`. I counted **409 declarations** using it — essentially the whole stylesheet:

| Property | uses | Property | uses |
| --- | --- | --- | --- |
| width | 88 | height | 15 |
| padding-top | 59 | line-height | 14 |
| margin-left | 54 | font-size | 13 |
| padding-bottom | 33 | top / left / right / bottom | 58 |
| margins (all) | 107 | text-indent, min-height | 2 |

Width, padding, margin, absolute position, height, line-height, *and* font-size are all the same unit. The page is **one proportional canvas that zooms with the viewport** — pixel-perfect fidelity to the 4K design at any width, zero per-property media queries for sizing. *(Verified: at 2560px, `0.026vw × 52 = 34.6112px` body — exact.)*

## Breakpoints — minimal + aspect-ratio aware

Only **3 width bands** (`<1400`, `1400–2000`, `>2000`) plus `(min / max-aspect-ratio: 16/9)`. The width bands re-pin the `--vw` scale so it stays legible on small and huge screens (that re-pinning lives in `d.js` — CSS defines `--vw` only once). The **aspect-ratio queries** reveal a **full-viewport, cinematic layout** — deciding whether to pin scaling to width vs height so full-bleed sections always fit.

## The fluid spectrum — where each site sits

The real payoff of studying all three: one axis, selective → total fluidity.

|  | Unit | Scope | Respects zoom? |
| --- | --- | --- | --- |
| **Utopia** | clamp(min, rem+vw, max) | per-property, bounded | Yes (rem) |
| **REF** | vw = px / size-ref × 100 | selective; rest rem | mixed |
| **Watson** | calc(--vw × px) | **everything**, unbounded | No (pure vw) |

!!! warning "The trade-off they accepted"
    Because **font-size is also `vw`-based**, the site **doesn't respect the user's browser font-size / zoom** the way `rem` would. That's the deliberate cost of pixel-perfect scaling — ideal for a controlled, cinematic brand experience, worse for user text-scaling / accessibility. REF hedged (rem + 62.5%); Watson went all-in on fidelity. That's the core judgment call separating them.

!!! note "Why it works here"
    It's an **Awwwards Site of the Month** — a brand showcase where cinematic fidelity *is* the product. “Everything scales off one `--vw`” buys **exact design fidelity with almost no responsive CSS** — the right bet for a bespoke, motion-led showcase, and the wrong bet for a content/app site that needs accessible, reflowing text. Same technique, opposite verdict depending on the job.
