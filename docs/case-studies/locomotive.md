# locomotive.ca

The pragmatic middle — introduces the missing technique between fixed-rem and fluid-vw: a **stepped** root font-size. Also the “structured vanilla” third way on framework.

| Layer | What they use |
| --- | --- |
| Framework | **None** — conventional vanilla (`vendors.js` + `app.js`, compiled `main.css`) |
| Styling | **BEM** (`cm__btn--secondary`) + `is-` / `show--` state classes; 169 classes |
| Root font | var(--font-size) — **stepped** 15 → 21px |
| Sizing | rem scales in **discrete steps** via the stepped root; px + rem type |
| Responsive | The most thorough set — structural + font-band ladder + height + feature queries |
| Scroll | **Lenis** (they invented Locomotive Scroll, then moved to Lenis) |

## Framework — the “structured vanilla” third way

A classic `vendors.js` + `app.js` split with a compiled `main.css` — a traditional, well-organized hand-built site. Distinct from both the Nuxt sites *and* the minified-`d.js` bespoke twins. So the set now shows **three kinds of “no framework”:** Nuxt/Vue · minified micro-engine ([Watson](watson.md), [Obys](obys.md)) · **structured vanilla** (here).

## The star — a stepped root font-size

Root is `html { font-size: var(--font-size) }`, and `--font-size` **steps up per width band** — verified live:

| Viewport band | --font-size |
| --- | --- |
| ≤ 1599px (mobile → laptop) | 15px |
| 1600–1999 | 17px |
| 2000–2399 | 19px |
| ≥ 2400 | 21px |

So **everything in `rem` scales — but in discrete steps, not fluidly.** It's the *controlled* cousin of [Obys](obys.md)'s continuous-vw root:

- **Obys**: `html{font-size:0.694vw}` → smooth, unbounded, needs re-pin.
- **Locomotive**: stepped 15→21px → predictable, bounded, no sub-pixel drift.

The smart part: **15px for every common screen** (phones → laptops ≤1599) — pixel-tuned for the majority — stepping up only on **large monitors** so the design doesn't look lost on a 4K display.

## Responsiveness — the most thorough of the set

Structural breakpoints (`699 / 1024 / 1025`) + the **font-size band ladder** (`1600 / 2000 / 2400`) + **height queries** (`max-height: 480 / 768`) + feature queries (`hover`, Safari hack, reduced-motion). Comprehensive device coverage — but the band ladder mostly steps *one* variable, so it's not per-element breakpoint bloat. **Zero `clamp`** — the sixth site, still none.

!!! note "Where it sits — the pragmatic middle"
    Between [C2MTL](c2mtl.md) (conventional) and [Obys](obys.md) (fluid): conventional, robust, BEM — but its stepped-root-rem gives **controlled growth on big screens** that C2MTL lacks, without going full-fluid. Arguably the most **pragmatic** approach in the set: pixel-precise where it matters, gracefully larger where there's room.
