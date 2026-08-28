## 2026-06-19 - Add ARIA Labels to Inputs and Buttons
**Learning:** Icon-only buttons and inputs missing visible labels fail accessibility standards for screen readers.
**Action:** Always add aria-labels to elements without text, like search bars or close buttons.

## 2026-06-20 - Keyboard Accessibility for Non-Native Interactive Cards
**Learning:** `div` and `span` cards lacking proper semantic interaction states are completely inaccessible to keyboard users, preventing them from opening modals or expanding text.
**Action:** Always include `tabindex="0"`, `role="button"`, and explicit `keydown` listeners (handling 'Enter' and 'Space', with `e.preventDefault()` on 'Space' to prevent scrolling) when converting non-interactive elements into actionable components.
