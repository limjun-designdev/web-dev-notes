# Principles cheat-sheet

- **Name the stable thing, not the volatile one** — role or scale-position, never the raw value.
- **Theming lives at Tier 2.** Re-point semantics; leave primitives and components untouched.
- **Primitives carry no role words.** The moment a name means something, promote it a tier.
- **Remove state from the class name.** Put it on a `data-` attribute.
- **`rem` for type**, unitless line-heights that scale inversely to size.
- **Responsive is another theme** — breakpoints re-point semantic tokens.
- **Keep the clamp, ditch the ratio** when you need art-directed sizes.
- **62.5% root** gives px-easy `rem` math without losing accessibility.
- **Trust the system.** Wanting to override many steps means the ratio is wrong — retune it.
