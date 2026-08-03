# Color primitives

Numbered tonal scales — low = light, high = dark — with the ends left open (`50`, `950`). This page's accent, as a primitive scale:

<div class="swatch-scale" aria-hidden="true">
  <span class="dark-txt"  style="background:#ece3db">100</span>
  <span class="dark-txt"  style="background:#dccabd">200</span>
  <span class="dark-txt"  style="background:#c9ac96">300</span>
  <span class="light-txt" style="background:#b58e74">400</span>
  <span class="light-txt" style="background:#a1785d">500</span>
  <span class="light-txt" style="background:#886147">600</span>
  <span class="light-txt" style="background:#6b4c39">700</span>
  <span class="light-txt" style="background:#483528">800</span>
  <span class="light-txt" style="background:#2e1f18">900</span>
</div>

!!! warning "Anti-pattern · tier leak"
    A primitive must **never carry a role word**. `--color-point-brown-100` welds intent (“point/accent”) to hue (“brown”). Split it: keep `--color-brown-100` as primitive, move intent up to `--color-accent`. Then a brown→green rebrand is one line — `--color-accent: var(--color-green-600)`.

The rule: **the moment a name means something (`point`, `primary`, `danger`), it belongs one tier up.**
