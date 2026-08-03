# cuberto.com

The most refined fluid-root of the set — and the clearest proof of the running theme: they **recreate `clamp()`'s bounded-fluid behaviour by hand**, on the root font-size.

| Layer | What they use |
| --- | --- |
| Framework | **None** — single `bundle.js` + all-inline CSS; Lenis |
| Styling | `cb-`-namespaced components (`cb-navbar-grid-col`) — prefix-for-collision, 144 classes |
| Root font | fluid vw, **capped at 10px ≥1600** |
| Sizing | **130 rem** font-sizes — all scale via the fluid-capped root |
| Responsive | One main bp (768) + 1600 cap + **pointer queries** (touch/mouse) |
| Extras | Signature custom cursor (hence the `pointer: fine` rules) |

## The star — a fluid root, bounded at both ends

The root font-size is switched across three bands — verified live:

| Band | html font-size | 1rem = |
| --- | --- | --- |
| < 768px (mobile) | 2.667vw | 10px @375, fluid |
| 768 – 1599 | 0.625vw | 10px @1600, fluid |
| ≥ 1600px | 10px (fixed) | **capped** |

Everything is authored in **rem** (130 font-sizes), so it all scales fluidly within the design range — then **freezes at 1600px** so it never grows unbounded on a 4K monitor. Two references (375 mobile, 1600 desktop), a hard cap above.

!!! note "They rebuilt clamp by hand"
    Min at small screens, fluid in the middle, max above 1600 — that's *exactly* `clamp(min, fluid, max)`'s behaviour, achieved with **three breakpoint-switched `vw` values on the root font-size**. It's the most [Obys](obys.md)-like approach, but **bounded** where Obys is open-ended. The field keeps re-inventing clamp rather than using it — **0 clamp across 7 sites** now.

## The custom-cursor tell

Heavy `(pointer: fine)` vs `(pointer: coarse)` queries (25+ rules) — they adapt hover and cursor behaviour to input type, the signature of Cuberto's famous custom-cursor interactions. Responsiveness here isn't just width; it's *input modality*.

!!! note "Where it sits — the polished fluid-root"
    The refined version of [Obys](obys.md)'s fluid-rem: same "one root scales everything," but with two references and a cap. Arguably the **ideal** fluid-root implementation — fluid where it helps, bounded where it doesn't — and the closest the field gets to `clamp`'s behaviour without touching `clamp`.
