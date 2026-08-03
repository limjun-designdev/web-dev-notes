# Class naming after BEM

“CSS naming” is really **two separate problems**: naming *selectors/classes*, and naming *custom properties*. BEM only tackled the first — by cramming identity, variant, and state into one class string (`button button--primary button--loading`). The same button, three modern ways:

## 1 · Utility-first

```html
<button class="inline-flex items-center gap-2 rounded-md
               bg-blue-600 px-4 py-2 text-white
               hover:bg-blue-700 disabled:opacity-50">Save</button>
```

No class *names* at all — assemble from a fixed vocabulary. Naming disappears as a problem.

## 2 · Data-attributes ← the direct BEM-modifier replacement

```html
<button class="button" data-variant="primary" data-state="loading">Save</button>

.button                         { /* base */ }
.button[data-variant="primary"] { background: var(--color-primary); }
.button[data-state="loading"]   { opacity:.5; pointer-events:none; }
```

One clean block name; variant + state on **attributes**, where JS toggles them and devtools shows them. Radix, shadcn, Ark all do this. *(The callouts on this page work this exact way — via `data-kind`.)*

## 3 · Scoped / local naming ← the React favourite

CSS Modules, Vue & Svelte `<style scoped>`, most CSS-in-JS. The build **hashes every class name**, so collisions become impossible and you return to short, plain names.

```css
/* Card.module.css — plain names, the build scopes them */
.card {
  padding: var(--space-m);
  & .title { font-size: var(--font-size-lg); }        /* native nesting */
  &[data-state="active"] { border-color: var(--color-accent); }
}
/* shipped HTML → class="Card_card__x7f2a"  · collision-proof */
```

!!! note "Why it matters — and the caveat"
    BEM's whole reason for existing was global collisions. Scoped naming **deletes that at the build step**. **Catch:** it needs a bundler — great in React/Vue/Svelte, but it *doesn't survive a Shopify Liquid build*. There, data-attributes (#2) are the portable fallback.

## 4 · CUBE CSS

```html
<button class="button cluster" data-state="loading">Save</button>

.cluster { display:flex; gap:var(--space-2); align-items:center; } /* Composition */
.button  { /* Block */ }
.button[data-state="loading"] { opacity:.5; }              /* Exception */
```

!!! note "The pattern"
    Utility-first, data-attributes, and CUBE all **remove state from the class name** — they just disagree on where it goes. *(Scoped naming solves a different axis — collisions, not state — so it composes with any of them.)* The quiet winner in component libraries is **data-attributes**: `data-state="open"` is one truth both CSS and JS read.
