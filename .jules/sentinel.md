## 2025-03-02 - Stored XSS via DOM interpolation
**Vulnerability:** Unsanitized variables (`p.id`, `err.message`) were directly interpolated into `.innerHTML` strings in `index.html`, leading to potential Stored XSS vulnerabilities.
**Learning:** Vanilla JavaScript does not auto-escape values injected into `.innerHTML`. The codebase had a custom `escapeHtml()` function but it was not consistently applied to all dynamically rendered data, and it crashed on null/undefined/number inputs.
**Prevention:** Consistently apply `escapeHtml()` to all untrusted variables before `.innerHTML` interpolation, and ensure utility functions handle edge cases (null, numbers) robustly without throwing `TypeError`.
