## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2024-05-24 - Event Delegation for Large Render Loops
**Learning:** Attaching individual event listeners inside large dynamic render loops (e.g., conclusions, sessions, observations grids) forces the browser to evaluate `querySelectorAll` bindings repeatedly on re-renders, causing main thread blocking and memory leaks over time.
**Action:** Implemented Event Delegation by attaching a single event listener to the static parent containers (`DOM.conclusionsGridContainer`, `DOM.sessionsGridContainer`, `DOM.observationsTimelineContainer`) inside the `initEvents()` initialization block instead of binding per-card inside `loadConclusionsTab()`, etc.
