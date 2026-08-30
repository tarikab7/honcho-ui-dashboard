## 2026-06-19 - Add ARIA Labels to Inputs and Buttons
**Learning:** Icon-only buttons and inputs missing visible labels fail accessibility standards for screen readers.
**Action:** Always add aria-labels to elements without text, like search bars or close buttons.
## 2026-06-21 - [Event Delegation for Dynamic UI Accessibility]
**Learning:** Adding keyboard accessibility (`tabindex`, `role="button"`, and `keydown` events) to lists of dynamically rendered elements (like cards and timeline items) is best achieved through event delegation on the static parent container rather than binding inline listeners in the render loop. This significantly reduces DOM thrashing and avoids memory leaks, while allowing complete functional coverage for `Enter` and `Space` key actions. It also highlighted the necessity of conditional application (e.g. only adding `tabindex` to `.conclusion-card` elements when they are actually `.expandable`).
**Action:** When adding accessibility layers to dynamically generated HTML list views, attach delegated `keydown` and `click` listeners inside the `initEvents()` lifecycle method instead of using `querySelectorAll` loops post-render.
