# Grid

The least “new” of the four. It's just a normal CSS Grid where every **spacing** value — gutters and outer margins — is a fluid `clamp()` borrowed from your **Space** scale. Column count stays fixed; the gaps breathe.

```css
.grid {
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  gap: var(--space-s-m);              /* fluid gutter, from Space */
  padding-inline: var(--space-m-l);   /* fluid margin */
}
```

!!! note "If you know Space, you know Grid"
    The calculator just hands you the column / gutter / margin values — the fluidity is all the Space tool's doing. (It can also emit a `max-width` cap.)
