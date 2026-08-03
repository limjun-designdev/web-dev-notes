# Cascade layers — `@layer`

Control the cascade by *intent*, not by specificity. Declare a layer order once, and later layers win — no matter how specific the earlier selectors are.

## The problem — specificity wars

Normally, when two rules match, the **more specific selector wins** (and `!important` nukes everything). That's how codebases drift into `.nav ul li a.active` arms races and `!important` patches — especially when third-party CSS out-specifies yours. Specificity is an *accident of how you wrote the selector*, not a statement of intent.

## What @layer changes

You define an explicit, ordered set of layers. **Layer order beats specificity entirely:** a one-class rule in a later layer beats a five-selector rule in an earlier layer.

```css
/* 1. declare the order ONCE, up top — this is the whole game */
@layer reset, base, components, utilities;

/* 2. assign rules to layers, in any file, any order */
@layer components {
  .button { background: var(--color-primary); }
}
@layer utilities {
  .bg-red { background: red; }   /* wins — utilities is later */
}
```

Now `.bg-red` always beats `.button`'s background, because `utilities` comes after `components` — even though both are single classes. You order by *role*, once, and stop thinking about specificity.

!!! note "The two rules to memorize"
    **1 · Later layer wins** — regardless of selector specificity. **2 · Unlayered styles beat ALL layered styles** — anything outside a layer sits above every layer. (So you can migrate gradually: existing CSS stays "on top" until you move it into a layer.)

## The classic use — taming third-party CSS

```css
@layer vendor, app;

@layer vendor { /* @import a UI kit into here */ }
@layer app    { .card { padding: 2rem; } }  /* your one class beats their #ids */
```

Wrap a library in an early `vendor` layer and your `app` layer overrides it with plain classes — no `!important`, no specificity hacks. This alone is why teams adopt it.

## A sensible default order

```css
@layer reset, tokens, base, layouts, components, utilities;
```

- **reset** → normalize/reset (lowest priority)
- **tokens** → your `:root` custom properties
- **base** → element defaults (`h1`, `p`…)
- **components** → `.button`, `.card`
- **utilities** → single-purpose overrides, always win (highest)

This is why Tailwind v4 ships its `base / components / utilities` as real `@layer`s — utilities reliably beat components without `!important`.

!!! warning "Gotchas"
    Order is fixed by the **first** time a layer name appears — declare all names up top so order is explicit, not accidental. `!important` *inverts* layer order (earlier layers win for important declarations) — rarely needed, good to know. Supported in every modern browser since 2022.

!!! note "Why it matters for your naming pages"
    Half of BEM's ceremony existed to *manage specificity* by hand. `@layer` handles that structurally, so you can use [simpler, flatter class names](../css-architecture/class-naming.md) and let layer order — not selector gymnastics — decide who wins.
