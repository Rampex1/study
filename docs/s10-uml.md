# 10. UML for requirements

*Lecture 09 — Requirements Modeling with UML (09 UML pp.3-34; Lecture Exercises handout PDF pp.2-6)*

[Section 9](s09-grl-ucm.md) covered URN, which is built for requirements. UML was not, so this lecture is about using a restricted, simplified subset of it to model requirements: a domain model, message exchanges, lifecycles and workflows. The last third compares UML activity diagrams with Use Case Maps.

## Models and effective models

A model is a reduced (simplified, abstract) representation of one aspect of a system for a specific purpose. It is used to understand complex problems or solutions, to communicate them, and to direct implementation. A good model is abstract, understandable, accurate, predictive and inexpensive (p.3). Re-expressing the owner's requirements in several modeling languages often exposes holes in your understanding, so models should be simple enough that stakeholders will edit them (p.4).

Two rules for modeling the current system (p.5): limit the detail, because there is no point modeling every tiny facet of something about to be replaced, but do not limit the scope of the work you study, because the more of the work you cover, the more improvement opportunities surface.

Requirements models answer different questions (p.6): the domain model (class diagram) gives who and what, the scenario or workflow models (UCM, BPMN, activity, sequence, state machine) give when and how, the goal model (GRL, i*) gives why, and the feature model gives variability.

## Which UML diagrams matter for RE

UML 2.x has thirteen diagram types (p.8): structural (class, object, composite structure, component, use case), dynamic (state machine, activity, sequence, communication, timing, interaction overview), physical (deployment) and model management (package). Five are the most relevant to RE (p.9):

| Diagram | Use in RE |
|---|---|
| Use case diagram | Structuring use cases (already covered; see [Section 5](s05-use-cases.md)) |
| Activity diagram | Workflow and process modeling; closely related to Use Case Maps |
| Class diagram | Domain modeling |
| Sequence diagram | Message-exchange scenarios |
| State machine | Detailed behavior (objects, protocols, ports), black-box system behavior, object and document lifecycles |

!!! exam "On the exam"
    "Which UML models are useful for requirements engineering and how do various models work with each other?" (Review p.19). Useful: use case, activity, class, sequence and state machine diagrams (09 UML p.9). They cooperate by answering different questions about the same system. The class diagram fixes the vocabulary (who and what). Use cases structure the functionality. Activity and sequence diagrams describe the flow of work and messages between the actors and components named in the class diagram. State machines describe the lifecycle of the objects and documents in it. Goal and feature models (GRL, feature models) add why and variability (p.6), and UCMs are the URN counterpart of activity diagrams. The Review also asks for the differences and relationships between the models (Review p.4).

## Class diagrams for domain models

A domain model defines the concepts that exist in the domain, their attributes and their relationships (generalization, composition and more specific ones), giving the basic vocabulary (p.10). For requirements the course uses a precise subset (p.11): no operations, attributes with types, associations (not attributes) when the type is another class, and precise multiplicities.

```mermaid
classDiagram
    class Course {
        courseId: String
        name: String
    }
    class Offering {
        offerId: String
        year: Integer
        semester: String
    }
    class Student {
        mcGillId: String
        first: String
        last: String
    }
    Course "1" <-- "*" Offering : offerings
    Offering "0..*" -- "0..*" Student : assistants
```

*Domain model from the slides' example: courses, their offerings and the students who assist them (p.11).*

### Modularity and crosscutting concerns

Requirements units, such as a requirement or use case, cannot readily be encapsulated in object-oriented software units. Two symptoms (p.12): scattering, where one requirement's elements are spread over many classes, and tangling, where one class holds elements for many requirements.

The same problem shows in requirements text (pp.13-15). In the slides' banking example, two requirements (charge interest, allow withdrawals) both demand that the transaction is fully completed and an audit history is kept. To find crosscutting concerns, look for behavioral terms mentioned in more than one place. Then separate each concern into its own statement (complete the transaction; maintain an audit history) and add a composition rule saying that when charging interest or withdrawing, the cross-cutting statements apply. This is separation of concerns (p.16). Typical concerns, mostly crosscutting, include security, performance, concurrency, logging, auditing, testing and transaction management, and also use cases, non-functional requirements, product-line variability and alternative architectures (p.17).

## Sequence diagrams at the requirements level

Draw sequence diagrams for requirements, not design (p.18). Do not design the system or restrict the design space, and do not use detailed system-internal objects. Participants are limited to actors (users) and major system components already known at the requirements level.

```mermaid
sequenceDiagram
    actor R as Medical Receptionist
    participant P as PatientInfo
    participant D as Mentcare-DB
    participant A as Authorization
    R->>P: ViewInfo(PID)
    P->>D: report(Info, PID, UID)
    D->>A: authorize(Info, UID)
    A-->>D: authorization
    alt authorization OK
        D-->>P: Patient info
    else authorization fails
        D-->>P: Error (no access)
    end
```

*The slides' example of a requirements-level sequence diagram, with an alt fragment for the two outcomes (p.18).*

The handout's exercise applies this to a hurricane tracking system: a user selects a hurricane from a list, the system holds names, wind speeds, locations and trajectories in its database, a simulation module computes wind speed probabilities and arrival times per request, and a visualization module turns that output into an image for the user (Handout PDF p.3). Handout PDF p.2 also asks whether the class-diagram modularity problems exist for sequence diagrams.

## State machines for lifecycles

In RE, state machines are popular for the lifecycle of documents and other artefacts, using a simpler subset (p.20): states and transitions with events and optional conditions, few actions (like having no operations in class diagrams), and hierarchical states or orthogonal regions only if they simplify the model.

The handout asks for the lifecycle of a software bug in a tracker such as Bugzilla or Jira, and of a personal flotation device (Handout PDF p.4). An example bug lifecycle:

```mermaid
stateDiagram-v2
    [*] --> New : report filed
    New --> Assigned : triage assigns developer
    New --> Closed : rejected as invalid or duplicate
    Assigned --> Resolved : fix committed
    Resolved --> Verified : tester confirms fix
    Resolved --> Reopened : fix fails test
    Reopened --> Assigned : reassigned
    Verified --> Closed : release ships
    Closed --> [*]
```

## Activity diagrams

Activity diagrams model both control flow and data flow. An action starts because other actions finish, because objects or data become available, or because an external event occurs (p.22). They describe a system's dynamic behavior as a workflow: sequence, alternative, parallel flow and data flow (p.24).

![Activity diagram notation](img/activity-legend.svg)

*UML activity diagram elements as the course uses them (09 UML pp.24-29, 31, 33).*

### Control flow nodes

- **Fork and join** (p.25). A join starts its outgoing action only after all incoming actions have completed (synchronization). A fork starts all outgoing actions concurrently, optionally with guards such as [cond1].
- **Decision and merge** (p.26). A decision picks exactly one outgoing branch by its guard. If several guards are true the choice is nondeterministic. A merge continues after any one incoming flow, with no synchronization. A decision may carry a decision input note.
- **Implicit join and fork** (p.27). An action with several incoming edges waits for all of them (implicit join), and several outgoing edges start in parallel (implicit fork). Local preconditions and postconditions can be attached to an action.
- **Two terminal nodes** (p.28). An activity final node terminates the entire activity, returning to the parent activity if any. A flow final node terminates only its own flow, and the activity continues if parallel flows are unfinished. The slides' example uses it to drop the "no more components to be built" loop branch without ending the activity.

### Object flow, partitions and exceptions

- **Object flow and pins** (p.29). Objects pass along edges, drawn as object nodes or as action pins. Actions may have several input and output pins, selection behavior (FIFO, LIFO) or transformation behavior can be noted, and an object can be characterized, for example with a state such as [Filled] or as a stream or exception.
- **Partitions** (p.31). Swimlanes assign actions to responsible parties. They can be hierarchical and multi-dimensional.
- **Exceptions** (p.33). An activity zone can raise exceptions, drawn as zigzag lines, that are handled by other activities through input pins.

### Worked example: the Amazon order

Handout Exercise 6 describes an order received at an Amazon warehouse (Handout PDF p.5). It is accepted or rejected; a rejected order is closed at once. An accepted order is filled, then shipped, and an invoice is sent. The customer pays the invoice, Amazon accepts the payment, and once the payment is accepted and the order shipped, the order is closed. The task: find which actions run in parallel and show the object flow of the order and the invoice.

![Activity diagram of the Amazon order](img/activity-example.svg)

*Example solution for Exercise 6 using the lecture's notation; partitions are added for clarity (Handout PDF p.5; notation 09 UML pp.24-33).*

Reading it: the decision after Receive Order splits rejected from accepted. A fork after Fill Order starts shipping and invoicing in parallel. The order's object flow runs through Order [Requested] after Receive Order, Order [Filled] after Fill Order, Order [Shipped] after Ship Order and Order [Closed] after Close Order. Send Invoice produces an Invoice object, which Make Payment (customer lane) consumes, and Accept Payment follows. A join waits for both shipping and payment. A merge then lets the rejected branch and the join output share one Close Order and one activity final.

Handout Exercise 8 adds a region interruption (Handout PDF p.6): on a cancel request, an order may be cancelled until its shipment has been received, and a cancelled order need not be closed. Using the exception notation from p.33, the cancel can be modelled as an exception leaving the order-handling actions to a cancel handler, which ends without Close Order.

## Activity diagrams versus UCMs

The slides present activity diagrams as closely related to UCMs (pp.9, 23). Shared concepts map as follows: responsibility corresponds to action; start and end points, alternatives and concurrency exist in both; a stub with a plug-in corresponds to an action with a sub-activity diagram; and components correspond to partitions. See [Section 9](s09-grl-ucm.md) for UCM notation.

!!! exam "On the exam"
    "What are the advantages and disadvantages of UML Activity Diagrams compared to URN Use Case Maps?" (Review p.19). The slides list what is unique to each (09 UML p.23).

    | | Activity diagrams | Use Case Maps |
    |---|---|---|
    | Advantages | Data flow modeling with rich data; integration with other UML models | Dynamic stubs with several plug-ins; plug-ins can continue in parallel with their parent; 2D layout of components; scenario definitions (integrated testing); integration with feature models and GRL in URN |
    | Disadvantages (the gaps above) | Lack the UCM-only features: no dynamic stubs with several plug-ins, no plug-ins continuing in parallel with the parent, no 2D component layout, no scenario definitions, no built-in link to GRL and feature models | Lack rich data flow modeling and integration with the other UML models |

    Both share action/responsibility, start and end points, alternatives and concurrency.

!!! exam "On the exam"
    "Activity diagram" is a key topic, and so are the differences and relationships between the models (Review p.4). Know the notation on pp.24-33 and be able to draw a process with decisions, forks, joins, finals, object flow and partitions (09 UML pp.24-33; Handout PDF pp.5-6).

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "In a UML activity diagram, what does a join node do?", "options": ["Starts its outgoing action once all incoming actions have completed", "Starts its outgoing action once any one incoming action completes", "Chooses one incoming flow according to a guard", "Ends the whole activity when the first flow arrives"], "answer": 0, "why": "A join synchronizes: the next action starts after all incoming actions complete; a merge needs only one (09 UML pp.25-26)."},
  {"type": "mcq", "q": "What is the difference between an activity final node and a flow final node?", "options": ["Activity final only ends a single flow, flow final ends everything", "Activity final ends the entire activity, flow final ends only its flow", "Activity final is for decisions, flow final is for forks", "They are the same symbol with different guards"], "answer": 1, "why": "The activity continues after a flow final if parallel flows are unfinished (09 UML p.28)."},
  {"type": "mcq", "q": "Two flows started by a fork are brought back together with a merge node instead of a join. What is the effect?", "options": ["The next action starts as soon as either flow arrives, without synchronization", "The next action still waits for both flows", "Only the first flow continues and the second is terminated by the merge", "The merge picks one flow according to its guards"], "answer": 0, "why": "A fork starts all outgoing flows concurrently and a join waits for all incoming ones, while a merge continues after any one incoming flow with no synchronization (09 UML pp.25-26)."},
  {"type": "mcq", "q": "Which of these is a restriction the course puts on class diagrams used as domain models?", "options": ["Every class must list its operations", "Attributes of class type are written as attributes", "Associations carry precise multiplicities", "Multiplicities are left out to stay abstract"], "answer": 2, "why": "The precise subset has no operations, typed attributes, associations for class types and precise multiplicities (09 UML p.11)."},
  {"type": "tf", "q": "A requirements-level sequence diagram should show detailed system-internal objects.", "answer": false, "why": "Participants are limited to actors and major system components, to avoid restricting the design space (09 UML p.18)."},
  {"type": "mcq", "q": "Which capability is unique to UML activity diagrams rather than UCMs?", "options": ["Dynamic stubs with several plug-ins", "Scenario definitions for testing", "Links to GRL goal models", "Data flow modeling with rich data"], "answer": 3, "why": "Activity diagrams offer rich data flow and integration with other UML models; the others are UCM strengths (09 UML p.23)."},
  {"type": "mcq", "q": "Which problem is described as scattering?", "options": ["One requirement's elements spread over many design units", "One class holding elements of many requirements", "Two classes with the same name", "A sequence diagram with too many objects"], "answer": 0, "why": "Scattering spreads one requirement across many classes; tangling is one class serving many requirements (09 UML p.12)."},
  {"type": "open", "q": "Describe an activity diagram for this process: a library receives a book return; if the book is damaged it is sent to repair, otherwise it is shelved; in either case the member is notified at the same time as the loan record is closed, and the process ends when both are done. Put the librarian and the member system in swimlanes.", "model": "Nodes: initial node; action Receive Return; decision with guards [damaged] and [not damaged]; actions Send To Repair and Shelve Book; a merge joining those two branches; a fork after the merge; parallel actions Notify Member and Close Loan Record; a join waiting for both; activity final. Partitions: Librarian (Receive Return, Send To Repair, Shelve Book) and Member System (Notify Member, Close Loan Record). Optionally show a Book object flow with a [Returned] state. Notation: decision, merge, fork, join, final and partitions (09 UML pp.25-28, 31)."}
]
</script>
