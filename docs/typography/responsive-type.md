# Responsive type without fluid

`--font-size-base` is your **most stable** token — body text at 16–18px reads well everywhere, so it rarely changes. What changes responsively is the *headings*. The clean way: **re-point the semantic token at the breakpoint**, leaving the primitive scale fixed.

```css
:root { --font-size-h1: var(--font-size-2xl); }          /* mobile 24px */
@media (min-width:768px) {
  :root { --font-size-h1: var(--font-size-4xl); }        /* desktop 36px */
}
.h1 { font-size: var(--font-size-h1); }  /* never knows a breakpoint exists */
```

!!! note "Mental model"
    Responsive is just another “theme”. Dark mode re-points semantics for a *color scheme*; breakpoints re-point semantics for a *screen size*. Same move, same tier. Avoid redefining the *primitive* base at a breakpoint — it breaks the scale's ratios.
