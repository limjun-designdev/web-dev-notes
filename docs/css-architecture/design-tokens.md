# Design tokens — the 3-tier model

Nearly everyone serious layers custom properties into three tiers. Read one value's chain bottom-up:

```
Tier 3 · Component    **--button-bg**
          ↓ points at
Tier 2 · Semantic     **--color-primary**
          ↓ points at
Tier 1 · Primitive    **--blue-600** → #2563eb
```

- **Primitives** — raw values, zero meaning (`--blue-600`).
- **Semantic** — intent, points at a primitive (`--color-primary`).
- **Component** — scoped to one thing, points at a semantic (`--button-bg`).

!!! note "Why three tiers"
    **Theming happens at Tier 2.** Dark mode re-points *only* the semantic layer — primitives and components never move. Impossible if components reference `--blue-600` directly.

```css
[data-theme="dark"] {
  --color-primary: var(--blue-500);   /* lighter on dark */
}
/* .button still says var(--button-bg). It never knew. */
```

*This page proves it* — its light/dark themes re-point only the semantic tokens; teal & slate primitives are defined once.

## Naming anatomy

| Token | category | role | variant | state |
| --- | --- | --- | --- | --- |
| --color-bg-danger-hover | color | bg | danger | hover |
| --font-size-lg | font | size | lg | — |

Left→right, general→specific — the structure Figma Variables and the W3C Design Tokens spec use.
