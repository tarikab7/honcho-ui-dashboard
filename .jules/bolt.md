## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-20 - Event Delegation for Large Lists
**Learning:** Attaching individual event listeners inside render loops (like conclusions, sessions, and observations) causes memory leaks and blocks the main thread during data refresh.
**Action:** Replaced `querySelectorAll().forEach()` bindings in render functions with centralized Event Delegation in `initEvents()` using `e.target.closest()` to improve rendering performance and memory efficiency.
