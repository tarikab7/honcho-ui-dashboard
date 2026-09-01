## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.

## 2026-06-19 - Event Delegation for Performance
**Learning:** Attaching event listeners in a loop to large dynamically rendered lists (like conclusions and sessions) caused memory leaks and main thread blocking.
**Action:** Implemented event delegation on the parent grid containers to attach a single event listener, improving rendering performance and reducing memory overhead.
