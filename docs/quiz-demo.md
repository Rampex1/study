# Quiz demo

This page checks that the quiz engine, admonitions and diagrams work. It is replaced by real sections in later milestones.

!!! exam "On the exam"
    Items in a box like this are named in the course review deck.

```mermaid
flowchart LR
  E[Elicitation] --> A[Analysis] --> S[Specification] --> V[Validation]
```

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "Which of these is NOT a GRL contribution value?", "options": ["Make", "Help", "Block", "Hurt"], "answer": 2, "why": "The values are Make, Help, Some+, Unknown, Some-, Hurt and Break."},
  {"type": "tf", "q": "Verification asks: are we building the right product?", "answer": false, "why": "That is validation. Verification asks: are we building the product right?"},
  {"type": "open", "q": "Write a measurable availability requirement for an online banking system.", "model": "The system shall be available 99.5% of the time each calendar month, excluding scheduled maintenance announced 48 hours in advance.", "marks": 2}
]
</script>
