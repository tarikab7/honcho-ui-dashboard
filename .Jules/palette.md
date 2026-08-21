## 2026-06-19 - Add ARIA Labels to Inputs and Buttons
**Learning:** Icon-only buttons and inputs missing visible labels fail accessibility standards for screen readers.
**Action:** Always add aria-labels to elements without text, like search bars or close buttons.

## 2026-08-21 - Keyboard Accessibility on Non-Native Interactive Elements
**Learning:** When making `div` or `span` elements act as buttons/cards, adding `tabindex="0"` and `role="button"` is not enough. You must also implement `:focus-visible` styles (matching `:hover`) and explicit `keydown` handlers for 'Enter' and 'Space' (using `preventDefault()` on Space) to ensure they are fully usable by keyboard navigators.
**Action:** When implementing custom cards or list items that are clickable, treat them as full custom controls by implementing tabindex, ARIA roles, focus styles, and keydown bindings.
