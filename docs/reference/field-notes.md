# Field notes — what 7 award-winning sites actually do

The through-line of every case study in one place: how top studios really handle responsiveness, framework, and CSS — and where that diverges from the theory.

## The fluid spectrum

Every case study is one point on a single axis — conventional (rem + breakpoints) → total-fluid (everything in vw).

| Site | Framework | CSS method | Responsiveness engine |
| --- | --- | --- | --- |
| [C2MTL](../case-studies/c2mtl.md) | Nuxt | BEM | rem + breakpoint ladder (+ height bp) |
| [Locomotive](../case-studies/locomotive.md) | vanilla | BEM | stepped root rem (15→21) + heavy bp |
| [REF](../case-studies/ref.md) | Nuxt | Tailwind + data-attrs | rem + selective vw · `--size-ref` · 2 bp |
| [Exo Ape](../case-studies/exoape.md) | Nuxt | scoped + tokens | vw text-style tokens · 1 bp |
| [Obys](../case-studies/obys.md) | bespoke | terse hand-written | fluid root rem (1 line) |
| [Cuberto](../case-studies/cuberto.md) | bespoke | cb- namespaced | fluid root rem, **capped** (≈ clamp by hand) |
| [Watson](../case-studies/watson.md) | bespoke | minified | `calc(--vw × px)` on everything |

*Conventional → total-fluid, top to bottom.* [Utopia](../utopia/type.md)'s bounded `clamp` sits off this axis entirely — which is the first finding.

## Five findings from real evidence

!!! warning "1 · Nobody ships clamp"
    **0 of 7** use `clamp()` / Utopia — even Cuberto, which rebuilds clamp's exact min/fluid/max behaviour by hand rather than use it. The textbook "best practice" appeared in *none* of them. The field chose **re-pinned `vw`** (pinned to a design reference, switched at breakpoints) or **rem + breakpoints**. Theory and shipped reality diverge — hold "best practice" loosely.

!!! note "2 · Vue/Nuxt over React — 3 to 0"
    Three Nuxt, four no-framework (bespoke micro-engines · structured vanilla · single-bundle custom), **zero React/Next**. Not a coincidence — see the framework gradient below.

!!! note "3 · The 62.5% → 10px root recurs"
    REF & C2MTL use the fixed [62.5% trick](../typography/font-size.md); Obys uses a *fluid* version (`html{font-size:0.694vw}`). "1rem = 10px, px-easy" is a genuine house standard.

!!! note "4 · Two bespoke twins"
    Watson & Obys share the exact `d.js` / `d.css` single-bundle signature — almost certainly a shared in-house engine or studio lineage. The "different level" you can feel is likely the same hands.

!!! note "5 · The job picks the tool"
    Showcase / brand → fluid, cinematic (Watson, Obys). Conversion / content page → conventional, robust (C2MTL). Same calibre of studio, different bets, chosen by purpose — not dogma.

## The framework gradient

```
data-heavy app / product     →  React / Next
content / marketing agency   →  Vue / Nuxt            (REF, Exo Ape, C2MTL)
robust vanilla (no framework)→  hand-built + build    (Locomotive)
flagship motion showcase     →  bespoke, single bundle (Watson, Obys, Cuberto)
```

**Why design agencies pick Nuxt/Vue over Next/React:**

- **Vue is HTML-first** (templates are HTML + directives); React's JSX is JS-first. Creative devs think in markup/CSS.
- **Scoped CSS is built in** (`<style scoped>`) — write real SCSS, scoped, no CSS-in-JS.
- **Less ceremony** — no dependency arrays / re-render footguns. The hard part here is *motion, not state*.
- **Nuxt static-gen + first-class page transitions** fit motion-led content sites; Next's RSC / App-Router targets dynamic apps.
- **Regional path-dependence** — Vue dominates European creative agencies, where much of the awwwards scene lives.

Not "Vue is better" — its HTML-first, scoped-CSS, static-friendly profile matches how *designers* build; React/Next matches how *product teams* build.

## The bespoke-engine tier

At the very top (Watson, Obys), studios drop frameworks entirely. That single `d.js` is their **whole site compiled into one hand-built app** — no virtual DOM, no reactivity layer. Inside, typically:

- **WebGL / canvas engine** (raw WebGL / OGL / three.js) — much of the "visual" is GPU pixels, not DOM.
- **GSAP** motion timelines (those named easing curves in Watson are its CSS-side vocabulary).
- **Custom smooth-scroll** (Lenis or their own) so animation is scroll-velocity-linked.
- **Hand-rolled page transitions** + direct imperative DOM control + the `requestAnimationFrame` loop.

!!! note "Why bespoke reads as “premium”"
    A framework puts a render layer between you and the GPU — overhead and unpredictability for 60–120fps scroll-linked WebGL. Bespoke means **you own every frame**: hand-tuned easing, stagger, inertia, shader timing — plus tiny payload, no runtime. That's motion that feels *designed* vs. *assembled*, and why extreme-bespoke is the **norm at the awwwards / FWA top tier**, not the exception.

!!! warning "Theory vs the field — the takeaway"
    Your fundamentals (Utopia, 3-tier tokens, text-styles) are the *right mental models*. But shipped award-tier work favours **re-pinned `vw` or rem+breakpoints over `clamp`**, **Vue/Nuxt or bespoke over React**, and **the job's needs over any single dogma**. Learn the theory; read the field; pick per purpose.
