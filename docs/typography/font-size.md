# Font-size systems

The professional backbone is a **modular type scale**: pick a base (`1rem`) and a ratio; each step is the previous × ratio. Generated, never guessed.

| Ratio | Name | Feel |
| --- | --- | --- |
| 1.125 | Major second | Tight — dense UI |
| 1.200 | Minor third | Balanced |
| 1.250 | Major third | Most common — safe default |
| 1.333 | Perfect fourth | Punchy |
| 1.618 | Golden | Editorial / dramatic |

- **`rem`, never `px`** — respects the user's browser font-size. The #1 junior mistake.
- **T-shirt names** for primitives (`xs sm base lg xl…`), a **semantic tier** on top (`--font-size-body`, `--font-size-h1`).
- **Line-height travels with size**, unitless, inverse — small text looser (`1.5`), display tighter (`1.1`).

!!! warning "Anti-pattern · value in the name"
    `--font-size-16` names its *value* — the thing most likely to change. It breaks 3 ways: (1) the name lies when 16→17px; (2) a fluid `clamp()` has no single number to name; (3) it carries no intent and beats nothing over hard-coding `16px`.

    Contrast `--font-size-100` (a scale *position* — stable) with `--font-size-16` (the *value*). Same as `--blue-500` vs `--blue-2563eb`. **Name the stable thing.**
