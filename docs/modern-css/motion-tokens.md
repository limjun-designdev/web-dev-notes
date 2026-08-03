# Motion tokens

Treat animation like every other system — named **easing** and **duration** tokens instead of ad-hoc beziers and magic milliseconds. One vocabulary → one consistent "feel."

## Easing tokens — a palette of curves

Random `cubic-bezier`s make every animation feel slightly different. A named easing set fixes the "personality" of motion once:

```css
--ease-out-quint:  cubic-bezier(.22, 1, .36, 1);   /* decisive settle */
--ease-out-quad:   cubic-bezier(.5, 1, .89, 1);
--ease-in-out:     cubic-bezier(.45, 0, .55, 1);
--ease-in-quint:   cubic-bezier(.64, 0, .78, 0);   /* accelerate away */
```

*You saw this live:* Watson shipped a full library (`--o1…--o6` out-curves, `--io1…--io6` in-outs) — the CSS-side vocabulary of a bespoke motion system. Curves are **primitives**; you compose from them.

## Which ease, when

| Ease | Use for |
| --- | --- |
| **ease-out** | Things *entering* or responding to input — fast start, gentle settle. The UI default. |
| **ease-in** | Things *leaving* the screen — gentle start, accelerate away. |
| **ease-in-out** | Moving between two on-screen states — symmetric. |
| **linear** | Continuous / looping (spinners, marquees) — and the new `linear()` for spring-like curves. |

## Duration tokens — a timing scale

```css
--dur-fast: 150ms;   /* hovers, small state changes */
--dur-base: 300ms;   /* most transitions */
--dur-slow: 600ms;   /* large moves, page transitions */
```

A tiny scale, like type or space — so timings are consistent, not `0.24s` here and `280ms` there. Then compose:

```css
.button { transition: background var(--dur-fast) var(--ease-out-quad); }
```

!!! note "Motion “text-styles”"
    Just as a [text style](../typography/text-styles.md) bundles size + line-height, a **motion preset** can bundle duration + ease into one named intent — `--motion-enter`, `--motion-exit` — so components animate with one word, consistently.

## The non-negotiable — `prefers-reduced-motion`

Large motion triggers nausea and vestibular issues for real users. Respect the OS setting:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: .01ms !important;
    transition-duration: .01ms !important;
    scroll-behavior: auto !important;
  }
}
```

The blanket reset is a safe floor; better still, design a *reduced* variant (cross-fade instead of slide) rather than nuking everything. *This doc does it* — its transitions and smooth-scroll are gated behind `prefers-reduced-motion`.

!!! warning "The principle"
    Motion is a **system**, not a per-element afterthought. Tokenize **easing + duration** (and often travel distance), compose presets, and always honour `prefers-reduced-motion`. Consistency of *feel* is what separates polished motion from twitchy motion.

## Which tool — CSS → WAAPI → GSAP

Animation isn't CSS-vs-library; it's a spectrum of increasing power and weight. Match the tool to the job:

| Tool | What it is | Reach for it when… |
| --- | --- | --- |
| **CSS** (transition / `@keyframes`) | declarative; runs on the compositor | hover, state changes, loaders, simple reveals — no runtime values needed |
| **WAAPI** — `el.animate()` | CSS's engine, driven from JS (0 KB) | you need JS control (play / reverse / seek) or runtime-computed values, still `transform`/`opacity` |
| **Motion One** | ~5 KB lib over WAAPI | nicer API + light sequencing, without GSAP's weight |
| **GSAP** | full orchestration engine | complex timelines, FLIP / physics / draggable / morph, scrubbed scroll, or animating SVG / canvas / WebGL |

!!! note "The 2026 performance truth"
    If you animate only **`transform` + `opacity`**, CSS and WAAPI run **off the main thread** (compositor) — smooth even when JS is busy. GSAP's `rAF` tween computes values on the *main* thread each frame, so it can jank under load. For compositor properties, native isn't just "enough" — it's often *faster*. (`will-change: transform` pre-promotes a layer to avoid a start hitch — use sparingly; every layer costs memory.)

!!! warning "Rule of thumb"
    Compositor properties + simple-to-moderate choreography → **CSS / WAAPI**. Runtime-computed values, complex timelines, or non-DOM targets → **GSAP**. You write the trigger/condition JS either way — so if the tween is `transform`/`opacity`, a class-toggle or `el.animate()` usually removes the library entirely. (GSAP is free since 2025, but bundle weight still counts.) It's exactly the boundary your [case studies](../reference/field-notes.md) sit on — they use GSAP only because they cross into WebGL + orchestration.

## Native vs library

**"Native" = built into the browser.** WAAPI (`element.animate()`) is already part of vanilla JS — like `querySelector` or `fetch`. Nothing to install, **0 KB**, can't be abandoned. A *library* (Motion, GSAP) is extra code you download and bundle. Same language; one ships inside the browser, the other you add.

```css
// WAAPI — native, already there:
box.animate([{ opacity: 0 }, { opacity: 1 }], 300);

// Motion / GSAP — a library, imported first (adds KB):
import { animate } from "motion";
animate(box, { opacity: 1 }, { duration: 0.3 });
```

## What Motion adds over raw WAAPI

Motion is a **hybrid engine**: it runs on WAAPI (so `transform`/`opacity` stay compositor-accelerated) and fills the gaps WAAPI leaves. For ~5 KB you get:

| Adds | Why it matters |
| --- | --- |
| **Spring physics** | Real stiffness/damping springs — and velocity is *preserved through interruptions* (what makes gesture/drag feel natural). WAAPI has no springs. |
| **Stagger** | `delay: stagger(0.05)` cascades many elements in one line. WAAPI: hand-compute every delay. |
| **Sequencing / timeline** | Orchestrate several animations with relative timing — the light version of GSAP timelines. |
| **scroll() / inView()** | Convenient scroll-linked + enter-viewport triggers. WAAPI has none. |
| **Independent transforms** | `x`, `y`, `scale`, `rotate` as separate props; WAAPI forces one `transform` string. |
| **Saner defaults** | Seconds not ms; keeps end-state without `fill:forwards` + `commitStyles()`; animates colors, CSS vars, plain numbers. |

```css
// spring + stagger — one line; WAAPI can't do either natively
animate('.item', { y: 0, opacity: 1 },
        { type: 'spring', stiffness: 300, delay: stagger(0.05) });
```

!!! note "Is 'Motion One' abandoned? No."
    **Framer Motion** (React) and **Motion One** (vanilla) — both by Matt Perry — merged in 2024 into one independent project, **"Motion"** (motion.dev). `import { animate } from "motion"` is the old Motion One API; `"motion/react"` is the old Framer Motion. The **core is MIT / free** (can't be paywalled retroactively); a paid **Motion+** tier funds the maintainer — a longevity signal, not a red flag. If dependency risk still worries you, **WAAPI is the zero-dependency rung right below it.**

!!! warning "Pick the lowest rung"
    The spectrum is a *ladder*, not a checklist — use the **lowest rung that does the job**, and different animations in one project can sit on different rungs. Simple move/fade → **CSS**. Need JS control or runtime values → **WAAPI**. Want **springs / stagger / orchestration** without GSAP's weight → **Motion**. Complex timelines, physics, FLIP, or SVG/canvas/WebGL → **GSAP**.
