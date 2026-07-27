## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.
## 2026-06-20 - Event delegation for dynamically rendered lists
**Learning:** Re-binding event listeners on every item within loops (e.g., in `renderConclusions`, `loadSessionsTab`, and `loadObservationsTab`) causes memory leaks and main thread blocking in large DOM lists because previous listeners attached directly to child elements are not inherently collected.
**Action:** Attached a single event listener to the parent container during `initEvents()` utilizing `e.target.closest()` to catch events that bubble up from the dynamically rendered items.
