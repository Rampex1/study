# 2. Inception

*Lecture 02 — Inception*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s02-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s02-concepts.html" title="Section 2 concept map" loading="lazy"></iframe>

## Purpose of inception

Inception is the early investigation of a problem before development starts. The goal is to understand the problem well enough to form a justified opinion on whether the system is worth building, and whether deeper exploration is worth paying for (02 Inception pp.4, 30). The activities are:

- Find the root cause of the problem.
- Identify stakeholders and their needs or problems.
- Identify the solution boundary.
- Use the business requirements gathered from stakeholders as input.

The results are a **product vision** and a **project scope**.

```mermaid
flowchart TD
    BR["Business requirements"] --> RC["Root causes"]
    RC --> PS["Problem statement"]
    PS --> V["Product vision"]
    V --> S["Project scope (in / out)"]
    S --> VS["Vision and scope document"]
```

## Business requirements

The business requirements describe why the project exists (02 Inception p.5). They have three parts:

| Part | Content | Example |
|---|---|---|
| Business opportunity | The market opportunity, competing products, the business problem and the advantage of the proposed solution | Exploit the poor security record of a competing product |
| Business objectives and success criteria | Measurable benefits and how success will be judged | Positive cash flow within 6 months; 50% or more of the market |
| Business risks | Major risks of building the product, and of not building it | Competition, timing, user acceptance, implementation issues |

They keep all participants working for the same reasons and help stakeholders agree. User, system and software requirements must align with them, and a requirement that does not help reach a business objective should be left out (p.6).

## Root-cause analysis

There is often a problem behind the problem. Root-cause analysis recursively asks which factors contribute to the problem (02 Inception p.7). Example: for an unprofitable e-commerce site, the cause might be poor site design, bad pricing, poor after-sale customer management, or several of these.

- Root causes do not all have the same impact, and some are not worth fixing yet (p.8).
- Relative impact can be estimated with a Pareto bar chart, whose rule of thumb is that about 20% of the causes produce 80% of the problems (p.8).
- A problem statement is then written for the root cause judged worth solving with a computer solution (p.8).

## Problem statement

The template has four slots (02 Inception p.9):

1. The problem of ... (what the problem is)
2. affects ... (the stakeholders)
3. the impact of which is ... (consequences)
4. A successful solution would be ... (key benefits)

**Example: restaurant management application.** Inefficient running of the restaurant affects customers, the impact is lower service levels and food quality, and a successful solution gives waiting and kitchen staff current information on orders and inventory (p.9).

**Worked example: a road-closure forecasting app that lets the general public subscribe to warning messages** (02 Lecture Exercises p.2). The problem of drivers and commuters lacking advance notice of upcoming road closures affects the general public relying on road access, the impact of which is unexpected delays, wasted travel time, missed appointments and inefficient rerouting. A successful solution would be a system that forecasts and communicates road closures ahead of time, allowing users to plan alternate routes and avoid disruptions.

## Vision and scope

- **Product vision:** what the product is about and what it might eventually become. It aligns all stakeholders in one direction (02 Inception p.12).
- **Project scope:** the part of the long-term vision that the current project covers. It draws the line between in and out for each release (p.12).
- In agile projects, scope creep is handled by keeping prioritized requirements in a backlog and allocating a few to each release (p.12).

| | Vision | Scope | Requirements |
|---|---|---|---|
| Applies to | Possibly many projects | One project | What is needed to meet business objectives |
| Concern | Customer and enterprise views | The project manager | The product's needed behaviour |
| Rate of change | Slow, over years | More dynamic | Many rapid changes |

(p.16)

### Vision statement template

The template follows Geoffrey Moore (02 Inception p.13):

- For [target customer]
- who [need or opportunity]
- the [product name]
- is [product category]
- that [key benefit or compelling reason to use it]
- Unlike [primary alternative, current system or process],
- our product [primary differentiation].

Two filled-in examples (pp.14-15):

- **Chemical Tracking System:** For scientists who need to request containers of chemicals, the Chemical Tracking System is an information system that will provide a single point of access to the chemical stockroom and vendors. It will store the location of every container, the quantity remaining and the full history of each container's location and usage. It will save the company 25% on chemical costs in the first year by using chemicals already in the company, disposing of fewer partly used or expired containers, and using one standard purchasing process. Unlike the current manual ordering processes, our product will generate all reports required by government regulations on chemical usage, storage and disposal.
- **CRM-Innovator:** For a mid-sized company's marketing and sales departments who need basic CRM functionality, the CRM-Innovator is a Web-based service that provides sales tracking, lead generation and sales representative support features that improve customer relationships at critical touch points. Unlike other services or package software products, our product provides very capable services at a moderate cost.

### Scope as boundary

Scope is the product's purpose and the system's boundaries. It tells you how much work the system does and how much is left to interacting systems, and it feeds cost and time estimates (02 Inception p.25). The approach is to list everything the system might do, then exclude as much as possible to cut complexity, or widen the goals if the problem is too simple. Example, a university registration system: from a wide list of course browser, room allocation, registration, exam schedule and payment, the reduced scope keeps course browser, registration and payment, while room allocation and exam schedule are left to other systems or a later stage (p.25).

```mermaid
flowchart LR
    P["Problem statement"] --> V["Vision statement"]
    V --> S["Scope"]
    S --> IN["In scope (this release)"]
    S --> OUT["Out of scope (other systems / later)"]
```

## Project viability

Viability asks whether the project is worth doing. Two tools help answer it.

### Lean Business Model Canvas

A one-page template for summarizing a business model (02 Inception p.17). Its boxes split into a product side and a market side:

| Box | What goes in it |
|---|---|
| Problem | Top 3 problems |
| Solution | Top 3 features |
| Key metrics | Key activities you measure |
| Unique value proposition | A single, clear, compelling message that states why you are different and worth paying attention to |
| Unfair advantage | Something that can't easily be copied or bought |
| Channels | Path to customers |
| Customer segments | Target customers |
| Cost structure | Customer acquisition costs, distribution costs, hosting, people |
| Revenue streams | Revenue model, lifetime value, revenue, gross margin |

Problem, solution, key metrics and cost structure sit on the product side; unfair advantage, channels, customer segments and revenue streams on the market side, with the value proposition in the middle.

### Product business model and value exchange

- Matching product properties to stakeholder desires is the core of economics: supply against demand, with endless desires and finite resources (02 Inception p.18).
- Every product has a business model, a conceptual model of how the product creates value for the user, how that value is delivered, and how the provider captures value from it (p.18).
- Product requirements must align with the business model (p.18).

| Step | Music streaming example (p.19) |
|---|---|
| Value creation | Music streams, podcasts, recommendations |
| Value delivery | Content delivery network, user devices |
| Value capture | Ad fees, subscription fees, user data |

From that model come requirements on streaming speed, data formats, sampling rate and recommendation algorithms (p.19).

Terminology (p.20): value means desirability; requirements are product properties that support stakeholder goals; a goal is a desire the stakeholder will sacrifice something for, which makes an economic exchange possible.

The e3value notation models requirements from value exchanges: a value network of participants, value objects, exchanges, and goals. A business value interface can be described as use cases and is the basis for a data model, APIs and coordination protocols (pp.21-22). Different audiences want different views: who participates and which services for architects, investment, expenses, revenues, market size and payback period for decision makers (p.23).

**Worked example: business model of GitHub for distributed development** (02 Lecture Exercises p.3). Participants: developer, enterprise, GitHub, IDE providers, cloud infrastructure providers. Developer goal: develop a high-quality product quickly and cheaply. Value exchanges, for example developer and GitHub: GitHub gives project management functions and proof of subscription; the developer gives a subscription and money.

## Context diagram

A context diagram is a graphic of the boundary between the **work** and its **external entities**, and the information flows between them (02 Inception p.26).

- The work is some mix of software, hardware and human components.
- External entities are users or interacting systems.
- The boundary separates the system from its environment, and defining it clearly is extremely important. Moving it changes what must be built, and stakeholders who assume different boundaries end up talking about different systems (p.26).

!!! exam "On the exam"
    **Likely question:** What are context diagrams? **Answer:** A context diagram shows the boundary between the work (the system, some mix of software, hardware and people) and its external entities (users or interacting systems), plus the labelled information flows crossing that boundary (02 Inception p.26). It is one of the course's key models, and you should be able to draw one (Review pp.4, 13).

### Worked example: hurricane forecasting

The system is a hurricane forecasting application that lets researchers run simulations and lets the general public subscribe to warning messages (02 Lecture Exercises p.4).

```mermaid
flowchart LR
    SAT["Satellite System"]
    NHC["National Hurricane Center"]
    SENS["Sensors"]
    GPS["GPS System"]
    SIM["Advanced Simulator"]
    RES["Researcher"]
    PUB["General Public"]
    APP(("HF Application"))
    SAT -->|"Image"| APP
    APP -->|"Location / area"| SAT
    NHC -->|"Warnings"| APP
    APP -->|"Location / area"| NHC
    SENS -->|"Raw sensor data"| APP
    APP -->|"Sensor calibration"| SENS
    GPS -->|"GeoJSON"| APP
    APP -->|"Aggregated sensor data"| SIM
    SIM -->|"Simulation data"| APP
    APP -->|"Visualization of simulation data"| RES
    RES -->|"Query"| APP
    PUB -->|"Subscription"| APP
    APP -->|"Warning message (SMS)"| PUB
```

Points to take from it (p.4):

- Showing the Advanced Simulator as an external entity clarifies the scope: building a simulator is not part of the application.
- Naming the public-facing entity "SMS" is only right if the team has made a well-informed decision to deliver warnings by SMS. Otherwise, name the entity by role: General Public.
- All users must be reflected in the diagram, directly or indirectly, with the description clarifying how.

### Worked example: restaurant management

The same pattern for a restaurant management (RM) application (02 Inception p.27):

```mermaid
flowchart LR
    PAY["Payment System"]
    INV["Inventory Management System"]
    OWN["Franchise Owner"]
    CUS["Customer"]
    COOK["Cook"]
    WAIT["Waiter"]
    TAX["Revenue Canada"]
    APP(("RM Application"))
    APP -->|"Payment information"| PAY
    PAY -->|"Authorization"| APP
    APP -->|"Order / recipe information"| INV
    INV -->|"Inventory status"| APP
    APP -->|"Daily sales reports"| OWN
    OWN -->|"Pricing information"| APP
    CUS -->|"Order data"| APP
    APP -->|"Order confirmation, receipt"| CUS
    APP -->|"Pending orders"| COOK
    COOK -->|"Updated order"| APP
    APP -->|"Task"| WAIT
    WAIT -->|"Updated order"| APP
    APP -->|"Tax report"| TAX
    TAX -->|"Acknowledgement"| APP
```

### How to draw one

1. Put the system (the work) in a single central node and do not show internals.
2. List every user role and every interacting system. Each becomes an external entity around the node.
3. Draw an arrow for each information flow between the system and an entity, with the arrowhead showing direction.
4. Label every arrow with the data that moves (for example "Query" or "Warning message"), not with actions or technology.
5. Use separate arrows when data flows both ways, and name each one.
6. Check that no entity talks to another entity through the diagram, and that every stakeholder who uses the system appears somewhere.
7. Reconsider the boundary: anything you decide the system will not build, such as the simulator above, becomes an external entity.

## Vision and scope document

The document gathers (02 Inception p.29):

- Business requirements.
- The vision of the solution, including major features and dependencies.
- Scope and limitations, for the initial and later releases.
- Business context, including priorities and operating environment.
- Risks.

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "In the problem statement template, which slot comes right after 'affects'?", "options": ["The impact of which is", "A successful solution would be", "Unlike", "The root cause is"], "answer": 0, "why": "The template runs: the problem of, affects, the impact of which is, a successful solution would be (02 Inception p.9)."},
  {"type": "mcq", "q": "Which statement best describes a context diagram?", "options": ["The classes and methods inside the system", "The boundary between the work and external entities plus the information flows between them", "A list of all functional requirements", "A schedule of releases"], "answer": 1, "why": "It shows the work, external entities (users or interacting systems) and the information flows across the boundary (02 Inception p.26)."},
  {"type": "mcq", "q": "A Pareto chart is used in root-cause analysis to do what?", "options": ["Schedule the project", "Estimate the relative impact of root causes", "Draw the system boundary", "Compute payback period"], "answer": 1, "why": "It estimates relative impact, following the idea that about 20% of causes produce 80% of problems (02 Inception p.8)."},
  {"type": "mcq", "q": "How does the product vision differ from the project scope?", "options": ["The vision changes often and covers one project; the scope is stable and spans many projects", "The vision is set per release; the scope is fixed once for the whole product", "The vision evolves slowly and can span many projects; the scope is tied to one project and changes more often", "The vision lists the features; the scope lists the business objectives"], "answer": 2, "why": "Vision evolves slowly over years and may span projects; scope is project specific and more dynamic (02 Inception p.16)."},
  {"type": "tf", "q": "In a context diagram, the work may include hardware and human components as well as software.", "answer": true, "why": "The work is some combination of software, hardware and human components (02 Inception p.26)."},
  {"type": "tf", "q": "Requirements that do not help achieve the business objectives should still be included for completeness.", "answer": false, "why": "Requirements that do not help achieve business objectives should not be included (02 Inception p.6)."},
  {"type": "tf", "q": "A product business model describes how the product creates value for the user, how the value is delivered, and how the provider captures value.", "answer": true, "why": "These are the three parts of the business model, and product requirements must align with it (02 Inception p.18)."},
  {"type": "mcq", "q": "In the music streaming example, ad fees and subscription fees are examples of what?", "options": ["Value creation", "Value delivery", "Value capture", "Business risk"], "answer": 2, "why": "Ad fees, subscription fees and data are how the provider captures value (02 Inception p.19)."},
  {"type": "open", "q": "Draw or describe a context diagram for a restaurant management application. List the external entities and the labelled data flows.", "model": "The RM Application is one central node. External entities include a payment system, an inventory management system, a franchise owner, a customer, a cook, a waiter and the Canadian tax authority. Example flows: the customer sends order data and receives an order confirmation or receipt; the cook receives pending orders and returns an updated order; the waiter receives updated tasks; the payment system receives payment information and returns an authorization status; the inventory system exchanges order or recipe information and inventory status; the owner receives daily sales reports; tax information goes to the tax authority. Every flow is labelled with data and has a direction, and no internals of the system are shown (02 Inception pp.26-27)."},
  {"type": "open", "q": "Why is the system boundary important, and what happens when stakeholders disagree about it? Use the hurricane simulator as an example.", "model": "The boundary separates the work from its environment. Moving it changes what must be built, and stakeholders who assume different boundaries refer to different systems, a common source of conflict (02 Inception p.26). In the hurricane example, showing the Simulator as an external entity makes it explicit that building a simulator is not part of the application (02 Lecture Exercises p.4)."}
]
</script>
