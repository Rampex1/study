# 1. Fundamentals

*Lecture 01 — Fundamentals*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s01-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s01-concepts.html" title="Section 1 concept map" loading="lazy"></iframe>

## What a requirement is

A requirement states a need together with the constraints and conditions attached to it (the IEEE 29148 wording, 01-Fundamentals p.10). Its properties:

- It is short and concise.
- It says something about the system.
- All stakeholders agree it is valid.
- It helps solve the customer's problem.

Requirements capture stakeholder needs and serve as an agreement among stakeholders. They do not describe how the solution works, and they do not capture the cost of the system (01 Lecture Exercises p.4).

**Requirements engineering (RE)** is a set of activities for eliciting, analyzing and communicating the purpose of a system and the contexts it will be used in. It is explicitly not a phase or stage. It bridges stakeholder needs in the real world and what technology makes possible (01-Fundamentals p.11). A **stakeholder** is anyone who is affected by the system-to-be or has a stake in its development (p.11; 03 Elicitation p.4). That includes customers and users, but also owners, domain experts, developers, regulators and others, and all of them need to be identified. Section 3 lists the typical roles.

!!! exam "On the exam"
    "What is a stakeholder?" Anyone affected by the system-to-be or with a stake in its development, not just customers and users.

## Why requirements matter

- Failure cases: Mars Climate Orbiter (metric vs English units between two teams, p.4), Quebec's GIRES (could not cope with changing requirements, cancelled 2003, p.5), the Canadian Gun Registry (over 2000 change requests, p.6), the Phoenix payroll system (p.7).
- Defect data: 56% of defects originate in requirements, and 82% of the effort to fix defects is spent on those introduced there (p.16).
- Defects introduced early and left unrepaired are very costly, and many defects are introduced early (01 Lecture Exercises p.5).
- Typical process problems: missing expertise, incomplete or over-optimistic initial ideas, tools whose complexity outweighs their benefit, and change management (p.13).
- The Standish Group Chaos Report (2015) is the source for project-size and agile-vs-waterfall success data (pp.17-19). Project size matters, and that agility also lets projects fail and restart faster (p.19).
- Success factors named afterward: emotional maturity (soft skills, consensus building) and modest execution (few, automated process parts) (pp.20-21).

!!! exam "On the exam"
    "Why is it important to focus on requirements?" Answer with the defect data: most defects are introduced during requirements, and those defects cost the most to repair if they are found late (p.16). Good requirements do not remove the need for testing, and RE is not a phase.

### Agile myth

"Agile development does not need requirements" is a myth. Agile teams capture requirements by other means such as user stories, acceptance tests and wireframes (01 Lecture Exercises p.6).

### Coping with change

Three aids (p.15):

- **Requirements baseline:** good enough to start design at acceptable risk, formally reviewed and agreed, with later changes going through change control. Rough guide: under 0.5% change per month (6% per year).
- **Business requirements:** state the primary benefits sponsors, buyers and users expect.
- **Project scope:** with business requirements, it lets each new request be vetted as in, out, or in the backlog.

## Levels of requirements

| Level | Meaning | Example (airline kiosk, p.24) |
|---|---|---|
| Business | Primary benefit the organization expects | Airline wants to cut counter staff costs by 25% |
| User | Goal or function users and stakeholders expect; does not always become a system requirement | Passengers check in at a kiosk |
| System | Requirement on the whole system to be built (may include hardware and people) | Kiosk shall print boarding passes after successful check-in |

Further points (pp.25-26):

- An **application-domain requirement** (business rule) comes from business practice in an industry or company, or from regulation or standards. It may lead to functional or non-functional system requirements.
- Software requirements are derived from system requirements. Hardware, and often the OS, sit in the environment of the software.
- Software RE is a special case of RE, and software is only part of systems engineering.

**Worked example: an aircraft flotation device** (01 Lecture Exercises p.7):

- Business: the transport agency wants better survival odds after a water landing.
- User: passengers wear an inflated device when leaving the aircraft.
- System: when inflated, the adult device keeps the head of a 40 to 200 kg person above water.

Domain requirements (pp.29-32):

- If they are not met, the system may be unworkable.
- Examples: the Z39.50 database standard for a library system, and Ontario's health information privacy act.
- Two problems: they are written in domain language that engineers may not understand, and domain experts leave them implicit as tacit knowledge ("it's obvious").

**Worked example: seal surveillance (p.30; 01 Lecture Exercises p.8).** A multi-year project tracks seals in the North with transmitting tags. Tags are hard and dangerous to attach, and the problem is that batteries last several weeks while the project spans many years. Which tag should the project choose?

| Option | Transmits every | Lifetime | Cost |
|---|---|---|---|
| 1 | 60 min | 1 year | $4500 |
| 2 | 40 min | 9 months | $4500 |
| 3 | 40 min | 2 years | $5500 |

On the specs alone, the longest-lived tag looks best. The domain constraint changes that: tags are attached to the seals' fur, and seals lose their fur every 9 months (01 Lecture Exercises p.8). No tag stays on a seal longer than 9 months, so any lifetime beyond that is wasted. Option 2 then wins: it transmits as often as Option 3, costs the same as Option 1, and its 9 months match the time a tag actually stays on.

The lesson is that knowledge about the environment, not about the software, decided which solution satisfies the requirement. A biologist would find the moulting cycle obvious and might never mention it, which is the tacit-knowledge problem above (p.32).

## Types of requirements

```mermaid
flowchart TD
    G["Goal"] -->|derives| F["Functional req"]
    G -->|derives| N["Non-functional req"]
    B["Business"] -->|refined into| U["User"]
    U -->|refined into| S["System"]
    S -->|refined into| SW["Software"]
    S -->|refined into| HW["Hardware"]
```

Levels and types are independent. A requirement has a type (functional or non-functional) and sits at a level (business, user, system, software). At every level there are both functional and non-functional requirements, and goals can appear at any level. System requirements may be refined into hardware or software requirements (01 Lecture Exercises p.10).

| Item | Gist | Verifiable? |
|---|---|---|
| Goal | An intention of one or many stakeholders that guides RE | No, not yet a requirement |
| Functional requirement | What the system should do: inputs accepted, outputs produced, data stored, computations, order and synchronization (p.35) | Yes |
| Non-functional requirement (NFR) | A quality of the system rather than a function | Yes |

Goals are used to discover and evaluate verifiable requirements. Every requirement must be verifiable by a test, inspection, audit or similar (p.33).

**Goal-to-NFR example (p.34).** The goal is "easy to use by experienced controllers, with few user errors". Two derived NFRs follow, each with a number:

- Over 90% of functions usable after three hours of training.
- No more than two user errors per day on average.
- Assumption recorded: "experienced" means at least two years on the old system.

!!! exam "On the exam"
    Goal vs requirement: a goal states an intention and is not verifiable. Requirements, functional and non-functional, are derived from goals and must be verifiable. Levels (business, user, system, software) are how general a requirement is, while types (functional, non-functional) are what kind it is. Both views apply to the same requirement.

## Non-functional requirements

- NFRs matter because if they are not met the system is useless. They are hard to state precisely early, and imprecise ones are hard to verify (p.37).
- Other names: quality requirements, quality of service, extra-functional requirements.
- One grouping has three categories (pp.37-38): performance requirements (usability, efficiency, reliability, maintainability, reusability, with security noted too), design constraints (platform, technology), and commercial constraints (process, cost, delivery date).
- The second taxonomy (Kotonya and Sommerville, p.39) is shown below. Other taxonomies also exist.

```mermaid
flowchart TD
    NFR["Non-functional requirements"]
    NFR --> P["Product"]
    NFR --> O["Organizational"]
    NFR --> E["External"]
    P --> U["Usability"]
    P --> P1["Efficiency"]
    P --> P2["Reliability"]
    P --> P3["Portability"]
    P1 --> PF["Performance"]
    P1 --> SP["Space"]
    O --> O1["Delivery"]
    O --> O2["Implementation"]
    O --> O3["Standards"]
    E --> E1["Interoperability"]
    E --> E2["Ethical"]
    E --> E3["Legislative"]
    E3 --> EP["Privacy"]
    E3 --> ES["Safety"]
```

!!! exam "On the exam"
    "Name the three main categories of NFRs": product, organizational, external (p.39). Be ready to write an NFR with a meaningful measure, such as response time, mean time to failure or training time (p.41).

Measurable properties (p.41):

| Property | Example measures |
|---|---|
| Speed | Transactions per second, response time, screen refresh time |
| Size | KBytes, number of RAM chips |
| Ease of use | Training time, number of help frames |
| Reliability | Mean time to failure, probability of unavailability, failure rate, availability |
| Robustness | Time to restart after failure, percent of events causing failure, probability of data corruption |
| Portability | Number of target systems |

**Emergent properties** (p.42) belong to the system as a whole. No single component can satisfy them, they appear only after subsystems are integrated, and they depend on the architecture. Examples: reliability, maintainability, performance, usability, security, safety.

## Main RE activities

```mermaid
flowchart TD
    RE["Requirements engineering"] --> I["Inception"]
    RE --> D["Development"]
    RE --> M["Management"]
    D --> EL["Elicitation"]
    D --> AN["Analysis"]
    D --> SP["Specification"]
    D --> VV["Verification and validation"]
```

Development groups elicitation, analysis, specification, and verification and validation (p.50). As a flat list, the main activities are inception, elicitation, specification, analysis, verification/validation, and management (01 Lecture Exercises p.12).

| Activity | What it does (pp.52-60) |
|---|---|
| Inception | Starts the process from a business need, market opportunity or idea; builds a business case, preliminary feasibility and scope. Stakeholders: business managers, marketing, product managers. Techniques: brainstorming, JAD meetings |
| Elicitation | Gathers information on the problem domain, the problems, and constraints. Sources: stakeholders, existing systems, documentation, domain experts. Techniques: brainstorming, interviews, task observation, questionnaires, use cases and scenarios, prototyping |
| Analysis | Studies stakeholder needs to arrive at a solution; resolves conflicts between requirements (for example by negotiation); finds system boundaries; derives software requirements from system requirements; often linked to modeling |
| Specification | Defines the behavior of the new system in a precise document. Each requirement must be objectively verifiable by inspection, demonstration, analysis or test |
| Validation | Checks the right product is being built, referring back to stakeholders. Main concern in RE |
| Verification | Checks the product is built right. In RE this mostly means checking consistency and detecting conflicts |
| Management | Copes with change (business process, technology, better understanding); traceability is key |

!!! exam "On the exam"
    "What are the main activities for RE?" Inception, elicitation, analysis, specification, verification and validation, management. "What is the purpose of requirements specification?" To write down, precisely, how the system must behave: its functions, performance, design constraints, quality attributes and external interfaces, with each requirement checkable by a stated method (p.58).

Validation and verification techniques used in RE (p.59): simple checks, formal reviews, logical analysis, prototypes and enactments, design of functional tests.

Other points:

- IEEE 29148 definitions (p.52): validation confirms by examination that the requirements define the right system as the stakeholders intend. Verification confirms that they are well formed.
- Requirements documents range from a few informal paragraphs to thousands of pages (p.62). Types listed (p.61): vision and scope, elicitation notes (raw, often unstructured and inconsistent), business, stakeholder, system and software requirements documents.
- The requirements analyst talks to users in the application domain and to developers in the technical domain. The role needs interviewing, listening, facilitation, writing and modeling skills. RE is a social activity (p.63).
- Modeling helps analyze requirements and move from one level of abstraction to the next (business to user to system to software). This is the **requirements sandwich**: you must understand the "floor" of one requirements layer to reach the "ceiling" of the next (01 Lecture Exercises p.11).

## Writing a good requirement

Use these checks:

- Say something about the system, briefly (p.10).
- Make it verifiable: a test, inspection or audit can confirm it (pp.33, 58).
- State a measure and a threshold for quality attributes, as in the controller example (p.34).
- Name who acts. The example "Every order shall be allocated a unique identifier" is weak because it does not say who does the allocating (p.36).
- Record assumptions explicitly (p.34).
- Make domain knowledge explicit instead of leaving it implicit (p.32).

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "According to the defect distribution data in the lecture, where do most defects originate?", "options": ["Requirements", "Design", "Code", "Testing"], "answer": 0, "why": "56% of defects originate in requirements, and 82% of defect-fixing effort goes to those (01-Fundamentals p.16)."},
  {"type": "mcq", "q": "Which are the three main categories of non-functional requirements in the Kotonya and Sommerville taxonomy?", "options": ["Performance, design, commercial", "Product, organizational, external", "Usability, reliability, portability", "Business, user, system"], "answer": 1, "why": "The taxonomy splits NFRs into product, organizational and external requirements. Option A is the other grouping (01-Fundamentals p.39)."},
  {"type": "mcq", "q": "Which statement about goals and NFRs is correct?", "options": ["A goal is verifiable and an NFR is not", "Both are verifiable", "An NFR can be derived from a goal", "An NFR is more abstract than a goal"], "answer": 2, "why": "A goal is not yet verifiable; verifiable functional and NFRs are derived from it (01-Fundamentals p.33)."},
  {"type": "mcq", "q": "Which requirement level states the primary benefit the sponsoring organization expects?", "options": ["System", "Software", "User", "Business"], "answer": 3, "why": "Business requirements identify the primary benefits for sponsors, buyers and users, as in cutting counter staff costs by 25% (01-Fundamentals p.24)."},
  {"type": "tf", "q": "Agile development removes the need for requirements.", "answer": false, "why": "It is a myth. Agile teams still capture requirements, just in other forms such as user stories, acceptance tests and wireframes (01 Lecture Exercises p.6)."},
  {"type": "tf", "q": "Requirements engineering is a single phase that happens at the start of a project.", "answer": false, "why": "RE is a set of activities and explicitly not a phase or stage (01-Fundamentals p.11)."},
  {"type": "tf", "q": "Emergent properties such as reliability can be satisfied by a single component in isolation.", "answer": false, "why": "They depend on how all components interoperate and appear only after integration (01-Fundamentals p.42)."},
  {"type": "tf", "q": "Validation checks that the product is built right, while verification checks that the right product is built.", "answer": false, "why": "It is the reverse: validation checks the right product, verification checks it is built right (01-Fundamentals p.59)."},
  {"type": "open", "q": "Explain the difference between requirements levels and requirements types, and why the same requirement has both.", "model": "Levels (business, user, system, software) describe how general a requirement is and who it addresses; each level refines the previous one. Types (functional, non-functional, plus goals and domain requirements) describe the kind of requirement. A requirement therefore has a level and a type, and each level contains both functional and non-functional requirements (01-Fundamentals p.25; 01 Lecture Exercises p.10)."},
  {"type": "open", "q": "A goal says the control system should be fast for operators. Write one verifiable non-functional requirement derived from it and name the measure used.", "model": "The system shall respond to 95 percent of operator commands within 2 seconds under normal load. The measure is user/event response time (the Speed property), and the numeric threshold makes it verifiable by test, unlike the goal (01-Fundamentals p.41)."}
]
</script>
