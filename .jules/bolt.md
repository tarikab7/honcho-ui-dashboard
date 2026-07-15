## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.

## 2026-06-20 - Event Delegation for Dynamic Lists
**Learning:** Attaching individual event listeners inside render loops (e.g. `querySelectorAll('.card').forEach(c => c.addEventListener(...))`) causes significant main thread blocking and memory leaks for large lists.
**Action:** Always use event delegation for dynamic lists by attaching a single listener to the parent container and using `e.target.closest('selector')` to handle events.
