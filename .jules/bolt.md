## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.

## 2026-06-19 - Event Delegation for Large Lists
**Learning:** Attaching event listeners in a loop (`forEach`) when rendering large arrays of DOM nodes (like conclusions or sessions) causes main thread blocking and memory spikes.
**Action:** Always use event delegation for dynamic lists by attaching a single `addEventListener` to the parent container and checking `e.target.closest()` to handle actions.
