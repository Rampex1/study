# Assignments

The instructor's advice for the final is to revisit the assignment questions and understand the reasoning behind each answer. This page restates each of the four assignments and gives a model answer you can check yourself against. Try each one on paper first, then open the answer.

A1 follows the official marking guide. A2 adapts the official sample solution, which was written for a gym version of the same questions. A3 and A4 had no published solution, so their answers are mock answers built from the lecture rules they test.

## A1: Writing good requirements

**What it tests:** the Review deck's "Skill: Able to write good requirements" (Review p.5), and [Section 1](s01-fundamentals.md).

### Characteristics of good requirements

The marking guide (A1 marking guide p.1) lists what a good requirement does:

| Characteristic | Check |
|---|---|
| Correct system | The subject is the system under discussion, at the right level: a software requirement names the software, not a person or the whole system |
| "shall" | Uses the binding verb with the correct identifier |
| Quality criterion | States a clear, measurable criterion, not "too long" or "user-friendly" |
| Positive end result | Says what the system achieves, not what it avoids |
| Feasible | Can be met; no absolute promise the software cannot control |
| Verifiable | A test, inspection or analysis can show it is met |
| Clear and unambiguous | Only one reading; vague terms like "valid ID" are pinned down |
| What, not how | Does not restrict the design space |

Two quick tests from the guide: the **negation test** (if nobody would ever ask for the opposite, such as "not user-friendly", the requirement says nothing) and the **level test** (could software alone do this? If not, it is a system requirement).

### Question

A smart parking management app (SPMA) is a web application for a university campus, covering user management, parking reservations and parking lot management. For each software requirement, explain why it is not good and rewrite it.

1. The smart parking management app shall tow a vehicle to the impound lot when it has overstayed a reserved parking spot for too long.
2. A driver shall present a valid ID when registering as a permit holder in the smart parking management app.
3. The smart parking management app shall guarantee a parking spot for every registered user at all times.
4. The smart parking management app shall be user-friendly.

??? success "Model answer (A1 marking guide pp.1-2)"
    **1. Towing.** Wrong level: software cannot tow a car, so this belongs in the system requirements, where the towing service is part of the system. "For too long" has no quality criterion. Better: *The SPMA shall flag a vehicle for towing when it has overstayed a reserved parking spot by more than 2 hours.*

    **2. Valid ID.** Wrong subject: the driver is not the system under discussion. This is not a user requirement either, since the driver wants to register, not to show ID. "A valid ID" is ambiguous: licence, passport or student card? Better: *The SPMA shall capture the driver's driver's licence number when registering the driver as a user.*

    **3. Guarantee a spot.** Not feasible: the absolute promise ignores the finite number of spots and events outside the software's control, such as overstays, construction or breakdowns. "At all times" is ambiguous: a reserved slot, any arrival, or all lots? Better: *The SPMA shall reserve a parking spot for a registered user for the requested time slot when the requested lot has not reached capacity.*

    **4. User-friendly.** Vague, fails the negation test, and is not verifiable. Better: *The SPMA shall allow a registered user to complete a parking reservation in three taps or fewer.* Any measurable usability requirement works, such as task time after training or an error rate ([Section 11](s11-nfr-measures.md)).

### Extra practice

Critique and rewrite these in the same way.

1. The system shall not crash.
2. The library clerk shall scan each returned book within 5 seconds.
3. The system shall use a PostgreSQL database to store reservations.

??? success "Model answer"
    **1.** Not a positive end result, and not verifiable, since you cannot prove the absence of all crashes. Restate it as a measurable reliability or availability requirement: *The system shall be available at least 99.5% of each calendar month* (A1 marking guide p.1; 10 NFRs pp.21-22).

    **2.** Wrong subject: the clerk is not the system, so this states a user's duty. Better: *The system shall record a returned book within 2 seconds of its barcode being scanned.*

    **3.** Says how, not what, so it restricts the design space. Keep it only if it is a genuine design constraint imposed by a stakeholder, for example a mandated platform. Otherwise state the need: *The system shall retain every reservation for at least 2 years.* (A1 marking guide p.1)

## A2: Questionnaire

**What it tests:** "What are typical problems with questions in a survey/questionnaire?" (Review p.14), and [Section 4](s04-elicitation-techniques.md).

The errors to look for are leading, loaded, double-barreled and absolute questions, overlapping answers, unbalanced or incomplete scales, and the most negative option not placed on the left (04 Lecture Exercises Part 1 pp.2-8).

### Question

A cinema chain has four locations in the Montreal area. The questionnaire for its customers is complete, so the owners ask nothing else, and every question is required. For each question, say whether it is written correctly. If it is not, explain why and write a better version. (The handout's heading reads "Questionnaire for Gym Members", which looks like a leftover from a previous year's gym version.)

1. How often on average per month do you visit the cinema? □ once □ twice □ 3-4 times □ at least four times
2. Which snack combo do you like to order at our snack stand? □ small popcorn + small soft drink □ large popcorn + large soft drink □ nachos + soft drink □ hot dog + soft drink
3. Which of our locations is the best cinema in Montreal? □ University & Milton □ Sherbrooke & St Laurent □ René-Lévesque & Saint Denis
4. Do you always book your tickets online and use the provided 3D glasses instead of bringing your own? □ Yes □ No

??? success "Model answer (adapted from the A2 sample solution pp.1-3)"
    **1. Not correct.** *Incomplete scale*, or a *loaded question*: someone who does not visit every month has no option. *Overlapping answers*: four visits fits both "3-4 times" and "at least four times". The order is fine, because the most negative option, "once", is already on the left. Better: *How often on average per month do you visit one of our cinemas?* □ less than once □ once □ twice □ three times □ four times or more. Alternatively, keep the scale and add skip logic: *Do you visit our cinemas? If not, skip to the next question.*

    **2. Not correct.** *Loaded*: it assumes the respondent buys snacks. *Incomplete scale*: no option for other items or other combos. Better: add skip logic (*Do you buy food at our snack stand? If not, skip to the next question.*), then add "other (please specify)" to the list.

    **3. Not correct.** *Leading*: it asks which location is "the best" and pushes the respondent to praise one. *Incomplete scale*: the fourth location is missing. *Loaded*: it assumes the respondent knows every location. Better: *How do you rate each of our locations?* Ask once per location, all four of them, on a balanced scale with the most negative on the left (very poor, poor, acceptable, good, very good), plus "do not know this location".

    **4. Not correct.** *Absolute*: "always" corners the respondent, whose answer will be "no". *Double-barreled*: online booking and 3D glasses are two questions. *Loaded*: it assumes the person books tickets and watches 3D films. Better, as two questions: *How often do you book your tickets online?* □ very rarely □ rarely □ frequently □ very frequently. Then: *When you see a 3D film, how often do you use the glasses we provide instead of your own?* □ very rarely □ rarely □ frequently □ very frequently □ does not apply (I do not see 3D films).

## A3: User stories

**What it tests:** "Being able to write good user stories", templates, INVEST, epics and "Why are acceptance criteria often added to a user story?" (Review p.16), and [Section 5](s05-use-cases.md).

### Question

Write user stories for the flight **Search** function of an airline website. Cover only what happens when the traveller selects an airport from the autocomplete suggestions, uses the date fields, presses Search, and opens a flight result. Use one template with role, goal and benefit throughout. Mark a story as «epic» if it should be broken down. Give each non-epic story up to 10 acceptance criteria that state the desired response. Write at least two non-epic stories, number every story and criterion, and stay above the user interface: no buttons, dropdowns or clicks.

Marks: story quality 20, one template used consistently 10, correct use of «epic» 10, acceptance criteria 40, numbering 10, abstraction level 10.

??? success "Mock answer (no official solution was published; rules from 04 Elicitation Techniques Part 2 pp.53-57, 61-65)"
    **US1 «epic»** As a traveller, I want to find flights for my trip so that I can choose one that fits my plans. *This is broken down into US2 to US5.*

    **US2** As a traveller, I want to choose my departure and arrival airports from airports that match what I type so that I search for real airports without knowing their codes.
    - AC2.1 The system suggests airports whose city name, airport name or airport code matches the text entered.
    - AC2.2 Each suggestion shows the city, airport name and airport code.
    - AC2.3 Choosing a suggestion sets that airport as the departure or arrival airport.
    - AC2.4 When no airport matches, the system says so and suggests nothing.
    - AC2.5 The system rejects the same airport as both departure and arrival, with an error message.

    **US3** As a traveller, I want to choose my travel dates so that the search returns flights on the days I can travel.
    - AC3.1 The system does not allow a departure date in the past.
    - AC3.2 For a round trip, the system does not allow a return date earlier than the departure date.
    - AC3.3 For a round trip, both dates are required; for a one-way trip, only the departure date is.
    - AC3.4 The system does not allow dates beyond the furthest date the airline sells.
    - AC3.5 The chosen dates are shown back to the traveller before searching.

    **US4** As a traveller, I want to search for flights matching my airports, dates and passengers so that I can compare my options.
    - AC4.1 If an airport or a required date is missing, the system names the missing information and does not search.
    - AC4.2 The results contain only flights between the chosen airports on the chosen dates.
    - AC4.3 Each result shows departure and arrival times, total duration, number of stops and the lowest available fare.
    - AC4.4 Fares shown are for the number of passengers chosen.
    - AC4.5 If no flight matches, the system says so and invites the traveller to change the dates or airports.

    **US5** As a traveller, I want to see the details of a flight in the results so that I can decide whether to book it.
    - AC5.1 The system shows each flight segment with its flight number, departure and arrival airports and times.
    - AC5.2 For connecting flights, the system shows each connection airport and the layover time.
    - AC5.3 The system shows the fare options available for that flight with their prices.

    **Why this earns the marks:** one template, used throughout (role, goal, benefit). The broad story is an epic, and every child story is small, testable and estimable (INVEST). Each criterion states a response the tester can check, including invalid input (AC2.5, AC3.1, AC4.1) and empty results (AC2.4, AC4.5). The numbering lets each criterion be traced (US4 → AC4.3). The wording names no widget: "choose", not "click the dropdown".

## A4: URN model

**What it tests:** feature models and configurations, GRL strategy evaluation, and UCM scenario definitions (Review pp.4, 17-18), and [Sections 8](s08-urn-feature-models.md) and [9](s09-grl-ucm.md). On the exam you draw these by hand, so practise the same model on paper.

### Problem

Warehouse Management Software (WMS) retrieves products to fulfil a customer order in one of two ways:

- **Robots** autonomously locate and retrieve products, then hand them to employees.
- **Employees** locate and retrieve products manually.

A deployment may use either method or both. When it uses both, robots handle high-demand products in the automated zone and employees handle the rest in the manual zone. Each method can be deactivated at run time.

After retrieval, an employee packages the order. The employee then either hands it to a shipping company or prepares it for in-store pickup, depending on the type of warehouse. An optional sensor monitors the order queue length, which decides which methods to activate.

The assignment asks for three models:

- **Feature model:** about a handful of features, plus two valid configurations, each with exactly one retrieval method.
- **Goal model:** for the warehouse operator and the employee, about six goals or softgoals each, with two or three at the top. Show how features affect the goals, and say which configuration is best for each stakeholder.
- **Scenario model:** one use case map without stubs, covering order placement to delivery. The sensor's reading updates the choice of methods during the order. Add two scenario definitions that work under both configurations.

??? success "Mock answer: feature model and configurations (rules from 07 Feature Modeling pp.19-25)"
    **Features.** WMS is the root.

    - **Product Retrieval** (mandatory) is an **OR group** with Robot Retrieval and Employee Retrieval: at least one, possibly both.
    - **Packaging** (mandatory).
    - **Order Handover** (mandatory) is an **XOR group** with Shipping and In-store Pickup: the warehouse type decides exactly one.
    - **Queue Length Sensor** (optional).

    No cross-tree constraint is needed. The sensor can still switch a single method on or off, since each method can be deactivated.

    **Configuration "Robots + Shipping + Sensor":** WMS, Product Retrieval, Robot Retrieval, Packaging, Order Handover, Shipping, Queue Length Sensor. It is valid:

    - every mandatory child is present;
    - the OR group has one member (at least one is required);
    - the XOR group has exactly one;
    - Employee Retrieval and In-store Pickup are decided as absent.

    **Configuration "Employees + In-store Pickup":** WMS, Product Retrieval, Employee Retrieval, Packaging, Order Handover, In-store Pickup. It is valid for the same reasons, with the sensor decided as absent.

    Both configurations are also **complete**: every feature has been decided.

??? success "Mock answer: goal model and evaluation (rules from 08 URN pp.51-52, 56-57)"
    **Warehouse Operator.** The top softgoals are **Profitability** (importance 100) and **Customer Satisfaction** (importance 80).

    - Profitability ← Low Labour Cost (50) + Low Equipment Cost (50)
    - Customer Satisfaction ← Fast Fulfilment (60) + Handle Demand Peaks (40)

    **Employee.** The top softgoals are **Long-term Employment** (importance 100) and **Job Satisfaction** (importance 50).

    - Long-term Employment ← Job Security (70) + Skill Development (30)
    - Job Satisfaction ← Low Physical Strain (50) + Manageable Workload (50)

    **Feature contributions** (blank means no link):

    | Feature | Fast Fulfil. | Labour Cost | Equip. Cost | Demand Peaks | Job Security | Skill Dev. | Phys. Strain | Workload |
    |---|---|---|---|---|---|---|---|---|
    | Robot Retrieval | +80 | +70 | −80 | | −60 | +40 | +70 | |
    | Employee Retrieval | −20 | −50 | +60 | | +80 | | −60 | −40 |
    | Queue Length Sensor | | | −20 | +80 | | | | +60 |

    **Evaluation.** Selected features are 100 and unselected ones 0. Each leaf is the sum of value × contribution / 100. Each top goal is the weighted sum of its leaves. Each stakeholder's score is the importance-weighted average of its top goals.

    | Element | Robots + Shipping + Sensor | Employees + In-store Pickup |
    |---|---|---|
    | Fast Fulfilment / Labour / Equipment / Peaks | 80 / 70 / −100 / 80 | −20 / −50 / 60 / 0 |
    | Profitability = (50·Labour + 50·Equip)/100 | (3500 − 5000)/100 = **−15** | (−2500 + 3000)/100 = **5** |
    | Customer Satisfaction = (60·Fast + 40·Peaks)/100 | (4800 + 3200)/100 = **80** | (−1200 + 0)/100 = **−12** |
    | **Operator score** = (100·Profit + 80·CustSat)/180 | 4900/180 = **27.2** | −460/180 = **−2.6** |
    | Job Security / Skill / Strain / Workload | −60 / 40 / 70 / 60 | 80 / 0 / −60 / −40 |
    | Long-term Employment = (70·JobSec + 30·Skill)/100 | (−4200 + 1200)/100 = **−30** | (5600 + 0)/100 = **56** |
    | Job Satisfaction = (50·Strain + 50·Workload)/100 | (3500 + 3000)/100 = **65** | (−3000 − 2000)/100 = **−50** |
    | **Employee score** = (100·LongTerm + 50·JobSat)/150 | 250/150 = **1.7** | 3100/150 = **20.7** |

    **Comments.**
    - Operator: Robots + Shipping + Sensor is best (27.2 against −2.6). It costs more in equipment, but it fulfils orders faster and absorbs demand peaks.
    - Employee: Employees + In-store Pickup is best (20.7 against 1.7). Job security outweighs the physical strain the robots would remove.

    The stakeholders disagree, which is exactly what a GRL model is for: making the trade-off visible ([Section 9](s09-grl-ucm.md)).

??? success "Mock answer: scenario model and scenario definitions (rules from 08 URN pp.5-24, 39-41)"
    **Components.**

    - Customer (actor)
    - WMS (system)
    - Robot (agent)
    - Employee (actor)
    - Queue Sensor (device)
    - Shipping Company (actor)

    **Main path.** It is one map with no stubs.

    1. Start point *order placed*, in Customer.
    2. WMS: *create order*, then *activate retrieval methods*. This sets the scenario variables `robotsActive` and `employeesActive` from the GRL feature variables Robot Retrieval and Employee Retrieval.
    3. Loop over the products. An OR-fork picks the branch:
        - **[robotsActive and (product in automated zone or not employeesActive)]**: Robot *locate product*, *retrieve product*, *hand over product*.
        - **[employeesActive and not the above]**: Employee *locate product*, *retrieve product*.
    4. An OR-join merges the two branches. Employee *scan product*, then WMS *update inventory*.
    5. WMS *adapt retrieval methods*. Its code: if Queue Length Sensor is selected, set `robotsActive` and `employeesActive` from `queueLength` and the selected features, and never deactivate the only selected method.
    6. An OR-fork: **[more products]** loops back to step 3; **[all retrieved]** continues to Employee *package order*.
    7. An OR-fork on the handover feature:
        - **[Shipping]**: Employee *hand to shipping company*, end point *order shipped*.
        - **[In-store Pickup]**: Employee *prepare for pickup*, then Customer *pick up order*, end point *order picked up*.

    **Sensor path.** Start point *queue reading* (Queue Sensor) → WMS *update queue length*, which sets `queueLength` → end point *queue updated*. The scenario's second start point triggers it, so the reading arrives while the order is being processed. That is the feedback loop.

    **Comment on the map.** Code is specified for *activate retrieval methods*, *adapt retrieval methods*, *update queue length*, and the loop counter in *update inventory*.

    **Scenario definition 1, "Order shipped after queue spike":**
    - Start points: *order placed*, *queue reading*.
    - Initial values: products = 3, the first in the automated zone; `queueLength` = 25.
    - Expected end point: *order shipped* under the robot configuration. Under the employee configuration, every product takes the employee branch, and the run also ends at an end point.

    **Scenario definition 2, "Order picked up in store":**
    - Start point: *order placed*.
    - Initial values: products = 2; `queueLength` = 0.
    - Expected end point: *order picked up*.

    Each definition is checked against both configurations. The guards always leave one OR-fork branch true, so the traversal never gets stuck ([Section 9](s09-grl-ucm.md), traversal rules).
