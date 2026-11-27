# 9. GRL and UCM

*Lecture 08 — Evaluating Requirements Models with URN*

[Section 8](s08-urn-feature-models.md) introduced URN and its three kinds of model. This page covers the two main URN sub-languages in turn: first the Goal-oriented Requirement Language (GRL), which models why stakeholders want things and how to choose among alternatives, then Use Case Maps (UCM), which model scenarios.

## GRL: goal models

GRL is built on two older ideas: i* supplies the concepts and syntax, and the NFR Framework supplies the evaluation mechanism (08 URN p.33). It is used mainly for non-functional requirements, quality attributes, rationale and reasoning about alternatives and trade-offs. Concretely, a GRL model shows business goals, stakeholder priorities, alternative solutions and decisions. It decomposes high-level goals into alternative tasks (called operationalization), models positive and negative influences between elements, and captures dependencies between stakeholders (p.33). Its value is that goals drive requirements elaboration and conflicting stakeholder goals can be argued about, negotiated and resolved on the model, with the rationale documented (p.36).

![GRL notation](img/grl-legend.svg)

*GRL elements, links and contribution labels as the course draws them (URN pp.35, 109).*

### Intentional elements and actors

The slides list five intentional elements (p.35):

- **Softgoal:** a quality or concern whose achievement is qualifiable but not measurable. It is satisficed (satisfied well enough) rather than fully achieved.
- **Goal:** an objective whose achievement is quantifiable.
- **Task:** a proposed solution that achieves a goal or satisfices a softgoal. Tasks are the alternatives you choose between.
- **Resource:** the fourth element type in the list, drawn as a plain rectangle (p.109).
- **Belief:** captures rationale.

An **actor** (stakeholder) is the holder of intentions and is drawn as a boundary around the elements it owns (pp.31, 35). The commuting example has Commuter, City and Colleague actors. A recurring pattern (p.32): the system has functional goals with alternative tasks, several stakeholders hold their own, often non-functional, concerns as softgoals, and the options have side effects on those concerns.

### Links

- **Decomposition** joins a parent to its children with AND, OR or XOR (p.28). The children are the ways to achieve the parent.
- **Contribution** is an arrow from a source to a target giving the desired impact. **Correlation** is its dashed relative and shows side effects (pp.35, 109).
- **Dependency** links a depender to a dependee for a dependum, for example the business owner depending on the online shopper for payment (p.35). The dependum is optional. In the commuting example, Commuter depends on City to provide public transport (p.31).

### Contribution values

Contributions can be written as icons, text, numbers, or icon plus label (p.109). The values come in two families (pp.27, 29, 35). Qualitative values are Make, Help, Some+, Unknown, Some-, Hurt and Break. Quantitative values are numbers in [-100, 100].

The course's "four options" are the four evaluation approaches on p.58, each defined by what contribution values it accepts:

| Approach | Contribution values | Importance | Satisfaction levels |
|---|---|---|---|
| Quantitative | [-100, 100] | [0, 100] | [-100, 100] |
| Qualitative | Make to Break | High, Medium, Low, None | Qualitative labels |
| Mixed (hybrid) | Qualitative | Quantitative | Quantitative |
| Relative | Any number | not listed | [0, 100] |

The qualitative satisfaction labels are Satisfied, Weakly Satisfied, Unknown, Weakly Denied, Denied, Conflict and None (pp.58, 109).

!!! exam "On the exam"
    "What are the four options for contribution values in URN goal models?" (Review p.18). Answer: the four approaches of 08 URN p.58. Quantitative uses [-100, 100]. Qualitative uses Make through Break (Make, Help, Some+, Unknown, Some-, Hurt, Break). Mixed (hybrid) uses qualitative contribution types with quantitative importance and satisfaction. Relative uses any number as the contribution with satisfaction in [0, 100].

!!! exam "On the exam"
    "What are the key concepts of URN goal models?" (Review p.18). Name the intentional elements (softgoal, goal, task, resource, belief), actors, the links (decomposition, contribution and correlation, dependency), contribution values and strategies with their evaluation (08 URN pp.35, 58).

### Strategies and evaluation

A **strategy** is one possible solution: a user-defined set of initial satisfaction values for chosen elements, kept separate from the goal model (p.56). An evaluation mechanism executes the strategy by propagating values, usually bottom-up, from the selected tasks to the stakeholder goals. It uses the initial values, the links and contribution types, and any importance set on elements. Strategies can then be compared for trade-off analysis (pp.56-57).

Propagation rules (pp.51-52):

- **AND decomposition:** the minimum of the children's values.
- **OR and XOR decomposition:** the maximum of the children's values.
- **Contributions:** the weighted sum of the source values, each multiplied by its contribution and divided by 100, then limited to [-100, 100].
- **Dependency:** the dependee's value is a ceiling; a source can never be more satisfied than the element it depends on.

```mermaid
flowchart TD
    S["Set start values on tasks<br/>(the strategy)"] --> D["Decompositions:<br/>AND = min, OR/XOR = max"]
    D --> C["Contributions:<br/>sum of value x weight / 100,<br/>clamp to -100..100"]
    C --> E["Dependencies:<br/>cap at the target's value"]
    E --> G["Stakeholder goal values"]
    G --> R["Compare strategies,<br/>rank by importance"]
```

The other analysis direction is top-down: search for the best result given the structure, which resembles planning or constraint solving. GRL variables can also feed back from the model into UCM conditions (p.57).

!!! exam "On the exam"
    "How are URN goal models analyzed?" (Review p.18). Define strategies (initial values on tasks), execute them with the evaluation mechanism, propagating satisfaction bottom-up to stakeholder goals by the rules above, then compare strategies (08 URN pp.51-52, 56-57). Top-down analysis is the alternative direction (p.57).

### Importance and ranking

The commuting example evaluates four strategies: Regular Bus, Express Bus, Take own car and Hitch a ride. Each gives the Commuter two values, time lost and cost. Regular Bus gives 20 and 80, Express Bus 7 and 72, own car 35 and -62, hitch a ride 35 and -4 (pp.43-46). Importance values then weight the two softgoals. With importance 100 for time and 50 for cost the scores are 40, 28, 2 and 22, so the ranking is Regular Bus, Express Bus, Hitch a ride, own car (p.47). Changing the importance to 100 and 20 changes the ranking, with Hitch a ride second (p.48). The slides stress that the ranking, not a number like 37 versus 39, is the useful output, and that contribution values are simplistic and hard to define (p.50).

### Anomalies and aggregate contributions

Contributions at several levels can double count. In the slide's example (p.54), Task A is the AND of Task A.1 and Task A.2 (both 100) and contributes 40 to a Goal, which evaluates to 40. Add contributions of 20 from A.1 and A.2 directly to the Goal and it becomes 80, although nothing real changed. Removing A's own 40 gives 40 again. So when you refine a model you may have to remove a higher-level contribution to keep the result, or the reverse. **Aggregate contributions** address this by separating contributions that come from an element's children from the element's own individual contribution (p.55).

### Worked example: which solution balances best?

The exercise (Lecture Exercises results p.8) gives a goal model with a Main Goal. It is fed by Subgoal One (weight 40) and Subgoal Two (60). Subgoal Three contributes -40 to One and 40 to Two. Subgoal Four contributes -10 to One and 30 to Two. Subgoal Three is an OR of Solutions A and B, Subgoal Four an AND of Solutions C and D. Each solution sets one or two tasks and the question is which gives the best Main Goal value.

![Exercise goal model evaluated for Solution A](img/grl-example.svg)

*The p.8 model evaluated for the first solution (A = 100); Main Goal comes out at 8.*

For Solution A = 100: Subgoal Three is max(100, 0) = 100, and Subgoal Four is min(0, 0) = 0. Subgoal One is (-40 x 100) / 100 = -40 and Subgoal Two is (40 x 100) / 100 = 40. Main Goal is (40 x -40 + 60 x 40) / 100 = -16 + 24 = 8.

| Strategy | Subgoal Three | Subgoal Four | Main Goal |
|---|---|---|---|
| A = 100 | 100 | 0 | -16 + 24 = **8** |
| B = 50 | 50 | 0 | -8 + 12 = 4 |
| C = 100 | 0 | min(100, 0) = 0 | 0 |
| D = 50 | 0 | min(0, 50) = 0 | 0 |

Solution A balances best, with 8. C and D score 0 because the AND needs both children, and an unset child counts as 0 (results p.8).

The second exercise (results p.9) has the same shape but the Main Goal is an XOR of Subgoals One and Two, so it takes the maximum. The links are -80 (Three to One), 10 (Three to Two), -20 (Four to One) and 50 (Four to Two). Solutions A and B contribute 10 and 60 to Three, and C and D contribute 20 and 5 to Four.

| Strategy | Subgoal One | Subgoal Two | Main Goal (max) |
|---|---|---|---|
| A = 100, C = 50 | -8 - 2 = -10 | 1 + 5 = 6 | 6 |
| B = 50, C = 100 | -24 - 4 = -28 | 3 + 10 = 13 | **13** |
| A = -10, C = -100 | 0.8 + 4 = 4.8 | -0.1 - 10 = -10.1 | 4.8 |
| B = -10, D = -100 | 4.8 + 1 = 5.8 | -0.6 - 2.5 = -3.1 | 5.8 |

Here the second strategy wins, with 13.

!!! exam "On the exam"
    The Review lists "GRL (Goal model)" and "Strategy execution" as key topics (Review p.4). Expect to be given a small goal model and asked to evaluate a strategy. Always evaluate bottom-up, apply min for AND and max for OR/XOR, then do the weighted sums, and finally compare strategies.

Features, indicators and KPIs are the later parts of the URN deck (pp.60-97). A KPI is drawn as a stretched hexagon and a dimension as a dashed rectangle in the legend (p.109), but these are outside the GRL core above.

## UCM: scenario models

Use Case Maps model scenarios: causal relationships between responsibilities, drawn as paths. They target operational and functional requirements and business processes, and support reasoning about scenario interactions, performance and architecture (08 URN p.15). The key idea is a visual description of behavior superimposed over entities, from stakeholders and users down to software and hardware, so one picture says **when** things happen (the path), **what** happens (responsibilities) and **who** does it (components) (p.5).

![UCM notation](img/ucm-legend.svg)

*UCM path elements, stubs and components as the course draws them (URN pp.110-111).*

### Notation

| Element | Meaning | Page |
|---|---|---|
| Path | The causal route of a scenario; a start point (filled circle, optional precondition) begins it and an end point (bar, optional postcondition) finishes it | 5, 110 |
| Responsibility (X) | A step or action performed along the path | 5, 110 |
| OR-fork | Exclusive choice: exactly one outgoing branch is followed, guarded by conditions | 9, 18 |
| OR-join | Simple merge: continue as soon as any incoming path arrives | 9, 18 |
| AND-fork | Concurrency: always all outgoing paths | 9, 18 |
| AND-join | Synchronization: wait for all incoming paths | 9, 18 |
| Waiting place | A path stops until a condition holds and a trigger arrives; a timer is a special waiting place with a timeout path | 11, 20 |
| Stub | A diamond that hides a plug-in map: static (solid, one choice) or dynamic (dashed, several choices) | 6, 19 |
| Component | A rectangle (team, process, object, agent, actor) that owns the responsibilities inside it | 5, 111 |
| Failure point and abort | A failure point raises a failure variable; failure and abort start points catch it, and an abort stops all other paths in scope | 21-23 |

A trigger at a waiting place is either transient (counted only if a scenario is already waiting) or persistent (every trigger is remembered) (p.20).

### Components and binding

Components say who is responsible. In the commuting example the home, transport and elevator components each own the stubs and responsibilities drawn inside them (p.5). A component can contain a whole path section, and an actor component (stick figure) represents a user such as the commuter (pp.9, 111). Hierarchy keeps maps small: the root map shows only the big steps, and detail sits in plug-in maps.

### Stubs and plug-ins

A stub is a placeholder for a **plug-in map**. A static stub has a single plug-in map: traversal enters it, runs the plug-in and exits when it finishes (p.19). A dynamic stub holds several plug-in maps with selection conditions, and traversal takes the plug-in whose condition holds; in the commute example the choices are Car, Hitch a Ride, Regular Bus and Express Bus (pp.6-10). A synchronizing variant waits for a threshold of incoming paths (p.19).

**Binding** connects the stub's in-paths and out-paths to the plug-in map's start and end points. In the example, the in-path of the arm system stub is bound to the start of the Arm System map, its end point "armed" is bound to out1 and its end point "not armed" to out2 (p.14). A stub can have several out-paths, which is why "secure home" can lead either on to the commute or to "stay home" (p.6).

### Scenario definitions and traversal

A UCM does not execute by itself. To analyze it you write a **scenario definition** with three parts (pp.39-41):

- **Start points:** which start points are triggered, for example "ready to leave home" and "elevator arrived".
- **Initializations:** values for the variables that conditions test, such as matched, quit, the chosen transport.
- **End points:** the end points the scenario is expected to reach.

The traversal mechanism starts at the chosen start points and follows paths, applying these rules (pp.18-19, 39-41):

- At an OR-fork, take the branch whose condition is true under the current variable values.
- At an AND-fork, follow all branches; at an AND-join, wait until every incoming branch has arrived.
- At a static stub, go into its plug-in map and come out through the bound out-path. At a dynamic stub, go into the plug-in whose selection condition holds.
- At a waiting place, continue only after the trigger, for example the start point "elevator arrived" feeding the timer.

The scenario **passes** if traversal reaches all expected end points and fails otherwise. The slides give the failure causes: the traversal reaches a different end point than the one expected, or it gets **stuck**, for example at an OR-fork where none of the conditions is true under the initial values or the needed variable was never set, or at an AND-join that is never fed by all branches (Lecture Exercises results pp.10-12).

### Worked traversal

The model is the commuting map with its plug-ins (Lecture Exercises results p.10). The scenario definition is: start points "ready to leave home" and "elevator arrived"; initializations matched, not quit, Express Bus; end points "not armed" and "in cubicle". Does it pass?

![Commuting scenario model](img/ucm-example.svg)

*The commuting root map with the Secure Home, Arm System, Take Elevator and Express Bus plug-ins (Lecture Exercises results p.10; Car, Hitch a Ride and Regular Bus omitted).*

1. Start at "ready to leave home". The static stub "secure home" opens its plug-in; the in-path leads to the "arm system" stub, which opens the Arm System map.
2. At the first OR-fork in Arm System the branch to "not armed" has condition [quit]. quit is false, so it is not taken.
3. Traversal runs "accept code" and "check code", then reaches the OR-fork with [matched] and [not matched]. matched is true, so it follows [matched] to the end point **armed**, not to the retry loop.
4. "armed" is bound to out1 of the stub, so traversal continues with "lock door" and leaves Secure Home into the dynamic stub "commute". The selection condition picks Express Bus: an AND-fork runs "deal with work email" and "take #100" in parallel and the AND-join synchronizes them.
5. The static stub "take elevator" opens Take Elevator. "call elevator" leads to the timer; the second start point "elevator arrived" is the trigger, so the path continues to "select floor" and not to the timeout path "take stairs", and reaches "in cubicle".

**Answer: No.** Traversal reached "armed" but never "not armed" (p.10). The Arm System fork sent it to "armed" because the initial values were not quit and matched; to end at "not armed" the scenario needs quit set. Reaching "in cubicle" is not enough, because every listed end point must be reached.

The two neighbouring exercises use the same model. With initializations not matched, quit, alternative alarm and Car, traversal passes: quit sends Arm System to "not armed", out2 uses the alternative alarm system, and the car plug-in leads on; no elevator arrives, so the timer times out and "take stairs" reaches "in cubicle" (p.11). With not matched, quit, leave anyway and Regular Bus, the answer is no: traversal is stuck at the OR-fork in Regular Bus and does not reach "in cubicle", because no condition selects between take #95 and take #97 (p.12).

!!! exam "On the exam"
    "What are the key concepts of Use Case Maps?" (Review p.18). Paths with start and end points; responsibilities; OR-fork/join and AND-fork/join; waiting places and timers; static and dynamic stubs with plug-in maps and bindings; components; conditions and failure handling (08 URN pp.5-24, 110-111). The Review also lists UCM notation and scenario execution as key topics (Review p.4).

!!! exam "On the exam"
    "How are Use Case Maps analyzed?" (Review p.18). By scenario execution: write a scenario definition (start points, initial variable values, expected end points), traverse the map, applying OR-fork conditions, AND-fork/join semantics and stub plug-in selection, then check whether the expected end points are reached or the traversal is stuck or ends elsewhere (08 URN pp.39-41; Lecture Exercises results pp.10-12).

### Links between GRL and UCM

URN links connect the two languages for traceability, completeness, alignment, compliance and what-if analysis (p.37). In the commuting example, a plug-in such as Regular Bus links to the GRL task of the same name, and a GRL strategy can set variables that become UCM conditions (pp.37, 57). The goal model says why one alternative is preferred; the scenario model says what happens when it is chosen.

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "In a GRL strategy evaluation, how is the value of an AND decomposition computed?", "options": ["The maximum of the children's satisfaction values", "The average of the children's satisfaction values", "The minimum of the children's satisfaction values", "The sum of the children's values divided by 100"], "answer": 2, "why": "AND takes the minimum; OR and XOR take the maximum (08 URN p.51)."},
  {"type": "mcq", "q": "Which set lists the four options for contribution values in URN goal models?", "options": ["Make, Help, Hurt and Break", "Quantitative, qualitative, mixed and relative", "Satisfied, denied, conflict and unknown", "Positive, negative, neutral and unknown"], "answer": 1, "why": "The four evaluation approaches are quantitative [-100, 100], qualitative (Make to Break), mixed and relative (any number) (08 URN p.58)."},
  {"type": "tf", "q": "In GRL, a softgoal's achievement is qualifiable but not measurable, while a goal's is quantifiable.", "answer": true, "why": "The notation slide states exactly this distinction (08 URN p.35)."},
  {"type": "mcq", "q": "A goal receives contributions of 50 from a task at 80 and -20 from a task at 100. What is its satisfaction value?", "options": ["40", "60", "30", "20"], "answer": 3, "why": "Weighted sum: (50 x 80 + -20 x 100) / 100 = 20 (08 URN p.52)."},
  {"type": "open", "q": "A Main Goal receives 50 from Subgoal X and 50 from Subgoal Y. Subgoal X is an OR of Task P and Task Q, each contributing 100 to X. Subgoal Y is an AND of Task R and Task S, each contributing 100 to Y. Evaluate the strategy P = 100, Q = 0, R = 100, S = 50.", "model": "X = max(100, 0) = 100 and Y = min(100, 50) = 50. Contributions give Main Goal = (50 x 100 + 50 x 50) / 100 = 75 (08 Lecture Exercises results p.8 method; 08 URN pp.51-52)."},
  {"type": "mcq", "q": "Which UCM element lets a path select one of several plug-in maps according to conditions?", "options": ["A dynamic stub, drawn as a dashed diamond", "A static stub, drawn as a solid diamond", "An AND-fork, drawn as a thick bar", "A waiting place, drawn as a filled circle"], "answer": 0, "why": "A dynamic stub holds several plug-in maps with selection conditions; a static stub has a single plug-in (08 URN pp.6, 19)."},
  {"type": "mcq", "q": "What does a UCM AND-join do when only one of its incoming paths has arrived?", "options": ["It continues along the outgoing path at once", "It aborts every other path in its scope", "It waits until all incoming paths have arrived", "It picks one incoming path by its condition"], "answer": 2, "why": "An AND-join is a synchronization point that waits for all incoming paths, unlike an OR-join, which continues immediately (08 URN p.18)."},
  {"type": "tf", "q": "If no condition at an OR-fork holds under the scenario's initial values, the traversal falls through to the first branch.", "answer": false, "why": "The traversal gets stuck at the OR-fork and does not reach the expected end points, as in the Regular Bus case (08 Lecture Exercises results p.12)."},
  {"type": "mcq", "q": "Which three parts make up a UCM scenario definition?", "options": ["Actors, goals and contribution values", "Components, stubs and plug-in bindings", "Preconditions, responsibilities and failure points", "Start points, initial variable values and end points"], "answer": 3, "why": "Each scenario definition lists start points, initializations and expected end points (08 URN pp.39-41)."},
  {"type": "open", "q": "A UCM has one start point S, then an OR-fork with branch [urgent] leading to end point E1 and branch [normal] leading to end point E2. The scenario definition starts at S with initializations urgent = false and normal = true and expects the end point E1. Does the traversal reach E1? Explain.", "model": "No. At the OR-fork only the branch whose condition is true is followed. urgent is false, so the branch to E1 is not taken; normal is true, so traversal follows it to E2. The scenario fails because the expected end point E1 is never reached (08 URN pp.18, 39-41; 08 Lecture Exercises results p.10 reached 'armed' but not 'not armed' the same way)."}
]
</script>
