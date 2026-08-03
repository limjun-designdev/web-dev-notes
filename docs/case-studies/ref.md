# ref.digital

A polished agency site, reverse-engineered live from its stylesheets and computed values. Every number below was read from the running page.

| Layer | What they use |
| --- | --- |
| Framework | **Nuxt 3 (Vue 3)** — SSR/SSG |
| Styling | Tailwind (customized, px-named) + Vue scoped styles + CSS custom properties |
| Root font | 62.5% → 1rem = 10px |
| Grid | Fluid `calc` grid: **8 cols** (≤1023px) → **24 cols** (≥1024px) |
| Responsive | 2 breakpoints + `vw`-scaling pinned to a design reference width |
| Extras | Lenis (smooth scroll), GTM, YouTube embeds |

## Framework — Nuxt/Vue, not React

- Bundle `/_nuxt/…js`; `window.__NUXT__` & `window.__VUE__` both present.
- `data-v-*` scoped-style attributes → Vue SFC scoped CSS.
- No `__NEXT_DATA__`, no React root.

## Why `1.6rem` = 16px

The root font-size is **`62.5%`**, confirmed: computed `html` font-size is literally `10px`. So `1rem = 10px` → `1.6rem = 16px`. The **“62.5% trick”**: trivial px↔rem math (÷10) while staying in `rem` so it respects user zoom. It even drives their Tailwind scale — `p-20` = 20px, `rounded-8` = 8px.

## CSS management — a layered hybrid

- **Tailwind utilities** (px-remapped): `p-20 z-100 rounded-8 !text-white focus:ring-2`.
- **Vue scoped styles** — the “scoped/local” route, in Vue.
- **Semantic classes** — typography as `body-1`, `body-2`; BEM-ish component classes (`app-consent-manager__text`).
- **State classes prefixed `-`**: `-is-scroll-up`, `-animations-enabled` (JS-toggled flags — BEM-modifier's job, as classes).
- **CSS custom properties** for the systemic layer — grid, fluid heights, reference width.

## The grid — 8 → 24

```css
:root {
  --columns: 8;                        /* mobile + tablet */
  --grid-margin: 1.6rem;               /* 16px, constant at every breakpoint */
  --gutter: 1.6rem;                    /* 16px */
  --sbw: 12px;                         /* scrollbar width, measured by JS */
  --grid-width: calc(100vw - var(--grid-margin)*2 - var(--sbw));
  --column: calc((var(--grid-width) - (var(--columns) - 1)*var(--gutter)) / var(--columns));
}
@media (min-width:1024px) { :root { --columns: 24; } }   /* desktop */
```

!!! note "Why 24 · why 8 · why they pair"
    **24 over 12:** 24 divides by 2, 3, 4, 6, 8 *and* 12 — every 12-layout still works, plus double the resolution for art-directed columns. **8 on mobile:** 24 would give ~10px columns (nonsense); 8 divides into halves/quarters and keeps each column usable. **The clever bit:** `24 / 8 = 3`, so proportions translate directly — 4-of-8 (½) on mobile = 12-of-24 (½) on desktop. One mental model, no re-deriving spans.

## Responsiveness — vw pinned to a reference width

Only **two** width breakpoints (`768`, `1024`). The rest is fluid via a per-breakpoint *design reference width*:

```css
:root                     { --size-ref: 375; }   /* mobile Figma width */
@media (min-width:768px)  { --size-ref: 768; }
@media (min-width:1024px) { --size-ref: 1440; }  /* desktop Figma width */

/* dimensions authored in vw = designPx / size-ref × 100 */
--header-height: 29.33333vw;                 /* mobile: 110 / 375  × 100 */
@media (min-width:1024px){ --header-height: 13.19444vw; } /* 190 / 1440 × 100 */
--sticky-header-height: min(3.33333vw, 4.8rem);  /* fluid, capped at 48px */
```

Verified: `29.33333vw` @375 = **110px**; `13.19444vw` @1440 = **190px**. The design *“zooms”* proportionally with the viewport inside each band; `min()` caps stop unbounded growth on wide screens.

!!! note "REF vs Utopia — two bets on “no per-pixel breakpoints”"
    **Utopia:** `clamp(min, rem+vw, max)` — two anchors, interpolates across the whole range, bounded both ends. **REF:** plain `vw` = `designPx / size-ref × 100`, one reference per band, re-pinned at each breakpoint, capped with `min()`. REF is dead-simple to author from a fixed Figma frame; Utopia is more sophisticated but more setup. Same goal, different engineering bet.

## Is this a modern approach? — a 2026 check

**Two axes people conflate:** *framework* modernity and *CSS* modernity are separate. REF is current on the first, mature-but-not-bleeding-edge on the second.

!!! note "Framework — Vue is not the dated part"
    **React dominates** (~70% “have used”, State of JS 2025; ~10:1 npm downloads; 3–5× the jobs) — but dominant ≠ modern. **Vue 3 + Nuxt 3 is fully current**, and design agencies routinely prefer Nuxt / Astro / hand-rolled over React for animation-led marketing sites. The genuinely newer entrants are Svelte, Solid, Qwik, Astro — not React-vs-Vue.

The **grid & CSS techniques**, split honestly:

| Technique | Verdict |
| --- | --- |
| Custom properties for the grid / token system | Current |
| Native CSS Grid template — `repeat(var(--columns), minmax(0,1fr))` | Current |
| `calc()` `--column` unit for manual spans | Pre-subgrid |
| Viewport breakpoints + `vw`-scaling | Prev-gen |
| 62.5% root font trick | Older-school |

The **newest-2026** build would instead reach for:

- **Container queries** (`@container`) — components respond to *their own* space, not the screen. The headline shift, now in every browser; replaces vw-scaling.
- **Subgrid** — cross-component alignment, instead of a `calc` column unit.
- **`clamp()` / Utopia** — bounded fluid, instead of raw `vw` (which needs the `min()` caps REF already uses).
- **Drop the 62.5% trick** — Tailwind v4 (Jan 2025) deliberately keeps the root at 16px.

!!! warning "Why an agency picks the “older” way on purpose"
    **vw-scaling gives pixel-exact Figma fidelity** — the whole design “zooms” from the mockup width, which container queries don't hand you as directly — and it's utterly predictable cross-browser. Agencies prize determinism and art-directed control over using the newest primitive.

!!! note "Verdict"
    A **deliberately-engineered, mature system (~2019–2022 signatures)** on a **modern framework**. Nothing dead or wrong — but greenfield in 2026 you'd lean on **container queries + subgrid + clamp** and drop the 62.5% trick. **The Vue choice is not the dated part.** The lesson to file: *framework modernity and CSS modernity are separate axes.*
