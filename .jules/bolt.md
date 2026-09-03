## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-20 - Event Delegation for Dynamic Lists
**Learning:** Attaching event listeners inside loop iterations for dynamic content (like conclusions, sessions, and observations) causes unnecessary main thread blocking and memory leaks across re-renders.
**Action:** Use Event Delegation by attaching a single event listener to the parent container (`DOM.conclusionsGridContainer`, `DOM.sessionsGridContainer`, etc.) in `initEvents()`.
