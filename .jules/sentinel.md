## 2024-05-24 - [Title]
**Vulnerability:** XSS vulnerability through unsanitized error message and peer ID injections in `innerHTML`.
**Learning:** Vanilla JavaScript does not auto-escape values when interpolating them into template literals that are assigned to `.innerHTML`. When `escapeHtml` was originally implemented, it failed to handle falsy values like `0` or `false` properly, leading to bugs.
**Prevention:** Always wrap dynamically generated variables, especially those derived from API responses or exceptions, with a robust `escapeHtml` function that properly casts variables to strings and handles null/undefined values correctly before injecting them via `.innerHTML`.
