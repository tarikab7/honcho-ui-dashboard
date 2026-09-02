## 2026-06-19 - Add ARIA Labels to Inputs and Buttons
**Learning:** Icon-only buttons and inputs missing visible labels fail accessibility standards for screen readers.
**Action:** Always add aria-labels to elements without text, like search bars or close buttons.
## 2026-06-20 - Delegate Interactive Card Accessibility Events
**Learning:** Attaching individual event listeners inside dynamic list loops for keyboard a11y (Enter/Space) creates performance bottlenecks and potential memory leaks in large DOM re-renders.
**Action:** Use Event Delegation on the container elements for both clicks and `keydown` events. Always include `e.preventDefault()` on the Space key to prevent unintended page scroll when activating focusable elements.
