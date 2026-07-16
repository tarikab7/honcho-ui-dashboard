## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-19 - Event Listeners Inside Render Loops
**Learning:** Attaching event listeners inside map/forEach render loops (like `.forEach(card => card.addEventListener(...))`) blocks the main thread on large datasets and causes memory leaks when DOM elements are replaced via `.innerHTML` without explicitly removing listeners.
**Action:** Use event delegation for lists and grids by attaching a single event listener to the parent container (e.g., `DOM.conclusionsGridContainer.addEventListener('click', ...)`) and checking `e.target.closest()` to handle child interactions efficiently.
