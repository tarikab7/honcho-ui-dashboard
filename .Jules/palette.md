## 2026-06-19 - Add ARIA Labels to Inputs and Buttons
**Learning:** Icon-only buttons and inputs missing visible labels fail accessibility standards for screen readers.
**Action:** Always add aria-labels to elements without text, like search bars or close buttons.
## 2024-10-24 - Keyboard Accessibility for Non-Native Interactive Elements
**Learning:** When adding keyboard interactivity to custom UI elements (like `div` or `span` cards acting as buttons) in vanilla JavaScript applications, adding `tabindex="0"` and `role="button"` is not enough. You must explicitly bind a `keydown` event listener for both the 'Enter' and 'Space' keys. Furthermore, it is critical to use `e.preventDefault()` specifically on the 'Space' key event to prevent the browser's default behavior of scrolling the page down.
**Action:** When making custom cards or non-native elements keyboard-focusable and interactive, always implement the full triplet: HTML attributes (`tabindex="0"`, `role="button"`), explicit `keydown` handler for 'Enter'/'Space' (with `preventDefault()` on 'Space'), and CSS `:focus-visible` styles that match the `:hover` state.
