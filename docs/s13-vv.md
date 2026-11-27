# 13. Verification and validation

*Lecture 12 — Requirements Verification and Validation*

## Verification versus validation

Once requirements are written down, they must be checked before design builds on them. The lecture splits that checking into two questions (12 V and V pp.3-4).

| | Verification | Validation |
|---|---|---|
| Question | "Are we building the product right?" | "Are we building the right product?" |
| Checks that | The specification is internally consistent, complete, unambiguous and correctly documented | The requirements reflect the true needs of the stakeholders and the real-world problem |
| Focus | Process and document quality | Stakeholder intent and real-world fit |
| Example | "Does this requirement contradict another one?" | "Does this requirement actually solve what the customer needs?" |

A requirement can pass verification (consistent, well written) and still fail validation (the customer never needed it).

!!! exam "On the exam"
    "What is the difference between verification and validation?" (Review p.22). Verification asks whether the product is built right: the specification is consistent, complete, unambiguous and correctly documented, which is about document and process quality. Validation asks whether the right product is being built: the requirements match what stakeholders really need (12 V and V pp.3-4).

## The four techniques

The lecture lists four general V&V techniques (p.5): simple checks, prototyping, functional test design, and reviews and inspections.

!!! exam "On the exam"
    "List different requirements V&V techniques" (Review p.22) and the handout question "Name four general requirements V&V techniques" (handout p.2). Simple checks, prototyping, functional test design, and reviews and inspections (12 V and V p.5).

### Simple checks

These use traceability techniques (p.6). Typical checks: confirm that all elicitation notes are covered by the requirements document, trace between levels (goals against tasks, features and requirements), check completeness and consistency, and build a traceability matrix. The requirements are also checked against the writing-quality criteria seen earlier. Simple checks mainly catch gaps (an elicited need with no requirement, a goal with no feature) and badly written requirements. The links and matrices are the ones described in [Section 12](s12-traceability.md).

### Prototyping

Prototypes are excellent for validation by users and customers (p.7). They are more accessible than a specification, they demonstrate the requirements, and they help stakeholders discover problems. They range from a paper prototype of a computerized system to formal executable models. The scenarios or use cases shown in a session must be chosen for good coverage, not just "playing around". Prototyping catches requirements that are wrong or incomplete from the user's point of view. See [Section 6](s06-existing-systems-prototyping.md) for prototyping itself.

### Functional test design

System-level functional tests must be written sooner or later, and they can and should be derived from the requirements specification (p.8). Designing them can reveal specification errors before anything is built: missing or ambiguous information makes it hard to formulate a test. Some processes, such as agile methods with test-driven development (TDD), start with tests before programming. This technique catches ambiguity, missing information and untestable requirements.

### Reviews and inspections

A group of people, often semi-outsiders, reads and analyzes the requirements, looks for potential problems, meets to discuss them, and agrees on action items (p.9). It is a widely used validation technique but can be expensive: it needs careful planning and preparation, pre-review checking, and appropriate checklists that must be developed and maintained. Reviews catch the broadest range of defects, including conflicts, omissions and unrealistic requirements.

| Technique | Mainly catches |
|---|---|
| Simple checks | Uncovered elicitation notes, missing links, poorly written requirements |
| Prototyping | Requirements that do not match what users need |
| Functional test design | Ambiguous, missing or untestable requirements |
| Reviews and inspections | Conflicts, omissions, unrealistic or unclear requirements |

## Types of reviews

Reviews vary in formality (p.10):

- **Reading and approval (sign-off).** Readers sign, which makes them more careful and responsible.
- **Walkthroughs.** The author or an expert leads and educates others; the audience reviews based on the presentation.
- **Active reviews.** The author asks reviewers questions that can only be answered with the document, for example asking the testing team to design tests from the specification or a technical writer to draft a user's guide.
- **Formal inspections.** Structured and detailed, with defined roles and preparation; the Fagan inspection is the example.

## The Fagan inspection

A Fagan inspection is a formal, structured process (pp.11-13). The rules:

- A session lasts at most 2 hours, to keep participants focused.
- There are 3 to 5 reviewers.
- The author is the presenter of the document.
- The moderator initiates the inspection, leads the meeting and makes sure the issues found get fixed.
- Every reviewer prepares using a checklist.
- Issues are recorded on special forms.
- The meeting works like a brainstorming session to identify potential problems.
- The boss is not involved.

```mermaid
flowchart TD
    S(["SRS complete"]) --> O["Overview (walkthrough by the author)"]
    O --> G["Reviewers are given the SRS and a checklist"]
    G --> R{"Reviewers ready?"}
    R -->|no| G
    R -->|yes| I["Inspection, 2 hours per session (about 70% of errors found here)"]
    I --> E["Moderator produces error report"]
    E -->|within 24 hours| W["Rework by the author"]
    E --> A["Analysis of error report"]
    W -->|"more than 5% of the material reworked"| G
    W -->|"less than 5% reworked"| M["Moderator reviews rework"]
    M -->|not correct| W
    M -->|OK| D(["Done"])
```

The slide's diagram says about 70% of errors are found during the inspection itself, and the moderator's error report goes to rework within 24 hours. The error report is also analyzed. If more than 5% of the material was reworked, the document goes back to the reviewers for a new inspection; if less, the moderator decides whether to re-inspect or just reviews the rework himself or herself (the slide labels this "moderator's discretion").

!!! exam "On the exam"
    Handout: "When do we redo an inspection according to Fagan, and why?" (handout p.2). When more than 5% of the document has changed, because correcting earlier errors easily introduces new ones. Some variants tolerate even less change (12 V and V p.13).

### Problem categories

Typical problems found in a review fall into four groups (p.14):

| Category | Meaning | Resolution |
|---|---|---|
| Requirements clarification | Badly expressed, or omits information gathered during elicitation | Reword using the elicited information |
| Missing information | Something is absent from the document | Add it |
| Requirements conflict | A significant conflict between requirements | The stakeholders involved negotiate |
| Unrealistic requirement | Not implementable with available technology or given other constraints | Consult stakeholders to make it more realistic |

## Review checklists

A checklist is an essential tool for an effective review: it lists common problem areas and guides reviewers (p.15). Questions cover comprehensibility, redundancy, completeness, ambiguity, consistency, organization, standards compliance and traceability. There are general checklists and ones for specific modeling and specification languages. Checklists have to be developed and maintained, so they evolve as a team learns which problems actually occur and as languages, domains and standards change.

!!! exam "On the exam"
    Handout: "Why are checklists evolving?" (handout p.2). They are meant to be developed and maintained (12 V and V p.15), so the problem areas they list are updated for the document type, language and experience of the organization.

NASA requires peer reviews and inspections on requirements, designs, code and test plans for several classes of software, from human-rated space systems to safety-critical research software (p.16). Formal inspections are recommended for the most critical products and should happen early, on models, requirements and preliminary design, to give the greatest return (p.19, see below). NASA's own checklists are much longer (pp.17-18): they cover allocation of functions, interfaces, quantifiable attributes, verifiability, traceability from mission needs and safety analyses, complete specification of functions, inputs and outputs, states and modes, timing, error handling, and safety requirements.

A short example, in the spirit of the Wiegers checklist and NASA's:

- Is every requirement clear, concise and unambiguous?
- Is every requirement testable, and could a thorough test set be derived from the document?
- Do any requirements conflict, or contain needless design detail?
- Are error conditions, performance and real-time constraints stated?
- Are assumptions and dependencies stated?
- Can each requirement be traced to a need and forward to design and tests?

## Strengths and risks of reviews

Advantages (p.19): effective even after counting cost; they find sources of errors, not only symptoms; authors are more attentive when they know the work will be examined and conform to standards; and they familiarize large groups with the requirements, building buy-in. Risks: they can be dull and draining, are time consuming and expensive (though usually cheaper than the alternative), and bring personality problems and office politics.

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "Which question best describes requirements validation?", "options": ["Are we building the right product?", "Are we building the product right?", "Is the document free of typing errors?", "Is the specification formatted to the standard?"], "answer": 0, "why": "Validation checks that requirements reflect real stakeholder needs; verification asks whether the product is built right (12 V and V pp.3-4)."},
  {"type": "mcq", "q": "Which check is an example of verification rather than validation?", "options": ["Asking whether two requirements contradict each other", "Asking whether the customer really needs a feature", "Showing users a prototype to see their reaction", "Asking whether the system fits the real-world problem"], "answer": 0, "why": "Contradiction is a consistency problem within the document, which is verification; the others concern stakeholder needs (12 V and V p.4)."},
  {"type": "mcq", "q": "Designing system-level tests from the specification can reveal which kind of defect early?", "options": ["Missing or ambiguous information", "Slow response times in the code", "Memory leaks in the implementation", "Bugs in the user interface layout"], "answer": 0, "why": "Missing or ambiguous information makes tests hard to formulate, exposing specification errors before the system is built (12 V and V p.8)."},
  {"type": "tf", "q": "In a Fagan inspection, the author acts as the moderator who leads the meeting.", "answer": false, "why": "The author is the presenter; the moderator initiates and leads the inspection and ensures fixes (12 V and V p.12)."},
  {"type": "mcq", "q": "According to Fagan, when should an inspection be redone?", "options": ["When more than 5% of the document has changed", "When fewer than 5% of the document has changed", "Whenever any reviewer disagrees with the author", "Whenever the manager requests a second opinion"], "answer": 0, "why": "Re-inspection is needed above 5% change because fixing errors easily introduces new ones; the boss is not involved (12 V and V pp.11, 13)."},
  {"type": "tf", "q": "A walkthrough is a review led by the author or an expert to educate others, with the audience reviewing from the presentation.", "answer": true, "why": "That is the lecture's description of walkthroughs, one of the review types with differing formality (12 V and V p.10)."},
  {"type": "mcq", "q": "A review finds two requirements that significantly conflict. What does the lecture say should happen?", "options": ["The stakeholders involved negotiate a resolution", "The author deletes the later requirement", "The moderator picks one requirement to keep", "The conflict is deferred to the testing phase"], "answer": 0, "why": "Requirements conflicts are resolved by negotiation among the stakeholders involved (12 V and V p.14)."},
  {"type": "open", "q": "Three requirements: (a) 'The system shall be user friendly.' (b) A requirement that appears in the elicitation notes but not in the SRS. (c) A requirement a customer may not actually want. Which V and V technique would you apply to each, and what defect would it catch?", "model": "(a) Functional test design: trying to write a test for 'user friendly' exposes that it is ambiguous and untestable (12 V and V p.8). (b) Simple checks with traceability from elicitation notes to the SRS: reveals the uncovered note, a completeness gap (p.6). (c) Prototyping: showing users a prototype lets them discover that the requirement does not match their needs, a validation problem (p.7). A review with a checklist could also catch all three (p.15)."}
]
</script>
