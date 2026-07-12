## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-20 - Event Delegation for Large Lists
**Learning:** Attaching individual event listeners inside render loops for large lists (like conclusions, sessions, and observations) causes memory leaks and main thread blocking in this codebase's architecture due to repetitive rebinding on every render.
**Action:** Use Event Delegation by attaching a single event listener to the parent container (e.g., `DOM.conclusionsGridContainer`) to handle events for all children, resolving memory leaks and performance bottlenecks.
