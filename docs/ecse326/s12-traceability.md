# 12. Requirements management and traceability

*Lecture 11 — Requirements Management and Traceability*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s12-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s12-concepts.html" title="Section 12 concept map" loading="lazy"></iframe>

## Why management is hard and change is inevitable

Requirements management covers a systematic way to elicit, organize and document requirements, together with a process for keeping the customer and the project team in agreement while the requirements evolve (11 Management and Traceability p.7). It builds on the requirements documents from [Section 1](s01-fundamentals.md) and the quality measures in [Section 11](s11-nfr-measures.md).

Four things make it challenging (p.4):

- **Scalability.** With hundreds or thousands of requirements, handling links, statuses and versions manually quickly becomes too much.
- **Volatility.** Requirements keep changing during the project, and updating one can silently invalidate many others (ripple effects).
- **Traceability.** Links between requirements and other artifacts are implicit, take time to keep accurate, and break silently when artifacts change.
- **Tool.** No single tool fits every context.

Change is inevitable because of six pressures (p.5): technical (new technologies, platform shifts), business (evolving priorities and market conditions), regulatory (new laws, standards, compliance mandates), stakeholder (changing needs, new users), dependencies (collaborating systems and APIs evolve) and errors (conflicts, inconsistencies, misunderstood requirements).

**Volatility** is the number of requirement changes (additions, deletions, modifications) in a given time interval (p.6). Not all requirements change at the same rate:

| Kind | Concerns | Example (hospital) |
|---|---|---|
| Stable | The essence of the system and its domain, derived from the client's principal business or the domain model; changes slowly | A hospital always has doctors, nurses and patients |
| Volatile | The instantiation for one customer, environment and moment | A nurse wants to enter specific patient information |

!!! exam "On the exam"
    **Likely question:** Why is requirements management challenging? **Answer:** Scalability, volatility, implicit and fragile traceability links, and the lack of a one-size-fits-all tool (11 Management and Traceability p.4).

    **Likely question:** Why is requirements change inevitable? **Answer:** Technical, business, regulatory, stakeholder, dependency and error-driven causes (p.5), and volatile requirements change faster than stable ones (p.6).

## Management activities and requirement attributes

Management covers all activities that keep requirements accurate and intact (p.8): managing changes to agreed requirements and to baselines, keeping project plans synchronized with requirements, controlling versions of requirements and documents, managing relationships between requirements and with other artifacts, and tracking status. A management setup is expected to provide (pp.9-10):

- identification of each requirement;
- traceability from the highest-level requirements to implementation, via links in a requirements database;
- impact assessment of proposed changes;
- controlled access to current information (consistency from a shared database, visibility with access control);
- change control and version control through a change-proposal process;
- tool support.

**Identification.** Every requirement needs a unique ID (p.11). Numbering by chapter or section is common, but numbers cannot be fixed until the document is complete and are hard to manage across documents. A unique hash or incremental ID (GitHub Issues, Jira work items, common in agile work) avoids that, but the numbers carry little meaning.

**Confidence.** A confidence attribute (full, high, average, low, very low) separates fully certain requirements from the rest (p.12). Without it a project either has too many constraints or loses trust in all requirements. Low-confidence requirements may be delayed until more certain and give designers more creative freedom.

**Status.** Statuses track the lifecycle of each requirement (p.13). An example set:

| Order | Status |
|---|---|
| 1 | Proposed |
| 2 | Approved |
| 3 | Implemented |
| 4 | Verified |
| 5 | Deleted or rejected (the end state for requirements that leave the process) |

**Version control** (p.14). Every version of a requirement is uniquely identified, the latest version is available to all team members, and changes are documented and communicated. The version identifier is updated with every change. Documents carry a revision history (changes, dates, by whom, why) and standard revision markers such as strikethrough, underline, colour or line markers. A version control tool can store the history and the justification for adding, modifying, deleting or rejecting a requirement.

## What traceability is

Requirements traceability is the ability to describe and follow the life of a requirement in both forward and backward directions: from its origins, through development and specification, to deployment and use, and through all later refinement and iteration (p.16). It is not only about requirements. The project data it connects includes regulations, stakeholders, user, system, sub-system and component requirements, design, source code, documentation, fault logs, change requests and project plans (p.17).

### Traceability information model

Because different artifacts need different links, the team defines which artifact types and link types to use before tracing. It is modelled as a UML class diagram, the **TIM** (traceability information model): artifacts are classes with typed attributes, link types are associations with multiplicities, and link attributes are association classes. Typical link types are satisfies, tests, refines, contains, contributes to, threatens and justifies (p.19). An example TIM (p.20):

```mermaid
flowchart BT
    SR["System Requirement"] -->|prevents| H["Preliminary Hazard"]
    SW["Software Requirement"] -->|derived from| SR
    SW -->|complies to| REG["Regulation"]
    AT["Acceptance Test"] -->|tests| SW
    CODE["Code"] -->|implements| SW
    UT["Unit Test"] -->|tests| CODE
    TL["Test Log"] -->|documents results| AT
    UR["Unit Test Result"] -->|documents results| UT
```

!!! exam "On the exam"
    **Likely question:** What is traceability of requirements? **Answer:** The ability to follow a requirement's life forwards and backwards, from origin through specification and deployment to later refinement, across requirements, design, code, tests and other project data (11 Management and Traceability pp.16-17).

## Why traceability matters

Traceability is important for mission-critical systems and is mandated by standards (p.21). Two uses are named:

- **Impact analysis:** see which artifacts a change affects before making it.
- **Verification support:** confirm that every requirement is implemented and tested.

Regulators require it (p.22). The US FDA requires traceability analysis to verify that the design implements all specified requirements, that all design aspects trace to requirements, and that all code links to specifications and test procedures. The FAA's DO-178C requires developers to demonstrate traceability of designs against requirements at every stage.

The cost is scale. Requirements and trace counts grow quickly as a project progresses, and an excessive number of links turns into an inaccurate tangle that is very hard to maintain in an evolving system (p.23).

!!! exam "On the exam"
    **Likely question:** Why is requirements traceability important? **Answer:** It supports impact analysis and verification, is essential in mission-critical systems and is required by standards such as FDA guidance and DO-178C (11 Management and Traceability pp.21-22).

## Traceability matrix and list

A traceability matrix visualizes the links between pairs of elements, such as requirement to requirement, use case to requirement or requirement to test case. There is one matrix per relationship, such as depends on, refines, prevents, implements or tests (p.24). A "depends on" matrix for six requirements (p.24), where a mark in row Ri, column Rj means Ri depends on Rj:

| Depends on | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|
| **R1** |   |   | × | × |   |   |
| **R2** |   |   |   |   | × | × |
| **R3** |   |   |   | × | × |   |
| **R4** | × |   |   |   |   |   |
| **R5** |   |   |   |   |   | × |
| **R6** |   |   |   |   |   |   |

Real matrices are far larger: a sample for a set of services is a big grid that is mostly empty (p.25).

The same idea applies to requirements against design, code and tests. An × marks a link; a blank cell means no link.

| | D1 | D2 | C1 | C2 | C3 | T1 | T2 | T3 |
|---|---|---|---|---|---|---|---|---|
| **R1** | × |   | × |   |   | × |   |   |
| **R2** |   | × |   | × |   |   | × |   |
| **R3** |   | × |   | × |   |   |   | × |
| **R4** |   |   |   |   |   |   |   |   |

How to read it:

- **Forward trace** (requirement to implementation): read along a row. R1 is realized by design D1 and code C1 and tested by T1. R3 shares D2 and C2 with R2 but has its own test T3.
- **Backward trace** (back to the origin): read down a column. T2 traces back to R2 only. Code C3 has no × in its column, so it traces to no requirement.
- **Gaps:** an empty row (R4) is a requirement with no design, code or test, so it is unimplemented and unverified. An empty column (C3) is code that no requirement justifies.

Matrices become a problem with hundreds or thousands of requirements, because they grow large and sparse. A **traceability list** is the simplified form: each requirement carries a list of the identifiers it relates to (p.26), for example R1 depends on R3 and R4.

!!! exam "On the exam"
    **Likely question:** What is a traceability matrix? **Answer:** Give the definition (rows and columns are artifacts, a mark means a link, one matrix per link type) and show a forward and backward read (11 Management and Traceability pp.24-26).

## Creating links and avoiding mistakes

Seven common mistakes when tracing (p.27):

1. Failure to plan: most projects have no TIM.
2. Ill-defined trace granularity, giving too many, too few or mismatched links.
3. Redundant trace paths.
4. No unique project-wide IDs.
5. Missing trace links.
6. Massive unstructured dumps of trace data.
7. Traceability treated as an afterthought.

There are four ways to create links:

| Approach | How it works | Page |
|---|---|---|
| Manual | Engineers draw links between requirements, faults, hazards and tests, for example by drag and drop in a tool such as DOORS; very demanding, and the goal is full automation | 28-29 |
| Just in time (information retrieval) | Text similarity between artifacts finds related ones (tools Poirot and RETRO) | 30 |
| Project exhaust | Commits tagged with requirement or test references, and monitored activity such as logs, email and clicks, are used to infer links | 31 |
| Process generated | The process forces links as artifacts are created, such as linking a commit to a ticket | 32 |

Link maintenance is hard: traceability is enforced to support change, yet maintaining traces adds work, can impede change, and links break easily (p.33).

## Baselines

A **baseline** is a non-modifiable version of a document that captures one moment, like a save point (p.35). It may cover several documents at once and makes comparison and management possible. Its change history records which objects, attributes and links were created, deleted or edited since the baseline, often with user sessions, and access to it must be controlled. Setting a baseline for a newly imported document avoids losing any change.

A **requirements baseline** holds the functional and non-functional requirements the development team has committed to implement in a specific release (p.36). Stakeholders review and approve requirements before they go in, and afterwards all changes should go through the defined change control process. Baselines can be created, deleted, compared (to see changes since a given time), copied and signed for authorization or contract purposes (p.37).

!!! exam "On the exam"
    **Likely question:** What is a baseline? **Answer:** A non-modifiable snapshot of requirements at a point in time, committed for a release, changed only through change control (11 Management and Traceability pp.35-37).

## Change management

Change management policies cover (p.39): the change request process and the information each request needs; how impact and cost are analysed, with the traceability information used; who sits on the body that formally considers requests; and software support. A change request also has a status of its own, such as proposed, rejected, accepted or included.

Proposed changes are recorded on a change request form passed to everyone who analyses the change. It holds the date, customer, requester, product and version, a description with rationale, fields for the change analysis, signature fields, status and comments (p.40). Requirements or configuration management tools can supply electronic forms, a request database, notifications and signatures (p.41).

The overall flow: requirements enter a baseline after approval, and later changes pass through a request, analysis (using traces) and decision.

```mermaid
flowchart TD
    A["Requirements reviewed and approved by stakeholders"] --> B["Baseline created for the release"]
    B --> C["Change request form filled in (rationale, requester, version)"]
    C --> D["Impact and cost analysis using trace links"]
    D --> E{"Change body decides"}
    E -->|rejected| F["Request closed with status rejected"]
    E -->|accepted| G["Requirements and linked artifacts updated"]
    G --> H["Version identifiers and revision history updated"]
    H --> I["New baseline created"]
```

!!! exam "On the exam"
    **Likely question:** How do you conduct change management? **Answer:** Record the change on a request form, analyse its impact and cost through trace links, have the formal change body decide, then update the affected artifacts under version control and re-baseline (11 Management and Traceability pp.36, 39-41).

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "Which is one of the challenges of requirements management named in the lecture?", "options": ["Too few stakeholders to interview", "Scalability to thousands of requirements and links", "Requirements that never change", "Standards that forbid tracing"], "answer": 1, "why": "Scalability, volatility, traceability and tooling are the four challenges; large systems overwhelm manual handling of links, statuses and versions (11 Management and Traceability p.4)."},
  {"type": "mcq", "q": "Which statement matches the lecture's definition of requirements volatility?", "options": ["The number of requirement changes in a given time interval", "The share of requirements with low confidence", "The number of stakeholders who disagree", "The count of requirements in a baseline"], "answer": 0, "why": "Volatility counts additions, deletions and modifications in a specified interval (11 Management and Traceability p.6)."},
  {"type": "tf", "q": "In a traceability matrix, an empty row for a requirement suggests it has no design, code or test linked to it.", "answer": true, "why": "A row with no marks means a requirement that is not traced forward, so it is unimplemented or unverified (11 Management and Traceability pp.24-25)."},
  {"type": "mcq", "q": "In the lecture's TIM example, which link type connects Code to Software Requirement?", "options": ["Tests", "Derived from", "Complies to", "Implements"], "answer": 3, "why": "Code implements a software requirement, while unit tests test the code (11 Management and Traceability p.20)."},
  {"type": "mcq", "q": "Which describes a baseline?", "options": ["An editable draft shared with stakeholders", "A read-only snapshot of the committed requirements at a point in time", "A list of rejected change requests", "A tool that creates trace links automatically"], "answer": 1, "why": "A baseline is a non-modifiable snapshot; the requirements baseline is the set committed for a release (11 Management and Traceability pp.35-36)."},
  {"type": "tf", "q": "Once requirements are in a baseline, changes to them should follow a defined change control process.", "answer": true, "why": "Requirements are reviewed and approved before entering the baseline, and later changes go through change control (11 Management and Traceability p.36)."},
  {"type": "mcq", "q": "Which is a status in the lecture's example requirement lifecycle?", "options": ["Estimated", "Archived", "Verified", "Prioritized"], "answer": 2, "why": "The example set is proposed, approved, implemented, verified, then deleted or rejected (11 Management and Traceability p.13)."},
  {"type": "mcq", "q": "Which link-creation approach infers links from commits tagged with requirement references and monitored activity such as logs and email?", "options": ["Manual linking", "Process generated", "Information retrieval", "Project exhaust"], "answer": 3, "why": "Project exhaust uses repository check-ins and monitored human activity to infer and maintain trace links (11 Management and Traceability p.31)."},
  {"type": "open", "q": "A system has requirements R1 (login), R2 (search) and R3 (export). The design has elements D1 (auth module) and D2 (query module), and the tests are T1 (login test) and T2 (search test). Build the traceability matrix and say what a missing link indicates.", "model": "Rows R1 to R3, columns D1, D2, T1, T2. R1 links to D1 and T1, and R2 links to D2 and T2. R3 has no mark in any column. An empty row means a requirement with no design and no test, so it is not implemented or verified and the trace shows a gap (pp.24-25). An empty column would be a design element or test that traces back to no requirement. Forward traces read along rows and backward traces read down columns (p.16). Such gaps are what verification support and impact analysis rely on (p.21)."}
]
</script>
