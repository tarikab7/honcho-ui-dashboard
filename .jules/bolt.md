## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-08-26 - O(N) Event Listeners in Lists
**Learning:** The application was binding individual `addEventListener` functions to elements inside long lists (Conclusions, Sessions, Observations) during each `innerHTML` render cycle. In a vanilla architecture that re-renders full blocks via `innerHTML` on state changes, this pattern causes main thread blocking (due to loops) and creates significant memory leaks (as old nodes with attached listeners are destroyed but garbage collection might lag).
**Action:** Always use Event Delegation by attaching a single `addEventListener` to the parent container (`e.g., DOM.conclusionsGridContainer`) and using `e.target.closest()` to handle child interactions, avoiding the overhead of re-binding listeners.
