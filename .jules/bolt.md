## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-20 - Event Delegation for Large Lists
**Learning:** Reattaching event listeners individually within list rendering functions (e.g., `renderConclusions`, `loadSessionsTab`) loops on every DOM update, leading to memory leaks and main thread blocking, which is a significant performance bottleneck for large dynamic lists.
**Action:** Always use Event Delegation by attaching a single event listener to the parent container (e.g., `DOM.conclusionsGridContainer`) during initialization (e.g., in `initEvents()`) and rely on event bubbling and `e.target.closest(selector)` to handle interactions.
