# Text styles — bundled type tokens

A **text style** packs everything about a piece of type — **size + line-height + letter-spacing + weight** — into one named unit, instead of wiring those properties separately every time. It's literally what a Figma “text style” is, and what the W3C Design Tokens spec calls a composite `typography` token.

A CSS variable can't hold four properties at once, so the usual form is a **utility class**:

```css
.text-heading-1 {
  font-size: var(--step-4);   /* fluid size from Utopia Type */
  line-height: 1.05;
  letter-spacing: -0.02em;
  font-weight: 750;
}
```

!!! note "It's the semantic tier — for type"
    One class carries the whole “voice” of a text role. You've seen it in the wild: **REF's `body-1` / `body-2` are exactly this.**

!!! warning "Not part of Utopia"
    Utopia is only four tools (Type · Space · Grid · Clamp). Text-styles is a *separate* design-system concept that **consumes** a Utopia size and bundles it with its companions — different layers, different origins.
