# 6. Existing systems, prototyping and usage data

*Lecture 04 — Elicitation Techniques (Part 3)*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s06-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s06-concepts.html" title="Section 6 concept map" loading="lazy"></iframe>

## Analysis of existing systems

Studying an existing system is useful when the project is a new, improved version of it. The analyst wants to know what is used, unused or missing, what works well and what does not, and how the system is really used (how often, how important) compared with how it was meant to be used and how people would like to use it (04 Elicitation Techniques Part 3 p.9).

Reasons to do this:

- It guards against the risk of nostalgia: users can be disillusioned by a new system that departs too far from the old one or fails to do what they want.
- It brings real usage patterns, human issues, common activities and the relative importance of tasks and features into the design.
- It catches obvious improvements, meaning features that are absent or work poorly, and shows which "legacy" features can or cannot be left out (p.10).

### Reviewing documentation

Start by reading what already exists. Sources fall into technical documents (user manuals, development documents, bug reports, change histories, requirements documents), organizational and business material (memos, organization charts, business plans, financial reports, usage and marketing data) and external references (textbooks, surveys, standards, regulations). Such documents are often out of date, poorly written or wrong, yet they are a good starting point. Complement them with observation, apprenticeship, questionnaires and interviews (p.11).

### Observation, apprenticeship and ethnography

- **Observation:** the analyst watches specialists or important potential users at work, in silence or with the user narrating, and sessions may be videotaped (p.12).
- **Apprenticeship:** the analyst learns the job from a master, by observing, asking questions and performing part of the work under supervision (p.13).
- **Ethnography:** over an extended period, an observer embedded in the working environment notes daily routines, physical layouts, interruptions, tool usage and social interactions. The focus is existing solutions; it can catch subtle but important nuances and help settle disagreements among stakeholders, but may take months (p.13).

Ethnography comes from anthropology (literally "writing the culture"). It explores human factors and the social organization of work. Work is often richer and more complex than the simple models that interviews produce. Workers are not asked to explain; the observer collects what is ordinary, makes the implicit explicit, and asks only about puzzling phenomena (p.14).

| Technique | Advantages | Disadvantages |
|---|---|---|
| Studying documentation | A good starting point to begin with (p.11) | Often out of date, poorly written or wrong; complement with observation, interviews and similar techniques (p.11) |
| Observation | Captures complex tasks with subtle facets and skilled work that users perform without thinking about each step and so cannot articulate: watch and learn (p.12) | Observed people notice the observer and change their behaviour (Hawthorne effect) (p.12); ethnography in particular can take months (p.13) |

!!! exam "On the exam"
    **Likely question:** What are an advantage and a disadvantage of observations, and of studying documentation? **Answer:** Observation: it reveals complex, tacit work that users cannot describe, but people behave differently when watched (the Hawthorne effect). Documentation: it is a good starting point, but it is frequently outdated, poorly written or incorrect (04 Elicitation Techniques Part 3 pp.11-12).

## Prototyping

A prototype sketches the essence of a solution and uses it to draw out new requirement details from stakeholders. As Marty Cagan puts it, customers do not know what they want, and it is very hard to envision a solution without seeing it. A requirements prototype is a mock-up or partial implementation. It helps stakeholders understand requirements, answers the "I'll know it when I see it" attitude early, and helps find new functionality, discuss usability and set priorities. It is most effective for resolving uncertainty early, so development effort should go into the uncertain parts, which also encourages user participation and mutual understanding (p.16).

### Evolutive versus throw-away

| | Evolutive | Throw-away |
|---|---|---|
| Fate | Turned into the product incrementally | Discarded after use |
| Focus | Requirements that are already better understood | Less well-understood aspects of the system |
| Benefit | Gives users a working system more quickly | Designed to elicit or validate requirements; less precise |

(04 Elicitation Techniques Part 3 p.17)

```mermaid
flowchart TD
    Q{"Are the requirements for this part well understood?"} -->|Yes| E["Evolutive prototype: grow it into the product"]
    Q -->|No| T["Throw-away prototype: probe the unclear aspects, then discard"]
    T --> F{"Fidelity"}
    F --> L["Low: paper or screen mock-up, quick and cheap"]
    F --> H["High: working, reactive application"]
```

### Realizations

Prototypes take many forms: paper prototypes, screen mock-ups, interactive prototypes made with animation tools (PowerPoint with hyperlinks, Moqups, Figma and similar) and pilot systems (p.18).

### Fidelity

Fidelity is how real, and especially how reactive, the prototype is. It can vary for throw-away prototypes (p.19).

| | High fidelity | Low fidelity |
|---|---|---|
| What it is | An application that works: press a button and something happens, usually involving programming or executable models | Static, not operated |
| Advantages | Conveys how the functionality works, lowers design risk, and allows more precise judgments about requirements | Easy, quick and cheaper to build; excellent for interfaces; lets users get involved before coding; encourages creativity |
| Disadvantages | Takes time and money to build, can be hard to change, gives a false sense of security, and often draws focus to details over goals and important issues | Can leave some interface aspects uncovered, is not interactive, and may look unprofessional to some stakeholders |

(pp.19-20)

A further argument favours modest polish: some specialists say users should feel sorry for the prototype so they are more willing to help, whereas a polished prototype can stop users from telling the truth for fear of hurting the author's feelings (p.20).

!!! exam "On the exam"
    **Likely question:** What is the difference between an evolutive and a throw-away prototype? **Answer:** An evolutive prototype is grown incrementally into the real product and starts from better-understood requirements; a throw-away prototype is less precise, aimed at poorly understood aspects, built to elicit or validate requirements and then discarded (04 Elicitation Techniques Part 3 p.17).

!!! exam "On the exam"
    **Likely question:** Is a very realistic (high-fidelity) prototype a good idea? **Answer:** Not always. It shows functionality and reduces design risk, but costs time and money, is harder to change, can give a false sense of security and pulls attention toward details. Users may also be reluctant to criticize something that looks finished, so a rougher prototype often yields more honest feedback (04 Elicitation Techniques Part 3 pp.19-20).

## Usage data analysis

The theme is data and continuous delivery instead of opinions. R&D is framed as an experiment system: the company that runs the most experiments with customers at the lowest cost per experiment wins, and the goal is to raise the number of experiments by an order of magnitude. Short R&D iterations (2 to 4 weeks) deliver three kinds of functionality (customer-requested, strategy-driven and experiments) to the installed base, and usage and other data flow back to decide the next hypotheses. Decisions should rest on data, not opinions (p.22).

### Kinds of data

Bosch-Sijtsema and Bosch (2015) place data-gathering methods along three axes: innovation phase, type of data (qualitative to quantitative) and amount of data (small and rich to large). The methods run along a diagonal: early methods give small amounts of rich qualitative data, late ones large amounts of quantitative data. Along the same diagonal the customer goes from conscious (aware of being studied) to uninformed (p.23).

| Phase | Methods | Data | Customer |
|---|---|---|---|
| Pre-development | Dialogues, ethnographic study, user stories, simulation | Small, rich, qualitative | Conscious |
| During development | Lead user dialogue, lab website crowdsourcing, surveys, logs, A/B tests | Mixed, growing in size | In between |
| Post-deployment | A/B tests, ads in existing products online | Large, quantitative | Uninformed |

### The HYPEX model

```mermaid
flowchart TD
    G["Strategic product goal"] -->|generate| B["Feature backlog"]
    B -->|select| F["Feature with expected behavior"]
    F -->|"implement minimum viable feature"| P["Product"]
    P -->|actual behavior| GA{"Gap analysis: actual vs expected"}
    F -->|expected behavior| GA
    GA -->|"no gap"| G
    GA -->|"relevant gap"| H["Develop hypotheses"]
    H -->|"implement alternative feature"| P
    H -->|"extend feature"| P
    H -->|abandon| X["Drop the feature"]
```

A feature selected from the backlog has an expected behavior. A minimum viable feature is implemented in the product, and the actual behavior observed is compared with the expected one. If there is no gap, work returns to the strategic goal. If there is a relevant gap, hypotheses are developed and lead to an alternative minimum viable feature, an extension of the current one, or abandoning the feature. The experimentation loop is the product, gap analysis and hypotheses (p.24).

### Implications for requirements engineering

1. Keep up-front elicitation minimal: gather only what is needed to build the Minimally Viable Product (MVP).
2. Instrument the application and analyze the collected data to keep checking your priorities.
3. Express the expected value in a model rather than writing the requirement directly.
4. Keep R&D spending small between data-driven proofpoints.

This is not easily applicable when there are few customers, when the system involves much more than software, or when control over deployment is limited (p.25).

!!! exam "On the exam"
    **Likely question:** What is the key idea of data-based requirements elicitation? **Answer:** Let measured data from the running product, gathered through frequent experiments and short iterations, decide which requirements and features matter, instead of relying on opinions. Build a minimal product, instrument it, compare actual with expected behavior and iterate (04 Elicitation Techniques Part 3 pp.22, 24-25).

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "Which phenomenon describes observed people changing their behaviour because an observer is present?", "options": ["Groupthink", "Hawthorne effect", "Nostalgia risk", "Scope creep"], "answer": 1, "why": "The Hawthorne effect is the stated challenge of observation (04 Elicitation Techniques Part 3 p.12)."},
  {"type": "mcq", "q": "Which is a typical weakness of existing documentation as a source?", "options": ["It is often outdated or wrong", "It always needs a programmer to read", "It cannot cover regulations", "It requires months of fieldwork"], "answer": 0, "why": "Documents are often out of date, poorly written or wrong, yet still a good starting point (04 Elicitation Techniques Part 3 p.11)."},
  {"type": "tf", "q": "Ethnography relies mainly on asking workers to explain what they do.", "answer": false, "why": "Discoveries come from observation and analysis; workers are not asked to explain, and questions are kept for puzzling phenomena (04 Elicitation Techniques Part 3 p.14)."},
  {"type": "mcq", "q": "Which prototype is built to be discarded after eliciting or validating requirements?", "options": ["Evolutive", "Pilot", "High-fidelity", "Throw-away"], "answer": 3, "why": "Throw-away prototypes target poorly understood aspects and are thrown away (04 Elicitation Techniques Part 3 p.17)."},
  {"type": "tf", "q": "A high-fidelity prototype can give a false sense of security.", "answer": true, "why": "It is listed among the disadvantages of high fidelity, with cost and difficulty of change (04 Elicitation Techniques Part 3 p.19)."},
  {"type": "mcq", "q": "Why might a deliberately rough prototype get more honest feedback?", "options": ["It is quicker to revise during a session", "Users hesitate to criticize a polished one", "It covers every aspect of the interface", "It lets users test real functionality"], "answer": 1, "why": "A polished prototype may keep users from telling the truth to avoid hurting feelings (04 Elicitation Techniques Part 3 p.20)."},
  {"type": "mcq", "q": "In the HYPEX model, what happens after a relevant gap between actual and expected behavior is found?", "options": ["Hypotheses are developed", "The backlog is deleted", "The product is released", "Requirements are frozen"], "answer": 0, "why": "A relevant gap leads to developing hypotheses, then an alternative or extended feature or abandonment (04 Elicitation Techniques Part 3 p.24)."},
  {"type": "tf", "q": "Data-based elicitation recommends specifying as many requirements as possible before building the MVP.", "answer": false, "why": "The first implication is to elicit as few requirements as you can before the MVP (04 Elicitation Techniques Part 3 p.25)."},
  {"type": "open", "q": "Give one advantage and one disadvantage each of observation and of studying documentation.", "model": "Observation: reveals complex or tacit work users cannot articulate; but people may change behaviour when watched (Hawthorne effect). Documentation: a good starting point; but often out of date, poorly written or wrong (04 Elicitation Techniques Part 3 pp.11-12)."},
  {"type": "open", "q": "Compare evolutive and throw-away prototypes and say whether a very high-fidelity prototype is a good idea.", "model": "Evolutive grows into the product from understood requirements; throw-away probes unclear aspects and is discarded. High fidelity gives precise feedback but is costly, hard to change, gives false security and may inhibit honest criticism (04 Elicitation Techniques Part 3 pp.17, 19-20)."}
]
</script>
