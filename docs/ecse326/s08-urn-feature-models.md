# 8. URN overview and feature models

*Lectures 06 (URN Overview) and 07 (Feature Modeling)*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s08-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s08-concepts.html" title="Section 8 concept map" loading="lazy"></iframe>

## What URN is for

The User Requirements Notation (URN) is a graphical, semi-formal and lightweight language for modeling and analyzing requirements. It can be used during elicitation, analysis, specification and validation (06 URN Overview p.4). A URN model is meant to show business objectives and constraints, plus high-level functional requirements, to every stakeholder in one picture (p.5). URN is an ITU standard (the Z.15x series) with Canadian roots, and its place in model-driven engineering is the early phases: requirements elicitation, specification and analysis, and architecture design (pp.7-8).

URN has two sub-languages. The Goal-oriented Requirement Language (GRL) covers goals, stakeholders and alternatives. Use Case Maps (UCM) cover scenarios and causal workflows. [Section 9](s09-grl-ucm.md) covers GRL and UCM in detail. Feature models are the third kind of URN model and the subject of the second half of this page.

## Model types and how they relate

URN models come in three kinds: structural and behavioral models (Use Case Maps), intentional models (goal models) and configuration models (feature models) (06 URN Overview p.6). A commuting example uses all of them: goal models for stakeholder dependencies (p.10) and for impacts and indicators (p.11), a feature model (p.12), a workflow model (p.13) and an overview of how they link (p.14).

| Model | Main question | What it shows | Where it comes from |
|---|---|---|---|
| Context diagram | Who and what is outside, and what flows across the boundary? | The work, its external entities and information flows | Inception ([Section 2](s02-inception.md)) |
| Feature model | Which variants can the product line offer? | Commonalities, variabilities and constraints among features | Feature modeling (this section) |
| Goal model | Why do stakeholders want it, and which alternative is best? | Stakeholders, goals, solutions, impacts, indicators | GRL |
| Workflow / scenario model | When and in what order does it happen? | Causal paths, responsibilities, components | UCM |

The models answer the "W5H" questions: where, what, who, when, why and how much. GRL answers why (goals), what (tasks), who (stakeholders) and how much (indicators). UCM answers what (responsibilities), who and where (components) and when (causal scenarios). The feature model answers what configuration (p.23).

!!! exam "On the exam"
    **Likely question:** What types of models does URN offer? **Answer:** Structural and behavioral models (Use Case Maps), intentional models (goal models) and configuration models (feature models) (p.6).

The models relate as follows. A feature model is described as a special case of a goal model (p.12). Feature model analysis selects a configuration such as "Regular Bus" and an evaluation mechanism propagates it up the feature tree (p.16). The integrated view links the feature model, the goal model and the workflow model of the commuting example through URN links, with GRL variables connecting to the workflow (pp.14, 20).

```mermaid
flowchart TD
    FM["Feature model<br/>(configuration)"] -->|"special case of"| GM["Goal model (GRL)"]
    FM -->|"URN links (integrated view)"| WM["Workflow model (UCM)"]
    GM -->|"URN links (integrated view)"| WM
    FM -->|"configuration evaluated by"| EV["Feature model analysis"]
```

!!! exam "On the exam"
    **Likely question:** How do context diagrams, feature models, goal models, and workflow/scenario models differ, and how do they relate? **Answer:** They answer different questions. A context diagram shows who and what is outside the system and what flows across the boundary. A feature model shows which variants a product line offers. A goal model (GRL) shows why stakeholders want the system and which alternative serves them best. A workflow model (UCM) shows when and in what order things happen. They relate as follows: the context diagram sets the system boundary ([Section 2](s02-inception.md)), a feature model is a special case of a goal model (06 URN Overview p.12), and URN links tie the feature, goal and workflow models into one integrated view (pp.14, 20).

## Software product lines

Parnas argued that a set of programs forms a family when it pays to study the common properties first and then the special properties of each member (07 Feature Modeling p.4). Many software-intensive systems come in variants, which is the problem of variability. Software product line engineering factors out the commonalities for reuse and manages the variabilities so products can be mass-customized (p.8). Variability is the ability of a system to be efficiently extended, changed, customized or configured for a particular context.

Benefits are better product reliability, usability and consistency across products, lower production and certification costs, and shorter time to market (p.9). A printer firmware product line reported 75% lower production cost, 33% shorter development time and 96% fewer reported defects.

The main challenge is that variability is complexity: developing a family is much harder than developing one system (p.11). Scale explodes quickly. With enough optional, independent features, there can be a distinct variant for every person on Earth, and then more variants than atoms in the universe (pp.12-13). A product line also needs up-front investment. In the cost curve, the family approach is more expensive at first and breaks even at roughly three systems, after which each extra system is cheaper (p.15). Time to market behaves the same way: time is spent building common artefacts first, and later products ship faster because of reuse (p.16). Reuse in the large works best in families of related systems, so it is domain dependent (p.18).

!!! exam "On the exam"
    **Likely question:** Explain what a software product line is. **Answer:** A family of related software products that share common features and differ in managed variations, built by reusing common artefacts (07 Feature Modeling pp.4, 8).

    **Likely question:** When does it make sense to build a software product line? **Answer:** When you expect several related systems, since the up-front investment breaks even at about three systems, after which cost per system and time to market both drop (pp.15-16). It is a poor fit for a one-off system, because the benefits come only from reuse across variants.

## Feature models

A feature model records the problem-space view of a product line. During domain requirements engineering you elicit requirements, scope the product line and decide the commonalities and variabilities, usually as features. Feature models are the de facto standard for this kind of variability modeling (07 p.18). The root is the product line, the tree below it breaks the product into features, and extra constraints cut across the tree.

Feature models are **created in domain engineering and used in application engineering** (08 Lecture Exercises results p.14). Domain engineering builds the infrastructure for the whole product family. Application engineering builds one particular product (08 URN p.61), and it uses the feature model to pick that product's configuration. In the URN/SPL framework (p.79), domain engineering creates the feature model, a stakeholder goal model, a feature impact model and a feature scenario model; application engineering creates a product configuration from strategies and identifies whether it is valid.

![Feature model notation](img/feature-legend.svg)

*Feature model notation: mandatory and optional children, XOR and OR groups, and the two cross-tree constraints (Feature Modeling pp.19-20).*

The key elements (07 pp.19-20):

- **Feature:** a named rectangle; the tree is rooted at the product line.
- **Mandatory feature:** a filled circle at the child. It is selected whenever its parent is.
- **Optional feature:** a hollow circle at the child. It may be left out.
- **XOR group (alternative):** a hollow arc across the child edges. Exactly one child is chosen.
- **OR group (inclusive-or, IOR):** a filled arc across the child edges. At least one child is chosen, and several are allowed.
- **Cross-tree constraints:** dashed arrows between features that are far apart in the tree. "Implies" (also written requires) means selecting one forces the other. "Excludes" means they can never be selected together.

Two extensions exist beyond the basic notation. Cardinality-based models attach a multiplicity [n,m] to a parent, limiting how many sub-features a product may include (lower bound n, upper bound m). Feature attributes attach extra information such as cost or memory use, usually tied to non-functional requirements (p.27).

!!! exam "On the exam"
    **Likely question:** What are the key concepts and elements of feature models? **Answer:** Features arranged in a tree under a root, mandatory and optional relationships, XOR and OR groups, and cross-tree constraints (requires/implies and excludes). Cardinalities and attributes are extensions (07 Feature Modeling pp.19-20, 27).

### Relationships describe products, not run-time behaviour

**Worked example: which situation does each model specify?** Take four tiny models. Each has root System with children Action A and Action B, and only the relationship changes. Match them against six situations (07 Lecture Exercises results p.2):

1. System performs action A on Tuesdays and action B on Wednesdays.
2. System where the user selects either action A or action B.
3. One group of systems performs action A and another group performs action B.
4. One group performs A, another performs B, and a third group performs A and B.
5. One group performs A, another performs B, and a third group performs neither.
6. System that adapts itself automatically to perform either A or B, but never both at the same time.

| Relationship of A and B | Products in the family | Situation it specifies |
|---|---|---|
| XOR group | {A}, {B} | 3: one group of systems does A, another does B. Also 6 if A and B are read as run-time "modes" |
| OR group | {A}, {B}, {A, B} | 4: one group does A, one B, one both |
| Both mandatory | {A, B} | 1 (A on Tuesdays, B on Wednesdays) and 2 (the user picks A or B). Also 6 if read as "shipped" |
| Both optional | {}, {A}, {B}, {A, B} | 5: one group does A, one B, one neither |

The lesson: XOR, OR, mandatory and optional say which products exist in the family. They say nothing about when a product uses a feature. A system that runs A on Tuesdays and B on Wednesdays, or lets the user choose, must ship with both, so both are mandatory. Situation 6, a system that switches between A and B by itself, has two answers: mandatory if you ask what is shipped, XOR if A and B are modes. Situations 1 and 2 also fit the OR and optional models in part, because those families include the product {A, B}, and only that product could behave that way.

### Running example: order processing

The running example is an order processing product line (p.20).

![Order processing feature model](img/feature-example.svg)

*The OrderProcessing feature model with its two cross-tree constraints (Feature Modeling p.20).*

OrderProcessing has two mandatory children, Transaction and Fulfillment, and two optional ones, Approval and Basket. Transaction has mandatory Payment, Tax and Invoice, and optional ShipmentCost. Payment is an OR group of PayByBill, PayOnDelivery, CreditCard and FrequentFlyer. Invoice is an XOR group of Online and Printed. Fulfillment is an XOR group of Shipping and ElectronicDelivery. Shipping has optional PackageTrackingNo and mandatory PackageSlip. Two constraints apply: ElectronicDelivery excludes ShipmentCost, and ElectronicDelivery implies Online.

### Worked model: personal flotation devices

Personal flotation devices (PFDs) range from inflatable airline life vests to foam pool noodles. A first feature model describes their hardware (07 Lecture Exercises results p.3). In the diagram below an edge label says whether the child is mandatory or optional, "(XOR group)" or "(OR group)" on a parent marks its unlabelled children as a group, and dashed arrows are cross-tree constraints.

```mermaid
flowchart TD
    PFD["PFD"] -->|optional| FO["Foldable"]
    PFD -->|mandatory| BD["Buoyancy Device"]
    PFD -->|optional| ST["Strap"]
    PFD -->|optional| IS["Inflation System<br/>(OR group)"]
    PFD -->|optional| AM["Alert Mechanism<br/>(OR group)"]
    PFD -->|mandatory| IN["Instructions"]
    BD -->|mandatory| MA["Material<br/>(XOR group)"]
    BD -->|optional| WE["Wearable"]
    BD -->|mandatory| CA["Capacity<br/>(XOR group)"]
    MA --> AF["Air Filled"]
    MA --> FM["Foam"]
    CA --> AD["Adult"]
    CA --> CH["Child"]
    IS --> IT["Inflator Tube"]
    IS --> IC["Inflator Cord"]
    AM --> LI["Light"]
    AM --> WH["Whistle"]
    AF -.->|requires| IS
    FM -.->|excludes| IS
    WE -.->|requires| ST
```

Every PFD has a buoyancy device with a material and a capacity, and comes with instructions; everything else varies. The constraints do the real modeling work: an air-filled device needs an inflation system and a foam one cannot have one, so the one model admits both a pool noodle (Foam, no inflation system) and an airline vest (Air Filled with an inflator cord).

A second version describes functionality instead of hardware (p.4). Float with PFD is the only mandatory child. Demo PFD, Deflate PFD, Tighten Strap, Inflation System, Alert Mechanism and Lift with PFD are optional. Inflation System is an OR group of Inflate with Tube and Pull Inflator Cord, and Alert Mechanism an OR group of Flash Light and Blow Whistle. It adds one constraint: Deflate PFD requires Inflation System. A combined version (p.5) puts three mandatory groupings under the root: Setup & Demonstration (optional Demo PFD, mandatory Instructions), Emergency (mandatory Float with PFD, which has the mandatory Buoyancy Device subtree; optional Tighten Strap and Inflation System) and Rescue (optional Deflate PFD, Alert Mechanism and Lift with PFD). Foldable becomes a mandatory child of Air Filled, and all four constraints are kept. The hardware leaves under the functions (Strap, Inflator Tube, Inflator Cord, Light, Whistle) are possibly not needed in this version.

### Features, Use Case Maps and use cases

A feature is refined into scenarios at two levels of formality (07 Lecture Exercises results p.6). A Use Case Map is a semi-formal notation, the more formal option. A use case is structured text, the less formal option. In the PFD example, the Setup & Demonstration feature is refined into the crew's setup UCM (inspect PFD, keep, replace or add it, then demo with a PFD or play the safety video) and into a textual use case for the same behaviour. [Section 9](s09-grl-ucm.md) draws that UCM. Note that **not all features are functional**. Hardware features such as Material or Buoyancy Device have no scenario to refine, so only part of a feature model maps to UCMs and use cases.

## Configurations

A configuration is a feature selection. It specifies one member of the product line by selecting or deselecting features, usually top down, while obeying the model's constraints (07 p.21). Two separate properties are checked:

| Property | Meaning |
|---|---|
| Valid | No rule of the model is broken: mandatory children come with their parent, XOR groups have at most one selection, OR groups have at least one if the parent is chosen, and requires/excludes constraints hold |
| Complete | Every decision has been made, so no feature is left undecided |

The two are independent, and all four combinations occur (pp.21-24). Selection does not have to start at the root. If you pick a child first, its parent must also be selected, which in turn forces the parent's mandatory children and so on (p.25). A feature model can also be translated into a propositional formula and checked with a SAT solver. Examples are "Fulfillment implies Shipping or ElectronicDelivery", "ShipmentCost implies not ElectronicDelivery" and "ElectronicDelivery implies not ShipmentCost" (p.26).

### Worked checks against the order processing model

1. **Valid and complete (p.22).** OrderProcessing, Transaction, Payment, PayByBill, PayOnDelivery, Tax, Invoice, Online, Fulfillment and ElectronicDelivery. Mandatory features are present, the OR group Payment has two members, the Invoice XOR has exactly one (Online), the Fulfillment XOR has exactly one (ElectronicDelivery), ShipmentCost is not selected so the excludes holds, and Online is selected so the implies holds. Optional features not chosen are decided as absent.
2. **Valid but incomplete (p.21).** Select only the root, Transaction, Payment, Tax, Invoice and Fulfillment, leaving the groups undecided. Nothing is broken yet, but Payment, Invoice and Fulfillment still need a member.
3. **Invalid and incomplete (p.23).** The same selection with ShipmentCost and ElectronicDelivery both chosen breaks the excludes constraint. Without Online it also breaks the implies constraint. Invoice still has no member.
4. **Invalid but complete (p.24).** Every decision is made, but both Online and Printed are chosen, which breaks the XOR group.

A quick method for any exam question: list each mandatory child, then each group (XOR needs exactly one, OR needs at least one), then each cross-tree constraint, and finally check that no feature is unresolved.

!!! exam "On the exam"
    **Likely questions:** What is a configuration? What is a valid configuration? What is a complete configuration? **Answer:** A configuration is a selection of features for one product. It is valid if it respects every constraint of the feature model, and complete if every feature has been decided (07 Feature Modeling pp.21-24). A configuration can be valid but incomplete, valid and complete, invalid and incomplete, or invalid but complete.

## Feature models in URN

### Representation as a goal model

A feature model is essentially an AND/OR tree with extra links and constraints, and a GRL model is an AND/OR graph. URN therefore represents a feature model as a special case of a goal model (08 URN p.61; 08 Lecture Exercises results p.18). Features become GRL tasks, drawn as hexagons (pp.63-64). Each feature-model link maps to a GRL construct:

| Feature model | URN (GRL) representation | How it evaluates |
|---|---|---|
| Mandatory and optional links | Contributions, with values set automatically | Mandatory links only: equal shares that sum to 100, such as 33, 33 and 34, so the parent reaches 100 only if all children are selected (p.67). Optional links only: each is 100, so any one child fully satisfies the parent. Mixed: only the mandatory links count (p.68) |
| XOR and IOR (OR) groups | Decompositions | As for GRL decompositions; a selected parent is valid only if at most one (XOR) or at least one (OR) child is selected (p.66) |
| Includes (requires) and excludes | OCL constraints | jUCMNav checks them and reports a violation as an error, such as "Alternative Alarm System conflicts with Take own car" (p.74) |

### Configurations as GRL strategies

A configuration is expressed as a GRL strategy: a selected feature gets satisfaction value **100** and a feature that is not selected gets **0** (08 Lecture Exercises results p.19; 08 URN p.66). The evaluation then propagates the values up the tree. The configuration is **valid if the root reaches 100 and the tool raises no warnings** (p.66). Both conditions matter, as the commuting feature model shows.

```mermaid
flowchart TD
    C{{"Commuting"}} -->|mandatory| T{{"Transportation<br/>(XOR group)"}}
    C -->|optional| A{{"Alarm System"}}
    C -->|mandatory| O{{"Office Access<br/>(OR group)"}}
    T --> RB{{"Regular Bus"}}
    T --> EB{{"Express Bus"}}
    T --> OC{{"Take own car"}}
    T --> HR{{"Hitch a ride"}}
    A -->|optional| AA{{"Alternative Alarm System"}}
    O --> EL{{"Elevator"}}
    O --> STA{{"Stairs"}}
```

*The commuting feature model as URN draws it, features as tasks (08 URN p.64).*

| Strategy (selected = 100) | Root | Warnings | Valid? |
|---|---|---|---|
| Regular Bus only, automatic selection of mandatory features off (p.69) | 50: Transportation gives 100 x 50 / 100, Office Access gives 0 | Mandatory child not selected | No |
| Regular Bus, Elevator, Stairs (p.70) | 100; Transportation and Office Access are selected automatically | None | Yes |
| Take own car, Alarm System, Stairs (p.71) | 100 | None | Yes |
| Regular Bus, Express Bus, Elevator, Stairs (p.72) | 100 | XOR group needs exactly one selected child | No |
| Regular Bus only, automatic selection on (p.73) | 100 | OR group Office Access needs at least one selected child | No |

The last two rows are the trap: the root shows 100, but the configuration is still invalid because of the warning.

### Choosing between valid configurations

Validity says a product can exist; it does not say which product is better. To compare two valid configurations, model the **impact of the features on stakeholder goals**. Evaluating each configuration then shows the trade-offs among the stakeholders (08 Lecture Exercises results p.20). In the Via Verde example, a feature impact model links features to the stakeholders' softgoals with contribution values (08 URN p.83). The two detection features compare like this:

| Softgoal | Vehicle Arrival Detection with Sensors | Press Button |
|---|---|---|
| Reduce procurement cost | -10 | -5 |
| Increase throughput | 25 | -50 |
| Increase convenience | 75 | -10 |

Sensors cost slightly more to procure but help throughput and convenience, while Press Button hurts both. The impact on high-level goals is evaluated at the same time and with the same infrastructure as the validity check (p.84). So one strategy answers both questions: is the configuration valid, and how well does it serve each stakeholder? [Section 9](s09-grl-ucm.md) gives the GRL propagation rules used for the second question.

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "In the course notation, what marks an optional child feature?", "options": ["A filled circle at the child", "A hollow circle at the child", "A filled arc across the edges", "A dashed arrow to the parent"], "answer": 1, "why": "A hollow circle means optional; a filled circle means mandatory (07 Feature Modeling pp.19-20)."},
  {"type": "mcq", "q": "A parent has children drawn with a filled arc across their edges. Which selections are allowed?", "options": ["No children at all", "All children, never fewer", "Exactly one child", "Any non-empty subset of the children"], "answer": 3, "why": "A filled arc is an OR (inclusive-or) group, so at least one child is chosen and several may be (07 Feature Modeling p.20)."},
  {"type": "mcq", "q": "Roughly how many systems does the lecture cite as the break-even point for a software product line?", "options": ["One hundred", "One", "Three", "Ten"], "answer": 2, "why": "Up-front investment pays off at approximately three systems (07 Feature Modeling p.15)."},
  {"type": "tf", "q": "A configuration that selects both Online and Printed in the Invoice XOR group can still be complete.", "answer": true, "why": "It is invalid because the XOR is broken, but complete because every feature has been decided (07 Feature Modeling p.24)."},
  {"type": "tf", "q": "In the order processing model, selecting ElectronicDelivery together with ShipmentCost gives a valid configuration.", "answer": false, "why": "ElectronicDelivery excludes ShipmentCost (07 Feature Modeling pp.20, 23)."},
  {"type": "mcq", "q": "Which question does a UCM workflow model mainly answer, as opposed to a goal model?", "options": ["Why stakeholders want the system", "When things happen in causal sequence", "Which features exist", "Who the external entities are"], "answer": 1, "why": "UCM covers responsibilities, components and causal scenarios (when), while GRL answers why (06 URN Overview p.23)."},
  {"type": "mcq", "q": "In the PFD functionality model, which constraint is added to the three hardware-model constraints?", "options": ["Deflate PFD requires Inflation System", "Lift with PFD excludes Inflation System", "Tighten Strap requires Wearable", "Float with PFD excludes Deflate PFD"], "answer": 0, "why": "The functionality model adds that Deflate PFD requires Inflation System (07 Lecture Exercises results pp.4-5)."},
  {"type": "open", "q": "A small product line for a coffee machine has a mandatory Brew function, a mandatory Size choice (Small or Large, only one), optional Milk, and a mandatory Drink group where Espresso, Americano and Latte may be combined. Latte requires Milk. Sketch the feature model, then say whether the selection CoffeeMachine, Brew, Size, Large, Drink, Espresso, Latte is valid and complete, assuming every feature not listed is decided as absent.", "model": "Root CoffeeMachine with mandatory Brew and mandatory Size (XOR: Small, Large), optional Milk, and mandatory Drink (OR: Espresso, Americano, Latte); cross-tree constraint Latte requires Milk. The selection is complete, since every unlisted feature is decided as absent, but it is invalid: Latte is chosen without Milk, which breaks the requires constraint (07 Feature Modeling pp.19-24)."}
]
</script>
