// Renders every <script type="application/json" class="quiz"> as an interactive quiz.
// Question types: mcq {options, answer: index, why}, tf {answer: bool, why}, open {model},
// num {answer: number, unit?, rtol? (default 0.01), atol? (default 0), why}.
// Optional "marks" per question (default 1, shown only when set: used on the final exam).
// All text is plain (textContent); math in \( \) is typeset by KaTeX (js/math.js). Nothing is saved.

// Reads a typed number such as "0.25", "1e-3", "pi/3", "2^12" or "2 * pi". Returns NaN if unreadable.
// Only whitelisted tokens reach Function, and only the reader's own input is ever evaluated.
function parseNum(text) {
  const s = String(text).toLowerCase().replace(/π/g, "pi").replace(/[−–]/g, "-").replace(/×/g, "*").replace(/\s+/g, "");
  const token = /\d+(?:\.\d*)?(?:e[+-]?\d+)?|\.\d+(?:e[+-]?\d+)?|pi|[-+*/()^]/y;
  const out = [];
  while (token.lastIndex < s.length) {
    const start = token.lastIndex;
    const m = token.exec(s);
    if (!m || m.index !== start) return NaN;
    const t = m[0];
    // Numbers are normalised so "05" isn't a strict-mode octal error.
    out.push(t === "pi" ? "(Math.PI)" : t === "^" ? "**" : /^[\d.]/.test(t) ? String(Number(t)) : t);
  }
  if (!out.length) return NaN;
  try {
    // Space-joined so "1//2" stays two operators (a syntax error), not a JS comment.
    const v = Function(`"use strict"; return (${out.join(" ")});`)();
    return typeof v === "number" && Number.isFinite(v) ? v : NaN;
  } catch {
    return NaN;
  }
}

// Allowed error for a num question: rtol (default 1%) of the answer, or atol, whichever is larger.
function tolerance(q) {
  return Math.max(q.atol ?? 0, (q.rtol ?? 0.01) * Math.abs(q.answer));
}

function isCorrect(q, x) {
  return Math.abs(x - q.answer) <= tolerance(q) * (1 + 1e-9); // slack for float noise at the boundary
}

// Integers in full (ACK 12001, 65536 addresses); others to 4 significant figures, unless that
// rounding would itself be graded wrong under a tight tolerance.
function fmt(q) {
  const a = q.answer;
  if (Number.isInteger(a)) return String(a);
  const short = Number(a.toPrecision(4));
  return String(isCorrect(q, short) ? short : a);
}

if (typeof module === "object" && module.exports) module.exports = { parseNum, isCorrect, fmt };

if (typeof document !== "undefined") document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("script.quiz").forEach((src, qi) => {
    const form = document.createElement("form");
    form.className = "quiz";
    form.addEventListener("submit", (e) => e.preventDefault());
    src.after(form);

    let qs;
    try {
      qs = JSON.parse(src.textContent);
      if (!Array.isArray(qs) || qs.length === 0) throw new Error("empty");
    } catch (e) {
      form.append(el("p", "quiz-error", `Quiz failed to load: ${e.message}`));
      return;
    }

    const check = el("button", "md-button md-button--primary", "Check answers");
    check.type = "button";

    const items = qs.map((q, i) => {
      const box = el("div", "quiz-q");
      const marks = q.marks ?? 1;
      const head = el("p", "quiz-prompt", `${i + 1}. ${q.q}`);
      if (q.marks) head.append(el("span", "quiz-marks", ` (${marks} mark${marks === 1 ? "" : "s"})`));
      box.append(head);

      const name = `quiz${qi}-q${i}`;
      const opts = q.type === "tf" ? ["True", "False"] : q.options || [];
      opts.forEach((text, j) => {
        const label = el("label", "quiz-opt");
        const input = document.createElement("input");
        Object.assign(input, { type: "radio", name, value: j });
        label.append(input, " ", text);
        box.append(label);
      });
      if (q.type === "open") {
        const ta = document.createElement("textarea");
        Object.assign(ta, { rows: 4, placeholder: "Write your answer, then press Check." });
        box.append(ta);
      }
      let numInput = null;
      if (q.type === "num") {
        const row = el("label", "quiz-num");
        numInput = document.createElement("input");
        // Plain text keyboard: a decimal keypad has no minus, slash, ^ or letters on phones.
        Object.assign(numInput, { type: "text", autocomplete: "off", autocapitalize: "off", spellcheck: false, placeholder: "e.g. 0.25, pi/3, 2^10" });
        numInput.setAttribute("aria-label", `Answer to question ${i + 1}`);
        numInput.addEventListener("keydown", (e) => {
          if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); check.click(); }
        });
        row.append(numInput);
        if (q.unit) row.append(" ", el("span", "quiz-unit", q.unit));
        box.append(row);
      }

      const feedback = el("div", "quiz-feedback");
      feedback.hidden = true;
      box.append(feedback);
      form.append(box);
      return { q, box, name, marks, feedback, numInput };
    });

    const score = el("p", "quiz-score");
    form.append(check, score);

    check.addEventListener("click", () => {
      let got = 0, total = 0, openMarks = 0;
      for (const { q, box, name, marks, feedback, numInput } of items) {
        feedback.hidden = false;
        feedback.textContent = "";
        if (q.type === "open") {
          openMarks += marks;
          feedback.append(el("strong", "", "Model answer: "), q.model);
          typeset(feedback);
          continue;
        }
        total += marks;
        let ok, answerText;
        if (q.type === "num") {
          const x = parseNum(numInput.value);
          if (Number.isNaN(x)) {
            // Unreadable or empty: scores 0, but is not marked as a wrong answer.
            box.classList.remove("is-right", "is-wrong");
            feedback.append(el("strong", "", "Couldn't read that as a number. "),
              "Use digits, + - * / ^ ( ) and pi (write 8000, not 8,000; write -(2^2), not -2^2).");
            continue;
          }
          ok = isCorrect(q, x);
          answerText = fmt(q) + (q.unit ? ` ${q.unit}` : "");
        } else {
          const picked = form.querySelector(`input[name="${name}"]:checked`);
          const right = q.type === "tf" ? (q.answer ? 0 : 1) : q.answer;
          ok = picked !== null && Number(picked.value) === right;
          answerText = q.type === "tf" ? String(q.answer) : q.options[q.answer];
        }
        if (ok) got += marks;
        box.classList.toggle("is-right", ok);
        box.classList.toggle("is-wrong", !ok);
        feedback.append(
          el("strong", "", ok ? "Correct. " : `Answer: ${answerText}. `),
          q.why
        );
        typeset(feedback);
      }
      score.textContent = total ? `Score: ${got} / ${total}` : "";
      if (openMarks) {
        score.textContent += `${total ? " — plus " : ""}${openMarks} marks of open-ended answers: grade them yourself against the model answers.`;
      }
    });
  });

  function typeset(node) {
    window.renderMathInElement?.(node, { throwOnError: false });
  }

  function el(tag, cls, text) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }
});
