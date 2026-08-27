## 2026-06-19 - Add ARIA Labels to Inputs and Buttons
**Learning:** Icon-only buttons and inputs missing visible labels fail accessibility standards for screen readers.
**Action:** Always add aria-labels to elements without text, like search bars or close buttons.

## 2024-05-18 - Delegated accessibility for dynamic custom cards
**Learning:** Custom interactive elements like `.conclusion-card` and `.session-card` lacking semantic `<button>` tags require explicit `tabindex="0"`, `role="button"`, and `:focus-visible` styles to be accessible to keyboard users. When dynamically generating these cards in large lists, utilizing event delegation on their parent containers handles both click and keydown ('Enter', 'Space' + `e.preventDefault()`) events more performantly than binding listeners directly to each individual element in render loops.
**Action:** When creating or iterating on non-native interactive container components, ensure keyboard operability requirements are met using event delegation to simplify DOM footprint and prevent memory leaks.
