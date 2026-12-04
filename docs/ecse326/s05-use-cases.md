# 5. Use cases, user stories and misuse cases

*Lecture 04 — Elicitation Techniques (Part 2)*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s05-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s05-concepts.html" title="Section 5 concept map" loading="lazy"></iframe>

## Scenarios and why they help

Scenario-based elicitation starts from the user's work, not the product: understand the existing work and its externally observable behaviour first (04 Elicitation Techniques Part 2 p.6). The work is cut into vertical slices, each an end-to-end piece of functionality triggered by an external event. Each slice is a use case, and the slices should be as independent of one another as possible (p.7).

Scenarios fit interactive, functionally dominated problems and support scope, planning, validation and test cases. They fit poorly with embedded systems and non-functional problems such as scalability (p.8). This is why [Section 4](s04-elicitation-techniques.md) lists scenarios and stories under model-based elicitation: they restate requirements in another form.

Several kinds of scenario exist (p.10):

| Kind | Describes |
|---|---|
| As-is | The current situation, common in re-engineering, told by the user |
| Visionary (to-be) | A future system, for greenfield or re-engineering projects; rarely written by user or developer alone |
| Evaluation | User tasks against which the finished system is judged |
| Training | Step-by-step guidance that leads a novice through the system |

Essential use cases are abstract and technology-free ("customer identifies herself"); concrete ones are tied to a user interface ("customer inserts a card") (p.9).

### Ways of representing a scenario

Scenarios can be text (informal or formal), diagrams (workflow, state, interaction), or video, animation, comics and storyboards, and they can be acted out in collaborative workshops. Specialized notations include UML use case diagrams, UML sequence, activity, interaction and collaboration diagrams, the ITU notations Use Case Maps and Message Sequence Charts, and Live Sequence Charts. Different representations suit different situations. Storyboards, borrowed from film, show situations, roles and task sequences in a compact way (pp.4-5).

!!! exam "On the exam"
    **Likely question:** What are different ways of representing a scenario? **Answer:** Text, diagrams, video/animation/comics/storyboards and workshops, plus specialized notations (UML use case diagrams, UML behavioural diagrams, ITU Use Case Maps and Message Sequence Charts, Live Sequence Charts) (04 Elicitation Techniques Part 2 pp.4-5).

## How the artifacts relate

A use case model is a set of use cases plus an optional diagram showing how they relate (p.13). The diagram works as a table of contents; the real content lives in the textual description (pp.24, 38). A use case is a set of related scenarios. A scenario, in UML usage, is one instance of a use case: a specific path, for a specific actor, at a specific time, with specific data. One use case yields many scenarios, and each scenario may need many test cases (pp.7, 19). User stories sit upstream and in agile settings are refined through conversation into use case specifications, with acceptance tests feeding the specification too. Analysis of a specification then yields functional requirements and tests (p.68).

```mermaid
flowchart TD
    UCN["Use case name"] -->|"conversations"| UCS["Use case specification"]
    US["User story"] -->|"conversations"| RS["Refined user stories"]
    RS -->|"conversations"| AT["Acceptance tests"]
    RS -.->|"more details needed"| UCS
    AT -.->|"more details needed"| UCS
    UCS -->|"analysis"| FR["Functional requirements"]
    UCS -->|"analysis"| TS["Tests"]
```

!!! exam "On the exam"
    **Likely question:** Describe the relationships between user stories, use case diagrams, use case specifications, and scenarios. **Answer:** The use case diagram lists use cases and who takes part. Each use case is detailed in a specification. A specification covers many scenarios, each a single path through it. User stories are short statements refined by conversations and acceptance tests into specifications, and specifications are analyzed into requirements and tests (04 Elicitation Techniques Part 2 pp.7, 19, 24, 68).

## Use cases

A use case describes a sequence of interactions between the system and external actors that lets an actor reach a goal. Ivar Jacobson developed the idea, and it is not tied to object-oriented analysis. The aim is to model the system as actors experience it while pursuing their objectives (p.13).

### System interactions and the use case

The description is textual and structured, in the vocabulary of the application domain. It covers how the case starts and ends, its context, the actors, every circumstance in which the primary actor's goal is or is not reached, and what information is exchanged (p.16). It is a black-box view, though not everyone agrees: it records the actor's interaction with the system, not the computations inside. The typical pattern is an actor sending a request and data, the system validating them, possibly changing internal state, and replying with a result (p.17). So a use case is the story of the system interactions that give an actor an observable result of value; the interactions are its content, and the use case is their goal-oriented package. In the Deposit Money example, the interactions answer who takes part and why they happen, and the steps of the success scenario answer when something happens (p.14).

**Example: Deposit Money** (p.14). The actors and intention answer who takes part and why; the main scenario's steps answer when each thing happens.

- **Actors:** Client, Teller.
- **Intention:** the Client wants to deposit money into an account. Clients do not interact with the System directly; here a Client works through a Teller.
- **Precondition:** the Client has an account and the Teller is logged in.
- **Main scenario:** the Client asks the Teller to deposit an amount into an account.
    1. Teller requests System to perform a deposit, providing the deposit transaction details.
    2. System validates the deposit, credits the account with the amount and records the transaction details.
    3. System informs Teller that the deposit was successful.

    The Teller then tells the Client the deposit succeeded.
- **Alternative 2a:** System determines that it was given incorrect information. **2a.1:** System informs Teller about the error; use case continues at step 1.
- **Postcondition:** the Client's account balance has increased by the deposited amount.

Each step is one of three things (p.21):

- an input interaction (an actor sends an event to the system, so the actor is the subject);
- an output interaction (the system sends an event to an actor, so the system is the subject);
- a reference to another use case, or a system processing step or environment event included for clarity.

A step must mention System and/or an actor. Numbers give the order; "3.1" is a sequential substep and "3a" an alternative to step 3. Alternatives sit apart from the main scenario, are numbered after the step where the condition is checked, and say where the case continues or whether it ends in failure (pp.15, 22).

!!! exam "On the exam"
    **Likely question:** Describe the relationship of system interactions and a use case. **Answer:** A use case is made of the system interactions between actors and the system: inputs from actors, outputs from the system, and references to other use cases, ordered in a main scenario with alternatives. It is a black-box sequence that ends in a result of value for an actor (04 Elicitation Techniques Part 2 pp.13, 17, 21).

### Actors

An actor is any agent that interacts with the system to achieve a useful goal. It can be a person, another software system, a timer or hardware. It is a role that an external entity plays, and it is a subset of the stakeholders (p.18). Names should describe roles, not people: "Pension Clerk" rather than "Clerk", or "Product accountant" rather than "Data Entry Clerk #165" (p.46). An actor may interact indirectly with the system through another actor, as the Client does through the Teller in Deposit Money (pp.14, 40).

!!! exam "On the exam"
    **Likely question:** What can be an actor in a use case? **Answer:** A person, another software system, a timer or a hardware device, in each case playing a role external to the system (04 Elicitation Techniques Part 2 p.18).

### Key parts and the three templates

Templates differ but draw on a common set of items (pp.32-33):

| Item | Meaning |
|---|---|
| Identifier | Unique label for referencing the case |
| Name or title | Short "verb object" task name, such as Order a product |
| Authors | Who discovered it |
| Intention | Expected outcome from the actors' point of view |
| Preconditions | What must hold before it starts |
| Postconditions | System state afterwards; minimal guarantee holds whatever the outcome |
| Primary actor | Initiates the use case |
| Participants (secondary actors) | Provide services to the system or interact after the start |
| Related requirements and use cases | Links, with the relationship stated, for example "supposes UC2 completed" |
| Description of events | The main scenario and its alternatives |

The last item can take three formats (pp.34-36):

| Template | Form |
|---|---|
| Narrative | A paragraph focusing on the primary scenario and some secondary ones; very useful when the stakeholders first meet |
| Simple column | Linear sequences (main and alternatives), as numbered steps followed by lettered alternatives |
| Multiple column | One column per actor, for instance user actions beside system responses; allows a more detailed view |

!!! exam "On the exam"
    **Likely questions:** What are the key parts of a use case description? Briefly describe three different use case templates. **Answer:** Key parts: identifier, name, authors, intention, preconditions, postconditions, primary actor, participants (secondary actors), related requirements, related use cases and description of events (pp.32-33). Templates: narrative (a paragraph), simple column (numbered steps with alternatives) and multiple column (one column per actor) (04 Elicitation Techniques Part 2 pp.33-36).

### Worked example: elevator

An elevator control system splits into two use cases, Call Elevator and Ride Elevator (04 Lecture Exercises Part 2 pp.2-3).

**Call Elevator.** Actors: User, Exterior Floor Button, Motor, Floor Sensor, Door. Intention: the User wants the elevator to come to her floor. Precondition: the User is outside the cabin and the cabin is not at her floor.

Main scenario:

1. The User presses the exterior floor button and indicates the direction she wants to go (input).
2. The System acknowledges the request (output).
3. The System schedules the cabin to arrive at the User's floor (system processing).
4. The System tells the Motor to move toward that floor (output).
5. The Floor Sensor reports to the System that the cabin is approaching the floor (input).
6. The System tells the Motor to stop (output).
7. The System tells the Door to open (output).

Postcondition: the cabin is at the User's floor.

| Step | Condition | What happens |
|---|---|---|
| 1a | Elevator out of service (button light does not come on) | User gives up; ends in failure |
| 2a | Same request already exists | System ignores it; ends in success |
| 2-7a | User realizes she pressed the wrong button | She presses the right one, System acknowledges, case continues at the range |
| 2-7b | Elevator breaks down | User gives up; ends in failure |
| 2-7c | User abandons the request | She walks away; ends in failure |
| 5a | Floor Sensor fails | System keeps moving to the last floor, stops with the emergency brakes, keeps the door closed; ends in failure |
| 7a | Door fails to open | System marks the elevator out of service; ends in failure |

A range such as 2-7 means the condition can arise at any of those steps.

Take Elevator sits one level up: 1. User calls elevator (a reference to Call Elevator), 2. upon arrival, User walks into the cabin, 3. User rides elevator (a reference to Ride Elevator). It already has 1a (cabin at the floor, continue at step 2), 1b (User already inside, continue at step 3) and 2a (no elevator within 5 minutes, User gives up, failure) (04 Elicitation Techniques Part 2 p.23). One more alternative covers a full cabin (04 Lecture Exercises Part 2 p.3):

- **2b:** The elevator arrives but is full. **2b.1:** Use case continues at step 1.

A substep takes its parent's label, so 2b's substep is 2b.1. An alternative can loop back to an earlier step, here calling the elevator again.

**Ride Elevator.** Actors: User, Interior Floor Button, Motor, Floor Sensor, Door. Intention: the User wants to ride to the destination floor. Precondition: the User is in the cabin and the cabin is not at the destination floor (04 Lecture Exercises Part 2 p.4).

| Step | Action | Type |
|---|---|---|
| 1 | User presses the Interior Floor Button, telling the System which floor she wants | Input |
| 2 | System acknowledges the request | Output |
| 3 | System tells the Door to close | Output |
| 4 | System schedules arrival at the chosen floor | System processing |
| 5 | System tells the Motor to move toward that floor | Output |
| 6 | Floor Sensor tells the System the cabin is approaching the floor | Input |
| 7 | System tells the Motor to stop | Output |
| 8 | System tells the Door to open | Output |

Alternative: **2a:** the same request already exists. **2a.1:** System ignores the request; use case continues at step 6. Postcondition: the cabin is at the destination floor.

So steps 1 and 6 are inputs, steps 2, 3, 5, 7 and 8 are outputs, and step 4 is system processing (p.4). The test is the subject of the sentence: an actor acting on the System is input, the System acting on an actor is output. Hardware counts as an actor here, so "System tells the Motor" is output. Compare Call Elevator's 2a, which ends in success: the caller can simply wait. In Ride Elevator the User still has to get to her floor, so 2a rejoins the main scenario at step 6 instead of ending.

Steps 4-8 match Call Elevator's steps 3-7, so that sequence can be refactored into a separate Elevator Arrival use case that both include (p.4).

### Use case diagrams

A UML use case diagram defines the system boundary (the subject, which may be a physical system, component, subsystem or class), the actors and the use cases, and it structures and relates them. Relationships available are association between actor and use case, include, extend, and generalization of actors and of use cases (p.27). Include and extend should be used with caution.

![Use case diagram notation](img/uc-legend.svg)

*Notation of a UML use case diagram: actor, use case, system boundary and the relationships, with arrow directions (Elicitation Techniques Part 2 p.24).*

- **System boundary:** the separation between system and environment. Stakeholders often fight because they assume different boundaries, and moving it changes what gets built. The boundary is the same "bubble" as in a context diagram, and a use case often corresponds to a feature in a feature model (p.25).
- **Generalization:** like superclasses in a class diagram, it needs a genuine "is-a" relationship. A child actor inherits every relationship its parent has with use cases. In the hotel example, Member can reserve a room just like Customer, but Customer cannot earn credits. Use case generalization has unclear semantics and needs caution (p.28).
- **Include:** puts shared behaviour in one place so details are not repeated, and breaks a task into lower-level goals. The base case references the included case explicitly, cannot exist without it, and regains control when it finishes. The cost is that readers must look in several places (p.29).
- **Extend:** makes optional or exceptional interactions explicit while the base description stays simple. The extension adds steps at an explicit extension point in the base, and the base can run without it. Use sparingly because the semantics are disputed (p.30).

| | Include | Extend |
|---|---|---|
| Arrow points to | The included use case | The base use case |
| Base runs without it? | No | Yes |
| Typical use | Shared lower-level goal | Optional or exceptional addition |

The extension is often guarded by a condition and a named extension point (p.31). A university registration example shows every relationship at once.

![University registration use case diagram](img/uc-example.svg)

*University Registration System example: Applicant, Registrar, International Applicant and RCMP Security System around four use cases (Elicitation Techniques Part 2 p.39).*

Enroll in University always includes Enroll in Course. Perform Security Check extends it at the extension point XPCheck, after the Registrar enters the applicant's details, and involves the RCMP Security System. Enroll Family Member of Staff specializes it, adding preconditions and overriding steps such as the form and billing rate (pp.40-42).

The include shows up in the text too. Step 10 of Enroll in University (UC19) reads "Registrar enrolls the Applicant in courses (UC25)" (04 Lecture Exercises Part 2 p.13). UC25 itself reads (p.14):

**Enroll in Course (UC25).** Actors: Registrar, Applicant. Intention: the Registrar wants to enroll the Applicant in the courses on her application form. Precondition: the Registrar is logged in and the Applicant has been added to the System as a student.

Main scenario, repeated for each course listed on the application form:

1. Registrar tells the System to enroll the Applicant in a new course.
2. System displays the Enroll Student Screen.
3. Registrar inputs the course number and term.
4. System determines that the Applicant is allowed to take the course.
5. System adds the Applicant to the course registration list and informs the Registrar.

Alternative: **4a:** the course is already full. **4a.1:** System informs the Registrar that the Applicant cannot be enrolled; use case continues with the next course on the form. Postcondition (success): the Applicant is registered for each listed course where she is eligible and space is available.

Two lessons. A loop is written once, as a "for each" line above the steps. A failure inside the loop skips one course, not the whole use case, so 4a continues with the next course rather than ending.

**Moving the elevator boundary.** With the subject named Elevator Control System, User is outside, and so is the hardware, as actors: Exterior Floor Button, Interior Floor Button, Motor, Floor Sensor and Door. Inside, Take Elevator includes Call Elevator and Ride Elevator, and both include Elevator Arrival (04 Lecture Exercises Part 2 p.5). Rename the subject Elevator System, keeping the same content, and the hardware is now part of the system. The hardware actors disappear and the diagram shrinks to one actor, User, associated with one use case, Take Elevator (p.6). Same behaviour, different boundary, different diagram.

The wider boundary also brings in new actors with their own goals (p.6):

```mermaid
flowchart LR
    U["User"]
    T["Technician"]
    subgraph ES["Elevator System"]
        TE(["Take Elevator"])
        SE(["Service Elevator"])
        PM(["Program Move-In and Restricted Floor"])
        HE(["Handle Emergency"])
    end
    BM["Building Manager"]
    FD["Fire Department"]
    U --- TE
    T --- SE
    PM --- BM
    HE --- FD
    HE -.->|"extend"| TE
```

Handle Emergency extends Take Elevator: an emergency interrupts a normal ride only when it happens, and Take Elevator runs fine without it.

**Restructuring a bad diagram: the coffee maker.** A badly drawn coffee maker diagram has about thirty use cases. Nearly every small step is its own ellipse joined by include or extend: insert card, insert coins, return change, choose water temperature, have extra sugar, water supply off, power on, warm up. The fix is to use include and extend sparingly (04 Lecture Exercises Part 2 p.7). The restructured diagram keeps only real goals (p.8):

```mermaid
flowchart LR
    E["Employee"]
    M["Maintainer"]
    subgraph CM["Coffee Maker"]
        PC(["Prepare Coffee"])
        PAY(["Pay"])
        RN(["Resume Normal Operation"])
        SM(["Switch to Maintenance Mode"])
        RF(["Refill"])
        CL(["Clean"])
    end
    B["Bank"]
    M -->|"is-a"| E
    E --- PC
    PC -.->|"include"| PAY
    PAY --- B
    M --- RN
    M --- SM
    M --- RF
    CL -.->|"extend"| RF
```

The "is-a" arrow stands for UML generalization, a solid line with a hollow triangle at Employee. Maintainer is an Employee, so it inherits Prepare Coffee. Prepare Coffee always includes Pay, and the Bank is a secondary actor on Pay. Clean extends Refill as an optional add-on. Choices such as sugar, milk, cup type and payment method become steps and alternatives inside the specifications, not ellipses. A diagram is a table of contents for user goals, not a functional decomposition.

!!! exam "On the exam"
    **Likely questions:** Which relationships exist in a UML use case diagram? Draw a use case diagram. **Answer:** Relationships: association (actor to use case), include, extend, actor generalization and use case generalization. To draw one: set the boundary and name the system, put actors outside it, put one ellipse per use case inside, join actors with plain lines, point include arrows from base to included, extend arrows from extension to base, and generalization triangles at the general element (04 Elicitation Techniques Part 2 pp.24, 27-31, 39).

### Writing good use cases

Findings and rules:

- Find use cases with a narrow vertical slice (one scenario, high value or high risk first) and a horizontal slice (many scenarios) to set scope, using mock-ups and task observation, which beats the questionnaires of [Section 4](s04-elicitation-techniques.md) (p.37). Skip full templates for trivial cases such as login (p.38).
- Keep the main flow within one page, focus on what and not how, and avoid concrete data such as "product X" (p.44).
- Cover variations, exceptions and invalid input, do main scenarios first and avoid deep include hierarchies (p.45).
- Write use cases before the diagram, do not describe the user interface, and when in doubt leave it out (p.47).

**Worked example: a faulty use case (UC14, sign up for price alerts).** The main scenario reads: 1. Customer indicates she wants to sign up for price updates; 2. Customer inputs her name; 3. Customer inputs her email address; 5. Customer inputs "Samsung QN55Q8F Flat 55" QLED 4K Ultra HD Smart TV" as the product; 6. System confirms the sign-up. Its only alternative is "2.1: Customer does not enter her name / 2.1a: System informs Customer about the error" (04 Lecture Exercises Part 2 p.9). It has nine mistakes (pp.9-11):

| Mistake | Fix |
|---|---|
| No title | Add one: Sign up for Price Alerts |
| Step 1 input has no paired output | Add "2. System displays the registration form" |
| Steps 2-5 are separate, though their order does not matter | Merge them into one input step |
| Target price never entered | Customer must also input the target price |
| Step 4 missing from the numbering | Number consecutively |
| Concrete product named | Say "product specification", not a real TV model |
| Alternative numbered 2.1 / 2.1a | Use 2a for the condition and 2a.1 for its step |
| Alternative never says where it goes | Add "use case continues at step 2" |
| Missing exceptions and alternatives | Invalid email address or product; Customer already signed up for this product |

The numbering fix follows the standard convention: a letter marks an alternative, a dot number marks a step inside it (04 Elicitation Techniques Part 2 p.22). The missing target price is a completeness error: an alert cannot fire without a price to compare against.

## User stories

A user story is a sentence in simple business language saying what functionality should be supported: who wants it, what, and why. It is usually from the user's or client's viewpoint and is popular in agile development (04 Elicitation Techniques Part 2 p.51). The key idea is to move the focus from heavy documentation to discussion: stories are cheap to understand and remember, are sized for iterative planning, postpone the detail until just before development, and support participatory elicitation (p.70).

Stories rest on three Cs, from Ron Jeffries (p.52):

- **Card:** a physical token, often a sticky note, that gives the abstract idea a tangible and durable form and follows a template.
- **Conversation:** talks over the project between customers, users, developers and testers, mostly verbal and supplemented by documents.
- **Confirmation:** acceptance criteria or tests that show the goal of the conversation was met.

### Templates

All use the same backup-folder example (p.54).

| Template | Pattern | Origin |
|---|---|---|
| Role-goal-benefit | `As a <role>, I want <goal/desire> so that <benefit>` | Connextra, 2001 (benefit optional per Mike Cohn) |
| Benefit first | `In order to <receive benefit> as a <role>, I want <goal/desire>` | Chris Matts, stresses the benefit |
| Who-when-where | `As <who> <when> <where>, I <what> because <why>` | Adds context |
| Can-do | `As a <role>, I can <action with system> so that <external benefit>` | Capital One, 2004 |

(p.53)

!!! exam "On the exam"
    **Likely questions:** What is the key idea behind user stories? Describe two different templates for user stories. **Answer:** Key idea: short stories in business language (who, what, why) that trigger conversation rather than replace it. Templates: "As a role, I want goal so that benefit" and "In order to benefit as a role, I want goal", or the "I can" form (04 Elicitation Techniques Part 2 pp.51-54, 70).

### Good stories: INVEST

The INVEST mnemonic, from Bill Wake, lists six characteristics (p.56):

| Letter | Characteristic | Meaning |
|---|---|---|
| I | Independent | Stories can be reordered by priority |
| N | Negotiable | A basis for deciding what to build, not a fixed commitment |
| V | Valuable | Matters to the end user |
| E | Estimable | Understood and small enough to estimate; depends on team experience |
| S | Small | A few person-days at most |
| T | Testable | You can tell when it is done |

Level of detail matters. "As a team member, I can view iteration status" is too broad, while a story that names a table with ranks, sizes and a red expand button is too detailed. A well-sized story is "view the iteration's stories and their status with main fields" (p.57). Effort is estimated in story points (04 Elicitation Techniques Part 2 p.71).

**Worked example: user stories for personal flotation devices (life vests on a plane).** Take one viewpoint per stakeholder (04 Lecture Exercises Part 2 p.16):

1. As a flight attendant, I want the personal flotation device to be easily storable so that the demonstration of the device is more streamlined.
2. As a flight attendant, I want it to be fast and simple to put on the personal flotation device so that an emergency situation can be handled more smoothly.
3. As a passenger, I want the personal flotation device to be durable and sufficiently buoyant so that my chances of survival increase.
4. As a rescuer, I want the personal flotation device to be strong enough so that I can lift a passenger out of the water with it.
5. As a safety manager of an airline company, I want to provide a personal flotation device for each passenger and crew member on a plane.

The domain is a physical product, not software, and the template still works. Story 5 has no "so that" clause, which the template allows because the benefit is optional. Words such as "easily", "fast" and "strong enough" are not testable yet; the acceptance criteria below fix that.

**INVEST against good requirements.** INVEST lines up with the characteristics of a good requirement as follows (p.18):

| INVEST | Good requirement |
|---|---|
| Independent | No match |
| Negotiable | Prioritized |
| Valuable | Needed |
| Estimable | Clear, unambiguous, precise, consistent |
| Small | One thought |
| Testable | Testable |
| Specific template | Specific sentence structure |
| No match | Feasible |

Four of the six letters map onto a requirement quality, and Testable maps onto itself. Independent and Feasible have no counterpart. Both sides also prescribe a fixed form: a story template for stories, a sentence structure for requirements.

!!! exam "On the exam"
    **Likely questions:** Write good user stories. What are important characteristics of user stories? **Answer:** Write each story with role, goal and benefit, at a testable and moderate size. Characteristics: independent, negotiable, valuable, estimable, small, testable (INVEST) (04 Elicitation Techniques Part 2 pp.51, 56-57).

### Acceptance criteria

A story is brief, so many details remain open: how many photos, one at a time or as a slideshow, what a cancellation refund looks like and how far ahead cancelling is allowed (p.61). Acceptance criteria answer these by stating what to verify. They show how inputs are handled (for a train-search story, no past dates, an error for a missing train number) and what outputs appear (the result fields and which trains are listed) (pp.64-65). They can go beyond function to performance and other non-functional criteria, and defining them before assigning story points gives a better effort estimate (04 Elicitation Techniques Part 2 p.71).

The flotation stories above get these criteria, each starting "Verify that" (04 Lecture Exercises Part 2 pp.21-23):

| Story | Acceptance criteria |
|---|---|
| 1. Easily storable (flight attendant) | Removal from storage to ready for demonstration takes no longer than 45 seconds |
| 2. Fast and simple to put on (flight attendant) | An able-bodied passenger puts on their device in under one minute; an able-bodied passenger puts on their own and then helps a child put on theirs in under three minutes |
| 3. Durable and buoyant (passenger) | Inflated buoyancy is at least 35 lbs (150 N); inflated volume is at least 970 cu. in. (16 L); the survivor locator light is water-activated and TSO-C85 approved; the device still works with one punctured inflatable buoyancy cell |
| 4. Strong enough to lift (rescuer) | The device holds a 120 kg person, lifted by the shoulder pieces, for at least three minutes |
| 5. One per person (safety manager) | An adult-size device fits into an 8" x 6" x 3" space; the device "needs to be inspected not less than every 60 months" |

Each vague word becomes a number with a unit and a condition: "fast" becomes one minute for an able-bodied passenger. A single story can need several criteria, and most of these are non-functional (time, force, size).

A second train story is a route search: "As a passenger, I want to find arrivals and departure information by departure station and arrival station for a specific date so that I can find all trains for a specific route." Its criteria (04 Lecture Exercises Part 2 pp.24-25):

- *Inputs:* departure and arrival stations can only be entered from a predefined list. A past date cannot be entered, and a date is accepted only if a train schedule exists for it. An error message appears if either station is not picked from the list or no date is entered.
- *Outputs:* the result lists trains leaving the departure station after the current time; trains that have already left are excluded. For each train in the list it shows the train number, status (scheduled, approaching, en route), departure station name and code, departure time with time zone, trip duration, arrival station name and code, and arrival time with time zone. An option gives a more detailed view of each train.

Reuse the train-number criteria as a pattern: one group for input handling, one for outputs. What changes is that a route search returns a list, so each output criterion says "for each train in the list", and the list needs a filter (only trains not yet departed).

Stories can be too vague or incomplete and miss system-wide non-functional requirements (p.71). More detail is warranted when development is outsourced or the team distributed, less when customers are closely involved (pp.66-67).

!!! exam "On the exam"
    **Likely question:** Why are acceptance criteria often added to a user story? **Answer:** A story alone is too vague to test. Criteria spell out the details, input handling, outputs and non-functional limits, so everyone knows when the story is done and effort can be estimated (04 Elicitation Techniques Part 2 pp.52, 61, 64-65, 71).

## Misuse cases

A negative scenario has a goal that is undesirable for the organization but desirable to a hostile agent, and should be considered early (pp.73-74). Proposed by Sindre and Opdahl, a misuse case (or abuse case) captures what the system must be protected against. It is drawn as an inverted-colour ellipse performed by a misactor, a hostile agent (such as a car thief stealing a car), linked by "threatens" to a use case. The extra relations are threatens (misuse case to use case) and mitigates (use case to misuse case) (pp.75-76). Aggravates and conflicts are added for trade-offs, for example strict controls frustrating legitimate users (p.81).

Three steps find them (pp.77-79):

```mermaid
flowchart TD
    A["Start from a normal use case diagram"] --> B["Step 1: find misactors (hostile roles)"]
    B --> C["Step 2: find misuse cases and add 'threatens' links"]
    C --> D["Step 3: mitigate (new included case, extension or secondary scenario)"]
```

Benefits are eliciting security and safety requirements, finding threats, mitigations and failure-causing exceptions early, and documenting rationale. Risks are slipping into premature design during mitigation, when the goal is requirements, and missing misactors or threats (p.80).

!!! exam "On the exam"
    **Likely question:** Which kinds of requirements can be analyzed with misuse cases? **Answer:** Security and safety requirements, as part of security and risk analysis (04 Elicitation Techniques Part 2 pp.75, 80).

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "In a UML use case diagram, an include arrow points from the base use case to which element?", "options": ["The included use case", "The primary actor", "The extension point", "The system boundary"], "answer": 0, "why": "The base use case references the included one, so the arrow points at the included use case; in the registration example Enroll in University points to Enroll in Course (04 Elicitation Techniques Part 2 pp.24, 29, 39)."},
  {"type": "mcq", "q": "Which statement about the extend relationship is correct?", "options": ["The base use case cannot run without the extension", "The arrow points to the base use case", "The arrow points to the extension use case", "The extension always runs before the base"], "answer": 1, "why": "The extension adds optional steps at an extension point and its arrow points at the base use case, which can still run alone (04 Elicitation Techniques Part 2 pp.24, 30)."},
  {"type": "mcq", "q": "Which of these cannot be an actor in a use case?", "options": ["A hardware sensor", "Another software system", "A scheduled timer", "A module inside the system"], "answer": 3, "why": "Actors are external agents such as people, other systems, timers or hardware; internal computation is not an actor and is not shown in a use case (04 Elicitation Techniques Part 2 pp.17-18)."},
  {"type": "mcq", "q": "In INVEST, what does the E stand for?", "options": ["Efficient", "Elicited", "Estimable", "Essential"], "answer": 2, "why": "A story must be estimable, which depends on it being understood, small and on team experience (04 Elicitation Techniques Part 2 p.56)."},
  {"type": "mcq", "q": "Which use case template is written as a single paragraph on the primary scenario and some secondary ones?", "options": ["Multiple column form", "Simple column form", "Misuse form", "Narrative form"], "answer": 3, "why": "The narrative form is a paragraph on the primary scenario and some secondary ones (04 Elicitation Techniques Part 2 p.34)."},
  {"type": "mcq", "q": "Which kinds of requirements are misuse cases mainly used to analyze?", "options": ["Security and safety", "Usability and aesthetics", "Portability", "Legal and licensing"], "answer": 0, "why": "Misuse cases elicit security and safety requirements by modelling hostile misactors that threaten the system (04 Elicitation Techniques Part 2 pp.75, 80)."},
  {"type": "tf", "q": "A scenario, in UML usage, is one specific path through a use case, so a single use case can yield many scenarios.", "answer": true, "why": "A scenario is an instance of a use case for a specific actor, time and data (04 Elicitation Techniques Part 2 p.19)."},
  {"type": "tf", "q": "In a misuse case diagram, a use case mitigates a misuse case and a misuse case threatens a use case.", "answer": true, "why": "Threatens goes from misuse case to use case and mitigates goes from use case to misuse case (04 Elicitation Techniques Part 2 p.76)."},
  {"type": "open", "q": "Draw (describe) a use case diagram for a small library system in which members borrow books, a member may optionally pay a late fine, borrowing always checks the member's account, and staff are a kind of member who can also manage the catalogue.", "model": "System boundary: a rectangle named Library System. Actors outside it: Member and Staff, with Staff generalizing to Member (Staff is a Member and inherits its use cases). Use cases inside: Borrow Book, Check Account, Pay Late Fine, Manage Catalogue. Associations: Member with Borrow Book, Staff with Manage Catalogue. Borrow Book has an include (dashed open arrow) to Check Account, because the check always happens. Pay Late Fine has an extend (dashed open arrow) to Borrow Book, because it is optional and applies only when a fine exists. Include arrows point to the included use case and extend arrows to the base use case; generalization uses a solid line with a hollow triangle at the general element (04 Elicitation Techniques Part 2 pp.24, 27-31, 39)."},
  {"type": "open", "q": "Give a user story using the role-goal-benefit template, then write two acceptance criteria for it and explain why criteria are added.", "model": "Example: As a passenger, I want to search trains by train number and date so that I have the latest information about a specific train. Criteria: a past date cannot be entered, and an error message appears if the train number does not exist. Criteria are added because the story alone is too brief and vague to test, so they define input handling, outputs and when the story is done, and they help estimate effort (04 Elicitation Techniques Part 2 pp.51, 61, 64-65)."}
]
</script>
