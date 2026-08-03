# Space

Same engine, two upgrades. Spacing is built as **multiples of the type base**, so layout rhythm harmonizes with text. The default ladder (all editable):

| Step | Multiplier | @18px | @20px |
| --- | --- | --- | --- |
| 3xs | 0.25× | 4.5px | 5px |
| 2xs | 0.5× | 9px | 10px |
| xs | 0.75× | 13.5px | 15px |
| s | 1× (base) | 18px | 20px |
| m | 1.5× | 27px | 30px |
| l | 2× | 36px | 40px |
| xl | 3× | 54px | 60px |
| 2xl | 4× | 72px | 80px |
| 3xl | 6× | 108px | 120px |

Its unique trick is **pairs**: a value that starts at one step on mobile and climbs to a *higher* step on desktop — *one-up* (`s-m`) or *custom* (`s-l`) for bigger jumps.

```css
--space-s:   clamp(1.125rem, 1.08rem + 0.22vw, 1.25rem);  /* 18→20  gentle */
--space-s-m: clamp(1.125rem, 0.86rem + 1.30vw, 1.875rem); /* 18→30  opens up! */
```

| Use | For |
| --- | --- |
| --space-m | Component-internal — padding, gaps. Scales gently. |
| --space-s-l | Macro layout — section padding, big gaps. Opens up dramatically. |
