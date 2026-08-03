# obys.agency

The most elegant system of the set — a single fluid root font-size makes the *entire* stylesheet scale. Watson's destination, reached in one line.

| Layer | What they use |
| --- | --- |
| Framework | **None** — bespoke; single `d.js` + `d.css` (a near-twin of Watson) |
| Styling | ~20 ultra-terse hand-abbreviated classes (`ab-fo-img`, `ab-co-me-title`) |
| Root font | 0.694vw → 10px @1440, **fluid** |
| Sizing | **rem everywhere** — scales automatically via the fluid root |
| Grid | 12-column `calc` grid; rem gutters (fluid too) |
| Responsive | Only **3 breakpoints** (1300 / 900 / 842); no `clamp` |

## Framework — bespoke, and a near-twin of Watson

No framework; a single `/js/d.js` + `/css/d.css`, 3 scripts total. Same `d.js` / `d.css` single-bundle signature as [Watson](watson.md), same ~20 terse hand-abbreviated classes (`ab-` = about-page prefix, `is-intro` state). Strongly suggests a **shared house style or the same custom micro-framework**.

## The star — a fluid root makes everything in rem scale

One declaration does the whole job:

```css
html { font-size: 0.694444vw; }   /* 0.694vw = 10px at 1440 → fluid */
```

`0.694vw = 10 / 1440 × 100`, so **1rem = 10px at the 1440px reference and scales with the viewport.** Because `rem` is defined off the root, **every rem-based value — type, spacing, widths — becomes fluid automatically**, with no `vw` or `calc` written anywhere. (Confirmed: the only `vw` font-size in the whole sheet is the `html` rule itself.)

!!! note "The 62.5% trick, made fluid"
    Instead of [62.5%](../typography/font-size.md) (fixed 10px), it's `0.694vw` (10px at reference, *fluid*). **Watson vs Obys — same destination, opposite elegance:** Watson multiplied every value by `calc(--vw × px)` (explicit, verbose); Obys sets the *root* to `vw` and writes plain `rem` — the browser does the multiplication for free. One line makes the entire stylesheet fluid.

## Grid — 12-column calc, also fluid via rem

```css
--g: 1rem;  --m-x: 1rem;  --m-y: 1rem;   /* gutter + margins */
--c: calc((100vw - (var(--m-x)*2 + var(--g)*11)) / 12);  /* column width */
```

A classic fluid **12-col** grid — and because the gutters/margins are `1rem` (fluid root), even the **grid spacing scales** through the same one mechanism. Type, spacing, and grid: all fluid from a single `html` declaration.

## Breakpoints — only 3

`1300 / 900 / 842` (max-width), ~2 rules each. Barely any — the fluid-rem system handles scaling automatically, so breakpoints are needed only for structural changes and to re-pin the root on mobile (where a constant `0.694vw` would be too small; that re-pin lives at the breakpoints / in `d.js`). **Zero `clamp`** — the fifth site, still none.

!!! note "Where it sits — the elegant “total fluid”"
    Obys and [Watson](watson.md) share the “everything scales” philosophy, but **Obys's fluid-rem root is the more idiomatic, minimal expression** — and a direct fluid evolution of the 62.5% trick. Field tally now: **5 sites, 0 `clamp`, 3 Nuxt + 2 bespoke-`d.js`**. The pattern holds.
