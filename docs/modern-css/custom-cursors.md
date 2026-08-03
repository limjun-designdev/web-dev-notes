# Custom cursors

The signature agency flourish (Cuberto & friends): hide the real cursor, follow the mouse with a smoothed div, and **squeeze it by velocity** for the "liquid" feel. Here's the physics — and which tool you actually need.

## The anatomy

```css
body { cursor: none; }              /* hide the real cursor (or keep it — their call) */
.cursor {
  position: fixed; top: 0; left: 0;
  width: 40px; height: 40px; border-radius: 50%;
  pointer-events: none;             /* never block clicks */
  will-change: transform;
}
```

A fixed div, `pointer-events: none`, positioned entirely via `transform` (compositor-friendly).

## The lag = lerp in a rAF loop

The "follows with a slight delay" feel is **linear interpolation**: each frame, move the cursor a *fraction* of the way toward the mouse.

```
position += (target - position) * speed;   /* 0.1 = laggy/elegant · 0.5 = snappy */
```

Smaller `speed` = more lag. The classic **dot + ring** look is just two elements with *different* lerp speeds — a fast dot, a slow trailing ring.

## The squeeze = velocity-based squash & stretch

The clever part. Each frame, compute the cursor's **velocity** (how far it moved since last frame), then deform along that vector:

- **Rotate** to align with the direction of travel (`atan2(vy, vx)`).
- **Scale up along** the movement, **down across** it, proportional to speed — stretching the blob into a droplet.
- Squeezing one axis while stretching the other roughly **conserves area** → the "liquid" feel. Cuberto calls this the **"skewing" factor**.

## The whole core — ~25 lines of vanilla JS

```js
const el = document.querySelector('.cursor');
let mx=0,my=0, cx=0,cy=0, px=0,py=0;
addEventListener('mousemove', e => { mx=e.clientX; my=e.clientY; });

(function render(){
  cx += (mx-cx)*0.15;  cy += (my-cy)*0.15;         // lerp = the lag
  const vx=cx-px, vy=cy-py;  px=cx; py=cy;          // velocity
  const speed=Math.min(Math.hypot(vx,vy),60), s=speed/60;
  const angle=Math.atan2(vy,vx)*180/Math.PI;
  el.style.transform =
    `translate(${cx}px,${cy}px) rotate(${angle}deg) scale(${1+s*0.5},${1-s*0.3})`;
  requestAnimationFrame(render);
})();
```

## Scoped & stateful cursors

- **Global cursor, morphs on hover** — reads `data-cursor` attributes or `mouseenter/leave` and grows / shows a label ("View") / inverts color. (Cuberto's lib: "predefined states via event delegation.")
- **Scoped to a wrapper** — only active inside one container.
- **Magnetic elements** — cursor and button attract on proximity.

## Do you need GSAP? Can Motion do it?

| Approach | Follow-smoothing | The squeeze |
| --- | --- | --- |
| **Vanilla** | your lerp (~2 lines) | your velocity→scale (~4 lines) |
| **GSAP** | `gsap.quickTo()` — high-perf setter for rapid mousemove; duration = the lag | your own math |
| **Motion** | a **spring** toward the target — natural lag, gives velocity too | your own math |
| **Cuberto `mouse-follower`** | done for you | done for you (**requires GSAP**) |

The squeeze math is **library-agnostic** — GSAP/Motion only smooth the *position*; you compute velocity→rotate→scale yourself either way. A cursor-follow *is* a spring, so **Motion is a natural fit**, not a downgrade.

!!! note "Premium quality = tuning, not the library"
    Vanilla, Motion, and GSAP share the **same quality ceiling** — they all just update `transform` each frame. "Premium" lives in the **tuning by feel** (spring/lerp values, squeeze amount, state-morph easing), which you confirm by *building* it, not by picking a tool. The real cap on the top tier isn't GSAP-vs-Motion — it's **DOM vs WebGL**: a rounded div that follows + squeezes + morphs is fully premium in Motion/vanilla; *gooey / fluid / shader-distortion* cursors are canvas/WebGL regardless of the animation library.

## In the wild — Cuberto, reverse-engineered

Inspecting the live site (their own `mouse-follower` lib) shows the exact recipe — one global element, a pseudo-element circle, and a declarative attribute API:

```html
<div class="cb-cursor">
  <div class="cb-cursor-inner"></div>   /* text / SVG injected here */
</div>

.cb-cursor::before {                 /* THE circle */
  content:""; width:10rem; height:10rem; top:-5rem; left:-5rem;
  background: currentColor; border-radius:50%;
  transform: scale(0.1);              /* default = tiny dot */
  transition: transform .3s;          /* smooth resize */
}
```

**Every "size" is one `scale()` value** on that fixed 10rem base — never width/height (which would repaint):

| State class | ::before scale | effect |
| --- | --- | --- |
| (default) | 0.1 | small dot |
| -active | 0.2 | grows on hover / press |
| -pointer | 0.25 | over links |
| -opaque | 0.6 | medium |
| -lg | 1.05 | big bubble — holds "Explore" |

- **Color** = `currentColor` on the circle → one `color` change (with `transition: color`) recolors it smoothly. `.-inverse` = white.
- **`mix-blend-mode: exclusion`** = the "knockout / invert what's behind" look (with a `transition-delay: 999999s` hack to kill position-lag while blending).

**The API is declarative** — you tag the markup, the library delegates:

```html
<a class="cb-card" data-cursor-text="Explore">…   /* → "Explore" bubble */
<button data-cursor-icon="play">…               /* → play SVG injected */
<section data-cursor="-inverse">…               /* → white cursor */
```

On hover it adds a state class (scales `::before` up + recolors) and injects the text or `<svg>` into `.cb-cursor-inner`; on leave it resets.

## Build the whole thing without GSAP

Cuberto's library requires GSAP — but only *one* of the five parts actually uses it:

| Part | Powered by | GSAP? |
| --- | --- | --- |
| Circle sizing (`::before` scale states) | pure CSS | no |
| Color (`currentColor` + transition) | pure CSS | no |
| `mix-blend-mode` knockout | pure CSS | no |
| State system (data-attrs → class + inject) | vanilla JS delegation | no |
| Position follow (smoothing + squeeze) | lerp+rAF / Motion / GSAP | optional |

The state system — the part that *looks* library-worthy — is ~15 lines of vanilla event delegation:

```html
const cursor = document.querySelector('.cb-cursor');
const inner  = cursor.querySelector('.cb-cursor-inner');

document.addEventListener('mouseover', (e) => {
  const t = e.target.closest('[data-cursor-text],[data-cursor-icon],[data-cursor]');
  if (!t) return;
  if (t.dataset.cursorText) { cursor.classList.add('-lg');   inner.textContent = t.dataset.cursorText; }
  if (t.dataset.cursorIcon) { cursor.classList.add('-icon'); inner.innerHTML = `<svg><use href="#${t.dataset.cursorIcon}"/></svg>`; }
  if (t.dataset.cursor)     { cursor.classList.add(t.dataset.cursor); }   // e.g. "-inverse"
});
document.addEventListener('mouseout', (e) => {
  if (!e.target.closest('[data-cursor-text],[data-cursor-icon],[data-cursor]')) return;
  cursor.className = 'cb-cursor'; inner.textContent = '';   // reset all states
});
```

Combine that with the ~15-line lerp+squeeze loop above → a **complete Cuberto-style cursor in ~30 lines of vanilla JS + the CSS, zero GSAP.** Cuberto ship GSAP because it's a general-purpose library and already site-wide — *not* because the cursor needs it.

!!! warning "Must-dos"
    Disable it on touch (`@media (pointer: coarse)` — no mouse, no custom cursor), honour [`prefers-reduced-motion`](motion-tokens.md), and never hide the real cursor in a way that hurts keyboard / assistive-tech users. It's a *garnish*, never load-bearing.
