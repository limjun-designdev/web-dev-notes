# Container queries

The genuinely modern responsive primitive: a component responds to the width of *its own container*, not the viewport — so it's truly reusable anywhere.

## The problem with media queries

A media query only knows the **viewport**. So a card that should go horizontal "when it has room" has to guess — *at what screen width does this card have room?* — and the answer changes depending on whether it's in a wide main column or a narrow sidebar. Media queries couple a component's layout to the *page*, breaking reuse.

## How it works — two steps

```css
/* 1. mark an element as a container */
.card-wrap { container-type: inline-size; }

/* 2. query the container's width, not the screen */
@container (min-width: 30rem) {
  .card { display: grid; grid-template-columns: 1fr 2fr; }
}
```

Now `.card` goes two-column whenever **its wrapper** is ≥30rem — in the main column, the sidebar, a modal, anywhere. Same component, context-aware, zero page-level assumptions.

!!! note "Media query vs container query"
    **Media query** asks "how big is the *screen*?" → couples layout to the page. **Container query** asks "how big is my *parent*?" → the component owns its own responsiveness. It's the difference between a component that *works in one layout* and one that *works everywhere*.

## Container query units

Alongside the query you get units relative to the container, not the viewport:

| Unit | Meaning |
| --- | --- |
| cqi | 1% of the container's **inline** size (width) — the one you'll use most |
| cqb | 1% of the container's **block** size (height) |
| cqmin / cqmax | 1% of the smaller / larger container dimension |

So `font-size: 5cqi` scales type to the *container* — the component-scoped cousin of the `vw` tricks your case studies use on the viewport.

## Named containers

```css
.sidebar { container: layout / inline-size; }   /* name / type */

@container layout (min-width: 20rem) { /* query a specific ancestor */ ... }
```

Naming lets a child query a *particular* ancestor when several are nested. Without a name, `@container` targets the nearest container ancestor.

!!! warning "Gotchas"
    A container-query element can't measure *itself* — you query a **parent** (hence the wrapper). And `container-type: inline-size` establishes containment, which can affect layout, so apply it to wrappers, not the styled element. Supported in every modern browser since 2023.

!!! note "The case-study connection"
    This is the "newest 2026 move" the case studies keep *not* using — all 7 scale off the **viewport** (vw / breakpoints). Container queries scale off the **container**. For component libraries and design systems it's transformative; for a bespoke full-page showcase (one fixed layout) viewport-scaling is still simpler — which is exactly why the award sites haven't switched.
