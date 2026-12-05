---
name: frontend-development
description: Builds clean, responsive web pages with plain HTML, CSS and JavaScript, without frameworks or a build step. Use when creating, changing or styling a web page, form, button or other browser interface.
---

# Frontend development

## Files
- Use plain HTML, CSS and JavaScript only. No frameworks, libraries, CDN links or build step.
- Keep them in separate files, such as `index.html`, `style.css` and `script.js`.
- Do not use inline styles or inline event handlers.

## HTML
- Use semantic elements such as `header`, `main`, `section`, `button` and `label`.
- Include the viewport meta tag so the page scales on phones.

## Design
- Define colors and spacing once as CSS custom properties and reuse them.
- Use a small, consistent spacing scale and a limited color palette.
- Keep text readable: a system font, at least 16px body text, comfortable line height, limited line length and strong contrast.
- Center the content with a maximum width and give it room to breathe.
- Design for small screens first, then adapt for larger ones with flexbox, grid and media queries.
- Give buttons, links and inputs visible hover and focus styles.

## Slow actions
- While an action runs, show a loading message and disable the control that started it.
- If it fails, show a clear error message on the page that says what to do next. Do not only log it to the console.
- Always re-enable the control afterwards.
- Announce status changes to screen readers, for example with `role="status"`.
- Insert text from users or servers with `textContent`, not `innerHTML`.

## Check
- View the page at a narrow and a wide width, and try both the loading and the error state.
