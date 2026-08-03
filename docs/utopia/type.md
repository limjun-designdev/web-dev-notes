# Type & customizing

**One idea powers all four Utopia tools** (Type · Space · Grid · Clamp): stop jumping between breakpoints — define *two ends* and let `clamp()` interpolate. Each tool asks: what on the *smallest* screen, what on the *largest*.

|  | Min end | Max end |
| --- | --- | --- |
| Viewport | 320px | 1240px |
| Base size | 18px | 20px |
| Ratio | 1.2 | 1.25 |

The **two ratios** are the elegant core — tighter on small screens, wider on large, so the scale *“opens up”*. Watch the spread widen up the scale:

| Step | @320px | @1240px | spread |
| --- | --- | --- | --- |
| 0 (base) | 18px | 20px | 2px |
| 2 | 25.9px | 31.3px | 5px |
| 5 (display) | 44.8px | 61.0px | 16px |

!!! note "The seam — custom sizes, kept fluid"
    The **ratio and the clamp are separable**. The ratio only auto-fills the two anchor numbers; `clamp()` just needs a min and a max. Want art-directed sizes per role? **Keep the clamp, ditch the ratio** — Utopia's 4th tool, *Clamp*, is exactly this.

```js
vw coef  = (S2 − S1) / (V2 − V1) × 100
rem const = (S1 − (S2 − S1)/(V2 − V1) × V1) / 16

/* h1: exactly 28px mobile → 48px desktop, no ratio */
--font-size-h1: clamp(1.75rem, 1.32rem + 2.17vw, 3rem);
```

*Gotcha:* Utopia's “Insert Width” adds a **preview** column, not an anchor — one `clamp()` is a straight line between exactly two points. A width showing the max value simply sits at/above the max viewport.

!!! note "Two kinds of fluid — why clamp exists at all"
    A **fluid root font-size** (`html{font-size:vw}`, as [Obys](../case-studies/obys.md) / [Cuberto](../case-studies/cuberto.md) do) makes every `rem` fluid too — but **uniformly**: one knob scales *everything* by the same factor, so the ratio between sizes never changes and the whole scale zooms as a block. **Utopia is for the opposite:** each size scaling *independently* with its own min/max/rate, so body stays nearly constant while display swings and the scale "opens up." A single fluid root can't do that — it has one control. So: **fluid-root for uniform zoom** (simpler, one line); **`clamp`/Utopia for differential, per-size-bounded scaling.** Cuberto's breakpoint bands are literally a manual `clamp` on the root, bounding the uniform zoom.
