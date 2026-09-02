## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.

## 2026-06-19 - Event Delegation for Large Lists
**Learning:** Attaching individual event listeners inside dynamic `.innerHTML` render loops blocks the main thread and causes memory leaks in this vanilla JS application.
**Action:** Use event delegation by attaching a single event listener to the parent container to handle events for all children, which is significantly more performant and prevents memory leaks.
