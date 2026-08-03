# Subgrid

The alignment fix CSS Grid was missing: a nested grid **borrows its parent's track lines**, so components line up across a whole row — no fixed heights, no JS.

## The problem — nested grids don't align

A row of cards, each an internal grid of `image / title / text / button`. If one card's title wraps to two lines, its button drops below the neighbours' — because **each card's rows are its own**, independent of the siblings. Cross-card alignment is impossible with plain nested grids.

## Subgrid — "borrow the parent's ruler"

```css
.cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: auto auto 1fr auto;   /* img · title · text · button */
}
.card {
  grid-row: span 4;              /* occupy all 4 parent rows */
  display: grid;
  grid-template-rows: subgrid;   /* ← inherit the PARENT's row lines */
}
```

Now every card's image sits on the parent's row 1, every title on row 2, every button on row 4 — **all aligned across the row**, whatever each card's content length. No fixed heights, no measuring in JS.

!!! note "The mental model"
    A subgrid element **adopts its parent's tracks** instead of defining new ones. Works on `grid-template-rows`, `-columns`, or both; inherits the parent's `gap` by default. It's what makes **cross-component alignment** possible without every component hard-coding the same track sizes.

!!! note "Subgrid vs container queries"
    Orthogonal jobs: **subgrid** aligns siblings *to each other*; [container queries](container-queries.md) make a component adapt to *its own* space. Often used together — subgrid for rhythm, container queries for adaptation.

Grid shipped in 2017; **subgrid landed in every browser around 2023** — the piece that completes Grid.
