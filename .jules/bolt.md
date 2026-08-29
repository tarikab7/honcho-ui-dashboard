## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.

## 2026-06-20 - Event Delegation for Large Lists
**Learning:** Attaching individual event listeners inside render loops for large lists (like conclusions, sessions, or timeline observations) blocks the main thread, adds to rendering latency, and creates memory leaks when lists are dynamically re-rendered.
**Action:** Always use Event Delegation by attaching a single event listener to the parent container and using `e.target.closest()` to handle user interactions on dynamic list items.
