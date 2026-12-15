# Web UI

Websites, browser interactions, responsive layout, accessibility and client-side performance.

## Research

Start with the exact page, visible words, action, viewport, input method and browser. Map translated labels or accessibility names back to templates, route registration and active layout. Trace the component, computed styles or design tokens, state and event handler. Check whether a shared component has a local override. Separate a mobile browser from an installed app.

- “The button disappears” may be a breakpoint, clipping ancestor, overlay, scroll container, keyboard resize or conditional rendering. Compare element presence, bounds, focus order and hit target at the first failing width. For an on-screen keyboard, compare the visible viewport before and after focus. A narrower desktop window alone cannot verify a phone keyboard.
- “The page jumps” can come from late media dimensions, font swaps, client rendering or a route restoring scroll. Compare before and after the triggering resource or state change.
- “Clicking does nothing” needs a split between a missed event, a disabled control, a pending request and a stale view. Follow handler to rendered state. Hand off a confirmed server discrepancy to API research.

For a new page establish hierarchy, primary action, empty and filled states and device constraints. Prefer the existing component system or simple semantic HTML and CSS when interaction is small.

## Advice

Suggest a local layout or event fix when evidence isolates a single screen. Explain which widths, interactions and keyboard users benefit. Recommend a shared component change only when multiple consumers show the same defect, and name the other pages that need protection. For “make it premium,” translate the reference into a specific hierarchy, spacing and feedback on the main path, with human visual review. Preserve keyboard access and respect reduced-motion preferences when changing animation.

Verify in a real browser or isolated preview at widths on either side of the failure, with a long label and keyboard navigation. Assert the intended element is visible and clickable, receives focus, triggers exactly one expected action, and leaves adjacent content reachable. Include a second route when shared styling changes.
