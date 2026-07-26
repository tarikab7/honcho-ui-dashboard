## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-07-26 - O(N) Event Listeners in List Renders
**Learning:** Attaching individual event listeners inside loops (`document.querySelectorAll(...).forEach(...)`) every time a tab was refreshed (e.g., `loadConclusionsTab`) caused unnecessary main-thread overhead and memory leaks due to repeated binding to recreated DOM nodes.
**Action:** Implemented Event Delegation by attaching a single O(1) event listener to the static parent containers (`DOM.conclusionsGridContainer`, `DOM.sessionsGridContainer`) and utilizing `e.target.closest()` to identify interactive child elements.
