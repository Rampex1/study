# 8. URN overview and feature models

*Lectures 06 (URN Overview) and 07 (Feature Modeling)*

## What URN is for

The User Requirements Notation (URN) is a graphical, semi-formal and lightweight language for modeling and analyzing requirements. It can be used during elicitation, analysis, specification and validation (06 URN Overview p.4). A URN model is meant to show business objectives and constraints, plus high-level functional requirements, to every stakeholder in one picture (p.5). URN is an ITU standard (the Z.15x series) with Canadian roots, and its place in model-driven engineering is the early phases: requirements elicitation, specification and analysis, and architecture design (pp.7-8).

URN has two sub-languages. The Goal-oriented Requirement Language (GRL) covers goals, stakeholders and alternatives. Use Case Maps (UCM) cover scenarios and causal workflows. [Section 9](s09-grl-ucm.md) covers GRL and UCM in detail. Feature models are the third kind of URN model and the subject of the second half of this page.

## Model types and how they relate

The overview deck groups URN models into three kinds on its "Types of Models in URN" slide: structural and behavioral models (illustrated with a Use Case Map), intentional models (a goal model) and configuration models (a feature model) (06 URN Overview p.6). The commuting example then walks through goal models (stakeholder dependencies on p.10, impacts and indicators on p.11), a feature model (p.12), a workflow model (p.13) and an overview of how they link (p.14).

| Model | Main question | What it shows | Where it comes from |
|---|---|---|---|
| Context diagram | Who and what is outside, and what flows across the boundary? | The work, its external entities and information flows | Inception ([Section 2](s02-inception.md)); listed in Review p.18 |
| Feature model | Which variants can the product line offer? | Commonalities, variabilities and constraints among features | Feature modeling (this section) |
| Goal model | Why do stakeholders want it, and which alternative is best? | Stakeholders, goals, solutions, impacts, indicators | GRL |
| Workflow / scenario model | When and in what order does it happen? | Causal paths, responsibilities, components | UCM |

The slides frame the models with the "W5H" questions: where, what, who, when, why and how much. GRL answers why (goals), what (tasks), who (stakeholders) and how much (indicators). UCM answers what (responsibilities), who and where (components) and when (causal scenarios). The feature model answers what configuration (p.23).

!!! exam "On the exam"
    The deck's typology (p.6): structural and behavioral models (UCM), intentional models (goal models) and configuration models (feature models).

The deck states these relationships. A feature model is described as a special case of a goal model (p.12). Feature model analysis selects a configuration such as "Regular Bus" and an evaluation mechanism propagates it up the feature tree (p.16). The integrated view links the feature model, the goal model and the workflow model of the commuting example through URN links, with GRL variables connecting to the workflow (pp.14, 20).

```mermaid
flowchart TD
    FM["Feature model<br/>(configuration)"] -->|"special case of"| GM["Goal model (GRL)"]
    FM -->|"URN links (integrated view)"| WM["Workflow model (UCM)"]
    GM -->|"URN links (integrated view)"| WM
    FM -->|"configuration evaluated by"| EV["Feature model analysis"]
```

!!! exam "On the exam"
    "How do context diagrams, feature models, goal models, and workflow/scenario models relate to each other?" is a Review study question (Review p.18). The context diagram sets the system boundary ([Section 2](s02-inception.md)). A feature model is a special case of a goal model (06 URN Overview p.12), and the integrated view links feature, goal and workflow models (pp.14, 20). The Review also lists "differences between these models" and "their relationships" as key topics (Review p.4); the table above is the difference, the diagram the relationship.

## Software product lines

Parnas argued that a set of programs forms a family when it pays to study the common properties first and then the special properties of each member (07 Feature Modeling p.4). Many software-intensive systems come in variants, which is the problem of variability. Software product line engineering factors out the commonalities for reuse and manages the variabilities so products can be mass-customized (p.8). Variability is the ability of a system to be efficiently extended, changed, customized or configured for a particular context.

Benefits listed in the lecture are better product reliability, usability and consistency across products, lower production and certification costs, and shorter time to market (p.9). The printer firmware example reports 75% lower production cost, 33% shorter development time and 96% fewer reported defects.

The main challenge is that variability is complexity: developing a family is much harder than developing one system (p.11). Scale explodes quickly. With enough optional, independent features, there can be a distinct variant for every person on Earth, and then more variants than atoms in the universe (pp.12-13). A product line also needs up-front investment. In the cost curve, the family approach is more expensive at first and breaks even at roughly three systems, after which each extra system is cheaper (p.15). Time to market behaves the same way: time is spent building common artefacts first, and later products ship faster because of reuse (p.16). Reuse in the large works best in families of related systems, so it is domain dependent (p.18).

!!! exam "On the exam"
    "Explain what a software product line is" (Review p.17): a family of related software products that share common features and differ in managed variations, built by reusing common artefacts (07 Feature Modeling pp.4, 8). "When does it make sense to build a software product line?" (Review p.17): when you expect several related systems, since the up-front investment breaks even at about three systems, after which cost per system and time to market both drop (pp.15-16). It is a poor fit for a one-off system, because the benefits come only from reuse across variants.

## Feature models

A feature model records the problem-space view of a product line. During domain requirements engineering you elicit requirements, scope the product line and decide the commonalities and variabilities, usually as features. Feature models are the de facto standard for this kind of variability modeling (07 p.18). The root is the product line, the tree below it breaks the product into features, and extra constraints cut across the tree.

![Feature model notation](img/feature-legend.svg)

*The course's feature model notation: mandatory and optional children, XOR and OR groups, and the two cross-tree constraints (Feature Modeling pp.19-20).*

The key elements (07 pp.19-20):

- **Feature:** a named rectangle; the tree is rooted at the product line.
- **Mandatory feature:** a filled circle at the child. It is selected whenever its parent is.
- **Optional feature:** a hollow circle at the child. It may be left out.
- **XOR group (alternative):** a hollow arc across the child edges. Exactly one child is chosen.
- **OR group (inclusive-or, IOR):** a filled arc across the child edges. At least one child is chosen, and several are allowed.
- **Cross-tree constraints:** dashed arrows between features that are far apart in the tree. "Implies" (also written requires) means selecting one forces the other. "Excludes" means they can never be selected together.

Two extensions exist beyond the basic notation. Cardinality-based models attach a multiplicity [n,m] to a parent, limiting how many sub-features a product may include (lower bound n, upper bound m). Feature attributes attach extra information such as cost or memory use, usually tied to non-functional requirements (p.27). The slides give no drawing notation for either.

!!! exam "On the exam"
    "What are the key concepts of feature models?" and "What are the key elements in feature models?" are Review study questions (Review p.17). Name features arranged in a tree under a root, mandatory and optional relationships, XOR and OR groups, and cross-tree constraints (requires/implies and excludes). Cardinalities and attributes are extensions (07 Feature Modeling pp.19-20, 27).

### The course example

The lecture's running example is an order processing product line (p.20).

![Order processing feature model](img/feature-example.svg)

*The OrderProcessing feature model with its two cross-tree constraints, redrawn from Feature Modeling p.20.*

OrderProcessing has two mandatory children, Transaction and Fulfillment, and two optional ones, Approval and Basket. Transaction has mandatory Payment, Tax and Invoice, and optional ShipmentCost. Payment is an OR group of PayByBill, PayOnDelivery, CreditCard and FrequentFlyer. Invoice is an XOR group of Online and Printed. Fulfillment is an XOR group of Shipping and ElectronicDelivery. Shipping has optional PackageTrackingNo and mandatory PackageSlip. Two constraints apply: ElectronicDelivery excludes ShipmentCost, and ElectronicDelivery implies Online.

A second example, from Exercise 07, is a personal flotation device (PFD). The PFD root has Foldable, Buoyancy Device, Strap, Inflation System, Alert Mechanism and Instructions. Buoyancy Device has Material (Air Filled or Foam, XOR), Wearable and Capacity (Adult or Child, XOR). Inflation System (Inflator Tube, Inflator Cord) and Alert Mechanism (Light, Whistle) are OR groups. The constraints are: Air Filled requires Inflation System, Foam excludes Inflation System, and Wearable requires Strap (07 Lecture Exercises results p.3). A second version describes functionality instead of hardware: Demo PFD, Float with PFD, Deflate PFD, Tighten Strap, Inflation System (Inflate with Tube, Pull Inflator Cord), Alert Mechanism (Flash Light, Blow Whistle) and Lift with PFD, with the added constraint that Deflate PFD requires Inflation System (p.4). A combined version groups features under Setup & Demonstration, Emergency and Rescue, and keeps all four constraints (p.5).

## Configurations

A configuration is a feature selection. It specifies one member of the product line by selecting or deselecting features, usually top down, while obeying the model's constraints (07 p.21). Two separate properties are checked:

| Property | Meaning |
|---|---|
| Valid | No rule of the model is broken: mandatory children come with their parent, XOR groups have at most one selection, OR groups have at least one if the parent is chosen, and requires/excludes constraints hold |
| Complete | Every decision has been made, so no feature is left undecided |

The two are independent, and all four combinations occur (pp.21-24). Selection does not have to start at the root. If you pick a child first, its parent must also be selected, which in turn forces the parent's mandatory children and so on (p.25). The lecture also notes that a feature model can be translated into a propositional formula and checked with a SAT solver. Examples are "Fulfillment implies Shipping or ElectronicDelivery", "ShipmentCost implies not ElectronicDelivery" and "ElectronicDelivery implies not ShipmentCost" (p.26).

### Worked checks against the order processing model

1. **Valid and complete (p.22).** OrderProcessing, Transaction, Payment, PayByBill, PayOnDelivery, Tax, Invoice, Online, Fulfillment and ElectronicDelivery. Mandatory features are present, the OR group Payment has two members, the Invoice XOR has exactly one (Online), the Fulfillment XOR has exactly one (ElectronicDelivery), ShipmentCost is not selected so the excludes holds, and Online is selected so the implies holds. Optional features not chosen are decided as absent.
2. **Valid but incomplete (p.21).** Select only the root, Transaction, Payment, Tax, Invoice and Fulfillment, leaving the groups undecided. Nothing is broken yet, but Payment, Invoice and Fulfillment still need a member.
3. **Invalid and incomplete (p.23).** The same selection with ShipmentCost and ElectronicDelivery both chosen breaks the excludes constraint. Without Online it also breaks the implies constraint. Invoice still has no member.
4. **Invalid but complete (p.24).** Every decision is made, but both Online and Printed are chosen, which breaks the XOR group.

A quick method for any exam question: list each mandatory child, then each group (XOR needs exactly one, OR needs at least one), then each cross-tree constraint, and finally check that no feature is unresolved.

!!! exam "On the exam"
    "What is a configuration?", "What is a valid configuration?" and "What is a complete configuration?" are Review study questions (Review p.17). A configuration is a selection of features for one product. It is valid if it respects every constraint of the feature model, and complete if every feature has been decided (07 Feature Modeling pp.21-24). A configuration can be valid but incomplete, valid and complete, invalid and incomplete, or invalid but complete.

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "In the course notation, what marks an optional child feature?", "options": ["A filled circle at the child", "A hollow circle at the child", "A filled arc across the edges", "A dashed arrow to the parent"], "answer": 1, "why": "A hollow circle means optional; a filled circle means mandatory (07 Feature Modeling pp.19-20)."},
  {"type": "mcq", "q": "A parent has children drawn with a filled arc across their edges. Which selections are allowed?", "options": ["Exactly one child", "Any non-empty subset of the children", "No children at all", "All children, never fewer"], "answer": 1, "why": "A filled arc is an OR (inclusive-or) group, so at least one child is chosen and several may be (07 Feature Modeling p.20)."},
  {"type": "mcq", "q": "Roughly how many systems does the lecture cite as the break-even point for a software product line?", "options": ["One", "Three", "Ten", "One hundred"], "answer": 1, "why": "Up-front investment pays off at approximately three systems (07 Feature Modeling p.15)."},
  {"type": "tf", "q": "A configuration that selects both Online and Printed in the Invoice XOR group can still be complete.", "answer": true, "why": "It is invalid because the XOR is broken, but complete because every feature has been decided (07 Feature Modeling p.24)."},
  {"type": "tf", "q": "In the order processing model, selecting ElectronicDelivery together with ShipmentCost gives a valid configuration.", "answer": false, "why": "ElectronicDelivery excludes ShipmentCost (07 Feature Modeling pp.20, 23)."},
  {"type": "mcq", "q": "Which question does a UCM workflow model mainly answer, as opposed to a goal model?", "options": ["Why stakeholders want the system", "When things happen in causal sequence", "Which features exist", "Who the external entities are"], "answer": 1, "why": "UCM covers responsibilities, components and causal scenarios (when), while GRL answers why (06 URN Overview p.23)."},
  {"type": "mcq", "q": "In the PFD functionality model, which constraint is added to the three hardware-model constraints?", "options": ["Deflate PFD requires Inflation System", "Lift with PFD excludes Inflation System", "Tighten Strap requires Wearable", "Float with PFD excludes Deflate PFD"], "answer": 0, "why": "The functionality model adds that Deflate PFD requires Inflation System (07 Lecture Exercises results pp.4-5)."},
  {"type": "open", "q": "A small product line for a coffee machine has a mandatory Brew function, a mandatory Size choice (Small or Large, only one), optional Milk, and a mandatory Drink group where Espresso, Americano and Latte may be combined. Latte requires Milk. Sketch the feature model, then say whether the selection CoffeeMachine, Brew, Size, Large, Drink, Espresso, Latte is valid and complete, assuming every feature not listed is decided as absent.", "model": "Root CoffeeMachine with mandatory Brew and mandatory Size (XOR: Small, Large), optional Milk, and mandatory Drink (OR: Espresso, Americano, Latte); cross-tree constraint Latte requires Milk. The selection is complete, since every unlisted feature is decided as absent, but it is invalid: Latte is chosen without Milk, which breaks the requires constraint (07 Feature Modeling pp.19-24)."}
]
</script>
