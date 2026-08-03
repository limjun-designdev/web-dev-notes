# exoape.com

The disciplined middle of the spectrum — the most textbook design-token setup of the case studies, and the best real-world proof of the [Text styles](../typography/text-styles.md) concept.

| Layer | What they use |
| --- | --- |
| Framework | **Nuxt 2 / Vue** — static-generated (`nuxt generate`) |
| Styling | Vue scoped styles + semantic classes + `is-` state classes + design tokens |
| Root font | 16px (default) |
| Type sizing | `vw` text-style tokens (size / line-height / letter-spacing per role) |
| Responsive | **One breakpoint (600px)**; two references (375 / 1440) |
| Layout | Mostly conventional — only section heights use `vw` / `vh` |

## Framework — Nuxt 2 / Vue (static)

`window.__NUXT__` + `/_nuxt/static/[buildId]/payload.js` + `state.js` — the classic **Nuxt 2 full-static** fingerprint. Like REF, it's Vue/Nuxt — two of the four case studies here run Nuxt.

## CSS management — the cleanest of the set

- **Vue scoped styles** (15 `data-v-*`) + **semantic classes** (`preloader`, `wordmark`, `menu-button`) + **`is-` state classes** (`is-loading`, `is-active`). Readable and disciplined, SMACSS-flavoured — no minification, no utilities, no BEM.
- A real **design-token layer**: colors as `--color-{name}` with systematic **alpha steps** (`--color-white-02/04/06/08` = 20/40/60/80%).

## Typography — text-styles as vw token-triplets

The star, and a real-world implementation of this doc's **Text styles** page. Every role gets a triplet:

```css
--font-s-h1: 10vw;      /* size */
--font-lh-h1: 10vw;     /* line-height */
--font-ls-h1: -0.347vw; /* letter-spacing */
--font-f-lausanne-400: "Lausanne-400";  /* family (weights 300/400/500) */
```

Roles `h0–h4`, `p`, `p-small` — each a **size + line-height + letter-spacing** bundle, all in `vw`. `1.111vw = 16px / 1440 × 100`, so type is pinned to a **1440px** desktop reference (REF's `designPx / ref × 100` formula, applied to a whole text-style system).

## Responsiveness — two references, ONE breakpoint

Only **one real breakpoint — 600/601px** (the compound queries are SCSS artifacts). The token set is **re-pinned** across it — verified live:

| Token | mobile · ref 375px | desktop ≥601px · ref 1440px |
| --- | --- | --- |
| --font-s-p | 3.733vw → 14px | 1.111vw → 16px |
| --font-s-h1 | 16vw → 60px | 10vw → 144px |
| --font-s-h0 | 25.6vw → 96px | 17.36vw → 250px |

**Mobile-first:** base tokens pinned to **375px**, switched to a **1440px** reference at 601px, each fluid within its band. No `clamp` → unbounded above 1440, like the others.

!!! note "The key decision — fluid type, conventional layout"
    Only **14** `vw` declarations touch layout, and 13 are `height` (full-viewport sections). Spacing/layout is *not* vw-scaled. A deliberate split: **type scales fluidly for brand impact; layout stays conventional for control.** The exact opposite of Watson, which put everything in vw.

## The spectrum — now four points

|  | Type sizing | Layout sizing | Breakpoints |
| --- | --- | --- | --- |
| **Utopia** | `clamp` (bounded) | fluid or fixed | flexible |
| **REF** | mostly Tailwind rem | `vw` for select heights | 768 / 1024 |
| **Exo Ape** | `vw` text-style tokens | mostly conventional | **one (600)** |
| **Watson** | `vw` | **everything** `vw` | 3 + aspect-ratio |

!!! note "Why it earns its place"
    The **disciplined middle**: the most textbook design-token setup here (semantic classes, color-alpha tokens, text-style triplets), fluid type but restrained layout. Its `--font-s / --font-lh / --font-ls` triplet *is* a composite typography token — the clearest real proof of the [Text styles](../typography/text-styles.md) concept.
