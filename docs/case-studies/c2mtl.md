# c2mtl · koki-kiko

The traditionalist of the set — a partner/sales page that deliberately goes *conventional*: BEM, rem type, and a full breakpoint ladder. Robustness over cinema.

| Layer | What they use |
| --- | --- |
| Framework | **Nuxt 2 / Vue** static — the third Nuxt site here |
| Styling | **BEM** (global, not scoped) + a few utilities; Lenis; Neue Montreal (Web Font Loader) |
| Root font | 10px (62.5% trick) → rem is px-easy |
| Type sizing | Mostly **rem** (23 decls); a handful of `vw` hero headings (5) |
| Responsive | **Breakpoint ladder** 768 / 1024 / 1240 / 1920 + **height queries** |
| Extras | WebGL logo; GTM + GA + FB Pixel (it's a conversion page) |

## CSS management — BEM, and why it fits

Textbook `block__element--modifier`: `background__wrapper--peach`, `nav-toggle__svg--menu`, `tickets-toggle__label--open`. **Zero `data-v`** scoped attributes — a Nuxt site that chose **global BEM over Vue scoped styles**.

!!! note "The BEM callback"
    This study [opened](../css-architecture/class-naming.md) on disliking BEM — yet here's a high-craft site using it. The fit is real: a content-heavy marketing page with global styles (no build-scoping), predictable class clarity for a team. BEM's robustness is exactly what a sales page rewards — the same instinct behind choosing breakpoints over fluid.

## Type — 62.5% + rem (REF's foundation)

Root **10px** (the 62.5% trick), body 16px. Font sizes: **23 rem, 0 px, 5 vw** — overwhelmingly rem-based (px-easy via the 10px root), with only a handful of big `vw` hero headings (`10.13vw`, `13.33vw`). Conventional type, not a fluid system.

## Responsiveness — breakpoint ladder + height queries

The opposite of Watson: a full, conventional breakpoint ladder — plus something most sites skip, **height-based queries**.

| Query | rules | Purpose |
| --- | --- | --- |
| max-width: 767 / 1023 | 28 | mobile / tablet |
| min-width: 768 / 1024 / 1240 / 1920 | 129 | tablet → desktop → XL |
| min-width:1024 & max-height: 720/600/500 | 14 | short-viewport fixes |

`min-width:1024` alone carries **107 rules** — the desktop layout is authored breakpoint by breakpoint. The **`max-height` queries** are the sophisticated touch: they re-fit full-height sections when the *window is short* (small laptops, devtools open) — responsive to **height, not just width**. **Zero `clamp`.**

!!! note "The decision — robustness over cinema"
    It's a **partner/sales landing page** (GTM + GA + FB Pixel), not a showcase. A conversion page must render **predictably on every device** — every phone, laptop, short screen. A well-tested **breakpoint ladder + rem** delivers that; vw-everything (Watson) is riskier and art-directed. The robust tool for a robust job.

## The full spectrum — five points

|  | Type sizing | Layout responsiveness |
| --- | --- | --- |
| **Watson** | `vw` | *everything* vw · 3 bp + aspect |
| **Exo Ape** | `vw` text-styles | 1 breakpoint |
| **REF** | rem + some `vw` | 2 bp + vw heights |
| **C2MTL** | mostly **rem** | **4 width bp + height bp** |
| **Utopia** (theory) | `clamp` (bounded) | none |

!!! warning "The field-wide signal"
    Across four real award-tier sites: **none use `clamp`**. The theory favours bounded `clamp` / Utopia; the field favours **rem + breakpoints** or **re-pinned `vw`**. Worth holding in mind when “best practice” meets shipped reality.
