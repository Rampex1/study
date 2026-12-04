# 3. Elicitation basics

*Lecture 03 — Elicitation*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s03-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s03-concepts.html" title="Section 3 concept map" loading="lazy"></iframe>

## What elicitation is

Requirements elicitation is the process of discovering what a system must do by communicating with customers, users and anyone else with a stake in its development. The word itself means to bring out or call forth, and it can even require provoking people. It is a human activity between very different kinds of people (03 Elicitation p.4).

The goals are to (p.5):

- Decide which sources of information and which techniques to use.
- Collect information about the domain, the problem and the constraints.
- Produce a first document, mostly user requirements plus elicitation notes. It may be incomplete, disorganized and inconsistent, but a start has to be made.

!!! exam "On the exam"
    **Likely question:** What is requirements elicitation? **Answer:** The process of discovering what a system must do by communicating with customers, users and anyone else with a stake in its development. Its goals are to choose information sources and techniques, collect information about the domain, the problem and the constraints, and produce a first, possibly incomplete and inconsistent, document of user requirements and elicitation notes (03 Elicitation pp.4-5; Review p.5).

## Risks and challenges

| Kind | Typical problem (03 Elicitation pp.6-7) |
|---|---|
| Scope | Boundaries defined badly or too early; needless technical detail |
| Understanding | Stakeholders unsure what they need, unable to express it, unaware of what computers can do, or short on domain knowledge; stakeholders contradict each other, which is hard to detect, negotiate and prioritize |
| Volatility | Stakeholders will not commit to written requirements |
| Other | Experts rarely available; people lack motivation or resist change; hard to find the right level of detail; requirements mixed with design; no shared vocabulary |

Requirements do not simply appear. Some are hidden, others so obvious that nobody mentions them, and innovative requirements need creative thinking (p.7). The three most important challenges are scope, stakeholder understanding and changing requirements (03 Lecture Exercises p.15).

## Sources of requirements

Stakeholders are only one source. Requirements come from (p.10):

- Stakeholders.
- The environment the software will run in.
- The current situation and its problems.
- Existing documents.
- Similar systems.
- Previous systems (a reuse library).
- Requirements checklists, namely the PIECES framework.

A second list (p.11) names pre-existing systems (not necessarily software), pre-existing documentation, competing systems, documentation of interfacing systems, and standards, policies, collective agreements and legislation. Stakeholders include clients, customers, past and future users, buyers, managers, domain experts, developers, marketing and QA staff, lawyers, people on related systems, and anyone who can add value.

**TELIS** is a taxonomy of elicitation information sources from a 2016 paper by Burnay (p.12). Its top level has five branches: People, Environment, Vision, Infrastructure and Activities. People covers stakeholders, behaviour and experience. Environment covers interactions, market and community. Vision covers corporate life style and the value proposition. Infrastructure covers business artifacts and IT artifacts. Activities covers processes and finance.

!!! exam "On the exam"
    **Likely question:** Name typical sources of requirements. **Answer:** Stakeholders; pre-existing systems (not necessarily software); pre-existing documentation; competing and similar systems; documentation of interfacing systems; standards, policies, collective agreements and legislation; the current situation and its problems; requirements checklists such as PIECES (03 Elicitation pp.10-11; Review p.13).

## Stakeholders

The Robertson model (p.13) draws stakeholders as rings: the intended product at the centre, then the operational work area, the containing business, and the outside world. Regulators, negative stakeholders and interfacing technology sit in the outer ring.

```mermaid
flowchart TD
    S["Stakeholders"] --> CORE["Core team"]
    S --> BUS["Containing business"]
    S --> OUT["Outside world"]
    CORE --> C1["Project manager / leader"]
    CORE --> C2["Business analysts, designers, programmers, testers"]
    BUS --> B1["Client / sponsor, customer"]
    BUS --> B2["Users: normal operators, operational support"]
    BUS --> B3["Internal consultants (lawyers, marketing, support, ...)"]
    OUT --> O1["Regulators"]
    OUT --> O2["Interfacing technology"]
    OUT --> O3["Negative stakeholders"]
```

### The main roles

| Role | Description (03 Elicitation pp.14-19, 21) |
|---|---|
| Owner / client / champion | Pays for the software and usually has the last word. For custom work it is whoever holds the budget, for mass-market software it may be the company or its marketing department, for in-house software it is probably the users' manager |
| Customer / buyer | Buys the product once built. May be the client, the user, or an office manager buying for staff. Must take part actively or through a representative, such as a marketing person |
| Domain expert | Knows the problem domain, typical users, the environment and relevant standards (for example a meteorologist for weather forecasting) |
| Software engineer | Knows technology and process, represents the development team, judges technical and economic feasibility, estimates cost and time, and advises on new technology |
| Inspector | Expert in government and safety regulations (auditors, certification inspectors) |
| Market research specialist | Knows market trends and needs; can stand in for the customer in mass-market products |
| Lawyer | Knows the relevant laws |
| Expert of interacting systems | Knows the interfaces and special demands of systems that connect to yours |
| Negative stakeholder | Does not want the project to succeed; understand why, since they may hold competing requirements worth considering |
| User | Of the current and future system; knows what to keep or improve; includes expert users and users with disabilities |

Stakeholders are busy and see elicitation as an extra task, so you need their managers' commitment and must avoid appearing to threaten jobs, autonomy or recognition (p.20). Users should be chosen with care, with different seniority, and should speak with authority and be motivated (p.21).

### Ten typical stakeholders

**Worked example: stakeholders of Pokemon Go** (03 Lecture Exercises p.16):

1. Player.
2. Developer (Niantic).
3. Shareholder (Nintendo holds 32%).
4. Smartphone operating system provider (Google, Apple).
5. Smartphone AR kit developer.
6. Usability expert.
7. Privacy and security consultant.
8. App store (Google Play, Apple App Store).
9. Restaurant owner who adds a PokeStop.

A generic ten from the roles above: client, customer, user, domain expert, software engineer, inspector, market research specialist, lawyer, expert of an interacting system, negative stakeholder.

!!! exam "On the exam"
    **Likely question:** Name ten typical stakeholders. **Answer:** Client (owner, champion), customer or buyer, user, domain expert, software engineer, inspector, market research specialist, lawyer, expert of an interacting system, negative stakeholder (03 Elicitation pp.14-19; Review p.13).

    **Likely question:** What is a stakeholder? **Answer:** Anyone who is affected by the system-to-be or has a stake in its development, not only customers and users (03 Elicitation p.4).

## Human values

Schwartz's theory of basic human values arranges values on a circular map (03 Elicitation p.22). It has ten top-level categories, each with specific values:

| Category | Specific values |
|---|---|
| Self-direction | Freedom, independent, curious, creativity, choosing own goals, privacy, self-respect |
| Stimulation | Daring, a varied life, an exciting life |
| Hedonism | Enjoying life, self-indulgent, pleasure |
| Achievement | Intelligent, capable, successful, influential, ambitious |
| Power | Social recognition, wealth, authority, social power, preserving my public image |
| Security | Healthy, family security, social order, clean, reciprocation of favours, sense of belonging, national security |
| Conformity | Self-discipline, politeness, honouring of elders, obedient |
| Tradition | Humble, detachment, devout, respect for tradition, moderate, accepting my portion in life |
| Benevolence | Helpful, forgiving, honest, responsible, loyal, true friendship, meaning in life, mature love, a spiritual life |
| Universalism | Broadminded, equality, unity with nature, protecting the environment, inner harmony, a world of beauty, social justice, a world at peace, wisdom |

**Worked example: values of flotation-device stakeholders** (03 Lecture Exercises pp.2-6). The stakeholders of a personal flotation device include the industrial designer, traveler, cabin crew, maintenance crew, rescuer, transportation agency, physicist, airline, manufacturer, distributor and saboteur. Three values for four of them:

| Stakeholder | Values picked (category) |
|---|---|
| Manufacturer | Successful (achievement), healthy (security), wealth (power) |
| Transportation agency | Equality (universalism), responsible (benevolence), healthy (security) |
| Airline | Successful (achievement), healthy (security), wealth and preserving my public image (both power) |
| Industrial designer | Creativity (self-direction), a world of beauty (universalism), successful (achievement) |

Healthy (security) appears for all but the designer. The commercial stakeholders add achievement and power, and the designer adds creativity and beauty. Different values point to different requirements for the same device. For the traveler, almost anything is possible, from stimulation and hedonism to benevolence and tradition, so the group is too broad and users must be split into finer categories (p.7). That motivates user classes and personas.

## User classes and personas

Users can be classified by (03 Elicitation p.24): access privilege, tasks performed, features used, frequency of use, domain and computer expertise, platform, language or culture, direct versus indirect interaction, disfavored users who must be denied access for legal, security or safety reasons, and software agents or bots.

A **persona** is a fictitious but probable user of an important user class. It is useful when real users are unavailable or too many to interview. It should be detailed enough to feel real, and it should not be an outlier (p.25). Ideally it is built from real data, encounters or observation, and a name and photo create focus and empathy. It cannot interact, however. It describes behaviour patterns, objectives, problems, abilities, attitudes, environment, culture and demographics (p.26).

!!! exam "On the exam"
    **Likely question:** Why are personas used to describe users of a system? **Answer:** They partly make up for absent users, stand in for user groups too large to interview, and give the team a concrete person to focus on and empathize with (03 Elicitation pp.25-26).

### VARIED characteristics

| Letter | Meaning (p.28) |
|---|---|
| V | Vivid: reads like someone you could meet |
| A | Actionable: each detail informs some product decision |
| R | Real: grounded in observation or data, not invented |
| I | Identifiable: you can actually find and reach these people |
| E | Exact: clearly distinct; no catch-all "everyone" persona |
| D | Detailed: rich enough to reflect real complexity |

### Worked example

**Worked example: flotation-device personas.** Ten candidate personas (03 Lecture Exercises p.8): frequent traveler, novice traveler, traveler with small children, traveler with disabilities, elderly traveler, pregnant traveler, traveler who cannot swim, cabin crew, maintenance crew and rescuer. The last three are not passengers. Personas cover everyone who uses the device, not only the people who wear it.

Five of them are built out in full (pp.10-14). Each has a name, tagline, short biography, ratings out of 10 (for example safety knowledge or mobility), typical activities, drivers, goals and pain points. Typical activities, drivers and goals should relate to the system, here the flotation device.

| Field | Cabin crew example (p.10) |
|---|---|
| Name / role | Cab, flight attendant ("Safety comes first!") |
| Background | Moved from Slovakia, works for Air Canada, trained with life vests as a lifeguard |
| Ratings | Safety knowledge 10/10, leadership 8/10, work experience 7/10 |
| Activities | Demonstrates safety procedures, attends airline workshops, helps attach life vests |
| Goals | Make all passengers familiar with safety procedures; help those in need in an emergency |
| Pain points | Unclear life vest instructions; life vest not reliable |

The cabin crew and traveler-with-disabilities personas (pp.10, 13) are good in every field. The other three have weak fields:

| Persona | Weak field | Why it is weak |
|---|---|---|
| Frequent traveler, Diego (p.11) | Activity "overdrinking his own tequila" (a bit too much); driver "maximizing profit"; goal "being the first out of the plane" | Drivers, goals and pain points should relate to the flotation device; profit does not |
| Traveler with small children, Heather (p.12) | Rating "technical knowledge 8/10": what does it mean in this context? | A rating label too vague to say which skill matters for using a life vest |
| Traveler who cannot swim, Martin (p.14) | Activities traveling, excavating, researching, documentary writing; drivers making discoveries and educating people; goals finding Pharaoh Tut's tomb and leading a children's archaeology camp | Everything describes his career as an archaeologist; nothing involves the vest |

The general lesson: a persona is weak when its fields do not inform decisions about the system. Activities, drivers, goals and pain points must concern the system (pp.11, 14), and every rating must name a skill that matters in this context (p.12). That is the Actionable test from VARIED. The good parts show what to aim for: Diego's pain points (reaching the jacket under the seat, buckling the strap, inflating it manually, staying afloat) and Martin's (aviophobia, aquaphobia).

## Elicitation tasks and plan

```mermaid
flowchart TD
    PL["Plan: why, who, when, how, risks"] --> DU["During: viability, empathy, essence, models, invent, brainstorm"]
    DU --> AF["After: analyse, negotiate and prioritize, record in specification"]
    AF -->|"repeat as needed"| PL
```

- **Planning** answers why, who, when, how and what risks (03 Elicitation p.36).
- **During** the work you confirm the project is worth doing, understand each stakeholder's view with empathy, extract the essence of requirements and interpret descriptions. You may build models, and gaps in a model point to unknown or ambiguous situations that stakeholders, especially users, should resolve (p.36). You also invent better ways of working, ask why requirements are wanted since views are limited by past experience, and brainstorm for requirements stakeholders have not thought of (p.37).
- **Following** it you analyse the results, negotiate a coherent set acceptable to all stakeholders with priorities, and record it in the requirements specification (p.37).
- The cycle is incremental and driven by what you learn. Elicitation, analysis, specification and verification happen together (p.38).

An **elicitation plan** (p.39) states the objectives (for example validate market data, explore usage scenarios or develop a set of requirements), the strategies and processes (often a mix of surveys, workshops and interviews, depending on stakeholder types and numbers), and the resulting products (rough requirements and written, audio or video notes, generally unorganized, redundant and incomplete).

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "Which person is typically the 'ultimate stakeholder' who has the last say on what the product does?", "options": ["The owner/client", "The domain expert", "The inspector", "The software engineer"], "answer": 0, "why": "The owner or client funds the work and, in nearly every case, makes the final call on what the product does (03 Elicitation p.14)."},
  {"type": "mcq", "q": "Which is NOT one of the Schwartz top-level value categories shown in the lecture?", "options": ["Security", "Benevolence", "Scalability", "Achievement"], "answer": 2, "why": "The Schwartz map lists categories such as security, benevolence and achievement; scalability is not a human value (figure on 03 Elicitation p.22)."},
  {"type": "mcq", "q": "In the VARIED persona characteristics, what does the letter A stand for?", "options": ["Accurate", "Actionable", "Authentic", "Active"], "answer": 1, "why": "A is Actionable: persona details should trace to a product decision (03 Elicitation p.28)."},
  {"type": "mcq", "q": "Which statement about a negative stakeholder is correct?", "options": ["Their concerns should be removed from the requirements", "They should be kept out of elicitation sessions", "It is worth understanding why they oppose the project, since they may hold competing requirements", "They should be treated like any other end user"], "answer": 2, "why": "A negative stakeholder may simply hold competing requirements worth considering (03 Elicitation p.19)."},
  {"type": "tf", "q": "The first document produced by elicitation is expected to be complete, organized and consistent.", "answer": false, "why": "It is potentially incomplete, disorganized and inconsistent, but a start is needed (03 Elicitation p.5)."},
  {"type": "tf", "q": "A persona should represent an outlier or unlikely case so that edge cases are covered.", "answer": false, "why": "A persona is a probable user and not an outlier or unlikely case (03 Elicitation p.25)."},
  {"type": "tf", "q": "Competing systems and legislation are valid sources of requirements.", "answer": true, "why": "Sources include competing systems, standards, policies and legislation (03 Elicitation p.11)."},
  {"type": "tf", "q": "Elicitation is done once, before analysis and specification begin, and is never repeated.", "answer": false, "why": "It is incremental and repeated; elicitation, analysis, specification and verification happen together (03 Elicitation p.38)."},
  {"type": "open", "q": "Name ten typical stakeholders for a system and say what one of them contributes.", "model": "Examples: client, customer/buyer, user, domain expert, software engineer, inspector, market research specialist, lawyer, expert of an interacting system, negative stakeholder. A domain expert knows the problem domain, typical users, the environment and relevant standards (03 Elicitation pp.14-19)."},
  {"type": "open", "q": "Why are personas used to describe users of a system?", "model": "They are useful when real users are unavailable or too numerous to interview, they partly compensate for the absence of users, and a named, detailed fictitious user gives the team focus and empathy (03 Elicitation pp.25-26)."}
]
</script>
