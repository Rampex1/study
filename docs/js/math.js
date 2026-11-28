// Typesets \( \) and \[ \] math (from pymdownx.arithmatex) with KaTeX. Listed after quiz.js in
// mkdocs.yml so quiz prompts and options already exist. Bad TeX renders red instead of failing silently.
document.addEventListener("DOMContentLoaded", () =>
  window.renderMathInElement?.(document.body, { throwOnError: false })
);
