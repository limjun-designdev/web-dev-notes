# Scroll-driven animations

Animate on scroll **natively in CSS** — no scroll listeners, no `IntersectionObserver`, no JS. Progress is tied to scroll position, and it runs off the main thread (buttery smooth).

## Two timelines

| Timeline | Progress tied to… | Use for |
| --- | --- | --- |
| scroll() | a scroll container's scrollbar (0% top → 100% bottom) | reading progress bar, scroll-linked parallax |
| view() | an element passing through the viewport (enters → exits) | reveal / fade-in on scroll-into-view |

## Reveal on enter — a view timeline

```css
@keyframes fade-in {
  from { opacity: 0; translate: 0 2rem; }
  to   { opacity: 1; translate: 0 0; }
}
.reveal {
  animation: fade-in linear both;
  animation-timeline: view();           /* tie to its own viewport crossing */
  animation-range: entry 0% cover 30%;  /* run as it enters, finish 30% in */
}
```

Each `.reveal` fades and slides up as it scrolls into view — **zero JavaScript**. `animation-range` controls *where* in the crossing it plays (`entry`, `cover`, `exit`…).

## Reading progress bar — a scroll timeline

```css
@keyframes grow { from { transform: scaleX(0) } to { transform: scaleX(1) } }
.progress {
  transform-origin: left;
  animation: grow linear both;
  animation-timeline: scroll(root block);  /* the page's vertical scroll */
}
```

The bar fills 0→100% as the page scrolls, tracking the scrollbar directly.

!!! note "Why it's a big deal"
    The common scroll effects — reveal, parallax, progress — needed JS (`IntersectionObserver` or scroll listeners) and often janked because they ran on the main thread. Scroll-driven animations are **declarative and run on the compositor** → smooth by default, no JS. Named timelines (`scroll-timeline-name` / `view-timeline-name`) let one element drive another's animation.

!!! warning "Support & how to ship it"
    Chromium since 2023; Firefox & Safari have since followed — treat as **progressive enhancement** (unsupported = the element just shows normally, so it degrades safely). Always gate behind [`prefers-reduced-motion`](motion-tokens.md).

!!! note "The case-study connection"
    This is the CSS-native version of a big slice of **GSAP ScrollTrigger** — the scroll-reveal / parallax work your [7 sites](../reference/field-notes.md) do in JS. They still reach for JS because they need *WebGL + complex orchestration* CSS can't express — but for ordinary reveals and progress bars, the native version removes the library entirely.
