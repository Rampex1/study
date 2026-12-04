# 7. Specification

*Lecture 05 — Requirements Specification with the IEEE 830 and IEEE 29148 Standards*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s07-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s07-concepts.html" title="Section 7 concept map" loading="lazy"></iframe>

## What a requirements specification is

A requirements specification is the written document that states what a system must do. It describes each essential requirement (functions, performance, design constraints and quality attributes) together with the external interfaces, and it fixes the scope and boundaries of the system. Every requirement must be feasible and verifiable by a stated method such as inspection, demonstration, analysis or test. The document is elaborated from the notes taken during elicitation and serves as the basis for contracts between suppliers and customers (05 Specification p.3). In terms of [Section 1](s01-fundamentals.md), it is the main product of the specification activity, sitting after elicitation and analysis and before validation.

The audience is broad, and each group needs a different level of detail and formality (p.4):

| Reader | What they use it for |
|---|---|
| Customers and users | Validating that their needs are captured; the contract |
| Systems (requirements) analysts | Maintaining and analysing the requirements |
| Developers | Implementing the system |
| Quality assurance staff | Checking that requirements are met |
| Project managers | Measuring and controlling the project |

Because needs differ, organizations rely on templates. IEEE 830 and ISO/IEC/IEEE 29148 supply them.

!!! exam "On the exam"
    **Likely question:** What is requirements specification? **Answer:** The document that precisely and verifiably describes the requirements, scope and external interfaces of a system, written from elicitation results, usable as a contractual basis, and aimed at several audiences (05 Specification pp.3-4).

    **Likely question:** For whom are specification documents meant? **Answer:** Customers and users, systems analysts, developers, QA personnel and project managers (p.22).

## IEEE 830-1998

The title is "IEEE Recommended Practice for Software Requirements Specifications". It describes the content and the qualities of a good software requirements specification (SRS) and gives several sample outlines (p.5).

### Objectives and benefits

The standard aims to help customers describe precisely what they want and suppliers understand it. It also helps organizations create their own SRS template, and extra material such as quality checklists or a writer's handbook (p.6).

Its benefits (p.7):

- It gives customer and supplier a shared basis for agreeing on what the product does.
- It reduces development effort, because requirements are considered early and less redesign, recoding and retesting follows.
- It supports realistic cost and schedule estimates.
- It supplies a basis for validation and verification.
- It eases transfer of the product to new users or machines.
- It is a basis for later enhancement requests.

### How to produce a good SRS

The standard's guidance covers the goals of the SRS (functionality, interfaces, performance, qualities, design constraints), where the SRS fits in the project hierarchy, the characteristics of a good SRS (the qualities of good individual requirements, generalized to the whole document), evolution (which implies change management), and the use of prototyping to reach closure. It also says the SRS should stick to external behaviour of the product and leave design and the production process to other documents (p.8).

### Structure

At a high level an SRS has an introduction, a general description of the product, the detailed specific requirements, and optional appendices and an index (p.9). The introduction covers purpose, scope, definitions, references and an overview (p.10). The overall description places the product in its business context and describes its interfaces, functions, user classes, constraints, and assumptions (p.11). The specific requirements section is the heart: interfaces, functions, performance, logical data, design constraints, quality attributes and optional object-oriented models. Its requirements should be uniquely identifiable, traceable to a source and readable (pp.12-13). The standard's annex offers alternative ways to organize that section, for example by mode, user class, feature or functional hierarchy (p.14).

## IEEE 830 and ISO/IEC 12207

ISO/IEC 12207 (the same as IEEE/EIA 12207) is a common framework for software life cycle processes. IEEE 830 and IEEE/EIA 12207.1 both impose requirements on documents that describe software requirements. An annex of 830 maps one onto the other, for organizations that must comply with both, which a customer may demand in a call for tenders (p.15). The mapping shows, clause by clause, where an 830-compliant SRS already satisfies 12207 content and what must be added, such as the date of issue and status, the issuing organization and a change history (p.16).

```mermaid
flowchart LR
    A["ISO/IEC 12207<br/>(software life cycle processes)"] -->|"12207.1 constrains<br/>requirements documents"| C["Software requirements document"]
    B["IEEE 830-1998<br/>(SRS practice)"] -->|"also constrains"| C
    B -.->|"annex maps clauses<br/>to 12207.1"| A
```

!!! exam "On the exam"
    **Likely question:** What is the IEEE 830-1998 standard? **Answer:** A recommended practice for writing SRS documents, covering their content, qualities and sample outlines (p.5).

    **Likely question:** What is ISO/IEC 12207? **Answer:** A common framework of software life cycle processes. It overlaps with 830 because both constrain documents describing software requirements, and 830 includes a mapping for dual compliance (p.15).

    You need to know what these standards are, not memorize their content (Review p.6).

## ISO/IEC/IEEE 29148:2018

The full title is "Systems and software engineering — Life cycle processes — Requirements engineering". It treats both the processes and the products of requirements engineering across the life cycle of systems and software. It harmonizes IEEE 830, SWEBOK and seven other standards, appeared first in 2011 and was revised in 2018, and is consistent with ISO/IEC 15288 (systems engineering) and ISO/IEC 12207. Compared with its predecessors it stresses the characteristics of good requirements, RE activities and processes, operations and their context, and the structure of several kinds of information items (p.17).

Those items are four specifications, each with an example outline:

| Document | Concerns | Example outline highlights |
|---|---|---|
| BRS (business) | The organization and its needs | Business purpose, scope, management and operational requirements, preliminary operational concept, project constraints (p.18) |
| StRS (stakeholder) | What stakeholders need from the system | Stakeholders, business management and system operational requirements, user requirements, detailed life-cycle concepts, project constraints (p.19) |
| SyRS (system) | The whole system | System requirements split into functional, usability, performance, interface, security, environmental and other types, plus a verification section parallel to them (p.20) |
| SRS (software) | The software element | Introduction, references, requirements (functions, performance, usability, interface, logical database, design constraints), plus a verification section parallel to the requirements (p.21) |

```mermaid
flowchart TD
    S830["IEEE 830-1998"] -->|"harmonized into"| S29148["ISO/IEC/IEEE 29148:2018"]
    S29148 --> BRS["BRS outline (p.18)"]
    S29148 --> StRS["StRS outline (p.19)"]
    S29148 --> SyRS["SyRS outline (p.20)"]
    S29148 --> SRS["SRS outline (p.21)"]
```

!!! exam "On the exam"
    **Likely question:** What is the main difference between IEEE 830-1998 and IEEE 29148:2018? **Answer:** 830 is a practice for one document type, the software requirements specification. 29148 is a later, harmonizing standard that covers requirements engineering processes and gives templates for four kinds of specifications: business (BRS), stakeholder (StRS), system (SyRS) and software (SRS) (05 Specification pp.17, 22).

    **Likely question:** Name three benefits of using a specification standard. **Answer:** Any three of: an agreement basis between customer and supplier, less rework, realistic estimates, a basis for validation and verification, easier transfer, and a basis for enhancements (p.22).

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "Which standard gives example outlines for business, stakeholder, system and software requirements specifications?", "options": ["IEEE 830-1998", "ISO/IEC/IEEE 29148:2018", "IEEE/EIA 12207.1", "SWEBOK"], "answer": 1, "why": "29148 gives outlines for BRS, StRS, SyRS and SRS, whereas 830 covers only the software SRS (05 Specification pp.17, 22)."},
  {"type": "mcq", "q": "ISO/IEC 12207 is best described as a common framework for which of these?", "options": ["Software life cycle processes", "Requirements elicitation interviews", "User interface evaluation", "Project cost estimation"], "answer": 0, "why": "It is a common framework for software life cycle processes and is the same as IEEE/EIA 12207 (05 Specification p.15)."},
  {"type": "tf", "q": "IEEE 830 recommends that the SRS also contain the design and the production process of the product.", "answer": false, "why": "The SRS should focus on external behaviour; design and production process belong in separate documents (05 Specification p.8)."},
  {"type": "mcq", "q": "Which group is NOT listed as an audience of requirements specifications?", "options": ["Quality assurance personnel", "Project managers", "Regulatory auditors", "Systems analysts"], "answer": 2, "why": "Audiences are customers and users, analysts, developers, QA personnel and project managers (05 Specification p.4)."},
  {"type": "tf", "q": "An annex of IEEE 830 explains how to comply with both 830 and 12207.1 at once.", "answer": true, "why": "It maps the two sets of document requirements, useful when customers demand both (05 Specification p.15)."},
  {"type": "mcq", "q": "Which is a stated benefit of using an SRS standard?", "options": ["It guarantees fewer requirements", "It removes the need for customer review", "It supports realistic cost and schedule estimates", "It makes the product cheaper to run"], "answer": 2, "why": "Estimates, a basis for agreement, less rework and a basis for validation are listed benefits (05 Specification p.7)."},
  {"type": "mcq", "q": "Which change must be added to an 830-compliant SRS to satisfy the 12207.1 generic content, according to the mapping table?", "options": ["Change history", "Glossary", "References", "Summary"], "answer": 0, "why": "The table lists date of issue and status, issuing organization and change history as additions to 830 (05 Specification p.16)."},
  {"type": "open", "q": "What is the main difference between IEEE 830-1998 and ISO/IEC/IEEE 29148:2018?", "model": "830 is a recommended practice for a single document, the software requirements specification. 29148 harmonizes 830 and other standards, covers requirements engineering processes and good-requirement characteristics, and provides outlines for business, stakeholder, system and software specifications (05 Specification pp.5, 17, 22)."},
  {"type": "open", "q": "Name three benefits of using a requirements specification standard.", "model": "Any three of: a basis for agreement between customer and supplier; less redesign, recoding and retesting; realistic cost and schedule estimates; a basis for validation and verification; easier transfer to new users or machines; a basis for enhancement requests (05 Specification pp.7, 22)."}
]
</script>
