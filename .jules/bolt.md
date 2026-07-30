## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.

## 2026-06-20 - Event Delegation for Large Lists
**Learning:** Binding individual event listeners inside render loops (using `document.querySelectorAll().forEach`) for dynamically generated large lists like conclusions or sessions causes main thread blocking, increases garbage collection pressure, and leads to memory leaks in this specific Vanilla JS architecture.
**Action:** Use event delegation by attaching a single event listener to the parent container (e.g., `DOM.conclusionsGridContainer`) during initialization (`initEvents`) and checking `e.target.closest()` instead of attaching listeners iteratively during renders.
