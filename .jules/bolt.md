## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.

## 2026-07-17 - Event Delegation for Large Lists
**Learning:** Binding event listeners individually to newly created DOM elements within a render loop causes memory leaks and blocks the main thread, especially for large lists like conclusions or sessions.
**Action:** Use event delegation by attaching a single event listener to the parent container and checking `e.target.closest(selector)` to handle interactions.
