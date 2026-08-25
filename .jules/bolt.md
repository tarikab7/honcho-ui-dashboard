## 2026-06-19 - Sequential API Fetches in loadWorkspaceMeta
**Learning:** The loadWorkspaceMeta function was performing three sequential API fetches and one duplicate fetch for conclusions/list, blocking the UI update by adding unnecessary latency waterfalls.
**Action:** Replaced the sequential fetches with a single Promise.all concurrent execution and reused the initial conclusions payload instead of making a duplicate HTTP request.

## 2026-06-19 - Event Delegation for List Rendering
**Learning:** The previous implementation attached event listeners directly to individual list items inside render loops (, , etc.). This architecture-specific anti-pattern leads to memory leaks and blocked main thread rendering for large sets of cards.
**Action:** Use Event Delegation to attach a single event listener on the parent containers inside , resolving interactions via `e.target.closest()`. This should be the default pattern when modifying UI code.

## 2026-06-19 - Event Delegation for List Rendering
**Learning:** The previous implementation attached event listeners directly to individual list items inside render loops. This architecture-specific anti-pattern leads to memory leaks and blocked main thread rendering for large sets of cards.
**Action:** Use Event Delegation to attach a single event listener on the parent containers inside `initEvents()`, resolving interactions via `e.target.closest()`. This should be the default pattern when modifying UI code.
