---
name: accessibility-audit
description: Audit a web UI change for common WCAG 2.2 issues (semantics, names, keyboard, contrast, focus) and report findings by criterion with fixes. Use when reviewing a UI, form, or page, or when the user asks for an accessibility check.
---

# Accessibility audit

Audit the changed UI (or the named page) against common WCAG 2.2 problems. Prefer evidence from the markup and a keyboard pass over generic advice.

## Steps

1. **Scope the change.** Identify the screens, components, or routes that changed. Use a browser or the rendered HTML, not only the source, when you can.
2. **Semantics and structure.** Check for a single sensible heading order, landmarks (`header`, `nav`, `main`, `footer` or ARIA equivalents), lists and tables used as lists and tables, and buttons vs links used for their actual role. Flag clickable `div`s and missing `lang` on the page.
3. **Names and alternatives.** Every input needs a visible label tied to it (`label for` / wrapping `label`). Images that convey meaning need `alt`; decorative images should be empty `alt`. Icon-only buttons need an accessible name (`aria-label` or visually hidden text).
4. **Keyboard and focus.** Tab through the change: can you reach every control, see a visible focus ring, and escape dialogs? Check focus order vs visual order. Modals should trap focus and return it on close. No keyboard traps.
5. **Contrast and zoom.** Check text and UI component contrast (WCAG 2.2 1.4.3 / 1.4.11). Confirm the layout still works at 200% zoom and that information is not conveyed by color alone.
6. **Confirm with a tool** when the stack allows it, for example:
   - `npx @axe-core/cli <url>` or the axe browser extension on the changed views.
   - Lighthouse accessibility on the same pages (`npx lighthouse <url> --only-categories=accessibility`).
   Treat tool output as leads, not as the whole audit; they miss keyboard and some name issues.
7. **Fixes.** For each finding, give a concrete markup or CSS change. Do not recommend "add ARIA" when a native element would do.

## Output

```
Scope: ...
Tooling: <commands run, or "manual only">
Findings:
- [severity] WCAG <id> <name> — where — what's wrong — suggested fix
...
Residual risk: ...
```

Severity: `critical` (blocks use), `serious`, `moderate`, `minor`.
