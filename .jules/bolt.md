## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-20 - Migrate loop-bound event listeners to Event Delegation
**Learning:** Attaching individual event listeners to hundreds of dynamically rendered elements (like cards and timeline items) inside `renderConclusions()`, `loadSessionsTab()`, and `loadObservationsTab()` causes main thread blocking and memory leaks because the UI is re-rendered frequently without properly cleaning up old listeners.
**Action:** Always implement Event Delegation by attaching a single `click` event listener to a static parent container (e.g., `DOM.conclusionsGridContainer`) within `initEvents()` and using `e.target.closest()` to handle child interactions dynamically.
