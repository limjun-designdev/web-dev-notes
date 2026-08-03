# :has() — the relational selector

The most-requested CSS feature for a decade — the "parent selector," and more. Style an element by what's *inside* it or *next to* it. CSS can finally react up and sideways in the tree.

## The idea

`:has()` matches an element if the argument, evaluated *relative to it*, matches — so you select **up** (ancestors) and **sideways** (siblings), not just down.

```
.card:has(img)            /* a card that CONTAINS an image */
label:has(input:checked)  /* a label whose checkbox is checked */
.field:has(input:invalid) /* the wrapper when its input is invalid */
h2:has(+ p)               /* an h2 FOLLOWED BY a p (next-sibling) */
```

## What it unlocks — formerly JS-only

!!! note "Global state from a nested element — the killer use"
    `html:has(dialog[open]) { overflow: hidden; }` locks scroll when a modal opens. `body:has(.nav-open)` reacts to a deep toggle. This **replaces the classic "JS toggles a class on `<body>`" pattern** entirely.

- **Quantity queries** — `.gallery:has(> :nth-child(4))` → adapt once there are 4+ items.
- **Form reactivity** — `form:has(:invalid) .submit { opacity:.5 }` → pure-CSS disabled look.
- **Previous-sibling styling** — `:has(+ .selected)` styles the element *before* the selected one (impossible before).
- **Contains-X-then-Y** — `.card:has(video)` → lay a card out differently when it has video.

!!! warning "Notes"
    Specificity = its own, plus the *most specific* selector in the argument. Performance is a non-issue on modern engines — use freely. All browsers since **2023**.

!!! note "The reframe"
    CSS can now react to content and state **anywhere in the subtree or among siblings** — a large slice of "we need JS to toggle a class" evaporates. Pair with [@layer](cascade-layers.md) + [container queries](container-queries.md) for remarkably declarative, JS-free UI states.
