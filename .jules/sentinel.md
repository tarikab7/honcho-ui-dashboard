## 2026-06-19 - XSS Vulnerability via InnerHTML Injection
**Vulnerability:** User-controlled strings (`p.id` and error messages) were directly interpolated into `.innerHTML` templates without HTML escaping, leading to potential Stored XSS.
**Learning:** Vanilla JS template literals do not auto-escape contents when used with `.innerHTML`. It's crucial to proactively wrap every dynamic value in a sanitization function like `escapeHtml`. Furthermore, `escapeHtml` needs to gracefully handle non-string types to avoid runtime `TypeError`s.
**Prevention:** Apply an explicitly defined `escapeHtml` utility or use `DOMPurify` to every user-generated string before embedding it into HTML strings. Ensure utility functions that manipulate strings handle null/undefined and cast to string explicitly.
