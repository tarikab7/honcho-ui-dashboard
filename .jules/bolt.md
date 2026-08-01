## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-11 - [Event Delegation Over Iterative Binding]
**Learning:** Iteratively binding individual `click` event listeners to dynamically rendered DOM elements (like conclusion and session cards) inside loop-based render functions is a performance anti-pattern. This codebase specifically suffers from this when rendering large lists fetched from the API, causing high memory usage and blocking the main thread.
**Action:** Always implement Event Delegation by attaching a single listener to a static parent container (e.g. within `initEvents()`) and identifying the target via `e.target.closest()` to improve rendering performance and prevent memory leaks.
