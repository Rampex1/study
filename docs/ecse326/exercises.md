# Lecture exercises

The instructor's first piece of advice for the final is to go through each lecture's exercises carefully. This page collects every exercise from the lecture exercise decks as a question, with a model answer you can reveal. Multiple-choice items mark themselves; for open questions, write your answer first, then compare.

Answers follow the posted results decks. Lectures 09, 10 and 12 had no posted answers, so those answers are built from the lecture slides and say so. Page numbers are PDF pages of the deck named in each heading.

## 00. Practice polling questions and group exercise

Deck: *00 Practice Polling Questions and Group Exercise*. Covered in several sections.

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "A class diagram has class Book with attributes author, name, numberOfPages and libraryBarcodeNumber; an association Book (multiplicity *) to Author (multiplicity 1); an abstract class Author with attribute name; and two subclasses of Author by generalization, FreelanceAuthor and FullTimeAuthor. A Book is always written by exactly one Author. Which elements are problematic and why?",
  "model": "Three problems. (a) The author attribute of Book is redundant: the Book-Author association already records the author, and a class-typed property should be an association, not an attribute. (b) libraryBarcodeNumber belongs to a physical copy, not to the abstract book: by the abstraction-occurrence pattern it should move to a separate BookCopy class (one Book, many BookCopy). (c) The FreelanceAuthor/FullTimeAuthor generalization is wrong because the same author can be freelance at one time and full-time at another; by the player-role pattern, model these as roles linked to Author rather than subclasses. The BookCopy and role-class fixes are the patterns the slide names, spelled out here (Practice Polling results p.6)."
 }
]
</script>

## 01. Fundamentals

Deck: *01 Lecture Exercises*. Covered in [Section 1](s01-fundamentals.md).

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "Name system failures caused by requirements problems and say what went wrong in each (group discussion on requirements problems).",
  "model": "No official answer posted; the results slide only points to a list of failed software projects (01 Lecture Exercises results p.2). Good answers from the lecture: Mars Climate Orbiter (1999, about $125M lost) because two teams used metric and English units for a key function; Quebec's GIRES (budget $80M, $400M spent, cancelled 2003) because it could not cope with requirements changes; the Canadian gun registry (planned net cost $2M, about $1B by 2004) with 2000+ change requests and requirements/evolution problems found by the auditor; Canada's Phoenix payroll, where 80,000+ public servants were paid wrongly under some 80,000 pay rules (01-Fundamentals pp.4-7)."
 },
 {
  "type": "mcq",
  "q": "What is a requirement? Select all that apply: A. captures the needs of stakeholders; B. captures how a system will solve the customer's problem; C. is a statement of need with its associated constraints and conditions; D. serves as an agreement among stakeholders; E. captures the cost of the system.",
  "options": [
   "A, C and D",
   "A, B, C and D",
   "A and C only",
   "A, C, D and E"
  ],
  "answer": 0,
  "why": "A, C and D are correct. A requirement expresses a need with its constraints and conditions and is a statement all stakeholders agree on. B describes the solution (design), not the need, and E is not part of a requirement (01 Lecture Exercises results p.4; 01-Fundamentals p.10)."
 },
 {
  "type": "mcq",
  "q": "Why is it important to focus on requirements? Select all that apply: A. requirements are a phase in software development; B. good requirements eliminate the need for testing once development is complete; C. defects introduced early and not repaired are very costly; D. it delays thinking about possible solutions; E. many defects are introduced early.",
  "options": [
   "A, C and E",
   "C and E only",
   "B, C and E",
   "C, D and E"
  ],
  "answer": 1,
  "why": "Only C and E. About 56% of defects originate in requirements and they take 82% of fixing effort. RE is not a phase, testing is still needed, and delaying solution thinking is not the reason (01 Lecture Exercises results p.5; 01-Fundamentals pp.11, 16)."
 },
 {
  "type": "open",
  "q": "Discuss the statement 'Agile software development does not need requirements'. If you followed an agile approach, how were requirements handled?",
  "model": "The statement is a myth. Agile projects still need requirements; they capture them by different means, such as user stories, acceptance tests and wireframes, instead of a large up-front specification (01 Lecture Exercises results p.6)."
 },
 {
  "type": "open",
  "q": "For a personal flotation device (life vest) on an aircraft, state one business requirement, one user requirement and one system requirement.",
  "model": "Business: the transportation agency wants to improve the chances of survival after a water landing. User: passengers wear an inflated flotation device when they leave the aircraft after a water landing. System: when inflated, the adult device shall keep the head of one person weighing 40 to 200 kg above the water surface. Note how the system requirement is precise and verifiable while the business one states the organization's benefit (01 Lecture Exercises results p.7; 01-Fundamentals p.25)."
 },
 {
  "type": "open",
  "q": "Seal population surveillance: transmitting tags are attached to seals to track their location over a multi-year project. Choose one tag option and justify: Option 1 transmits every 60 minutes for 1 year ($4500); Option 2 every 40 minutes for 9 months ($4500); Option 3 every 40 minutes for 2 years ($5500).",
  "model": "The key is a domain constraint, not the tag specs: tags are attached to the seals' fur, and seals lose their fur every 9 months, so no tag stays on longer than 9 months. Any lifetime past 9 months is wasted, so Option 2 is best: same price as Option 1 but more frequent transmissions, and much cheaper than Option 3, whose 2-year life buys nothing. The slide gives only the constraint; the choice of Option 2 is synthesized from it. The lesson: missing application-domain knowledge leads to wrong decisions (01 Lecture Exercises results p.8; 01-Fundamentals p.30)."
 },
 {
  "type": "mcq",
  "q": "What are the differences between a goal and a non-functional requirement (NFR)? Select all correct: A. a goal is verifiable but an NFR is not; B. a goal is not verifiable but an NFR is; C. both are verifiable; D. an NFR is at a higher level of abstraction than a goal; E. an NFR is derived from a goal.",
  "options": [
   "A and D",
   "B and D",
   "B and E",
   "C and E"
  ],
  "answer": 2,
  "why": "B and E. A goal states a stakeholder intention and is not yet a requirement, so it is not verifiable; verifiable functional and non-functional requirements are derived from goals, so goals are the more abstract of the two (01 Lecture Exercises results p.9; 01-Fundamentals p.33)."
 },
 {
  "type": "open",
  "q": "Requirements have a type (functional or non-functional) and a level (business, user, system, software). Draw a graph whose nodes are the types and levels and whose labelled edges show how they relate. Also: how do goals and hardware requirements fit in?",
  "model": "Four level nodes in a chain: Business -> User -> System -> Software, each edge labelled 'refine'. Each level node is split into an FR part and an NFR part, because every level has both functional and non-functional requirements (types are orthogonal to levels). Goals can appear at any level, and FRs and NFRs are derived from goals. Hardware: System requirements may be refined into either hardware or software requirements, so a System -> Hardware 'refine' edge sits beside System -> Software (01 Lecture Exercises results p.10)."
 },
 {
  "type": "open",
  "q": "What is the role of modeling in requirements engineering?",
  "model": "It is described by the requirements (systems engineering) sandwich: requirements layers alternate with modelling layers. To get from the floor of one requirements layer to the ceiling of the next, you need to understand that layer, and modelling is what lets you analyze the requirements and move to the next level of abstraction, from business to user to system to software requirements (01 Lecture Exercises results p.11; 01-Fundamentals p.46)."
 },
 {
  "type": "open",
  "q": "What are the main requirements engineering activities?",
  "model": "Inception, elicitation, specification, analysis, verification/validation, and management. In the lecture's grouping, inception comes first, requirements development covers elicitation, analysis, specification and verification/validation, and requirements management runs alongside to handle change (01 Lecture Exercises results p.12; 01-Fundamentals p.50)."
 }
]
</script>

## 02. Inception

Deck: *02 Lecture Exercises*. Covered in [Section 2](s02-inception.md).

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "Write the problem statement for a Road Closure Forecasting application that lets the general public subscribe to warning messages. Use the four-part problem statement template.",
  "model": "The problem of drivers and commuters lacking advance notice of upcoming road closures affects the general public who rely on road access, the impact of which is unexpected delays, wasted travel time, missed appointments and inefficient rerouting. A successful solution would be a system that forecasts and communicates road closures ahead of time, so users can plan alternate routes and avoid disruption. Template slots: the problem of / affects / the impact of which is / a successful solution would be (02 Lecture Exercises results p.2; 02 Inception p.9)."
 },
 {
  "type": "open",
  "q": "Define the product business model of GitHub as a platform for distributed development (ignore GitHub Classroom). Give participants, a participant goal, and value exchanges.",
  "model": "Participants: developer, enterprise, GitHub, IDE providers, cloud infrastructure providers. Developer goal: develop a high-quality product quickly and cheaply. Value exchanges, for example developer and GitHub: GitHub provides project management functionality and subscription proof, the developer gives a subscription payment (money); the slide lists further exchanges with the other participants without detailing them. A business model describes how the product creates value for the user, delivers it, and how the provider captures value (02 Lecture Exercises results p.3; 02 Inception p.18)."
 },
 {
  "type": "open",
  "q": "Draw (describe) the context diagram for a Hurricane Forecasting (HF) application that lets researchers run simulations and lets the general public subscribe to warning messages.",
  "model": "Centre: HF Application. Flows: Satellite System sends Image, receives Location/area. National Hurricane Center sends Warnings, receives Location/area. Sensors send Raw sensor data, receive Sensor calibration. GPS System sends GeoJSON. HF sends Aggregated sensor data to the Advanced Simulator, which returns Simulation data. Researcher sends Query, receives Visualization of simulation data. SMS sends Subscription, receives Warning message. Instructor notes: showing the Advanced Simulator outside clarifies that building a simulator is out of scope; label the subscriber entity General Public unless a well-informed decision to use SMS was made; every user must appear directly or indirectly, explained in the description (02 Lecture Exercises results p.4; 02 Inception p.26)."
 }
]
</script>

## 03. Elicitation

Deck: *03 Lecture Exercises*. Covered in [Section 3](s03-elicitation.md).

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "List as many stakeholders as you can for personal flotation devices (aircraft life vests). For each, pick the three most important top-level categories of human values (Schwartz) and the particular values within them.",
  "model": "Stakeholders: industrial designer, traveler, cabin crew, maintenance crew, rescuer, transportation agency, physicist, airline, manufacturer, distributor, saboteur/terrorist. Instructor's value picks: manufacturer: successful (achievement), healthy (security), wealth (power). Transportation agency: equality (universalism), responsible (benevolence), healthy (security). Airline: successful (achievement), healthy (security), wealth and preserving my public image (power). Industrial designer: creativity (self-direction), a world of beauty (universalism), successful (achievement). Traveler: hard to decide, almost anything from stimulation/hedonism to benevolence/tradition, so the group is too broad and users must be categorized further (03 Lecture Exercises results pp.2-7; 03 Elicitation p.22)."
 },
 {
  "type": "open",
  "q": "List as many personas as you can for users of personal flotation devices on aircraft.",
  "model": "Frequent traveler, novice traveler, traveler with small children, traveler with disabilities, elderly traveler, pregnant traveler, traveler who cannot swim, cabin crew, maintenance crew, rescuer. Each is a probable, important user class with distinct needs, not an outlier (03 Lecture Exercises results p.8; 03 Elicitation p.25)."
 },
 {
  "type": "open",
  "q": "Define one persona for users of personal flotation devices, picking from: frequent traveler, novice traveler, traveler with small children, traveler with disabilities, elderly traveler, pregnant traveler, traveler who cannot swim, cabin crew, maintenance crew, rescuer. What makes a persona good or weak here?",
  "model": "Fields: name, tagline/quote, photo, short bio, ratings out of 10, typical activities with frequency, drivers, goals, pain points. Instructor-approved example: Cab, a cabin crew member, 'Safety comes first!'; former lifeguard trained on life vests; safety knowledge 10, crowd control 8, experience 7; activities: demonstrating the vest, workshops, attaching vests for those in need; drivers: be the best, help others; goals: passengers know safety procedures, help in emergencies; pain points: unclear instructions, unreliable vest. Weaknesses flagged: activities, drivers and goals unrelated to the device (overdrinking, maximizing profit, finding a pharaoh's tomb) and vague ratings ('technical knowledge' means what here?) (03 Lecture Exercises results pp.10-14)."
 },
 {
  "type": "open",
  "q": "Name three important challenges of requirements elicitation.",
  "model": "(a) Scope may not be well defined: boundaries set too soon or too broadly, or too much technical detail. (b) Stakeholder understanding: stakeholders do not know what they want or what is possible, cannot communicate what is really needed, or give conflicting information. (c) Volatility: requirements keep changing and stakeholders will not commit to a set of requirements (03 Lecture Exercises results p.15; 03 Elicitation p.6)."
 },
 {
  "type": "open",
  "q": "List ten types of stakeholders for Pokemon Go.",
  "model": "Instructor's list (nine): player; developer (Niantic); shareholder (Nintendo, 32%); smartphone OS provider (Google, Apple); smartphone AR kit developer (Google, Apple); usability expert (helps developers); privacy/security consultant (helps developers); app store (Google Play, Apple App Store); restaurant owner who adds a PokeStop to their restaurant. A tenth could come from the generic lecture roles, such as a regulator/lawyer or a negative stakeholder (03 Lecture Exercises results p.16)."
 }
]
</script>

## 04. Elicitation techniques, part 1

Deck: *04 Lecture Exercises (Part 1)*. Covered in [Section 4](s04-elicitation-techniques.md).

<script type="application/json" class="quiz">
[
 {
  "type": "mcq",
  "q": "Which mistake does this survey question make? 'Why is your product the best in the market?'",
  "options": [
   "Loaded question",
   "Leading question",
   "Double-barreled question",
   "Unbalanced scale"
  ],
  "answer": 1,
  "why": "It is a leading question: the wording pushes the respondent toward one side (that the product is the best). A neutral version asks the respondent to describe the product's features (04 Lecture Exercises Part 1 results p.2)."
 },
 {
  "type": "mcq",
  "q": "Which mistake does this survey question make? 'Where do you like to drink beer?'",
  "options": [
   "Absolute question",
   "Leading question",
   "Loaded question",
   "Incomplete scale"
  ],
  "answer": 2,
  "why": "It is a loaded question: it assumes the respondent drinks beer, so someone who does not drink beer or alcohol cannot answer truthfully. Fix it with skip logic: first ask 'Do you drink beer? If not, skip the next question', then ask where (04 Lecture Exercises Part 1 results p.3)."
 },
 {
  "type": "mcq",
  "q": "Which mistake does this survey question make? 'How happy or unhappy are you with the tuition fees and with your course curriculum?'",
  "options": [
   "Double-barreled question",
   "Overlapping answers",
   "Loaded question",
   "Absolute question"
  ],
  "answer": 0,
  "why": "It is double-barreled: it asks about two different things at once, so one answer cannot express different opinions on each. Split it into two questions, one about tuition fees and one about the curriculum (04 Lecture Exercises Part 1 results p.4)."
 },
 {
  "type": "mcq",
  "q": "Which mistake does this survey question make? 'Do you always shower before bed?'",
  "options": [
   "Leading question",
   "Unbalanced scale",
   "Double-barreled question",
   "Absolute question"
  ],
  "answer": 3,
  "why": "It is an absolute question: 'always' corners the respondent, and the honest answer could nearly always be no. Ask for a frequency instead, e.g. how many nights a week the respondent showers before bed (04 Lecture Exercises Part 1 results p.5)."
 },
 {
  "type": "open",
  "q": "A survey asks: 'How many nights a week do you shower before bed: Every day, 5-6 days, 3-4 days, 1-3 days, 0-1 days?' Which mistake does it make, and how should the answer options be rewritten? Mention any ordering or sensitivity advice.",
  "model": "Overlapping answers: multiple-choice options must be mutually exclusive, but here 1 falls in both 0-1 and 1-3, and 3 falls in both 1-3 and 3-4, so a respondent can fit two options. Better options: 0-1 day, 2-3 days, 4-5 days, 6-7 days, plus 'Prefer not to answer'. Respondents tend to pick the leftmost option, more so when it is positive, so put the most negative option on the left. Because hygiene may be a sensitive topic, offer 'prefer not to answer' (04 Lecture Exercises Part 1 results p.6)."
 },
 {
  "type": "mcq",
  "q": "Which mistake does this survey question make? 'What was the quality of the service you received: Fair, Good, Very Good, or Excellent?'",
  "options": [
   "Incomplete scale",
   "Unbalanced scale",
   "Overlapping answers",
   "Leading question"
  ],
  "answer": 1,
  "why": "It is an unbalanced scale: every option is neutral or positive, so there is no way to report poor service. A balanced version is Poor, Mediocre, Good, Excellent (04 Lecture Exercises Part 1 results p.7)."
 },
 {
  "type": "mcq",
  "q": "Which mistake does this survey question make? 'What type of vehicle do you own: Van, Sedan, or SUV?'",
  "options": [
   "Unbalanced scale",
   "Absolute question",
   "Incomplete scale",
   "Double-barreled question"
  ],
  "answer": 2,
  "why": "It is an incomplete scale: many other vehicle types exist, so at minimum an 'Other' option is needed, and the respondent may not own a vehicle at all. Better: 'Do you own a vehicle? If not, skip the next question', then offer Compact, Intermediate, Sedan, SUV, Van, Other (04 Lecture Exercises Part 1 results p.8)."
 }
]
</script>

## 04. Elicitation techniques, part 2

Deck: *04 Lecture Exercises (Part 2)*. Covered in [Section 5](s05-use-cases.md).

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "Call Elevator use case. Actors: User, Exterior Floor Button, Motor, Floor Sensor, Door. Precondition: User is outside the cabin and the cabin is not at her floor. Main scenario: 1. User presses the Exterior Floor Button, indicating the direction she wants. 2. System acknowledges the request. 3. System schedules the cabin's arrival at her floor. 4. System tells Motor to move toward that floor. 5. Floor Sensor tells System the cabin is approaching. 6. System tells Motor to stop. 7. System tells Door to open. The only alternative given is 2a: the same request already exists, System ignores it, use case ends in success. A related Take Elevator use case has the User call the elevator, walk in on arrival, then ride it. Which other alternatives or exceptions should be specified for these two use cases?",
  "model": "Call Elevator: 1a elevator out of service (button light does not come on): User gives up, ends in failure. 2-7a User realizes she pressed the wrong button: she presses the correct Exterior Floor Button, System acknowledges, and the use case resumes where it was. 2-7b elevator breaks down: User gives up, failure. 2-7c User abandons the request and walks away, failure. 5a Floor Sensor fails: System keeps moving to the last floor (top or bottom), stops there with the emergency brakes and keeps the Door closed, failure. 7a Door fails to open: System sets the elevator's status to out of service, failure. A range label such as 2-7a means the condition can occur during any of steps 2 to 7. Take Elevator: 2b the elevator arrives but is full: continue at step 1 (call again) (04 Lecture Exercises Part 2 results pp.2-3). Take Elevator already lists cabin already at the floor, User already inside, and no arrival within 5 minutes (04 Elicitation Techniques Part 2 p.23)."
 },
 {
  "type": "open",
  "q": "Elevator system, continued. Specify the Ride Elevator use case (the User is already inside the cabin and wants to reach a destination floor; hardware involved: Interior Floor Button, Motor, Floor Sensor, Door), including title, actors, intention, precondition, main scenario, at least one alternative and postcondition. Then classify each main-scenario step as an input interaction, output interaction or system processing step, and say what the steps reveal about the relation to Call Elevator.",
  "model": "Title: Ride Elevator. Actors: User, Interior Floor Button, Motor, Floor Sensor, Door. Intention: the User wants to ride the elevator to the destination floor. Precondition: User is in the cabin; cabin is not at the destination floor. Main scenario: 1. User presses the Interior Floor Button, indicating the destination floor. 2. System acknowledges the request. 3. System tells Door to close. 4. System schedules arrival at the chosen floor. 5. System tells Motor to move toward it. 6. Floor Sensor tells System the cabin is approaching. 7. System tells Motor to stop. 8. System tells Door to open. Alternative: 2a the same request already exists: System ignores it; use case continues at step 6. Postcondition: cabin is at the destination floor. Step types: 1 and 6 are input interactions (actor sends to System); 2, 3, 5, 7 and 8 are output interactions (System sends to actor); 4 is system processing. The arrival steps from step 4 on repeat Call Elevator, so refactor them into a shared Elevator Arrival use case included by both (04 Lecture Exercises Part 2 results p.4; 04 Elicitation Techniques Part 2 p.21)."
 },
 {
  "type": "open",
  "q": "A use case diagram has the boundary Elevator Control System. Actors outside it: User (0..*), Exterior Floor Button (2..*), Interior Floor Button (2..*), Motor (1), Door (1), Floor Sensor (2..*). Use cases: Take Elevator (associated with User) includes Call Elevator and Ride Elevator, and both of those include Elevator Arrival; the hardware actors are associated with the use cases they take part in (e.g. Exterior Floor Button with Call Elevator, Interior Floor Button with Ride Elevator, Motor and Floor Sensor with Elevator Arrival). Keeping the same content, what would the diagram look like if the system were the Elevator System instead of the Elevator Control System?",
  "model": "Widening the boundary to the whole elevator puts the buttons, Motor, Door and Floor Sensor inside the system, so they stop being actors. The instructor's diagram is a box named Elevator System containing a single use case, Take Elevator, joined by an association to the one remaining actor, User, outside the box. The Call Elevator, Ride Elevator and Elevator Arrival cases described the controller's exchanges with that hardware, which are now internal, so they do not appear. Moving the boundary changes what the system is and what gets modeled (04 Lecture Exercises Part 2 results p.6; 04 Elicitation Techniques Part 2 p.25)."
 },
 {
  "type": "open",
  "q": "Start from a use case diagram with boundary Elevator System, one actor User and one use case Take Elevator. Expand it to capture further typical interactions with an elevator system. Describe the result: boundary, actors, use cases and relationships with their direction.",
  "model": "Boundary: Elevator System. Actors outside: User, Technician, Building Manager, Fire Department. Use cases inside: Take Elevator (associated with User), Service Elevator (associated with Technician), Program Move-In and Restricted Floor (associated with Building Manager, e.g. reserving the elevator for a move or restricting access to floors), Handle Emergency (associated with Fire Department). One relationship between use cases: Handle Emergency extends Take Elevator, drawn as a dashed arrow labelled extend from Handle Emergency to Take Elevator, because an emergency is an exceptional addition while normal rides run without it. There are no include or generalization relationships (04 Lecture Exercises Part 2 results p.6; 04 Elicitation Techniques Part 2 p.30)."
 },
 {
  "type": "open",
  "q": "A CoffeeMaker use case diagram is a bad example of include/extend. Actors: employee, maintainer (generalized to employee) and Bank. About 30 small use cases are chained by include and extend: make an order includes choose product, pay and prepare cup; pay is specialized into pay with credit card (includes insert card, associated with Bank) and payCash (includes insert coins, extended by return change); choose product includes choose water temperature and select type of coffee, and is extended by product is unavailable; have extra sugar and have extra milk extend select type of coffee, and out of supplies extends both; in power save mode and down for maintenance extend make an order; prepare cup is specialized into use paper cup and use own cup (extended by clean cup); the maintainer can switch to maintenance mode (includes water supply off, main power off, authenticate), maintain (includes refill, extended by clean) and resume normal operation (includes authenticate, water supply on, power on, warm up). Restructure it into a good use case diagram and describe it.",
  "model": "Keep only user-goal use cases and move the step-level detail into the textual descriptions; use include and extend sparingly. Boundary: Coffee Maker. Actors: Employee, Maintainer and Bank, all outside. Maintainer generalizes to Employee (solid line, hollow triangle at Employee), so a maintainer can also do everything an employee does. Use cases: Prepare Coffee (associated with Employee), Pay (associated with Bank), Resume Normal Operation, Switch to Maintenance Mode and Refill (each associated with Maintainer), and Clean. Relationships: Prepare Coffee includes Pay (dashed arrow pointing to Pay); Clean extends Refill (dashed arrow pointing from Clean to Refill). Everything else (choose product, sugar, milk, cups, coins, card, power and water switching, authenticate, warm up) disappears from the diagram (04 Lecture Exercises Part 2 results pp.7-8; 04 Elicitation Techniques Part 2 pp.27-30)."
 },
 {
  "type": "open",
  "q": "Find the mistakes in this use case and correct them. Identifier: UC14. Actors: Customer. Intention: Customer wants to sign up for price alerts on a product. Precondition: several products exist in the System. Main scenario: 1: Customer indicates to the System that she wants to sign up for price updates. 2: Customer inputs her name. 3: Customer inputs her email address. 5: Customer inputs 'Samsung QN55Q8F Flat 55-inch QLED 4K Ultra HD Smart TV' as the product for which to receive price alerts. 6: System confirms that the Customer has signed up for the price alert. Alternatives/Exceptions: 2.1: Customer does not enter her name: 2.1a: System informs Customer about the error. Post-condition: Customer is registered for product alert of the chosen product.",
  "model": "(0) Title missing: add one such as Sign Up for Price Alerts. (1) Incomplete interaction pair: step 1 is an input with no System response; add 2. System displays the registration form. (2) The inputs are split over separate steps 2-5; do they really have to happen in this order? If not, make them one step. (3) Missing input: the Customer should also enter a target price. (4) Wrong numbering: step 4 is missing. (5) Over-specification: no concrete data such as a named TV model; just say product specification. (6) Wrong alternative numbering: use 2a with sub-step 2a.1, not 2.1/2.1a. (7) Missing continuation: the alternative must end with e.g. use case continues at step 2. (8) Missing exceptions: invalid email address, product not found. (9) Missing alternative: the Customer is already signed up for that product (04 Lecture Exercises Part 2 results pp.9-11)."
 },
 {
  "type": "open",
  "q": "University Registration System. The Enroll in University use case (UC19; actors Applicant, Registrar; precondition: Registrar logged in, Applicant passed initial eligibility checks) has the Registrar inspect the paper application form, create a new student record, enter name, address and phone (extension point XPCheck), the System check the Applicant is new and on the eligible list and add her, then 10: Registrar enrolls the Applicant in courses (UC25), and 11: System prepares a bill. Specify the included Enroll in Course use case (UC25) in full: title, identifier, actors, intention, precondition, main scenario, alternatives, postcondition.",
  "model": "Title: Enroll in Course. Identifier: UC25. Actors: Registrar, Applicant. Intention: the Registrar wants to enroll the Applicant in the courses listed on her application form. Precondition: Registrar is logged in; the Applicant has already been added to the System as a student. Main scenario, repeated for each course on the application form: 1. Registrar tells the System to enroll the Applicant in a new course. 2. System displays the Enroll Student Screen. 3. Registrar enters the course number and term. 4. System determines that the Applicant may take the course. 5. System adds the Applicant to the course registration list and informs the Registrar. Alternative: 4a the course is already full: 4a.1 System tells the Registrar the Applicant cannot be enrolled; use case continues with the next course on the form. Postcondition (success): the Applicant is registered in each listed course for which she is eligible and space is available (04 Lecture Exercises Part 2 results pp.13-14)."
 },
 {
  "type": "open",
  "q": "Using the template 'As a \u003crole>, I want \u003cgoal> [so that \u003cbenefit>]', specify user stories for the domain of personal flotation devices (inflatable life vests on airplanes), from several stakeholder viewpoints.",
  "model": "Instructor's sample stories: (a) As a flight attendant, I want the flotation device to be easy to store so that demonstrating it is more streamlined. (b) As a flight attendant, I want putting on the device to be fast and simple so that an emergency can be handled more smoothly. (c) As a passenger, I want the device to be durable and buoyant enough so that my chances of survival increase. (d) As a rescuer, I want the device to be strong enough so that I can lift a passenger out of the water by it. (e) As an airline safety manager, I want to provide a device for every passenger and crew member on a plane. Good answers use different roles, state a goal and usually a benefit (who, what, why), and stay small and testable (04 Lecture Exercises Part 2 results p.16; 04 Elicitation Techniques Part 2 p.51)."
 },
 {
  "type": "open",
  "q": "Contrast the INVEST characteristics of user stories (Independent, Negotiable, Valuable, Estimable, Small, Testable) with the characteristics of good requirements (feasible, needed, testable, prioritized, clear, unambiguous, precise, consistent, one thought, specific sentence structure). Which map to which, and which have no counterpart?",
  "model": "Negotiable maps to prioritized. Valuable maps to needed. Estimable maps to the group clear, unambiguous, precise and consistent (you cannot estimate what you do not understand). Small maps to one thought. Testable maps to testable. Requirements' specific sentence structure corresponds to the user stories' specific template (As a role, I want goal, so that benefit). Independent has no counterpart among the requirement characteristics, and feasible has no counterpart in INVEST (04 Lecture Exercises Part 2 results p.18)."
 },
 {
  "type": "open",
  "q": "Specify acceptance criteria ('Verify that ...') for the personal flotation device user stories: (a) flight attendant: easy to store so the demonstration is streamlined; (b) flight attendant: fast and simple to put on so an emergency is handled smoothly; (c) passenger: durable and buoyant enough to raise survival chances; (d) rescuer: strong enough to lift a passenger out of the water with it; (e) airline safety manager: a device for every passenger and crew member.",
  "model": "Instructor's criteria, all measurable: (a) going from storage to ready for demonstration takes no longer than 45 seconds. (b) An able-bodied passenger can put on the device in under one minute, and in under three minutes can put on their own and then help a child with theirs. (c) Inflated buoyancy at least 35 lb (150 N); inflated volume at least 970 cubic inches (16 L); the survivor locator light is water-activated and TSO-C85 approved; the device still works with one inflatable buoyancy cell punctured. (d) The device holds a 120 kg person lifted by the shoulder pieces for at least three minutes. (e) An adult-size device fits into an 8 x 6 x 3 inch space, and the device must be inspected at least every 60 months. The point: criteria turn vague words (easy, fast, durable, strong) into testable thresholds (04 Lecture Exercises Part 2 results pp.21-23)."
 },
 {
  "type": "open",
  "q": "Specify acceptance criteria for this user story: 'As a passenger, I want to find arrival and departure information by departure station and arrival station for a specific date so that I can find all trains for a specific route.' Cover both how inputs are handled and which outputs are given.",
  "model": "Verify that: (inputs) departure and arrival stations can only be chosen from a predefined list of stations; a past date cannot be entered, and a date can only be entered if a train schedule already exists for it; an error message appears if the departure or arrival station is not chosen from the list or no date is entered. (outputs) The result is a list of trains leaving the departure station after the current time, so trains that have already left are excluded; for each train in the list it shows train number, status (scheduled, approaching, en route), departure station name and code, departure time with time zone, trip duration, arrival station name and code, and arrival time with time zone; an option gives a more detailed view of each train in the list (04 Lecture Exercises Part 2 results pp.24-25)."
 }
]
</script>

## 07. Feature modeling

Deck: *07 Lecture Exercises*. Covered in [Section 8](s08-urn-feature-models.md).

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "Four small feature models all have root System with two children, Action A and Action B. (M1) A and B form an XOR group. (M2) A and B form an OR (inclusive-or) group. (M3) A and B are both mandatory. (M4) A and B are both optional. Which of the following situations does each model specify? (1) A system performs A on Tuesdays and B on Wednesdays. (2) A system where the user selects either A or B. (3) One group of systems performs A and another group performs B. (4) One group performs A, another B, and a third group both A and B. (5) One group performs A, another B, and a third group neither. (6) A system that adapts itself automatically to perform A or B, but never both at the same time.",
  "model": "M1 (XOR) specifies 3: every product has exactly one of A or B. M2 (OR) specifies 4: products with A, with B, or with both. M3 (both mandatory) specifies 1 and 2: every product ships with both actions, and when each one is used (by weekday or by user choice) is run-time behavior, which a feature model does not capture. M4 (both optional) specifies 5: products with A, with B, or with neither. Situation 6 depends on the reading. If the model describes what is shipped, it is M3 (both actions are in the product). If A and B are read as run-time modes, it is M1, which the deck marks separately with the note 'modes'. The deck also shows 1 and 2 in gray beside M2 and M4, apparently because only the members that contain both actions could do them. The key idea: a feature model specifies which products exist in the family, not run-time choices. (07 Lecture Exercises results p.2)"
 },
 {
  "type": "open",
  "q": "Specify a feature model for personal flotation devices (PFDs), covering devices from inflatable airline life vests to foam pool noodles. Use mandatory and optional children, XOR and OR groups, and requires/excludes cross-tree constraints.",
  "model": "Instructor's model (hardware view): root PFD with children Foldable (optional), Buoyancy Device (mandatory), Strap (optional), Inflation System (optional), Alert Mechanism (optional) and Instructions (mandatory). Buoyancy Device has Material (mandatory; XOR group of Air Filled and Foam), Wearable (optional) and Capacity (mandatory; XOR group of Adult and Child). Inflation System is an OR group of Inflator Tube and Inflator Cord. Alert Mechanism is an OR group of Light and Whistle. Constraints: Air Filled requires Inflation System; Foam excludes Inflation System; Wearable requires Strap. The deck also gives a functionality view: PFD with mandatory Float with PFD and optional Demo PFD, Deflate PFD, Tighten Strap, Inflation System (OR: Inflate with Tube, Pull Inflator Cord), Alert Mechanism (OR: Flash Light, Blow Whistle) and Lift with PFD, plus Deflate PFD requires Inflation System. A combined model puts the features under three mandatory groupings (Setup \u0026 Demonstration, Emergency, Rescue) and keeps all four constraints. (07 Lecture Exercises results pp.3-5)"
 },
 {
  "type": "open",
  "q": "What is the relationship between Use Case Maps, features and use cases? Explain using the personal flotation device (PFD) domain.",
  "model": "Features in the feature model are refined into scenario descriptions at two levels of formality. A Use Case Map is a semi-formal notation (more formal). A use case is structured text (less formal). In the PFD domain, the feature group Setup \u0026 Demonstration (with Demo PFD and Instructions) is refined into the crew's setup UCM (inspect PFD; keep, replace or add; demo with PFD or play safety video; ready for journey) and into a textual use case for the same behavior. Not all features are functional: hardware features such as Material, Buoyancy Device or Strap have no scenario to refine, so only part of the feature model maps to UCMs and use cases. (07 Lecture Exercises results p.6)"
 }
]
</script>

## 08. URN

Deck: *08 Lecture Exercises*. Covered in [Sections 8](s08-urn-feature-models.md) and [9](s09-grl-ucm.md).

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "Specify a scenario model (Use Case Maps) for the various uses of a personal flotation device (PFD) on a journey by aircraft or watercraft: setup and demonstration by the crew, an emergency, and the rescue. Include a root map that ties the three together.",
  "model": "Root map: start 'begin journey' -> stub Setup and Demonstration -> OR-fork: [emergency] -> stub Emergency -> stub Rescue -> end 'rescued'; [else] -> end 'reached destination'. Setup and Demonstration (component Crew): start 'setup' -> OR-join -> 'inspect PFD' -> OR-fork: [PFD ok] 'keep', [PFD defect] 'replace', [PFD missing] 'add' -> OR-join -> OR-fork: [more to inspect] back to the first OR-join; [else] -> OR-fork: [else] 'retrieve demo PFD' -> 'demo with PFD' -> 'put PFD back'; [screens available] 'play safety video'; [demo not required] empty path -> OR-join -> end 'ready for journey'. Emergency (components Passenger, Crew, PFD): start 'emergency' -> OR-fork: Passenger 'take PFD from under seat' (only if the PFD is foldable) or Crew 'hand out PFD' -> OR-join -> 'put PFD on' -> 'tighten strap' -> OR-fork: [others do not need help] skip; [else] AND-fork -> 'help others' by Passenger and by Crew -> AND-join -> OR-join -> OR-fork: 'board life raft' or 'exit means of transport' -> OR-join -> Passenger 'pull inflation cord' -> PFD 'inflate automatically' -> OR-fork: [not fully inflated] 'inflate with tube'; [else] -> OR-join -> end 'exited'. Rescue (components Passenger, PFD, Rescuer): start 'outside' -> OR-join -> AND-fork -> Passenger 'whistle' and, in PFD, an OR-fork ([else] 'flash light upon contact with water'; [battery dead] skip) -> AND-join -> OR-fork: [no help in sight] back to the OR-join; [else] Rescuer 'pull out of water' -> 'deflate PFD' -> end 'rescued'. Whistle, flash light, pull inflation cord, inflate automatically and inflate with tube are marked as variable features. (08 Lecture Exercises results pp.2-5)"
 },
 {
  "type": "open",
  "q": "Specify a GRL goal model showing whether the railings of a bridge across the Formula 1 race track in Montreal should or should not be boarded up with 2.5 m high wooden panels during the race weekend. Identify the stakeholders, their goals, the alternatives and the contributions.",
  "model": "Three actors. Driver: softgoal Safety. Organizer: softgoal Improve traffic flow for pedestrians, plus two alternative tasks, Bridge with boards and Bridge without boards. Spectator: softgoal See as much as possible of the race. Contributions: Bridge with boards -> Safety (+), -> Improve traffic flow for pedestrians (+), -> See as much as possible of the race (-). Bridge without boards -> Safety (-), -> Improve traffic flow (-), -> See as much as possible (+). A belief, 'It is possible to throw things from the bridge onto the race track', is attached to Bridge without boards as the rationale for its negative effect on Safety. Evaluating each task as a strategy shows the trade-off: boards favor the driver and the organizer, no boards favor the spectator. (08 Lecture Exercises results p.6)"
 },
 {
  "type": "open",
  "q": "Specify a GRL goal model for a personal flotation device (PFD) that takes three stakeholders into account: traveler, airline and regulator. Use PFD features as tasks.",
  "model": "Tasks (features): Pull Inflator Cord, Inflate with Tube, Foldable, Flash Light, Blow Whistle, Demo PFD, PFD. Airline softgoals: Reduce weight to be carried, Fit PFD into available space, Ensure safety of travelers. Regulator softgoal: Ensure airlines provide safe travel environment. Traveler softgoal: Have a safe flight. A shared softgoal Improve safety sits outside the actors. Contributions: Pull Inflator Cord, Inflate with Tube, Flash Light and Blow Whistle each -> Reduce weight (-). Foldable -> Fit PFD into available space (+). Demo PFD and PFD each -> Ensure airlines provide safe travel environment (+). Pull Inflator Cord, Inflate with Tube, Flash Light, Blow Whistle, Demo PFD and PFD each -> Improve safety (+). Improve safety -> Have a safe flight (+) and -> Ensure safety of travelers (+). The model shows the trade-off between safety features and the airline's weight concern. (08 Lecture Exercises results p.7)"
 },
 {
  "type": "open",
  "q": "GRL goal model: Main Goal receives contributions from Subgoal One (weight 40) and Subgoal Two (weight 60). Subgoal Three contributes -40 to Subgoal One and 40 to Subgoal Two. Subgoal Four contributes -10 to Subgoal One and 30 to Subgoal Two. Subgoal Three is an OR decomposition of tasks Solution A and Solution B. Subgoal Four is an AND decomposition of tasks Solution C and Solution D. Evaluate four strategies, where any solution not listed is 0: (1) Solution A = 100; (2) Solution B = 50; (3) Solution C = 100; (4) Solution D = 50. Which strategy best satisfies the Main Goal? Show the bottom-up values.",
  "model": "Rules: AND = min of children, OR = max, contributions = sum of (value x weight)/100, limited to [-100, 100]. (1) Three = max(100, 0) = 100; Four = min(0, 0) = 0; One = (-40 x 100)/100 = -40; Two = (40 x 100)/100 = 40; Main = (40 x -40 + 60 x 40)/100 = -16 + 24 = 8. (2) Three = max(0, 50) = 50; Four = 0; One = -20; Two = 20; Main = -8 + 12 = 4. (3) Three = 0; Four = min(100, 0) = 0; One = Two = 0; Main = 0. (4) Three = 0; Four = min(0, 50) = 0; Main = 0. Best: strategy 1 (Solution A), Main Goal = 8. C or D alone cannot help, because the AND takes the minimum and the other child is 0. My working agrees with the results deck. (08 Lecture Exercises results p.8; rules 08 URN pp.51-52)"
 },
 {
  "type": "open",
  "q": "GRL goal model: Main Goal is an XOR decomposition of Subgoal One and Subgoal Two. Subgoal Three contributes -80 to Subgoal One and 10 to Subgoal Two. Subgoal Four contributes -20 to Subgoal One and 50 to Subgoal Two. Solution A contributes 10 and Solution B contributes 60 to Subgoal Three. Solution C contributes 20 and Solution D contributes 5 to Subgoal Four. Evaluate four strategies, where any solution not listed is 0: (1) A = 100, C = 50; (2) B = 50, C = 100; (3) A = -10, C = -100; (4) B = -10, D = -100. Which strategy best satisfies the Main Goal? Show the bottom-up values.",
  "model": "Rules: contributions = sum of (value x weight)/100; XOR = max of children. (1) Three = 100 x 10/100 = 10; Four = 50 x 20/100 = 10; One = (10 x -80 + 10 x -20)/100 = -8 - 2 = -10; Two = (10 x 10 + 10 x 50)/100 = 1 + 5 = 6; Main = max(-10, 6) = 6. (2) Three = 50 x 60/100 = 30; Four = 100 x 20/100 = 20; One = -24 - 4 = -28; Two = 3 + 10 = 13; Main = 13. (3) Three = -10 x 10/100 = -1; Four = -100 x 20/100 = -20; One = 0.8 + 4 = 4.8; Two = -0.1 - 10 = -10.1; Main = 4.8. (4) Three = -10 x 60/100 = -6; Four = -100 x 5/100 = -5; One = 4.8 + 1 = 5.8; Two = -0.6 - 2.5 = -3.1; Main = 5.8. Best: strategy 2, Main Goal = 13. Note that negative inputs in 3 and 4 still give positive Main values, because two negatives through negative weights become positive. My working agrees with the results deck. (08 Lecture Exercises results p.9; rules 08 URN pp.51-52)"
 },
 {
  "type": "open",
  "q": "Commuting UCM. Root map: start 'ready to leave home' -> static stub 'secure home' (component home) -> dynamic stub 'commute' (component transport) -> static stub 'take elevator' (component elevator) -> end 'in cubicle'; 'secure home' also has an out-path to end 'stay home'. Secure Home plug-in: start -> stub 'arm system' with out1 and out2; out1 -> 'lock door' -> end (continues to commute); out2 -> OR-fork on the variables alternative alarm / leave anyway / stay home: 'use alternative alarm system' then lock door, or straight to lock door, or to end 'stay home'. Arm System plug-in: start -> OR-join -> OR-fork: [quit] -> end 'not armed' (bound to out2); otherwise 'accept code' -> 'check code' -> OR-fork: [matched] -> end 'armed' (bound to out1), [not matched] -> back to the OR-join. Take Elevator plug-in: 'call elevator' -> timer -> 'select floor' -> end; the timer is released by a second start point 'elevator arrived'; on timeout, 'take stairs' -> end. Commute plug-ins: Car ('drive car'); Hitch a Ride ('hitch a ride in car'); Regular Bus (AND-fork -> 'deal with work email' and an OR-fork between 'take #95' and 'take #97', chosen by variables #95/#97 -> OR-join -> AND-join -> 'take #96' -> end); Express Bus (AND-fork -> 'deal with work email' and 'take #100' -> AND-join -> end). Scenario: start points 'ready to leave home' and 'elevator arrived'; initializations matched, not quit, Express Bus; expected end points 'not armed' and 'in cubicle'. Pass or fail? If it fails, give all reasons.",
  "model": "Fails. Traversal: ready to leave home -> secure home -> arm system -> Arm System: quit is false, so the [quit] branch is not taken -> accept code -> check code -> matched is true -> end 'armed' -> out1 -> lock door -> commute selects Express Bus: AND-fork runs 'deal with work email' and 'take #100', AND-join -> take elevator: call elevator -> timer, released by the start point 'elevator arrived' -> select floor -> 'in cubicle'. End points reached: armed and in cubicle. The only reason for failure: 'armed' is reached instead of the expected 'not armed'. My traversal agrees with the results deck. (08 Lecture Exercises results p.10; traversal rules 08 URN pp.39-42)"
 },
 {
  "type": "open",
  "q": "Same commuting UCM. Root map: 'ready to leave home' -> static stub 'secure home' -> dynamic stub 'commute' -> static stub 'take elevator' -> end 'in cubicle'; 'secure home' also exits to end 'stay home'. Secure Home: 'arm system' stub; out1 -> 'lock door' -> on to commute; out2 -> OR-fork: [alternative alarm] 'use alternative alarm system' -> lock door; [leave anyway] -> lock door; [stay home] -> end 'stay home'. Arm System: start -> OR-join -> [quit] -> end 'not armed' (out2); else 'accept code' -> 'check code' -> [matched] end 'armed' (out1) / [not matched] back to OR-join. Take Elevator: 'call elevator' -> timer released by start point 'elevator arrived' -> 'select floor' -> end; timeout path 'take stairs' -> end. Commute plug-ins: Car ('drive car'), Hitch a Ride, Regular Bus (AND-fork: email || OR-fork take #95 / take #97 -> AND-join -> take #96), Express Bus (AND-fork: email || take #100 -> AND-join). Scenario: start point 'ready to leave home' only; initializations not matched, quit, alternative alarm, Car; expected end points 'not armed' and 'in cubicle'. Pass or fail? If it fails, give all reasons.",
  "model": "Passes. Traversal: ready to leave home -> secure home -> arm system -> Arm System: quit is true, so the first OR-fork goes straight to end 'not armed' (not matched is never tested) -> out2 of the stub -> alternative alarm is true -> 'use alternative alarm system' -> lock door -> commute selects Car -> 'drive car' -> take elevator: 'call elevator' -> timer; 'elevator arrived' is not triggered, so the timer times out -> 'take stairs' -> 'in cubicle'. End points reached: not armed and in cubicle, exactly the expected ones. My traversal agrees with the results deck. (08 Lecture Exercises results p.11; traversal rules 08 URN pp.39-42)"
 },
 {
  "type": "open",
  "q": "Same commuting UCM. Root map: 'ready to leave home' -> static stub 'secure home' -> dynamic stub 'commute' -> static stub 'take elevator' -> end 'in cubicle'; 'secure home' also exits to end 'stay home'. Secure Home: 'arm system' stub; out1 -> 'lock door' -> on to commute; out2 -> OR-fork: [alternative alarm] 'use alternative alarm system' -> lock door; [leave anyway] -> lock door; [stay home] -> end 'stay home'. Arm System: start -> OR-join -> [quit] -> end 'not armed' (out2); else 'accept code' -> 'check code' -> [matched] end 'armed' (out1) / [not matched] back to OR-join. Take Elevator: 'call elevator' -> timer released by start point 'elevator arrived' -> 'select floor' -> end; timeout path 'take stairs' -> end. Commute plug-ins: Car, Hitch a Ride, Regular Bus (AND-fork -> 'deal with work email' and an OR-fork between 'take #95' and 'take #97', chosen by variables #95/#97 -> OR-join -> AND-join -> 'take #96' -> end), Express Bus. Scenario: start point 'ready to leave home' only; initializations not matched, quit, leave anyway, Regular Bus; expected end points 'not armed' and 'in cubicle'. Pass or fail? If it fails, give all reasons.",
  "model": "Fails. Traversal: ready to leave home -> secure home -> arm system -> quit is true -> end 'not armed' -> out2 -> leave anyway -> lock door (no alternative alarm) -> commute selects Regular Bus -> AND-fork: the email branch runs 'deal with work email', but the transport branch reaches the OR-fork between take #95 and take #97 and neither condition holds, because no #95 or #97 variable is initialized. Traversal is stuck there, so the AND-join never completes, 'take #96' and the take elevator stub are never reached, and 'in cubicle' is not reached. 'not armed' is reached. Reason for failure: stuck at the OR-fork in Regular Bus, so 'in cubicle' is missed. My traversal agrees with the results deck. (08 Lecture Exercises results p.12; the lecture's passing variant also initializes #97, 08 URN p.40)"
 },
 {
  "type": "mcq",
  "q": "What are the two aspects that characterize a family of products, models or systems?",
  "options": [
   "Commonality and variability",
   "Cohesion and coupling",
   "Functional and non-functional requirements",
   "Domain engineering and application engineering"
  ],
  "answer": 0,
  "why": "A product family is characterized by what all members share (commonality) and what differs from one member to the next (variability); a feature model describes both. (08 Lecture Exercises results p.13; 08 URN p.61)"
 },
 {
  "type": "mcq",
  "q": "Are feature models created or used in domain engineering or in application engineering?",
  "options": [
   "Created in domain engineering, used in application engineering",
   "Created and used only in application engineering",
   "Created in application engineering, used in domain engineering",
   "Created and used only in domain engineering"
  ],
  "answer": 0,
  "why": "Domain engineering builds the infrastructure for the whole product family, including the feature model; application engineering builds one product and uses the feature model to choose its configuration. (08 Lecture Exercises results p.14; 08 URN pp.61, 79)"
 },
 {
  "type": "open",
  "q": "In a feature model, what kinds of links can exist between two features?",
  "model": "Mandatory (child always selected with its parent), optional (child may be left out), membership in an XOR feature group (exactly one child) or an IOR (inclusive-or) feature group (at least one child), and the cross-tree constraints includes (requires) and excludes. (08 Lecture Exercises results p.15; 07 Feature Modeling p.20)"
 },
 {
  "type": "open",
  "q": "In feature modeling, what is a configuration?",
  "model": "A selection of features: each feature is marked in (selected) or out (not selected), describing one member of the product line. (08 Lecture Exercises results p.16; 07 Feature Modeling p.21)"
 },
 {
  "type": "open",
  "q": "In feature modeling, what is a valid configuration?",
  "model": "A selection of features that respects all constraints of the feature model, that is, all the relationships among features: mandatory children with their parents, XOR and OR group rules, and includes/excludes constraints. (08 Lecture Exercises results p.17; 07 Feature Modeling pp.21-24)"
 },
 {
  "type": "open",
  "q": "How are feature models represented using URN?",
  "model": "As a special case of a GRL goal model: a goal model is an AND/OR graph and a feature model is an AND/OR tree. Mandatory and optional links are mapped to contributions (with automatically set values), XOR and IOR feature groups are mapped to decompositions, and includes/excludes constraints are mapped to OCL constraints. (08 Lecture Exercises results p.18; 08 URN pp.61, 66-68, 74)"
 },
 {
  "type": "open",
  "q": "How are feature configurations expressed using URN?",
  "model": "With GRL strategies: a selected feature gets satisfaction value 100 and a feature that is not selected gets 0. The configuration is valid if the root ends up satisfied (100) and no warnings are raised. (08 Lecture Exercises results p.19; 08 URN pp.65-66)"
 },
 {
  "type": "open",
  "q": "If URN is combined with feature modeling, how do we know that one valid configuration is superior to another valid configuration?",
  "model": "Model the impact of the features on stakeholder goals (a feature impact model linking features to GRL goals with contributions). Evaluating each configuration as a strategy then shows the trade-offs among stakeholders for that configuration, so valid configurations can be compared by how well they satisfy the stakeholders' goals. (08 Lecture Exercises results p.20; 08 URN pp.83-84)"
 },
 {
  "type": "open",
  "q": "Which indicators (KPIs) could be used for the goal model about boarding up the railings of a bridge across the Formula 1 race track with 2.5 m wooden panels, and which conversion functions could be used for them?",
  "model": "Indicators: Throughput (pedestrian traffic flow over the bridge), AvgMinutesOnBridge, ItemsThrownOnRaceTrack, SpectatorSatisfaction. Conversion: linear interpolation based on worst, threshold and target values for all of them except SpectatorSatisfaction, which uses a mapping from qualitative values to satisfaction values. With interpolation, the real-world target value maps to 100, the threshold to 0 and the worst value to -100, with linear values in between. (08 Lecture Exercises results p.21; conversion functions 08 URN pp.90, 94-95)"
 },
 {
  "type": "open",
  "q": "Which indicators (KPIs) could be used for the personal flotation device goal model, and which conversion functions could be used for them?",
  "model": "Indicators: #MinutesToPutOn, Buoyancy, and Strength (how much weight the PFD can hold). Conversion: linear interpolation based on worst, threshold and target values for all three (target maps to 100, threshold to 0, worst to -100). (08 Lecture Exercises results p.22; 08 URN p.90)"
 }
]
</script>

## 09. UML for requirements

Deck: *09 Lecture Exercises*. Covered in [Section 10](s10-uml.md).

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "The lecture showed modularity problems for class diagrams: scattering (one requirement's elements spread over many classes) and tangling (one class holding elements of many requirements). Do the same problems also exist for sequence diagrams? If yes, give an example; if not, explain why not.",
  "model": "No official answer posted; yes. Requirements units cannot readily be encapsulated in design units, and crosscutting concerns such as security, logging or transaction management appear in many places (09 UML pp.12-17). Scattering: an authorization exchange (like the authorize/authorization messages with an Authorization component in the lecture's patient-info example, p.18) must be repeated in the sequence diagram of every use case that needs access control. Tangling: a single sequence diagram, such as viewing patient info, mixes messages for its main concern with messages for authorization, error handling and audit logging. Separation of concerns would model the crosscutting interaction once and add a composition rule saying where it applies, as the lecture does for crosscutting textual requirements (p.15). (09 UML pp.12-18)"
 },
 {
  "type": "open",
  "q": "Using a UML sequence diagram at the requirements level, describe: The Hurricane Tracking System (HTS) gives users information on currently active hurricanes. A user selects a hurricane from a presented list. The HTS stores each active hurricane's unique name, current wind speed, current location and current trajectory in its HTS database. For each user request, given the hurricane's name, a simulation module determines the latest wind speed probabilities and arrival times along the most likely trajectory. A visualization module takes the simulation output and produces an image, which is provided to the user.",
  "model": "No official answer posted; at the requirements level, use only the actor and major components (09 UML p.18). Lifelines: User (actor), HTS, HTS Database, Simulation Module, Visualization Module. Messages: User -> HTS: requestActiveHurricanes; HTS -> HTS Database: getActiveHurricanes; Database -> HTS: list of names (reply); HTS -> User: present list (reply); User -> HTS: selectHurricane(name); HTS -> Simulation Module: simulate(name); Simulation Module -> HTS Database: getHurricaneInfo(name); Database -> Simulation Module: wind speed, location, trajectory (reply); Simulation Module computes wind speed probabilities and arrival times along the most likely trajectory; Simulation Module -> Visualization Module: produceImage(simulation output); Visualization Module -> HTS: image (reply); HTS -> User: image (reply). Do not add internal design objects such as controllers or data classes. (09 UML p.18)"
 },
 {
  "type": "open",
  "q": "Using UML state machines, describe the lifecycle of (a) a software bug in a bug management system such as Bugzilla or Jira, and (b) a personal flotation device used for aircraft and watercraft.",
  "model": "No official answer posted; use the simple subset the lecture recommends for artefact lifecycles: states and transitions with events and optional [conditions], few actions, hierarchy only if it simplifies (09 UML p.20). (a) Initial -> New (bug reported); New -> Assigned (assigned to developer); New -> Closed (rejected [invalid or duplicate]); Assigned -> Resolved (fix committed); Resolved -> Verified (test passes); Resolved -> Reopened (test fails); Reopened -> Assigned (reassigned); Verified -> Closed (fix released); Closed -> Reopened (bug recurs); Closed -> final. (b) Initial -> Stowed (installed under seat); Stowed -> Inspected (crew inspection); Inspected -> Stowed [ok]; Inspected -> Discarded [defective or expired]; Stowed -> Worn (put on in emergency); Worn -> Inflated (pull inflation cord or automatic inflation; inflate with tube if not fully inflated); Inflated -> Deflated (deflate after rescue); Deflated -> Discarded or -> Stowed after repacking; Discarded -> final. States drawn from the PFD scenarios in 08 Lecture Exercises results pp.2-4. (09 UML p.20)"
 },
 {
  "type": "open",
  "q": "Using a UML activity diagram, describe: When a requested order is received at an Amazon warehouse, the order is either accepted or rejected. A rejected order is closed right away. An accepted order is first filled before it is shipped and an invoice is sent. Once the invoice is received, the customer makes a payment, which Amazon then accepts. Once the payment has been accepted and the order has been shipped, the order is closed. Consider which actions may run in parallel, and show the object flow for the requested order and the invoice.",
  "model": "No official answer posted; Initial node -> object node Requested Order -> Receive Order -> decision: [rejected] -> merge; [accepted] -> Fill Order -> fork into two parallel flows: (1) Ship Order; (2) Send Invoice -> object node Invoice -> Make Payment (customer) -> Accept Payment. Join (waits for Ship Order and Accept Payment) -> merge -> Close Order -> activity final. The merge lets the rejected branch and the joined branch share Close Order without synchronization. Parallel: shipping runs concurrently with invoicing, payment and payment acceptance; filling must finish first. Object flow: Requested Order is the input of Receive Order (pins may also show the order in states such as [Filled] or [Shipped]); Invoice flows from Send Invoice to Make Payment. Partitions (Warehouse, Customer, Accounting) are optional. (09 UML pp.24-29, 31)"
 },
 {
  "type": "open",
  "q": "Extend the Amazon order activity diagram (receive order; accept or reject; fill; then ship in parallel with send invoice, customer payment and payment acceptance; join; close order) with this behavior: upon receipt of an order cancel request, an order may be cancelled until the order's shipment has been received. A cancelled order does not need to be closed.",
  "model": "No official answer posted; enclose the actions that may be cancelled (Receive Order through Fill Order and Ship Order) in an interruptible zone. Inside it, an event node 'cancel request received' has an interrupting edge (zigzag) leaving the zone to a handler action Cancel Order, which goes straight to an activity final node, not to Close Order. Because an activity final ends the whole activity, any unfinished parallel invoice or payment flow also stops (09 UML p.28). Once Ship Order has completed the flow has left the zone, so a cancel request is no longer accepted. The lecture shows this zone-and-zigzag notation as exceptions handled by other activities (09 UML p.33)."
 }
]
</script>

## 10. NFRs and quality measures

Deck: *10 NFR handout*. Covered in [Section 11](s11-nfr-measures.md).

<script type="application/json" class="quiz">
[
 {
  "type": "open",
  "q": "Quality attribute lists rarely include NFRs about a system being fun, cool, beautiful or exciting. (a) In which application domains must such NFRs be taken into account? (b) How can these NFRs be measured?",
  "model": "No official answer posted; (a) Domains where the experience is itself the product or drives adoption: video games and entertainment (the lecture's domain-specific measures slide uses video games, p.33), consumer and social apps, websites and e-commerce, toys, and consumer devices. (b) Refine each goal into a measurable fit criterion instead of a subjective word (p.11). Use user-satisfaction measures such as satisfaction ratio per user class or usage ratio, e.g., 'at least 80% of polled players rate the game very good or better after one month' (pattern from p.26). If the quality cannot be tested before delivery, measure a prototype or secondary indicators such as session length, return rate or voluntary replays (p.34). The handout also advises letting customers brainstorm such qualities before proposing the conventional NFR categories. (10 NFRs pp.11, 26, 33-34)"
 }
]
</script>

## 12. Verification and validation

Deck: *12 V&V handout*. Covered in [Section 13](s13-vv.md).

<script type="application/json" class="quiz">
[
 {
  "type": "mcq",
  "q": "Which list names the four general requirements V\u0026V techniques from the lecture?",
  "options": [
   "Simple checks, prototyping, functional test design, reviews and inspections",
   "Unit testing, integration testing, system testing, acceptance testing",
   "Interviews, workshops, observation, questionnaires",
   "Traceability, prioritization, negotiation, sign-off"
  ],
  "answer": 0,
  "why": "No official answer posted; the lecture's list is simple checks (traceability, completeness and consistency), prototyping, functional test design, and reviews and inspections. Formal V\u0026V also appears as a section of the deck. (12 V and V p.5)"
 },
 {
  "type": "open",
  "q": "When should an inspection be redone according to Fagan, and why?",
  "model": "No official answer posted; re-inspect when more than 5% of the document (material) has changed during rework, because it is too easy to introduce new errors while correcting earlier ones; some variants tolerate even less change (p.13). In the process diagram, if less than 5% was reworked, the moderator reviews the rework instead, and the moderator may also send the document back to the reviewers at their discretion (p.11). (12 V and V pp.11, 13)"
 },
 {
  "type": "open",
  "q": "Why are review checklists evolving?",
  "model": "No official answer posted; checklists list common problem areas and guide reviewers, and the lecture says they must be developed if needed and maintained (pp.9, 15). They evolve because each review shows which kinds of problems actually occur (add items for new recurring defects, drop items that never find anything), and because different documents, modeling and specification languages, domains and standards need their own checklists; there are general and language-specific ones, up to large standards such as NASA's inspection checklists (pp.15-18). (12 V and V pp.9, 15-18)"
 }
]
</script>
