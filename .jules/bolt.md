## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-20 - O(n) DOM Event Listener Registration in Render Loops
**Learning:** The application was binding event listeners dynamically using `document.querySelectorAll(...).forEach(...)` inside of recurring tab render loops (conclusions, sessions, observations), which causes O(n) DOM queries and memory leaks each time a tab re-rendered without garbage collecting the old detached nodes and listeners.
**Action:** Replaced inline event listener attachment with Event Delegation pattern, attaching a single event listener to the static parent containers within the initialization function and using `e.target.closest()` to handle the interactions.
