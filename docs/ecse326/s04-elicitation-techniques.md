# 4. Elicitation techniques

*Lecture 04 — Elicitation Techniques (Part 1)*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s04-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s04-concepts.html" title="Section 4 concept map" loading="lazy"></iframe>

## The five groups of techniques

Elicitation techniques include brainstorming and design thinking, workshops, interviewing, questionnaires, use cases/scenarios/user stories, analysis of existing systems (documentation, task observation, ethnography), prototyping (including a pilot system) and usage data analysis (04 Elicitation Techniques Part 1 p.4). They fall into five groups, each with its own central idea (pp.5-9).

```mermaid
flowchart TD
    T["Elicitation techniques"] --> A["Artifact-based"]
    T --> S["Stakeholder-based"]
    T --> M["Model-based"]
    T --> C["Creativity-based"]
    T --> D["Data-based"]
```


| Group | Central idea | Examples |
|---|---|---|
| Artifact-based | Learn as much as possible from documents, systems and other artifacts before spending stakeholders' time | Document studies, similar companies, domain analysis, requirements taxonomies |
| Stakeholder-based | Get detailed information that is specific to the problem or to a stakeholder | Questionnaires and interviews, observation, task demo, personas |
| Model-based | Restate requirements in a different language, which can raise new questions | Modeling, scenarios and stories, mockups and prototyping |
| Creativity-based | Invent requirements nobody has dreamed of, for innovation and competitive advantage | Brainstorming, design thinking, creativity workshop, constraint relaxation |
| Data-based | Let data drive which requirements or features matter to stakeholders | Usage data analysis |

!!! exam "On the exam"
    **Likely question:** What are the five major groups of elicitation techniques? **Answer:** Artifact-based (learn from documents and existing systems before using stakeholders' time, e.g. document studies), stakeholder-based (get problem- or stakeholder-specific detail, e.g. interviews and questionnaires), model-based (restate requirements in another language to raise new questions, e.g. scenarios and prototypes), creativity-based (invent new requirements, e.g. brainstorming) and data-based (let usage data decide what matters) (04 Elicitation Techniques Part 1 pp.5-9; Review p.14).

## Brainstorming

Brainstorming is used to invent new ways of doing things, or when much is unknown. It suits early project stages, especially when there is little expertise with this kind of application, the terrain is uncertain, or innovation matters (p.11). It has two main activities, the storm and the calm, and three kinds of role: scribe, moderator and participants.

```mermaid
flowchart TD
    P["Prepare: provocative project name and problem statement, distraction-free room, props"] --> ST["The storm (diverge): collect as many ideas as possible, no criticism"]
    ST --> CA["The calm (converge): clarify, combine, eliminate, rank, vote"]
    CA --> W["Winning idea or ideas"]
```

### Objectives and roles

The aim is to hear ideas from everyone, especially unconventional ones, in an informal and non-judgemental tone. If there are too many participants, a playoff-style filter can be used and the most creative invited back to several sessions. To encourage creativity, pick a provocative project name and problem statement, a room without distractions but with whiteboards, coloured pens and good acoustics, and suitable props or mock-ups (p.12).

- **Scribe:** writes every idea down, may contribute, and may ask clarifying questions in the first phase without criticizing (p.13).
- **Moderator or leader:** cannot also be the scribe. There are two schools. The traffic cop only enforces the rules of order. The agent provocateur does that too but takes more of a leadership role, arriving with wild ideas to throw in when discussion dries up and looking for variations and combinations of others' ideas (p.13).
- **Participants:** virtually any stakeholder, such as domain experts, end-users, clients and developers (p.14).

### The storm

The goal is quantity, not quality. Participants look to combine or vary ideas already given. No criticism or debate is allowed, so nobody is inhibited, and everyone knows nothing said will be held against them later. The scribe writes all ideas where everyone can see them, and ideas do not leave the room. Wild is good: participants should not censor themselves or spend long judging practicality (p.15).

### The calm

The group walks through the list, clarifying each idea, then labels ideas "maybe" or "no" with a consensus method fixed beforehand (informal consensus, 50% plus one versus a clear majority, a possible veto holder, or a Dutch auction). Watch the clock and the people: creative or technical meetings tend to lose focus after 90 to 120 minutes, so break or reconvene later, and avoid offending participants. The surviving ideas are consolidated, combined, clarified and improved, ranked by priority, and the winner or winners chosen (p.16).

!!! exam "On the exam"
    **Likely question:** What are the characteristics of the two main parts of a brainstorming session? **Answer:** The storm is the divergent phase: maximize the number of ideas, wild is good, no criticism or debate, everything written down visibly. The calm is the convergent phase: explain, filter, combine, clarify, prioritize and vote to keep the best idea or ideas, mindful of time and of offending people (04 Elicitation Techniques Part 1 pp.11, 15-16).

### Eliminating and voting

Common ways to cut ideas (p.17):

- Blend similar ideas, without forcing everything into one.
- Apply acceptance criteria prepared before the meeting and drop ideas that fail them.
- Score ideas with points per criterion met, possibly with a weighted formula.
- Vote with a threshold, or with campaign speeches, perhaps on only the top k ideas.

| Voting method (p.18) | How it works |
|---|---|
| Threshold | Each person votes up to n times; keep ideas with more than m votes; repeat with smaller n and m |
| Campaign speeches | Each person votes up to j (less than n) times; keep ideas with at least one vote; a voter defends each idea for the next round; repeat with smaller j |

### Tools, design thinking and challenges

Brainstorming can run by email, but then a good moderator is needed to keep flamers and trolls out, avoid race conditions from asynchronous communication and prevent over-detailed discussion. Wikis, shared documents, IdeaFisher and Miro are possible tools (p.19). Design thinking is a user-centered creative strategy for solving problems that uses divergent and then convergent thinking (p.20). Challenges of brainstorming and its variants are uncomfortable clusters of participants, groupthink (the pull toward harmony and conformity), superficial answers to technical issues, and bias and dominance (p.22).

## Interviews

Interviews suit targeted, stakeholder-specific questions: needs and opinions, details only that person can supply, and isolating conflicts. Questions should be open (who, what, when, where, why) to draw out detail, and the interviewer should listen and give time to answer (p.24). Interview many stakeholders, not only clients and users, and ask problem-oriented questions. Solution-specific questions can mislead: ask whether the person wants word processing, computation or both, rather than which named product (p.25).

### Process

The interview has three objectives: record input for analysis and modeling, discover information accurately and efficiently, and reassure the interviewee that their understanding was heard and valued. It has four steps: planning and preparation, the session, consolidation of information, and follow-up (p.26).

- **Planning (p.27):** set goals, learn about the domain and the interviewee, prepare questions by subject, tailor the interview, decide how notes are taken and get permission to record because of privacy, limit the duration, and send the agenda and attendee list beforehand.
- **Session (p.28):** put the interviewee at ease, be polite, introduce everyone and their roles, be persistent but flexible, and consider interviewing several people at once for synergy.
- **Consolidation and follow-up (p.29):** revise the notes soon, resolve inconsistencies in a follow-up, keep diagrams made during the talk, use the interviewee's terminology and build a glossary if needed, then thank participants and keep the door open.

### Common mistakes

1. Not interviewing all the right people, so some viewpoints are missed (p.30).
2. Asking direct questions too early. Asking how much horsepower is needed is direct; asking how many passengers, how far and how fast is indirect and better (p.30).
3. Interviewing one at a time instead of in small groups. Groups produce synergy, recall more requirements, reduce the spotlight on individuals and reveal conflicts, but one person must not dominate (p.31).
4. Assuming stated needs are exactly right. Users often do not know what they want and "order what he is eating", so the request must be narrowed to the real need (p.31).
5. Trying to look smart. Show empathy instead: reply to "my elevators are too slow" with "tell me why you feel that", not with a lecture about throughput (p.32).

### Kinds of questions

| Kind | Purpose and examples |
|---|---|
| Context-free start-up | Narrow the scope: who is behind the request, who will use it, what business problem and objective, how success is judged, what pre-existing solutions exist (p.33) |
| Constraints and schedule | Deadline, priorities, time, budget, resources, milestones (p.34) |
| Problem and solution | What a good solution is, the usage environment, what matters most, what might change (p.35) |
| Calibration and tracking | Are you the right person, are your answers official, who else should I talk to, is there anything I should have asked (p.36) |
| Indirect only | Sensitive motives, such as whether the person feels threatened by the system or wants to obstruct it (p.37) |
| Specific | By topic: functional behaviour, design constraints (environment, interfaces, standards, laws), performance, usability, security, reliability and availability, maintainability, precision and accuracy (pp.38-46) |

Unanswerable questions, such as how you tie your shoelaces, should be watched for (p.47). Beware of taking participant answers at face value. "If I'd asked my customers what they wanted, they'd have said a faster horse" is attributed to Henry Ford, though there is no evidence he said it (p.49). Steve Jobs: "You can't just ask customers what they want and then try to give that to them. By the time you get it built, they'll want something new" (p.50).

## Questionnaires

Benefits: a questionnaire can be cheap, asynchronous and distributed, reach a large number of people (possibly anonymously), and be quick to answer. Challenges: preparation time; open questions (suggestions) versus closed ones (opinions); answer choices and scales (nominal, interval, Likert) without central or left-choice tendencies; questions concrete enough to yield data but not insights; statistical significance in analysis; validity (bias, ambiguity); repetition and order of questions; inviting suitable participants despite risks of bias and fraud; and keeping people answering to the end (p.52).

Question types to consider (p.53): demography questions, which classify respondents but risk re-identification in a supposedly anonymous survey; attitudinal questions ("Do you agree with...?"), using a scale of 4-6 values without a centre or 5-7 with a neutral value; supplementary open questions, instructive but qualitative; optional or alternative questions per population; and redundant questions to add robustness. Decide the analysis in advance, including whether the survey will be repeated for before/after comparison, and run a pilot study on a small group (p.54).

### Interview versus questionnaire

| | Interview | Questionnaire |
|---|---|---|
| Strength | Suited to in-depth discussion | Easy to scale |
| Weakness | Hard to scale | Poor for open-ended answers |

(p.55)

### Advantages and disadvantages

| Technique | Advantage | Disadvantage |
|---|---|---|
| Questionnaire | Reaches many people cheaply, possibly anonymously (p.52) | Questions must be concrete, so it yields data but not insights; bias and ambiguity threaten validity (p.52) |
| Interview | Rich information, can probe in depth, follow up and read nonverbal clues (p.48) | Qualitative answers are hard to analyze and compare; depends on a skilled interviewer (p.48) |
| Observation | Reveals work people cannot articulate; details in [Section 6](s06-existing-systems-prototyping.md) | People may act differently when watched; see [Section 6](s06-existing-systems-prototyping.md) |
| Studying documentation | Artifact-based: learn before using stakeholders' time (p.5); a good starting point; details in [Section 6](s06-existing-systems-prototyping.md) | Often outdated, poorly written or wrong; see [Section 6](s06-existing-systems-prototyping.md) |

Observation and ethnography, and analysis of existing documentation, are covered in [Section 6](s06-existing-systems-prototyping.md).

!!! exam "On the exam"
    **Likely question:** What is an advantage and a disadvantage of questionnaires, interviews, observation and studying documentation? **Answer:** Questionnaires: cheap and scalable, but only suited to concrete questions and prone to bias. Interviews: deep and adaptable, but hard to analyze and dependent on the interviewer's skill (04 Elicitation Techniques Part 1 pp.48, 52, 55). Observation: reveals complex, tacit work users cannot describe, but people behave differently when watched. Documentation: a good starting point, but often outdated, poorly written or wrong (04 Elicitation Techniques Part 3 pp.11-12; Review p.14).

## Typical errors in survey questions

**Worked example: seven flawed survey questions and their fixes** (04 Lecture Exercises Part 1 pp.2-8).

| Error | Bad question | Why it fails and the fix |
|---|---|---|
| Leading | Why is your product the best in the market? | Sways the answer. Ask the respondent to describe the product's features (p.2) |
| Loaded | Where do you like to drink beer? | Assumes the respondent drinks beer. Add a screening question and skip logic (p.3) |
| Double-barreled | How happy are you with tuition fees and with your curriculum? | Asks about two things at once. Split into two questions (p.4) |
| Absolute | Do you always shower before bed? | Corners the respondent, who can always answer no. Ask how many nights a week (p.5) |
| Overlapping answers | How many nights a week do you shower before bed: Every day, 5-6 days, 3-4 days, 1-3 days, 0-1 days? | The ranges overlap: 1 is in both 0-1 and 1-3, and 3 is in both 1-3 and 3-4, so a respondent can fit two options. Choices must be mutually exclusive, for example 0-1, 2-3, 4-5, 6-7 days, plus "prefer not to answer" for sensitive topics. People tend to pick the left option, more so when it is positive, so put the most negative one on the left (p.6) |
| Unbalanced scale | Fair, Good, Very Good, Excellent | No negative option. Use Poor, Mediocre, Good, Excellent (p.7) |
| Incomplete scale | Van, Sedan or SUV | Omits other options and non-owners. Add "Other" and a screening question (p.8) |

!!! exam "On the exam"
    **Likely question:** What are typical problems with questions in a survey or questionnaire? **Answer:** Leading questions (sway the answer), loaded questions (assume something about the respondent; add a screening question), double-barreled questions (two things at once; split them), absolute questions (always/never; ask for a frequency), overlapping answer ranges (make choices mutually exclusive), unbalanced scales (no negative option; balance it) and incomplete scales (missing options; add "Other" and a screening question) (04 Lecture Exercises Part 1 pp.2-8; Review p.14).

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "Which group of elicitation techniques aims to invent undreamed-of requirements that give competitive advantage?", "options": ["Creativity-based", "Model-based", "Artifact-based", "Stakeholder-based"], "answer": 0, "why": "Creativity-based elicitation targets innovative requirements and includes brainstorming and design thinking (04 Elicitation Techniques Part 1 p.8)."},
  {"type": "mcq", "q": "Which technique belongs to the data-based group?", "options": ["Personas", "Usage data analysis", "Domain analysis", "Mockups and prototyping"], "answer": 1, "why": "Usage data analysis is the one technique highlighted as data-based (04 Elicitation Techniques Part 1 p.9)."},
  {"type": "mcq", "q": "In the storm phase of brainstorming, what is the goal?", "options": ["Rank ideas by priority", "Eliminate impractical ideas", "Produce many ideas without criticism", "Reach consensus on the winner"], "answer": 2, "why": "The storm values quantity over quality and forbids criticism or debate (04 Elicitation Techniques Part 1 p.15)."},
  {"type": "mcq", "q": "Which brainstorming moderator style comes prepared with wild ideas to throw out when discussion saturates?", "options": ["Scribe", "Traffic cop", "Participant", "Agent provocateur"], "answer": 3, "why": "The agent provocateur is a traffic cop who also leads and injects wild ideas (04 Elicitation Techniques Part 1 p.13)."},
  {"type": "mcq", "q": "Which is an advantage of interviews over questionnaires?", "options": ["They are easier to scale", "They suit in-depth discussion", "They are easier to analyze", "They are cheaper to distribute"], "answer": 1, "why": "Interviews suit in-depth discussion but are hard to scale (04 Elicitation Techniques Part 1 p.55)."},
  {"type": "tf", "q": "In the storm phase, participants should avoid wild ideas until their practicality is checked.", "answer": false, "why": "Wild is good in the storm; participants should not censor themselves (04 Elicitation Techniques Part 1 p.15)."},
  {"type": "tf", "q": "Interviewing stakeholders in small groups can produce synergy and recall more requirements than one-at-a-time interviews.", "answer": true, "why": "Group interviews let people recall needs when they hear others, though one person must not dominate (04 Elicitation Techniques Part 1 p.31)."},
  {"type": "tf", "q": "The question 'Do you always shower before bed?' is an example of an absolute question.", "answer": true, "why": "It corners the respondent, who can always answer no; better to ask how many nights a week (04 Lecture Exercises Part 1 p.5)."},
  {"type": "open", "q": "Fix this survey question and name its error: 'How happy are you with the tuition fees and with your course curriculum?'", "model": "It is double-barreled because it asks about two different things at once. Split it into two questions: how happy are you with the tuition fees, and how happy are you with your course curriculum (04 Lecture Exercises Part 1 p.4)."},
  {"type": "open", "q": "Describe the storm and the calm in a brainstorming session.", "model": "The storm is the divergent phase that generates as many ideas as possible, with no criticism and wild ideas welcome. The calm is the convergent phase that clarifies, combines, prioritizes and votes to keep the best ideas (04 Elicitation Techniques Part 1 pp.15-16)."}
]
</script>
