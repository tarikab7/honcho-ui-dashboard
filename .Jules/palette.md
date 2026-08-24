## 2026-06-19 - Add ARIA Labels to Inputs and Buttons
**Learning:** Icon-only buttons and inputs missing visible labels fail accessibility standards for screen readers.
**Action:** Always add aria-labels to elements without text, like search bars or close buttons.

## 2026-06-20 - Missing Keyboard Support on Non-Native Interactive Elements
**Learning:** Dynamically rendered cards (e.g., `div` or `span` elements) used for interactions (like opening modals or expanding text) lack `tabindex`, `role="button"`, and keyboard event handlers. This prevents screen reader and keyboard-only users from interacting with essential UI features like sessions and conclusions. Using inline event listeners in render loops also introduces potential memory leaks.
**Action:** When using non-native HTML elements as interactive controls, always add `tabindex="0"` and appropriate ARIA roles (e.g., `role="button"`). Implement delegated event listeners on parent containers to handle both `click` and `keydown` (Enter/Space) events, ensuring `e.preventDefault()` is used for the Space key to prevent scrolling.
