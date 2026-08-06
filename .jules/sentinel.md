## 2025-02-14 - Fix Stored XSS vulnerability in loadPeers()
**Vulnerability:** A Stored Cross-Site Scripting (XSS) vulnerability was found when rendering `p.id` into the DOM within `loadPeers()` via `DOM.infoPeersList.innerHTML` and `DOM.peerSelectorTabs.innerHTML`.
**Learning:** The vulnerability existed because data (`p.id`) from the backend was interpolated directly into an HTML string and assigned to `.innerHTML` without proper sanitization. Even if it's sanitized in some places, it was missed here.
**Prevention:** Always use `escapeHtml()` when interpolating any dynamic value (especially those originating from an external API or user input) into HTML template literals assigned to `.innerHTML`.
