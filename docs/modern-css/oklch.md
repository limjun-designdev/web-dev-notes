# Modern color — OKLCH & `color-mix()`

A perceptually-even color space that makes tonal scales consistent, shade-shifting a one-liner, and unlocks vivid wide-gamut color hex can't reach.

## Why hex / HSL fall short

HSL *looks* friendly (hue, saturation, lightness) but its lightness **lies**: HSL yellow and HSL blue at the same `50%` lightness are wildly different actual brightness. So stepping a scale by "even" HSL lightness gives *uneven*, muddy results, and darkening or mixing in hex is unpredictable. The channels don't match human perception.

## OKLCH — perceptually uniform

```css
--brand: oklch(62% 0.11 250);
              /*      L    C    H         */
              /* lightness · chroma · hue */
```

- **L** — perceptual lightness (0–100%). Equal steps *look* equally different — across every hue.
- **C** — chroma (saturation), 0 → ~0.4. Higher = more vivid.
- **H** — hue angle, 0–360.

!!! note "Why designers care"
    Because **L is perceptual**, a numbered tonal scale becomes trivial and even: step L by a fixed amount and every swatch reads as an equal jump — no more eyeballing hex to make a [100→900 scale](../css-architecture/color-primitives.md) look smooth. Same L across hues = same visual weight, so a multi-hue palette stays balanced.

## Relative color syntax — runtime color math

Derive one color from another, live, by tweaking a channel:

```css
--brand:       oklch(62% 0.11 250);
--brand-hover: oklch(from var(--brand) calc(l - 0.08) c h);
                /* same hue + chroma, 8% darker — a perfect hover */
```

No preprocessor, no second value to hand-maintain — hover states, tints, and dark-mode shifts become one-liners derived from the source token. It's the *computed* version of the 3-tier idea: semantics can be calculated from primitives.

## color-mix() — blend in a color space

```css
color-mix(in oklab, var(--brand) 70%, white)   /* a clean 70/30 tint */
```

Mix two colors by percentage, in a chosen space (`oklab` mixes perceptually). Great for tints/shades and theme tinting. *This doc already uses it* — the callout backgrounds are `color-mix(in oklab, var(--accent-weak) …)`.

## Bonus — wider gamut

OKLCH can express **P3 / wide-gamut** colors that `#rrggbb` physically can't — noticeably more vivid on modern displays, degrading gracefully to sRGB elsewhere.

!!! warning "Support & fallbacks"
    OKLCH + `color-mix()` ship in all modern browsers (2023); relative color syntax (`from`) is newest (2024) — wrap in `@supports` or give a hex fallback if you must support older browsers. For a token file: define primitives in OKLCH and let everything derive from them.
