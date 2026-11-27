// Renders every <script type="application/json" class="quiz"> as an interactive quiz.
// Question types: mcq {options, answer: index, why}, tf {answer: bool, why}, open {model}.
// Optional "marks" per question (default 1, shown only when set: used on the final exam).
// All text is plain (textContent): no Markdown or HTML inside quiz JSON. Nothing is saved.
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("script.quiz").forEach((src, qi) => {
    const form = document.createElement("form");
    form.className = "quiz";
    src.after(form);

    let qs;
    try {
      qs = JSON.parse(src.textContent);
      if (!Array.isArray(qs) || qs.length === 0) throw new Error("empty");
    } catch (e) {
      form.append(el("p", "quiz-error", `Quiz failed to load: ${e.message}`));
      return;
    }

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

      const feedback = el("div", "quiz-feedback");
      feedback.hidden = true;
      box.append(feedback);
      form.append(box);
      return { q, box, name, marks, feedback };
    });

    const check = el("button", "md-button md-button--primary", "Check answers");
    check.type = "button";
    const score = el("p", "quiz-score");
    form.append(check, score);

    check.addEventListener("click", () => {
      let got = 0, total = 0, openMarks = 0;
      for (const { q, box, name, marks, feedback } of items) {
        feedback.hidden = false;
        feedback.textContent = "";
        if (q.type === "open") {
          openMarks += marks;
          feedback.append(el("strong", "", "Model answer: "), q.model);
          continue;
        }
        total += marks;
        const picked = form.querySelector(`input[name="${name}"]:checked`);
        const right = q.type === "tf" ? (q.answer ? 0 : 1) : q.answer;
        const ok = picked !== null && Number(picked.value) === right;
        if (ok) got += marks;
        box.classList.toggle("is-right", ok);
        box.classList.toggle("is-wrong", !ok);
        const answerText = q.type === "tf" ? String(q.answer) : q.options[q.answer];
        feedback.append(
          el("strong", "", ok ? "Correct. " : `Answer: ${answerText}. `),
          q.why
        );
      }
      score.textContent = total ? `Score: ${got} / ${total}` : "";
      if (openMarks) {
        score.textContent += `${total ? " — plus " : ""}${openMarks} marks of open-ended answers: grade them yourself against the model answers.`;
      }
    });
  });

  function el(tag, cls, text) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }
});
