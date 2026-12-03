# Tutorials

The tutorials gave extra practice in the exam's open-ended style: critiquing and writing requirements, writing user stories and use cases, and drawing domain, context, feature, goal and scenario models. This page restates each tutorial's exercises and hides the answer until you click. Attempt each one on paper first; on the exam you draw everything by hand.

Answers follow the official tutorial solutions where one was posted, cited by page or slide. Where none was posted, the answer is built from the lecture rules and says so: "No official solution was posted". Instructions for the jUCMNav tool are left out, because the exam does not use it.

| Tutorial | Topic | Answers |
|---|---|---|
| 1 | Domain models and state machines | Election domain model official; the rest constructed |
| 2 | Characteristics of good requirements | Mostly official |
| 3 | Vision, scope, context diagrams, personas | Official |
| 4 | Brainstorming and design thinking | Constructed |
| 5 | User stories, use cases, requirements | Official |
| 6 | Feature modeling | Commuting model official; the rest constructed |
| 7 | Scenario modeling (UCM) | Partly official |
| 8 | Goal modeling (GRL) | Constructed |
| 9 | Requirements modeling: all five models per problem | Problems 1-2 official; 3-5 partly; 6-7 constructed |

## Tutorial 1: Domain Modeling and State Machines

**What it practises:** domain models as class diagrams and lifecycle state machines, [Section 10](s10-uml.md).

The handout gives six problem descriptions (Tut 1 Handout pp.1-2). For a description, do two things:

1. Draw the domain model as a class diagram. Show every concept the text mentions and its relationships. Leave out operations and attribute types.
2. Pick three classes and draw a state machine for each. Show all states and transitions, with events and guards. Show an action only when it sends something to another state machine or changes data that a guard reads. Keep the state machines consistent with the domain model.

The same systems come back in Tutorials 2 and 3, so BAMS and EMS are worth doing in full.

### Exercise 1: Bank Accounts Management System (BAMS)

OOBank has many branches, each with an address and a branch number. A client opens accounts at a branch. Each account has a unique account number, a balance and a credit or overdraft limit. Account types include a mortgage account (with a property as collateral), a checking account and a credit card account (with an expiry date, and possibly secondary cards). An account can be joint, for example for a husband and wife. Each type of account has an interest rate, a monthly fee and a set of privileges, such as writing cheques or purchase insurance. OOBank is divided into divisions and subdivisions (Planning, Investments, Consumer). Branches are subdivisions of the Consumer division. Each division has a manager and other employees. Each customer is assigned one employee as their personal banker.

??? success "Model answer (constructed)"
    No official solution was posted; this answer follows the lecture rules (09 UML pp.11, 20).

    ```mermaid
    classDiagram
        class OOBank
        class Division {
            name
        }
        class Subdivision {
            name
        }
        class Branch {
            address
            branchNumber
        }
        class Employee {
            name
        }
        class Client {
            name
            address
        }
        class Account {
            <<abstract>>
            accountNumber
            balance
            creditOrOverdraftLimit
        }
        class AccountType {
            name
            interestRate
            monthlyFee
        }
        class Privilege {
            description
        }
        class MortgageAccount
        class CheckingAccount
        class CreditCardAccount {
            expiryDate
        }
        class SecondaryCard {
            cardNumber
        }
        class Property {
            address
        }
        OOBank "1" *-- "*" Division
        Division "1" *-- "*" Subdivision
        Subdivision <|-- Branch
        Division "0..1" -- "1" Employee : manager
        Division "1" -- "*" Employee : employees
        Branch "1" -- "*" Account : opened at
        Client "1..*" -- "*" Account : holders
        Client "*" -- "1" Employee : personalBanker
        Account "*" -- "1" AccountType
        AccountType "*" -- "*" Privilege
        Account <|-- MortgageAccount
        Account <|-- CheckingAccount
        Account <|-- CreditCardAccount
        MortgageAccount "*" -- "1" Property : collateral
        CreditCardAccount "1" *-- "*" SecondaryCard
    ```

    Points a marker looks for:

    - **Joint accounts** are a many-to-many association, `Client 1..* -- * Account`. Do not add a JointAccount subclass.
    - **Per-type values** (interest rate, monthly fee, privileges) live in AccountType, not in every Account. Each account would otherwise repeat them. Subclasses still hold what differs in structure: collateral, expiry date and secondary cards.
    - **Branch is a Subdivision.** The Consumer division is a Division object, so it needs no class of its own.
    - **Collateral and personal banker are associations, not attributes**, because their type is another class (09 UML p.11).

    Three state machines. Each guard reads data from the class diagram. An action appears only where it changes that data or signals another machine.

    **Account**

    ```mermaid
    stateDiagram-v2
        [*] --> Active : open at branch
        Active --> Active : deposit(amt) / balance += amt
        Active --> Active : withdraw(amt) [balance - amt >= -limit] / balance -= amt
        Active --> Frozen : freeze by employee
        Frozen --> Active : unfreeze by employee
        Active --> Closed : close [balance == 0]
        Closed --> [*]
    ```

    **CreditCardAccount**

    ```mermaid
    stateDiagram-v2
        [*] --> Active : card issued
        Active --> Expired : expiryDate reached
        Expired --> Active : renewed / expiryDate = new date
        Active --> Closed : close [balance == 0] / cancel to each SecondaryCard
        Expired --> Closed : close [balance == 0] / cancel to each SecondaryCard
        Closed --> [*]
    ```

    **SecondaryCard**

    ```mermaid
    stateDiagram-v2
        [*] --> Requested : client requests card
        Requested --> Active : personal banker approves
        Requested --> Denied : personal banker denies
        Active --> Cancelled : cancel
        Denied --> [*]
        Cancelled --> [*]
    ```

    The "cancel to each SecondaryCard" action is the one interaction between machines: closing the credit card account cancels its secondary cards. The card request and approval match the BAMS system requirements in Tutorial 2 (Exercise deck slide 27).

### Exercise 3: Elections Management System (EMS)

The Ootumlia Elections Commission manages elections for many elected bodies, such as school boards and city councils. Each elected body has positions (seats), such as mayor or councillor. An election is scheduled for a date. Usually several or all positions are voted on together, but a by-election may fill one seat, for example after the incumbent resigns. The system tracks the candidates for each seat and the incumbent of each seat, because reporters want to know whether incumbents win or lose. It records the name and address of each candidate and incumbent. It keeps the list of eligible voters with their name and address. Each voter may vote only for certain positions, such as the council seat for their area, and is assigned to one poll. Each poll has a number and is in a polling station. The system counts votes for each candidate at each poll. It never records which voter voted for whom, or whether a voter voted at all.

??? success "Official answer (Requirements Modeling Sample Solutions p.7)"
    The posted domain model, from Tutorial 9's Exercise 5 (Sample Solutions p.7). The top half is a containment tree under a root class EMS:

    ```mermaid
    classDiagram
        class EMS
        class SpecificElection {
            date
        }
        class Election {
            name
            type: ElectionType
        }
        class ElectionType {
            <<enumeration>>
            General
            ByElection
        }
        class ElectedBody {
            name
        }
        class Position {
            name
        }
        class Person {
            name
            address
        }
        class ElectionRole {
            <<abstract>>
        }
        class Candidate
        class Voter
        class PollingStation {
            address
        }
        class Poll {
            number
        }
        EMS *-- "*" SpecificElection
        EMS *-- "*" Election
        EMS *-- "*" ElectedBody
        EMS *-- "*" Person
        EMS *-- "*" ElectionRole
        EMS *-- "*" PollingStation
        ElectedBody *-- "*" Position
        PollingStation *-- "*" Poll
        Person "1" -- "0..2" ElectionRole
        ElectionRole <|-- Candidate
        ElectionRole <|-- Voter
        Election "1" -- "0..*" SpecificElection
        Election "1" -- "0..*" ElectedBody
        Election "1" -- "0..*" Position
        SpecificElection "1" -- "0..*" Poll
        Voter "0..*" -- "1..*" Poll
    ```

    The solution also has three ternary associations, drawn as diamonds. Mermaid cannot draw them, so here they are as a table:

    | Ternary association | Ends (multiplicity) | Association class |
    |---|---|---|
    | Vote count | Candidate (0..\*), Poll (0..\*), Position (0..1) | Result, with attribute count |
    | Candidacy | Candidate (0..\*), Position (0..1), SpecificElection (0..\*) | Candidacy, with attribute incumbent |
    | Voter registration | Voter (0..\*), Position (0..\*), SpecificElection (0..\*) | none drawn; a note suggests the name VoterRegistration |

    The notes on the solution explain the design:

    - A Poll is unique to one specific election. A Position is shared among specific elections.
    - ElectionType could also be a Boolean.
    - One Election can cover several elected bodies, such as a school board and a mayor at the same time.
    - An ElectionRole (Candidate or Voter) is reused across specific elections, so the same role can be played in several situations. A Person has at most two roles.

    The privacy rule is modelled by leaving things out. There is no association between Voter and Candidate, and no "voted" flag on Voter. Votes exist only as Result.count per candidate, poll and position.

??? success "Model answer: EMS state machines (constructed)"
    No official solution was posted; this answer follows the lecture rules (09 UML p.20). The classes come from the official domain model above.

    **SpecificElection**

    ```mermaid
    stateDiagram-v2
        [*] --> Scheduled : date set
        Scheduled --> NominationsOpen : nominations open
        NominationsOpen --> NominationsClosed : nomination deadline
        NominationsClosed --> Voting : election date reached
        Voting --> Counting : polls close / close to each Poll
        Counting --> Completed : all polls reported
        Completed --> [*]
    ```

    **Poll**

    ```mermaid
    stateDiagram-v2
        [*] --> Assigned : created for specific election
        Assigned --> Open : polls open
        Open --> Closed : close
        Closed --> Reported : counts entered / Result.count set per candidate
        Reported --> [*]
    ```

    **Candidacy**

    ```mermaid
    stateDiagram-v2
        [*] --> Nominated : candidate registers for position
        Nominated --> Withdrawn : withdraw
        Nominated --> OnBallot : nominations close
        OnBallot --> Elected : counting done [highest total count]
        OnBallot --> Defeated : counting done [not highest total count]
        Withdrawn --> [*]
        Elected --> [*]
        Defeated --> [*]
    ```

    The Candidacy guards read Result.count, so the Poll machine's action that sets the counts is shown. The "close to each Poll" action links the SpecificElection machine to the Poll machines.

### Exercises 2, 4, 5 and 6: further practice

Model these the same way: a domain model, then three state machines.

- **GIS.** A map has a scale, a name, the latitude and longitude of its top-left corner, a height and width in metres, and a set of features. Every feature has a name. A point feature has one coordinate, and each type of point feature (tower, peak) has a bitmap symbol. A curve feature has a list of points, and each type of curve feature (road, railway, river) has a line pattern: colour, thickness, dash length and gap length. A region feature is like a curve but closed, with an optional fill pattern that is a bitmap or a colour.
- **ISO (OOBank investments).** The investment division manages mutual funds and investors' portfolios. An investor has several advisors at a time, each specialised in a type of investment. Investors make transactions that may carry a commission, paid to the advisor who arranged the transaction. Each investment records the number of units, its value today and the amount originally invested. A fund invests in securities: stocks, bonds or other mutual funds. A fund has advisors too, and is managed by OOBank or another fund company, which may manage several funds.
- **MPC (manufacturing plant).** Ten assembly lines. A product run allocates a line to a product for a fixed period and a set number of units. Each product is built in steps, and each robot does exactly one step. A product is made of parts, which are bought from suppliers or are smaller products built in earlier runs. Each step assembles a subset of the parts, which wait in numbered bins. Each completed assembly gets a serial number, recorded on the order when it is sold.
- **WDS (woodworking design).** Users store designs, which may have variants with substituted parts. A design is made of atomic components (wood pieces, hardware) and a hierarchy of assemblies, and assemblies and components can be reused. A wood piece has a 3-D geometry, a recommended wood type and a sequence of cuts. The geometry is made of arcs and line segments joined at vertices, and these outline faces. A junction is described by the faces that touch.

??? success "Modelling hints (constructed)"
    No official solution was posted; this answer follows the lecture rules (09 UML p.11).

    | System | Key structure |
    |---|---|
    | GIS | `Map 1 ◆ * Feature`. Abstract Feature (name) with subclasses PointFeature, CurveFeature and RegionFeature. Region can specialise Curve. Feature types are classes (PointFeatureType with symbol, CurveFeatureType with LinePattern): abstraction-occurrence. A curve has an ordered list of Points {ordered}. FillPattern is 0..1. |
    | ISO | `Investor * -- * Advisor`; `Transaction * -- 1 Investor` and `Transaction * -- 0..1 Advisor` (commission). Abstract Security with subclasses Stock, Bond and MutualFund. MutualFund is itself a Security, so a fund can hold funds. Investment (units, originalAmount, currentValue) links a holder to a Security. `FundCompany 1 -- * MutualFund`, with OOBank as one FundCompany. |
    | MPC | ProductRun links AssemblyLine and Product (period, unit count). `Product 1 ◆ * Step`, `Robot 1 -- 1 Step`. Abstract Part with subclasses PurchasedPart and Product, so a product can be a part. Bin (number) holds parts. `Assembly * -- 0..1 Order`; Assembly has a serialNumber. |
    | WDS | Composite pattern: abstract DesignElement with subclasses Component and Assembly, and `Assembly * -- * DesignElement` for reuse. Component has subclasses WoodPiece and Hardware. `Design 1 -- * Variant`. `WoodPiece 1 ◆ * Face`, `Face * -- * Edge` (Arc or LineSegment), `Edge * -- 2 Vertex`. `Junction * -- 2 Face`. |

    Lifecycles worth drawing: ProductRun (Scheduled, Running, Completed), Order (Received, Filled, Shipped), Transaction (Requested, Executed, Settled) and Design (Draft, Variant created, Archived).

## Tutorial 2: Characteristics of Good Requirements

**What it practises:** writing and critiquing requirements, and the business, user and system levels, [Section 1](s01-fundamentals.md).

### The rules

The tutorial deck gives the anatomy of a good requirement (Good Requirements deck slide 2). Take *"The Online Banking System shall allow the Internet user to access her current account balance in less than 5 seconds."* It names the system under discussion, uses a verb with an identifier (shall or must), states a positive end result, and gives a measurable quality criterion.

Each requirement is a complete sentence with a subject (the system) and a predicate. Use "shall" for mandatory and "may" for optional. It must be feasible, needed and testable, and also clear, unambiguous, precise, one thought, prioritised and given an ID (slides 4, 14).

| Pitfall | Danger signs (slides 5-9) |
|---|---|
| How instead of what (over-specification, designing the system) | names of components, materials, software objects, database fields |
| Let-out or escape clauses | if, but, when, except, unless, although |
| Ambiguity | "or" making a compound requirement; definition by examples only; etc., and so on |
| Vague terms | user-friendly, highly versatile, flexible, to the maximum extent, approximately, as much as possible, minimal impact |
| Multiple requirements in one | and, or, with, also |
| Rambling | long sentences, arcane language, references to unreachable documents |
| Speculation | usually, generally, often, normally, typically |
| Suggestions | may, might, should, ought, could, perhaps, probably |
| Wishful thinking | 100% reliable, safe, handle all failures, fully upgradeable, run on all platforms |

Three quick tests (slides 11-13):

- **What versus how:** does it say what is needed, or how to build it?
- **Negation:** would anyone argue for the opposite? Nobody wants unreliable software, so "The software shall be reliable" says nothing.
- **Find the test:** if no test exists, or the only test is silly ("look, here it is!"), the requirement is problematic. "The car shall have an engine" fails.

Always ask "Why?" or "What is the purpose of this?" (slide 14).

### Exercise 1: In-class critiques

Find every problem in each requirement.

1. The Internet User quickly sees her current account balance on the laptop screen.
2. The Easy Entry System shall be easy to use and require a minimum of training except for the professional mode.
3. The Easy Entry Navigator module shall consist of order entry and communications, order processing, result processing, and reporting. The Order Entry module shall be integrated with the Organization Intranet System and results are stored in the group's electronic customer record.
4. The Easy Entry System may be fully adaptable to all situations and often require no reconfiguration by the user.
5. Which of these says what and which says how? (a) The system shall use Microsoft Outlook to send an email to the customer with the purchase confirmation. (b) The system shall inform the customer that the purchase is confirmed within 2 minutes of the confirmation.

??? success "Official answer for 1 (Good Requirements deck slide 3); 2 to 5 constructed"
    **1.** Official (slide 3): it is a requirement on the user, not the system. It has no identifier for the verb ("shall"). "Quickly" is a vague quality criterion. "On the laptop screen" is how, not what.

    For 2 to 5 the deck shows only the question. No official solution was posted; this answer follows the lecture rules on slides 5-11.

    | # | Problems | Better |
    |---|---|---|
    | 2 | Two requirements in one ("and"). "Easy to use" and "a minimum of training" are vague and untestable. "Except for the professional mode" is an escape clause. | *The Easy Entry System shall allow a trained clerk to enter an order in at most 2 minutes.* *The Easy Entry System shall allow a new clerk to enter orders unaided after 1 hour of training.* Write separate requirements for the professional mode. |
    | 3 | Several requirements in one, rambling. "Shall consist of ... modules" designs the system (how). "Integrated with" is vague. The last clause has no "shall" and states storage (how). | One requirement per need, each with a shall: *The Easy Entry System shall record each order result in the customer's electronic record within 1 minute of the result.* |
    | 4 | "May" is optional, so developers will ignore it. "Fully adaptable to all situations" is wishful thinking. "Often" is speculation. "By the user" puts the focus on the actor. | Name the situations it must handle, measurably: *The Easy Entry System shall support orders in English and French without reconfiguration.* |
    | 5 | (a) is how: it names a product (Outlook) and a channel (email). (b) is what: it states the result and a measurable time. | Keep (b). |

### Exercise 2: Critique and rewrite

The handout's exercise (Tut 2 Handout; Exercise deck slides 2-3). For each requirement, say whether it is correctly written. If not, explain why and write a better version.

**1. Electronic library system**, available to users from 07:00 to 22:00 every day.

- a. The electronic library system shall prevent a borrower from borrowing more than 5 books.
- b. The electronic library system shall create a backup of the list of daily loans at 02:00 and allow the administrator to view this list at will.
- c. The electronic library system shall ensure that only authorized members can borrow books.
- d. The borrower shall renew her membership every year.
- e. Upon request from an authorized borrower, the electronic library system shall display the list of currently borrowed books within 3 seconds.
- f. The electronic library system shall provide foolproof identification of all borrowers to prevent any unauthorized access to their account.
- g. The borrower may use the electronic library system to query the availability of books by providing the author's name and to print the resulting list.
- h. The electronic library system shall send an email to the borrower when her hold is ready for pickup.

**2. ATM system.** Readers know that ATM means Automated Teller Machine.

- a. Often an ATM user may usually perform multiple transactions during a single account session.
- b. The price of the ATM shall not exceed $30,000 and allow the maintainer to request a notification be posted to indicate to all ATM users that the system is about to become unavailable.
- c. The ATM user shall be able to view the current account balance after an update within 5 seconds.

**3. System/software requirements (elevator)**

- a. The elevator control software shall position the elevator cabin on the most frequently used floor.
- b. The system shall move the elevator cabin to the required floor.
- c. The system shall have one backup processor.
- d. The system shall have a speedometer.

**4. NASA system requirements.** SAFER is Simplified Aid for EVA Rescue, FTA is Flight Test Article, EVA is Extravehicular Activity and EMU is Extravehicular Mobility Unit.

- a. The SAFER FTA shall be stowed in the Orbiter Airlock Stowage Bag for launch, entry, landing, and on-orbit.
- b. The SAFER FTA shall be operated by an EVA Crewmember wearing EMU sizes medium through extra large without limiting suit mobility.

**5. An airplane and one of its subsystems.** What is wrong with these two?

- a. The A999 airplane shall be capable of operating over a planned operational life of twenty (20) years.
- b. The flight control subsystem shall have an operational life of twenty (20) years.

??? success "Official answer (Exercise deck slides 5-23; same text in the Tut 2 Solution .doc)"
    | # | Problem | Suggested wording |
    |---|---|---|
    | 1a | Ambiguous: 5 in total, at once, or each time? Only books, or CDs and DVDs too? | The electronic library system shall prevent a borrower from having more than 5 items borrowed at any time. |
    | 1b | Two requirements in one. The time is ambiguous (am or pm) and too restrictive. "At will" is unclear, even superfluous. Assumes "list of daily loans" is in the glossary. | The electronic library system shall create a backup of the list of daily loans between 02:00am and 05:00am. The electronic library system shall allow the administrator to view the list of daily loans. |
    | 1c | Correct, except books versus items. Assumes "authorized members" is in the glossary. | The electronic library system shall ensure that only authorized members can borrow items. |
    | 1d | A requirement on the borrower, not the system. "Every year" is unclear. Assumes "activation date" is in the glossary. | The electronic library system shall accept renewal of a borrower's membership between 330 and 600 days, inclusive, after the borrower's last activation date. |
    | 1e | Slightly ambiguous: whose borrowed books? "Display" implies a screen (how, not what). Books versus items. | Upon request from an authorized borrower, the electronic library system shall report the list of her currently borrowed items within 3 seconds. |
    | 1f | Wishful thinking (unrealistic) and unverifiable. It reads like a goal with a rationale. | The electronic library system shall identify borrowers with an error rate of less than 1%. |
    | 1g | Two requirements in one. "May" implies choice. Focus is on the actor, not the system. Books versus items. | The electronic library system shall allow a borrower to query the availability of items by providing the author's name. The electronic library system shall allow a borrower to print the results of her availability query. |
    | 1h | Describes the operation (email is how). When to inform the borrower is ambiguous. | The electronic library system shall inform the borrower that her hold is ready for pickup at the latest 24 hours after her hold has become available for pickup. |
    | 2a | "May" implies choice. Focus is on the actor. "Often" and "usually" are ambiguous. | The ATM system shall allow multiple transactions during a single account session. |
    | 2b | Two requirements in one. Which price is meant is ambiguous. The second part is verbose and ungrammatical. | The development cost of the ATM system shall not exceed $30,000. The ATM system shall allow maintenance personnel to inform ATM users that the system is unavailable. |
    | 2c | Focus is on the actor, not the system. | Upon request of the ATM user, the ATM system shall report her account balance within 5 seconds 95% of the time. |
    | 3a | Wrong level: software alone cannot move the cabin. | The elevator system shall position the elevator cabin on the most frequently used floor after being idle for more than 2 seconds. |
    | 3b | Ask why: what is the reason for moving the cabin? | The system shall transport its load to the required floor. |
    | 3c | What versus how. The only test is "yes, there is the backup processor". | The system shall be able to operate if one processor fails. |
    | 3d | What versus how. The only test is "yes, there is the speedometer". | The system shall measure its travel speed. |
    | 4a | Describes an operation instead of a requirement on the environment. | The SAFER FTA shall be designed for the stowage environment of the Airlock Stowage Bag for launch, entry, landing, and on-orbit as defined in TBD. |
    | 4b | Two thoughts in one. Describes the operation. Suit mobility cannot be verified, so state it as a goal. | The SAFER FTA shall be designed for use with EMU sizes medium through extra large. The SAFER FTA should not limit EVA Crewmember mobility. |
    | 5a | Correct. | Keep it. |
    | 5b | Delete it. A subsystem does not need to repeat a requirement already stated for the whole system. | (none) |

    For 2c the deck also offers a split version, factoring the performance part out (slide 15): *The ATM system shall allow the ATM user to view her account balance.* *The ATM system shall respond to transactions requested by the ATM user within 2 seconds 95% of the time.* *The ATM system shall complete transactions requested by the ATM user within 10 seconds 95% of the time.*

    Note 4b's "should" in the rewrite. It is deliberate: the deck turns an unverifiable property into a stated goal rather than a "shall".

### Exercise 3: Business, user and system requirements

For one of the Tutorial 1 systems, write several related business, user and system requirements. The airline kiosk example: *"Airline wants to reduce counter staff costs by 25%."* (business), *"Passengers check in for a flight using an airport kiosk."* (user), *"Kiosk shall print boarding passes upon successful check-in."* (system) (Exercise deck slide 24).

??? success "Official answer (Exercise deck slides 25-27)"
    The deck answers for BAMS.

    **Business requirements** (slide 25)

    - The bank wants to reduce the time required for an account transaction by 40%.
    - The bank wants to reduce the cost of counter staff by 25%.

    **User requirements** (slide 26)

    - The customer deposits a cheque into her checking account.
    - The customer transfers money from one of her checking accounts to another one of her checking accounts.
    - The customer makes a mortgage payment from her checking account.
    - The customer pays her credit card bill from her checking account.
    - The customer requests a secondary credit card for her credit card account.

    **System requirements** (slide 27)

    - The BAMS application shall determine the account holder, account number, recipient of the cheque, date, and amount given an image of a deposited cheque.
    - The BAMS application shall reject a deposited cheque with a date that is more than 180 days before the deposit date.
    - The BAMS application shall increase the balance of the account to which a cheque is deposited with the amount of the deposited cheque.
    - The BAMS application shall place a one-week hold on any amount deposited into a checking account from a deposited cheque.
    - The BAMS application shall transfer a given amount from one account to another account.
    - The BAMS application shall forward a request for a secondary credit card from the customer to the customer's personal banker.
    - The BAMS application shall allow a personal banker to approve or deny a request for a secondary credit card.
    - The BAMS application shall inform the customer of the decision of her personal banker regarding a request for a secondary credit card.

    Note the forms. Business requirements state a measurable benefit for the organisation. User requirements describe what the user does, with no "shall". System requirements name the system and use "shall". The levels trace: the cheque-image requirements support "deposits a cheque", which supports cutting counter staff costs.

## Tutorial 3: Vision, Scope and Personas

**What it practises:** vision statements and context diagrams, [Section 2](s02-inception.md); stakeholders and personas, [Section 3](s03-elicitation.md).

Use the Tutorial 1 problem descriptions (Tut 3 deck slide 2). The deck works BAMS and GIS (slide 3). For BAMS, the deck frames the system as online account access for OOBank customers: balances, bill payments, transfers, investments and cheque orders. For GIS, it frames it as tools for map makers to understand geographical patterns, with spatial images, map information and geographical data.

1. Write a vision statement with the template: For [target customer] / Who [need or opportunity] / The [product name] / Is [product category] / That [key benefit] / Unlike [primary alternative or current process] / Our product [primary differentiation].
2. Draw a context diagram showing the system's boundary.
3. List as many stakeholders as you can.
4. Write a detailed persona for a user of the system.

Before writing, answer the deck's prompts (slides 5, 12). For the vision: who is the target customer and what do they need, what type of product is it, what benefit does it give, and what do customers do today that improves? For the context diagram: what is outside the boundary, which external entities exchange information with the system, and what flows each way?

??? success "Official answer: vision statements (Tut 3 deck slides 6-10)"
    **BAMS** (slide 8). For OOBank customers who want easy and convenient banking services, the Bank Accounts Management System is an online accounts management system that will provide them access to their accounts anytime and from anywhere in the world. The system will be able to display balances, do bill payments, transfer funds, monitor investments, and order cheques. This will also allow the bank to save around 50% on the cost of transactions and attract new customers to their business. Unlike the current process of physically going to the bank, our product will provide users instant feedback on their account transactions and save users time as waiting in line at a bank will be a thing of the past.

    **GIS** (slide 10). For map makers who want to analyze and understand geographical patterns, the Geographical Information System is an information system that can produce 3-dimensional spatial images and allow users to access further information about specific areas on a map. It will help them to capture, preserve, and display data related to positions on Earth's surface and compare natural features with human activities. Unlike the current system of manually creating and updating maps, our product will allow users to include digital and photographic data in a less expensive and time-saving manner.

    | Template slot | BAMS (slides 6-7) | GIS (slide 9) |
    |---|---|---|
    | For / Who | OOBank customers wanting easy, convenient banking | Map makers studying geographical patterns |
    | Is | An online accounts management system | An information system |
    | That | Access anytime, anywhere: balances, bills, transfers, investments, cheques | Spatial images and information about areas on a map |
    | Unlike | Going to a branch and waiting in line | Creating and updating maps by hand |
    | Our product | Instant feedback, less time, 50% lower transaction cost for the bank | Digital and photographic data, less time and cost |

??? success "Official answer: context diagrams (Tut 3 deck slides 13-14)"
    BAMS (slide 13). The system is one central node. Every flow is labelled and has a direction.

    ```mermaid
    flowchart LR
        BAMS((BAMS))
        BE[Bank Employee]
        CR[Credit Rating Company]
        IC[Insurance Company]
        PA[Property Appraiser]
        CC[Credit Card Application]
        BM[Bank Manager]
        CU[Customer]
        BE -- Authorization --> BAMS
        BAMS -- Confirmation --> BE
        BAMS -- Credit rating check --> CR
        CR -- Credit rating --> BAMS
        BAMS -- Insurance application --> IC
        IC -- Confirmation --> BAMS
        BAMS -- Property details --> PA
        PA -- Property value --> BAMS
        BAMS -- Card application --> CC
        CC -- Approval --> BAMS
        BM -- Query --> BAMS
        BAMS -- Reports --> BM
        CU -- Transaction details --> BAMS
        BAMS -- Transaction receipt --> CU
    ```

    GIS (slide 14):

    ```mermaid
    flowchart LR
        GIS((GIS))
        TP[3rd Party Users]
        MM[Map-maker]
        TP -- Query --> GIS
        GIS -- Response --> TP
        MM -- Map data --> GIS
        GIS -- Map visualization --> MM
    ```

??? success "Official answer: stakeholders (Tut 3 deck slides 16-17)"
    **BAMS:** bank, bank manager, personal banker; IT department, finance department; software engineer, security expert; credit rating company, property appraiser, insurance agent; customer, loan customer, shareholder, government, website hacker.

    **GIS:** map-maker, software engineer, usability expert; GIS domain expert, GIS researcher, geographer; government official, meteorologist; traffic engineer, city planner, tourist.

    The lists include negative stakeholders (website hacker) and people who never use the system but are affected by it (government, shareholder, city planner).

??? success "Official answer: persona (Tut 3 deck slides 19-20)"
    **Emily / Managing everyday finances** (BAMS). A 32-year-old working professional and OOBank customer. A busy weekday schedule makes branch hours inconvenient, so she wants to bank online from home, work or while travelling. She checks balances, pays bills and transfers funds regularly, monitors investments occasionally, and sometimes orders cheques. She values speed and immediate confirmation. She is comfortable with websites but not interested in technical details. To her, a good system is convenient, accessible and makes her confident her transactions went through.

    | Field | Content |
    |---|---|
    | Domain knowledge 4/10 | Knows balances, bill payments, transfers, investments, cheques |
    | Technical knowledge 5/10 | Comfortable online, no specialised knowledge |
    | Experience 6/10 | Traditional banking and some online services |
    | Typical activities | Check balances, pay bills, transfer between accounts, monitor investments, order cheques |
    | Drivers | Save time, avoid trips to the bank, bank outside branch hours |
    | Goals | Access accounts anytime and anywhere, see balances quickly, pay and transfer online, monitor investments, order cheques without a branch visit |
    | Pain points | Waiting in line, visiting during business hours, time lost on routine transactions, not knowing at once whether a transaction completed |

    Every activity, driver, goal and pain point concerns the banking system. That is the test the course applies to personas ([Section 3](s03-elicitation.md)).

## Tutorial 4: Brainstorming and Design Thinking

**What it practises:** brainstorming as an elicitation technique, the storm (diverge) and calm (converge) phases, [Section 4](s04-elicitation-techniques.md).

The tutorial was a group workshop on "Digital solutions to improve public transit with autonomous vehicles" (Tut 4 slides p.1). Brainstorming has two parts (p.2):

| Diverge (storm) | Converge (calm) |
|---|---|
| Generate as many ideas as possible | Review and filter ideas |
| Quantity, not quality | Combine, clarify, prioritise, improve |
| Wild ideas are welcome | Keep the best idea or ideas |

The activities, in order:

1. **Forget immediate interests** (p.4). Name your preferred solution and a new one you tried recently, then put those preferences aside.
2. **Magic wand** (p.5). What is the biggest problem with current solutions? If you could use a magic wand once, what one thing would you change? Compare with a partner and find something in common.
3. **WIBGI** (p.6). Finish "Wouldn't it be great if...", as in "Wouldn't it be great if we could watch television in color" in the days of black-and-white TV. Read others' WIBGIs, add more, and sort them from most to least radical.
4. **Be radical** (p.7). Agree on one or two important problems, look for new ways to improve or think about them, and make a poster of the group's most radical idea. A "radical-o-meter" raises the alarm when ideas get mundane. Aim for "wow!".
5. **Rate the ideas** (p.8). Each group pitches its idea in 2 minutes, and everyone rates its "wow!" factor from 1 to 10.

**Exercise.** (a) Which activities are divergent and which convergent, and why does the order matter? (b) Do steps 2 and 3 yourself for the transit topic.

??? success "Model answer (constructed)"
    No official solution was posted; this answer follows the lecture rules (04 Elicitation Techniques Part 1 pp.15-16, 20).

    **(a)** Steps 1 to 4 diverge: they aim at many, unusual ideas with no criticism. Step 1 removes the anchor of existing favourites. The magic wand and WIBGI give a frame that invites ideas without judging them, and the radical-o-meter stops the group settling for safe ideas too early. Step 5 converges: ideas are presented, compared and rated, and the best is kept. Diverging first matters because criticism during the storm kills ideas and pushes the group toward groupthink. Design thinking is the same divergent-then-convergent pattern applied to a user-centred problem.

    **(b)** Example answers:

    - *Problem:* buses are unreliable at night and far from many homes.
    - *Magic wand:* a vehicle comes to my door within 5 minutes, at any hour.
    - *WIBGIs, most to least radical:* wouldn't it be great if transit had no fixed routes at all; if an autonomous shuttle met every metro train at my station; if I could book a seat on the next driverless bus from my phone; if the app told me exactly when my bus will arrive.

    In the converge step, the group might keep "on-demand autonomous shuttles from the metro station". That could become a vision statement ([Section 2](s02-inception.md)) and then user and system requirements.

## Tutorial 5: User stories, use cases and requirements

**What it practises:** user stories, use case diagrams and use case specifications ([Section 5](s05-use-cases.md)); functional and non-functional requirements written at the right level ([Section 1](s01-fundamentals.md)); and traceability from stories to use cases to requirements ([Section 12](s12-traceability.md)).

For each problem the handout asks you to (Tut 5 handout p.1):

- (a) write user stories;
- (b) draw a use case diagram (only the diagram);
- (c) trace the user stories to the use cases;
- (d) write functional and non-functional requirements related to the use cases;
- (e) trace the use cases to the requirements;
- write one complete use case specification. The slides pick **Sell Item by Auction** for Exercise 1 and **Buy Drink** for Exercise 2 (Tut 5 slides pp.2, 13).

The official specifications use structured keywords. **VALIDATES THAT** is a check, **DO ... UNTIL** is a loop, and **INCLUDE USE CASE** calls another use case. **RFS bf 3** says the alternative branches off basic-flow step 3. A **bounded** alternative may happen at any step in a range. **RESUME STEP** returns to the main flow and **ABORT** ends the use case.

### Exercise 1: Auction

Your team builds an online system for English-style auctions, meant to rival eBay and uBid. Its innovation is that it guarantees every bid is solvent.

- Every user must enrol, then log on for each session. Users can then sell, buy or browse auctions.
- Customers hold credit with the system, which secures every bid. They raise it by asking the system to debit their credit card.
- A seller starts an auction by giving the goods, a minimum bid price, a reserve price, a start date and a duration (e.g. 30 days). The seller can cancel until the auction starts.
- To follow an auction, a customer joins it, and only active auctions can be joined. A participant can bid, or post on the auction's bulletin board, which the seller and current participants see.
- A bid is valid if it exceeds the minimum bid increment over the previous high bid, and if the bidder's credit covers the sum of all their pending bids. Customers may bid in as many auctions as they like until each closes.
- When an auction closes, the system checks that the highest bid meets the reserve price. If it does, the system credits the seller with the highest bid minus a commission.
- The system is highly concurrent. Clients bid against each other in parallel, and one client can bid in several auctions while raising their credit.

Do tasks (a) to (e), then write the full specification of **Sell Item by Auction**.

??? success "Official answer: user stories and story-to-use-case trace (Auction solution p.1; Tut 5 slides pp.3-4, 9)"
    | ID | User story |
    |---|---|
    | US1 | As a seller, I want to sell an auction item at a reserve price so that I can make a profit. |
    | US2 | As a seller, I want to enrol in the auction system so that I can get paid for a sold auction item. |
    | US3 | As a buyer, I want to participate in an auction so that I can acquire an auction item at a price that is reasonable to me. |
    | US4 | As a buyer, I want to search the auction site so that I can find an auction item which is of interest to me. |
    | US5 | As a buyer, I want to enrol in the auction system so that a bought auction item can be delivered to me. |
    | US6 | As an auction site owner, I want a buyer to debit her credit card before an auction so that the debited amount can be used as a security for her bids. |
    | US7 | As an auction site owner, I want to earn a commission on a sold auction item so that I can make a profit. |
    | US8 | As a customer, I want to log into the auction system so that any of my transactions can only be performed by me. |
    | US9 | As a buyer, I want my funds for a bought auction item to be held by the auction system until I have received the auction item so that I will not be ripped off by a fraudulent seller. |
    | US10 | As the auction site owner, I want to ban fraudulent sellers so that the reputation of the auction site remains high. |

    US1 to US8 come straight from the description. US9 and US10 are extra features the solution adds.

    | Use case | User stories |
    |---|---|
    | Enrol | US2, US5 |
    | Identify | US8 |
    | Transfer Credit | US6 |
    | Search for Auction Item | US4 |
    | Buy Item under Auction | US3 |
    | Sell Item by Auction | US1 |
    | Close Auction | US1, US3, US5 (currently not satisfied!), US7 (currently not satisfied!), US9 (currently not satisfied!) |
    | none | US10 |

    **The lesson is in the gaps.** The trace shows that Close Auction does not yet take the commission (US7), hold funds until delivery (US9) or arrange delivery (US5). It also shows that no use case covers banning sellers (US10). A trace table exists to expose exactly this.

??? success "Official answer: use case diagram (Auction solution p.2; Tut 5 slides p.5)"
    ```mermaid
    flowchart LR
        CU["Customer"]
        BU["Buyer"]
        SE["Seller"]
        CC["Credit Card Company"]
        subgraph AS["Auction System"]
            EN(["Enrol"])
            ID(["Identify"])
            TC(["Transfer Credit"])
            BI(["Buy Item under Auction"])
            SI(["Search for Auction Item"])
            CA(["Close Auction"])
            SL(["Sell Item by Auction"])
        end
        BU -->|"is a"| CU
        SE -->|"is a"| CU
        CU --- EN
        CU --- ID
        CU --- TC
        TC --- CC
        BU --- BI
        BU --- CA
        SE --- CA
        SE --- SL
        BI -.->|"include"| SI
        BI -.->|"include"| CA
        SL -.->|"include"| CA
    ```

    - Buyer and Seller generalize to Customer, so both inherit Enrol, Identify and Transfer Credit.
    - Credit Card Company is a secondary actor outside the boundary.
    - Both Buy Item under Auction and Sell Item by Auction always end in Close Auction, so they include it.

??? success "Official answer: Sell Item by Auction specification (Auction solution p.3; Tut 5 slides pp.6-8)"
    | Field | Value |
    |---|---|
    | Use case | Sell Item by Auction |
    | Brief description | The intention of the Seller is to sell an item by auction. |
    | Precondition | The Seller has already identified herself to the System. |
    | Primary actor | Seller |
    | Secondary actors | None |
    | Dependency | INCLUDE USE CASE Close Auction |

    **Basic flow**

    1. Seller informs System about the item to be auctioned, its minimum bid price and reserve price, and the start and end date of the auction.
    2. System VALIDATES THAT the minimum price is less than or equal to the reserve price.
    3. System VALIDATES THAT the start date is after today and before the end date of the auction.
    4. System records the auction item.
    5. System starts the auction on its starting date.
    6. INCLUDE USE CASE Close Auction.

    Postcondition: the System has recorded the details of the auction item, and the auction of the auction item has completed.

    **Alternative flows**

    | Flow | Branches at | Steps | Postcondition |
    |---|---|---|---|
    | af1 (specific) | bf 2 | System informs Seller that the minimum price must be less than or equal to the reserve price; RESUME STEP bf 1 | None |
    | af2 (specific) | bf 3 | System informs Seller that the start date must be after today and before the end date; RESUME STEP bf 1 | None |
    | af3 (bounded) | bf 1-6 | Seller cancels the auction; System VALIDATES THAT the auction has not yet started; System deletes the auction item from its records; System informs Seller that the auction has been cancelled; ABORT | The System has not recorded the auction item; the auction is not scheduled |
    | af4 (specific) | af3 step 2 | System informs Seller that the auction has already started and cannot be cancelled anymore; RESUME STEP bf 6 | The auction is not cancelled and still active |

    The slides show only the basic flow and af1 (Tut 5 slides pp.7-8). The posted solution adds af2 to af4. The cancellation rule from the description ("cancel as long as the auction has not started") becomes a bounded flow af3 with its own failure branch af4.

    **The other two specifications, by key points**

    | Use case | Key points |
    |---|---|
    | Buy Item under Auction (pp.2-3) | Primary actor Buyer, who has already identified herself. Step 1 includes Search for Auction Item. Buyer asks to join; System VALIDATES THAT the auction has started (af1: not started, ABORT) and has not closed (af2: closed, ABORT). Then DO: Buyer bids; System VALIDATES THAT the bid is solvent (af3: insufficient funds, bid not recorded, RESUME at the UNTIL step) and over the minimum increment (af4: same handling); System records the bid; UNTIL the auction ends. Last step includes Close Auction. |
    | Close Auction (p.4) | Precondition: the auction's end date has passed. Primary actor Seller, secondary actor Buyer. System closes the auction and VALIDATES THAT the highest bid is at least the reserve price. It withdraws the highest bid from the Buyer's account, deposits it into the Seller's account, informs both of their balances, and tells losing bidders they were outbid. af1: the highest bid is below the reserve, so both are informed, ABORT, and no balance changes. No commission is taken, which is why US7 is "currently not satisfied". |

??? success "Official answer: requirements and use-case-to-requirement trace (Auction solution pp.4-5; Tut 5 slides pp.10-12)"
    **Functional requirements**

    | ID | Requirement |
    |---|---|
    | REQ1 | The auction system shall allow a seller to put an item up for auction by specifying its name, its minimum bid price and reserve price, and the start and end date of the auction. |
    | REQ2 | The auction system shall verify that the minimum bid price of an auction item is lower or equal to its reserve price. |
    | REQ3 | The auction system shall verify that the start date of an auction is after the date an auction item is entered into the auction system. |
    | REQ4 | The auction system shall verify that the start date of an auction is before its end date. |
    | REQ5 | The auction system shall allow a bid to be made for an auction item on or after the start date of the auction item and before or on its end date. |
    | REQ6 | The auction system shall allow a seller to cancel the auction of an auction item before the start date of the auction item. |

    **Non-functional requirements** (the "Kind" column is our label, not the solution's)

    | ID | Kind | Requirement |
    |---|---|---|
    | REQ7 | Security | The auction system shall require a customer to be authenticated to sell an auction item. |
    | REQ8 | Response time | In 95% of all cases, the auction system shall have a maximum response time of 3 seconds between the request to sell an auction item and its confirmation. |
    | REQ9 | Throughput | In 95% of all cases, the auction system shall have a minimal throughput of 100 requests to sell an auction item per minute. |
    | REQ10 | Capacity | In 95% of all cases, the auction system shall be able to support a minimum of 100 concurrent sellers. |
    | REQ11 | Accuracy | The auction system shall support a precision of at least 1/10^6 for each calculation. |
    | REQ12 | Availability | The auction system shall meet or exceed 99.9% uptime. |
    | REQ13 | Usability | The auction system shall enable at least 80% of sellers to sell an auction item within 10 minutes without any training provided. |

    | Use case | Requirements |
    |---|---|
    | Enrol | REQ12 |
    | Identify | REQ7, REQ12 |
    | Transfer Credit | REQ12 |
    | Search for Auction Item | REQ12 |
    | Buy Item under Auction | REQ5, REQ12 |
    | Sell Item by Auction | REQ1, REQ2, REQ3, REQ4, REQ5, REQ6, REQ8, REQ9, REQ10, REQ11, REQ12, REQ13 |
    | Close Auction | REQ12 |

    **What to copy from this answer:**

    - Every requirement has the system as its subject, uses "shall" and has an ID.
    - Each functional requirement maps to a step or alternative of the use case: REQ2 is bf 2, REQ3 and REQ4 are bf 3, and REQ6 is af3.
    - Each NFR has a measurable criterion: a percentile, a time, a rate, a count or a percentage.
    - The solution notes that most NFRs could be stated for all interactions, not only for selling. Availability (REQ12) already is, so it traces to every use case.
    - REQ8 to REQ13 are not stated in the use case text but relate to it.

### Exercises 2 and 3: Vending machine system and vending machine software system

A drink vending machine is a reactive system. Its physical parts are:

- drink shelves;
- a sensor that detects a delivered drink;
- drink selector buttons;
- lights showing drink availability;
- a display, a coin slot and a cancel button;
- a money box that stores coins;
- a small terminal inside the machine for the service person.

Customers and the service person interact with these parts. Software coordinates them, receiving messages from them and sending commands to them.

- To buy, the customer selects a drink and then inserts coins. When the amount reaches or exceeds the price, the drink is delivered with any change. If the drink cannot be delivered, the sale is cancelled.
- The money box has three collectors. The first holds coins until the sale completes or is cancelled, and it is big enough for the most expensive drink. The second receives those coins after the drink is delivered. It has limited capacity and must be emptied by the service person; when it is full, the machine goes out of service. The third holds a fixed stock of 25-cent coins for change.
- If no change is left and the customer does not insert the exact amount, "no change" is displayed and the money is returned.
- The machine accepts 25-cent, 1-dollar and 2-dollar coins. Prices are multiples of 25 cents.
- Each shelf holds one beverage kind at one price. The number of shelves and each shelf's capacity are fixed, and the shelves start empty.
- Only authorized personnel may service the machine, for example to replenish a shelf or change a price.

**Exercise 2** treats the whole **Vending Machine System**, hardware included. **Exercise 3** treats only the **Vending Machine Software System**. Do tasks (a) to (e) for each, and write the full **Buy Drink** specification. For Exercise 3, also trace the Exercise 2 system requirements to the Exercise 3 software requirements (Tut 5 handout pp.1-2; Tut 5 slides p.13).

Before you start, decide which parts are inside each boundary. That one decision changes the actors, the steps and every requirement.

??? success "Official answer: user stories, the same for both (VM System solution p.1; VM Software solution p.1)"
    | ID | User story |
    |---|---|
    | US1 | As a customer, I want to buy a drink from the vending machine so that I have something to drink when I am thirsty. |
    | US2 | As a service person, I want to ensure that the vending machine is operational so that the vending machine company is not losing out on business. |
    | US3 | As an owner of a vending machine company, I want a service person to be authenticated so that only an authorized person can access the vending machine. |
    | US4 | As an owner of a vending machine company, I want the vending machine to inform service personnel that the vending machine is out of service so that the vending machine can be serviced as soon as possible. *(extra feature)* |

    | Use case | User stories |
    |---|---|
    | Buy Drink | US1, US4 (currently not satisfied!) |
    | Service Machine | US2 |
    | Login | US3 |

    User stories are written from the stakeholder's point of view, so they do not change when the boundary moves. Everything below them does.

??? success "Official answer: Exercise 2, the whole Vending Machine System (VM System solution pp.1-4)"
    **Use case diagram.** The hardware is inside the system, so only people are actors.

    ```mermaid
    flowchart LR
        C["Customer"]
        SP["Service Person"]
        subgraph VM["Vending Machine"]
            BD(["Buy Drink"])
            SM(["Service Machine"])
            LG(["Login"])
        end
        C --- BD
        SP --- SM
        SM -.->|"include"| LG
    ```

    **Buy Drink specification** (p.2)

    | Field | Value |
    |---|---|
    | Brief description | The intention of the Customer is to buy a drink from the vending machine in exchange for money. |
    | Precondition | The vending machine is in service. |
    | Primary actor | Customer |
    | Secondary actors | None |

    **Basic flow**

    1. Customer selects a drink.
    2. System informs Customer of the price of the drink.
    3. DO
    4. System VALIDATES THAT a coin may still be inserted into the vending machine.
    5. Customer pays for the drink by inserting a coin into the vending machine.
    6. System VALIDATES THAT the coin is either a 25 cents, 1 dollar, or 2 dollar coin.
    7. System informs Customer of the remaining price to be paid.
    8. UNTIL the amount of inserted money is at least the price of the selected drink.
    9. System dispenses the selected drink and gives any required change.
    10. System VALIDATES THAT there is still a drink left on the shelf of the selected drink.
    11. System VALIDATES THAT a coin may still be inserted into the vending machine.
    12. Customer collects the drink and, if necessary, the change.

    Postcondition: the Customer has the selected drink, the money in the machine has increased by the price, and there is one less drink of that type. The machine is out of service if a coin cannot be inserted anymore; otherwise it is still in service.

    | Flow | Branches at | Steps | Result |
    |---|---|---|---|
    | af1 | bf 2 | System determines that the selected drink is not available and informs Customer; ABORT | Still in service; drinks and money unchanged |
    | af2 | bf 4 | System informs Customer that a coin cannot be inserted anymore; returns all coins; puts the machine out of service; ABORT | Out of service; drinks and money unchanged |
    | af3 | bf 6 | System informs Customer that the coin is not valid and returns it; RESUME STEP bf 7 | Money inserted for this sale unchanged |
    | af4 | bf 9 | System determines there is not enough change and informs Customer; returns all coins; ABORT | Still in service; drinks and money unchanged |
    | af5 | bf 10 | System informs that no drink is left on the shelf of the selected drink; RESUME STEP bf 11 | Customer informed |
    | af6 | bf 11 | System informs Customer that a coin cannot be inserted anymore; puts the machine out of service; RESUME STEP bf 12 | Out of service |
    | af7 (bounded) | bf 2-7 | Customer cancels the purchase; System returns all coins; ABORT | Still in service; drinks and money unchanged |

    **Other use cases** (p.3)

    - **Service Machine.** Precondition: no Customer is using the system. It includes Login. The Service Person then replenishes drinks, sets prices, collects money and replenishes change, and says service is over. The System VALIDATES THAT drinks are available and a coin can still be inserted, then returns the machine to functional mode. If either check fails, the machine goes out of service and the use case ABORTs.
    - **Login.** The System requests credentials, the Service Person enters them, and the System VALIDATES THAT they are correct and unlocks the machine. Wrong credentials loop back to re-entry; cancelling ABORTs with the machine still locked.

    **Requirements** (p.4)

    | ID | Requirement |
    |---|---|
    | REQ1 | The vending machine system shall allow a customer to buy a drink in exchange for money. |
    | REQ2 | The vending machine system shall verify that an inserted coin is either a 25 cents, 1 dollar, or 2 dollar coin. |
    | REQ3 | The vending machine system shall return an invalid coin to the customer. |
    | REQ4 | The vending machine system shall take the vending machine out of service if it is not possible to insert another coin. |
    | REQ5 | The vending machine system shall indicate to a customer that a drink shelf is empty. |
    | REQ6 | The vending machine system shall indicate to a customer when the selected drink is not available. |
    | REQ7 | The vending machine system shall indicate to a customer the remaining price to be paid for a selected drink. |
    | REQ8 | The vending machine system shall give change when the value of the inserted coins amounts to more than the price of the selected drink. |
    | REQ9 | The vending machine system shall cancel a sale if there is not enough change. |
    | REQ10 | The vending machine system shall cancel a sale if the customer indicates to cancel the sale before the selected drink has been dispensed. |
    | REQ11 (NFR) | In 95% of all cases, the vending machine system shall have a maximum response time of 1 second between inserting a coin and providing a response. |
    | REQ12 (NFR) | The vending machine system shall meet or exceed 99% uptime. |
    | REQ13 (NFR) | The vending machine system shall enable at least 80% of customers to buy a drink within 3 minutes without any training provided. |

    Trace: Buy Drink → REQ1 to REQ13. Service Machine → REQ12. Login → REQ12. REQ11 to REQ13 are not stated in the use case but relate to it.

??? success "Official answer: Exercise 3, the Vending Machine Software System (VM Software solution pp.1-5)"
    **Use case diagram.** The hardware is now outside the boundary, so every device is an actor. Customer and Service Person touch only the devices, not the software. The official diagram leaves out Login; the solution says so on p.1, and it is added here.

    ```mermaid
    flowchart LR
        C["Customer"]
        SP["Service Person"]
        SB["Selector Button"]
        CS["Coin Slot"]
        CB["Cancel Button"]
        DL["Drink Light"]
        SH["Shelf"]
        SN["Sensor"]
        MB["Money Box"]
        DS["Display"]
        TM["Terminal"]
        subgraph VS["Drink Vending Machine (software)"]
            BD(["Buy Drink"])
            SM(["Service Machine"])
            LG(["Login"])
        end
        C -.->|"pushes"| SB
        C -.->|"inserts coins into"| CS
        C -.->|"pushes"| CB
        C -.->|"reads"| DS
        SP -.->|"uses"| TM
        SP -.->|"reads"| DS
        SB --- BD
        CS --- BD
        CB --- BD
        DL --- BD
        SH --- BD
        SN --- BD
        MB --- BD
        DS --- BD
        DS --- SM
        TM --- SM
        SM -.->|"include"| LG
    ```

    The official diagram also puts multiplicities on the actors: one Coin Slot, Cancel Button, Sensor, Money Box, Display and Terminal; one or more Selector Buttons, Drink Lights and Shelves; any number of Customers and Service Persons.

    **Buy Drink specification** (p.2)

    | Field | Value |
    |---|---|
    | Intention | The intention of the Customer is to buy a drink in exchange of money. |
    | Multiplicity | Only one Customer can interact with the system at a given time. |
    | Primary actor | Customer |
    | Secondary actors | Selector Button, Coin Slot, Shelf, Sensor, Money Box, Drink Light, Cancel Button, Display |
    | Precondition | The System is in service, filled with drinks and change, and the Money Box is not full. |

    **Main success scenario.** Unnumbered rows are what the customer does to a device, outside the software. Numbered steps are what the software sees and does.

    | Step | Interaction |
    |---|---|
    | | Customer selects a drink by pushing the appropriate Selector Button. |
    | 1 | Selector Button notifies System of the selected drink. |
    | 2 | System displays the price of the selected drink on Display. |
    | | Customer inserts a coin into Coin Slot. |
    | 3 | Coin Slot notifies System. |
    | 4 | System recognizes the coin and updates the remaining price on Display. |
    | | Steps 3 and 4 repeat until the inserted money reaches or exceeds the price. |
    | 5 | System validates that there are sufficient funds for the selection and notifies Shelf to start dispensing the drink. |
    | 6 | Sensor informs System that the drink has been dispensed. |
    | 7 | System asks Money Box to collect the specified amount of money and, if necessary, provide the change. |
    | | Customer collects the drink and optionally the change. |

    **Extensions**

    | Extension | Handling | Ends |
    |---|---|---|
    | 2a. The selected drink is not available | System flashes Drink Lights | Failure |
    | 4a. System fails to identify the coin | System asks Money Box to eject the coin; continue at step 3 | Continues |
    | (3-4)a. Customer hits the Cancel Button | System asks Money Box to eject the coins | Failure |
    | (3-4)b. System times out | System asks Money Box to eject the inserted coins | Failure |
    | 5a. Inserted money exceeds the price and there is not enough change | System asks Money Box to eject the coins and displays "no change" | Failure |
    | 8a. The Money Box is full | System displays "no service" and goes out of service | Success |
    | 8b. The delivered drink was the last of its kind | System turns on that Drink Light | Success |

    Postcondition (success): one less drink and more change. The System is in service and the Money Box is not full, unless 8a occurred. Postcondition (failure): in service, with drinks and change unchanged, and the Money Box not full.

    **Other use cases** (p.3). **Service Machine** has secondary actors Display and Terminal. The Service Person logs in, then for each shelf sets a price and restocks it, and the System confirms each value on the Display. The Service Person then empties the Money Box, refills the change and ends maintenance. **Login** has the same actors. Wrong credentials show an error on the Display and loop back; cancelling ends in failure.

    **Software requirements** (p.4)

    | ID | Requirement |
    |---|---|
    | REQ1 | The vending machine software system shall instruct the drink shelf to dispense a drink once the value of the inserted coins amounts to at least the price of the selected drink. |
    | REQ2 | The vending machine software system shall accept notification from the sensor that a drink has been dispensed. |
    | REQ3 | The vending machine software system shall instruct the money box to collect the inserted coins once the drink has been dispensed. |
    | REQ4 | The vending machine software system shall verify that an inserted coin is either a 25 cents, 1 dollar, or 2 dollar coin. |
    | REQ5 | The vending machine software system shall instruct the money box to return an invalid coin to the customer. |
    | REQ6 | The vending machine software system shall take the vending machine out of service if the money box signals that it is not possible to insert another coin. |
    | REQ7 | The vending machine software system shall turn on the drink light of an empty drink shelf. |
    | REQ8 | The vending machine software system shall flash the drink light of an empty drink shelf when the selector button for this shelf is pressed. |
    | REQ9 | The vending machine software system shall display the remaining price to be paid for a selected drink. |
    | REQ10 | The vending machine software system shall instruct the money box to give change when the value of the inserted coins amounts to more than the price of the selected drink. |
    | REQ11 | The vending machine software system shall instruct the money box to return the inserted coins if there is not enough change. |
    | REQ12 | The vending machine software system shall instruct the money box to return the inserted coins if the cancel button is pressed and the drink has not yet been dispensed. |
    | REQ13 (NFR) | In 95% of all cases, the vending machine software system shall have a maximum response time of 1 second between receiving a signal from the coin slot and providing a response on the display. |
    | REQ14 (NFR) | The vending machine software system shall meet or exceed 99% uptime. |

    Trace (p.5): Buy Drink → REQ1 to REQ14. Service Machine → REQ14. Login → REQ14.

    **System requirements to software requirements** (p.5)

    | System req (Ex. 2) | Software req (Ex. 3) |
    |---|---|
    | REQ1 buy a drink for money | REQ1 instruct shelf, REQ2 accept sensor notification, REQ3 instruct money box to collect |
    | REQ2 to REQ12 | REQ4 to REQ14, one to one (system REQn → software REQn+2) |
    | REQ13 80% of customers buy within 3 minutes | none (---) |

??? success "Official answer: what changes when the boundary moves (VM System solution p.1; VM Software solution p.1, compared)"
    Both solutions open with the same warning. Draw the boundary around the whole machine and only people are actors. Draw it around the software and every device becomes an actor, with the people talking only to the devices.

    | Aspect | Exercise 2: Vending Machine **System** | Exercise 3: Vending Machine **Software System** |
    |---|---|---|
    | Inside the boundary | Software plus shelves, sensor, buttons, lights, display, coin slot, money box, terminal | Software only |
    | Actors | Customer, Service Person | Customer and Service Person, plus Selector Button, Coin Slot, Cancel Button, Drink Light, Shelf, Sensor, Money Box, Display, Terminal |
    | Customer's link in the diagram | Associated directly with Buy Drink | Pushes buttons, inserts coins and reads the display; no direct line to the software |
    | Buy Drink secondary actors | None | Eight devices |
    | Typical step | "Customer selects a drink." "System informs Customer of the price." | "Selector Button notifies System of selected drink." "System displays the price on Display." |
    | Who acts physically | "System dispenses the selected drink and gives any required change." | System "notifies Shelf to start dispensing"; "Sensor informs System"; System "asks Money Box" to collect and give change |
    | Requirement subject | "The vending machine system shall return an invalid coin." | "The vending machine software system shall instruct the money box to return an invalid coin." |
    | Empty-shelf requirement | "shall indicate to a customer that a drink shelf is empty" | "shall turn on the drink light of an empty drink shelf" |
    | Response-time NFR | From "inserting a coin" to "providing a response" | From "receiving a signal from the coin slot" to "providing a response on the display" |
    | Usability NFR (80% buy within 3 minutes) | REQ13 | No software requirement: the result depends on the hardware and the person, not only the software |
    | Number of requirements | 13 | 14: system REQ1 splits into three software requirements |

    **Exam takeaways:**

    - **Use the level test.** Software cannot return a coin, dispense a drink or light a lamp. It can only instruct or read a device, so a software requirement names the device it commands.
    - **Trace system requirements down.** One system requirement can split into several software requirements (REQ1 → REQ1-3), and some have no software counterpart (REQ13).
    - **Say which boundary you chose.** Name the system in the diagram title and in every "shall" sentence.

    The two Buy Drink specifications also use different templates. Exercise 2 uses the keyword style (VALIDATES THAT, DO ... UNTIL, RFS). Exercise 3 uses a main success scenario with numbered extensions and adds a Multiplicity field. Either template is acceptable; the boundary is what drives the content.

## Tutorial 6: Feature modeling

**What it practises:** feature models, configurations and their validity ([Section 8](s08-urn-feature-models.md)). In the tool, a configuration is a GRL strategy ([Section 9](s09-grl-ucm.md)). The slides on installing and using jUCMNav (Tut 6 slides pp.2-10, 12-14) are skipped here.

The notation: a filled circle marks a **mandatory** child and an empty circle an **optional** one. An **XOR** group means exactly one child, and an **OR** group means at least one. Cross-tree constraints are **requires** and **excludes**. Below, mandatory and optional are edge labels, groups are named in the parent's box, and constraints are dashed edges.

### Exercise 1: Draw the commuting feature model

This is the tutorial's worked example. Draw it from this description.

- Commuting always needs Transportation: exactly one of Regular Bus, Express Bus, Take own car or Hitch a ride.
- A commuter may have an Alarm System, which may itself have an Alternative Alarm System.
- Commuting always needs Office Access: Elevator, Stairs, or both.

Then say whether each configuration is valid. Mandatory features are selected automatically.

1. Regular Bus, Elevator, Stairs
2. Take own car, Alarm System, Stairs
3. Regular Bus, Express Bus, Elevator
4. Hitch a ride, Alternative Alarm System, Elevator

??? success "Answer (model: Tut 6 slides p.11; validity: no official solution was posted, this answer follows the lecture rules)"
    ```mermaid
    flowchart TD
        C["Commuting"] -->|"mandatory"| T["Transportation<br/>(XOR group)"]
        C -->|"optional"| A["Alarm System"]
        C -->|"mandatory"| O["Office Access<br/>(OR group)"]
        T --> RB["Regular Bus"]
        T --> EB["Express Bus"]
        T --> OC["Take own car"]
        T --> HR["Hitch a ride"]
        A -->|"optional"| AA["Alternative Alarm System"]
        O --> EL["Elevator"]
        O --> ST["Stairs"]
    ```

    | Configuration | Valid? | Why |
    |---|---|---|
    | 1. Regular Bus, Elevator, Stairs | Yes | One child in the XOR group; two in the OR group, which is allowed |
    | 2. Take own car, Alarm System, Stairs | Yes | Optional Alarm System chosen; groups satisfied |
    | 3. Regular Bus, Express Bus, Elevator | No | The XOR group needs exactly one child; two are selected |
    | 4. Hitch a ride, Alternative Alarm System, Elevator | No | A child is selected without its parent. Alternative Alarm System needs Alarm System, which is optional and therefore not auto-selected |

    The lecture runs the same kind of strategies in the tool (08 URN pp.69-73; see [Section 8](s08-urn-feature-models.md)). The trap: the root can show 100 even when a warning makes the configuration invalid.

### Exercise 2: Features of an elevator system

Model the features of an elevator system (Tut 6 slides p.16):

- calling an elevator;
- travelling to the destination floor;
- dealing with an emergency;
- floor buttons, elevator buttons and an emergency button.

Then extend the model with variations from elevators you have seen. Finally, define several configurations (GRL strategies) and check that each is valid.

??? success "Answer (no official solution was posted; this answer follows the lecture rules)"
    The listed features mix functions (calling, travelling, emergencies) with hardware (the buttons). Put each piece of hardware under the function it serves. The extensions shown are a Destination Keypad (destination dispatch), a Display, Voice Announcement, a Card Reader, Restricted Floors and Fire Service Mode.

    ```mermaid
    flowchart TD
        E["Elevator System"] -->|"mandatory"| CE["Call Elevator"]
        E -->|"mandatory"| TR["Travel to Destination Floor"]
        E -->|"mandatory"| HE["Handle Emergency"]
        E -->|"optional"| RF["Restricted Floors"]
        E -->|"optional"| FS["Fire Service Mode"]
        CE -->|"mandatory"| FB["Floor Buttons<br/>(XOR group)"]
        CE -->|"optional"| CR["Card Reader"]
        FB --> UD["Up/Down Buttons"]
        FB --> DK["Destination Keypad"]
        TR -->|"mandatory"| EB["Elevator Buttons"]
        TR -->|"optional"| DS["Display"]
        TR -->|"optional"| VA["Voice Announcement"]
        HE -->|"mandatory"| EMB["Emergency Button"]
        HE -->|"mandatory"| ER["Emergency Response<br/>(OR group)"]
        ER --> AB["Alarm Bell"]
        ER --> IC["Intercom"]
        ER --> MC["Call Monitoring Centre"]
        RF -.->|"requires"| CR
        DK -.->|"requires"| DS
    ```

    - **Restricted Floors requires Card Reader.** Access to restricted floors is checked by card.
    - **Destination Keypad requires Display.** A destination-dispatch system must show the passenger which car to take.

    | Configuration (strategy) | Selected features | Valid? |
    |---|---|---|
    | Basic apartment elevator | Elevator System, Call Elevator, Floor Buttons, Up/Down Buttons, Travel to Destination Floor, Elevator Buttons, Handle Emergency, Emergency Button, Emergency Response, Alarm Bell | Yes. All mandatory features are present, the XOR group has one child, the OR group has one, and no constraint is triggered |
    | Office tower | All mandatory features, plus Destination Keypad, Display, Voice Announcement, Intercom, Call Monitoring Centre, Card Reader, Restricted Floors, Fire Service Mode | Yes. The XOR group has one child, the OR group has two, Destination Keypad has its Display, and Restricted Floors has its Card Reader |
    | Broken | All mandatory features, plus Up/Down Buttons, Destination Keypad, Alarm Bell, Restricted Floors | No. The XOR group has two children, Restricted Floors lacks Card Reader, and Destination Keypad lacks Display |

    A valid configuration needs every mandatory child of a selected feature, the right number of children in each group, every selected feature's parent, and no broken constraint ([Section 8](s08-urn-feature-models.md)).

### Exercise 3: Feature models for the Tutorial 1 systems

Specify feature models, with several configurations, for some of the systems from the domain modeling tutorial (Tut 6 slides p.17). For example, the **Bank Accounts Management System** (Tut 1 handout p.1):

- OOBank clients open accounts at branches. Each account has a number, a balance and a credit or overdraft limit.
- There are several account types: mortgage (with a property as collateral), checking, and credit card (with an expiry date and optional secondary cards). Joint accounts are possible.
- Each account type has an interest rate, a monthly fee and its own privileges, such as writing cheques or purchase insurance.
- Each customer is assigned a personal banker.

Treat it as a product line that could be sold to several banks.

??? success "Answer (no official solution was posted; this answer follows the lecture rules)"
    The description is one bank, so look for what could differ between banks. Here that is the account types, the privileges, joint accounts, secondary cards and personal bankers.

    ```mermaid
    flowchart TD
        B["Bank Accounts Management System"] -->|"mandatory"| AM["Account Management"]
        B -->|"mandatory"| AT["Account Types<br/>(OR group)"]
        B -->|"optional"| JA["Joint Accounts"]
        B -->|"optional"| PB["Personal Banker"]
        B -->|"optional"| PR["Privileges<br/>(OR group)"]
        AT --> CH["Checking"]
        AT --> MO["Mortgage"]
        AT --> CC["Credit Card"]
        MO -->|"mandatory"| CO["Collateral Tracking"]
        CC -->|"optional"| SC["Secondary Cards"]
        PR --> CW["Cheque Writing"]
        PR --> PI["Purchase Insurance"]
        CW -.->|"requires"| CH
        PI -.->|"requires"| CC
    ```

    | Configuration | Selected features | Valid? |
    |---|---|---|
    | OOBank as described | All of the above | Yes |
    | Small credit union | Account Management, Account Types, Checking, Privileges, Cheque Writing | Yes. Cheque Writing has its Checking account |
    | Card-only bank with cheques | Account Management, Account Types, Credit Card, Privileges, Cheque Writing | No. Cheque Writing requires Checking |

    Data such as balance, interest rate or expiry date are attributes in the domain model, not features. A feature is a unit of variability that some products have and others do not.

## Tutorial 7: Scenario modeling with URN

**What it practises:** Use Case Maps, stubs and plug-ins, scenario definitions and traversal ([Section 9](s09-grl-ucm.md)), and linking features to the maps that realise them ([Section 8](s08-urn-feature-models.md)).

Most of the tutorial rebuilds the commuting model in jUCMNav, one tool step at a time. The finished model and three worked traversals are already on [Section 9](s09-grl-ucm.md#worked-traversal), so they are not repeated here. The walkthrough adds four modelling points (tut-007 slides 3-12):

- A responsibility that needs detail is refactored into a **stub**. A stub with several plug-ins is a **dynamic stub**: "commute" holds Car, Hitch a Ride, Regular Bus and Express Bus (slides 3-6).
- A stub can get an extra **out-path**. "secure home" gets out2, which leads to a new end point "stay home" (slide 8).
- A feature is linked to the map that realises it with a **URN link**, here the feature Commuting to the Commuting map (slide 9).
- Conditions need **code**, not only a label. Traversal evaluates the code; the label is only documentation (slide 12).

The exercises at the end of the deck use an elevator system (slides 15-17). No model answer was posted for them.

### Exercise 7.1: Conditions as code

The Arm System plug-in loops "accept code" and "check code" until an OR-fork sends the path to the end point "armed" on [matched] or back for another try on [not matched]. A separate branch with condition [quit] leads to "not armed". Both [matched] and [not matched] are labels only, with no code. Running a scenario gives the error *"Traversal has multiple alternatives at Or Fork. Taking first option to remain deterministic."*

1. Why does the traversal complain, and how do you fix the fork?
2. The model also uses these variables: Booleans `QuitAlarm` and `CodeChecked`; enumeration `NoAlarmChoice` (values include `ALTERNATE` and `HOME`); enumeration `BusChoice` (values include `NUMBER95`). Write code for [quit], for the three branches after out2 of Secure Home (use the alternative alarm, stay home, leave anyway), and for the #95/#97 fork in Regular Bus.

??? success "Answer (part 1 official, tut-007 slide 12; part 2 constructed)"
    **1. The fix (slide 12).** A condition with no code counts as true. Both branches are true at once, so the fork is not deterministic and the tool takes the first branch. Create a Boolean variable `Matched`, initialise it in the scenario definition (true for this scenario), and give the branches code: `Matched` for [matched] and `!Matched` for [not matched]. The two conditions are now **mutually exclusive** (never both true) and **complete** (one is always true). Every OR-fork needs both properties.

    **2. The other conditions.** These are constructed from the variable names in the slides' scenario definitions (slides 11-14). Where the slides do not name a value, the name is made up and marked "assumed".

    | Fork | Branch | Code |
    |---|---|---|
    | Arm System, first fork | [quit] to "not armed" | `QuitAlarm` |
    | | [else] to "accept code" | `!QuitAlarm` |
    | Secure Home, after out2 | use alternative alarm | `NoAlarmChoice == ALTERNATE` |
    | | stay home | `NoAlarmChoice == HOME` |
    | | leave anyway | `NoAlarmChoice == LEAVE` (assumed value) |
    | Regular Bus | take #95 | `BusChoice == NUMBER95` |
    | | take #97 | `BusChoice == NUMBER97` (assumed value) |

    The plug-in choice for the dynamic stub "commute" is a selection condition on each plug-in. An early version tests an enumeration (`CommuteOptions == CAR`, slide 12 screenshot). The finished model tests the GRL feature that is selected in the active strategy (tut-008 slide 11).

    **Trap.** If a scenario leaves `BusChoice` uninitialised, neither bus branch is true and traversal gets **stuck**, which is the third worked traversal on [Section 9](s09-grl-ucm.md#worked-traversal).

### Exercise 7.2: Trace three scenario definitions

Use the commuting model from [Section 9](s09-grl-ucm.md#worked-traversal) plus the "stay home" out-path of Secure Home. For each definition, list the path and the end points reached.

| Definition | Start points | Initialisations | Strategy |
|---|---|---|---|
| A. "my own car, home armed, elevator" | ready to leave home; elevator arrived | CodeChecked = false, QuitAlarm = false, Matched = true | Take own car |
| B. "regular bus #95, alternative alarm, stairs" | ready to leave home | CodeChecked = false, QuitAlarm = true, Matched = false, NoAlarmChoice = ALTERNATE, BusChoice = NUMBER95 | Regular Bus |
| C. "stay home" | ready to leave home | CodeChecked = false, QuitAlarm = true, Matched = false, NoAlarmChoice = HOME | none |

??? success "Answer (definitions and end points official, tut-007 slides 11-14; step-by-step trace follows the lecture rules)"
    **A.** Arm System: `QuitAlarm` is false, so the path runs "accept code" and "check code". `Matched` is true, so it reaches **armed** (out1). Secure Home runs "lock door" and reaches "left home". The strategy selects the Car plug-in: "drive car", "reached destination". Take Elevator: "call elevator" reaches the timer. The start point "elevator arrived" is the trigger, so the path takes "select floor" to "at desired floor", then **in cubicle**. End points reached: armed, left home, reached destination, at desired floor, in cubicle (slide 12 screenshot lists the same five).

    **B.** `QuitAlarm` is true, so Arm System goes straight to **not armed** (out2). In Secure Home, `NoAlarmChoice == ALTERNATE` runs "use alternative alarm system", then "lock door". The strategy selects Regular Bus. Its AND-fork runs "deal with work email" in parallel with the bus branch; `BusChoice == NUMBER95` picks "take #95", then "take #96". The AND-join fires once both branches arrive. In Take Elevator nobody triggers "elevator arrived", so the timer times out and the timeout path runs "take stairs" to **in cubicle**. End points: not armed, in cubicle (slide 13).

    **C.** `QuitAlarm` is true, so Arm System ends at **not armed** (out2). `NoAlarmChoice == HOME` sends Secure Home out through its second out-path to the root map's end point **stay home**. "commute" and "take elevator" never run. End points: not armed, stay home (slide 14).

    **Why C is worth doing.** One extra out-path on a stub makes a new end-to-end scenario, and its test only needs a new value for one variable.

### Exercise 7.3: Scenario model of the elevator system

Model how a user interacts with an elevator system (slide 15):

1. Draw a **root map** that shows the causal order of the main features: calling the elevator, travelling to the destination floor, and dealing with an emergency.
2. Draw a plug-in for **calling the elevator** by pressing a floor button outside the cabin.
3. Draw a plug-in for **travelling** to the destination floor by pressing a button inside the cabin.
4. Draw a plug-in for **dealing with an emergency**.

Use the Call Elevator, Ride Elevator and Take Elevator use cases on [Section 5](s05-use-cases.md) as the source for the steps and alternatives. Show who is responsible for each step.

??? success "Answer (no official solution was posted; this answer follows the lecture rules)"
    The steps come from the lecture's elevator use cases (04 Elicitation Techniques Part 2 p.23; 04 Lecture Exercises Part 2 pp.2-4). Legend for all four maps: a circle is a start point, a stadium shape an end point, a box marked X a responsibility, a diamond a stub, a blank circle an OR-fork or OR-join, and a double-bordered box an AND-fork or AND-join. Bracketed labels are conditions.

    **Root map (Take Elevator).** It follows the Take Elevator use case: 1a (cabin already at the floor), 1b (user already in the cabin), 2a (no cabin within 5 minutes), 2b (cabin full).

    ```mermaid
    flowchart LR
        subgraph U["User"]
            S(("wants to<br/>change floors")) --> F0((" "))
            F0 -->|"[else]"| CE{"Call Elevator"}
            CE -->|"out1"| J1((" "))
            F0 -->|"[cabin at floor]"| J1
            J1 --> F1((" "))
            F1 -->|"[cabin full]"| W["X wait for<br/>next cabin"]
            W --> CE
            F1 -->|"[else]"| WI["X walk into cabin"]
            WI --> J2((" "))
            F0 -->|"[in cabin]"| J2
            J2 --> RE{"Ride Elevator"}
            RE --> E1(["at destination floor"])
            CE -->|"out2"| E2(["gave up"])
            SE(("alarm pressed")) --> HE{"Handle Emergency"}
            HE --> E3(["passengers released"])
        end
    ```

    Calling has two outcomes, so the Call Elevator stub has two out-paths: out1 (the cabin arrives) and out2 (out of service, or no cabin within 5 minutes). The emergency path has its own start point, because the user can press the alarm at any time during the ride.

    **Call Elevator plug-in.**

    ```mermaid
    flowchart LR
        subgraph USR["User"]
            S(("call")) --> P["X push exterior<br/>floor button"]
        end
        subgraph SYS["Elevator Control System"]
            P --> F1((" "))
            F1 -->|"[out of service]"| E2(["no cabin<br/>(out2)"])
            F1 -->|"[request exists]"| E1(["cabin arrives<br/>(out1)"])
            F1 -->|"[else]"| A["X acknowledge<br/>request"]
            A --> SC["X schedule arrival"]
        end
        subgraph MOT["Motor"]
            SC --> MV["X move towards floor"]
        end
        subgraph SEN["Floor Sensor"]
            MV --> DT["X detect approaching floor"]
        end
        subgraph MOT2["Motor"]
            DT --> ST["X stop"]
        end
        subgraph DOOR["Door"]
            ST --> OP["X open door"]
            OP --> F2((" "))
            F2 -->|"[else]"| E1B(["cabin at user's floor<br/>(out1)"])
        end
        subgraph SYS2["Elevator Control System"]
            F2 -->|"[door fails]"| OS["X mark out of service"]
            OS --> E3(["no cabin<br/>(out2)"])
        end
    ```

    The diagram draws the Motor and the Elevator Control System twice only to keep the flow left to right; on paper each is one component. Alternative 5a of the use case (the floor sensor fails, so the cabin goes to the last floor and stops on the emergency brakes) is one more OR-fork after "move towards floor", added the same way.

    **Ride Elevator plug-in.** User: "push interior floor button". System: OR-fork. On [request exists], skip to the wait (use case 2a: continue at step 6). On [else], "acknowledge request", Door "close door", System "schedule arrival", Motor "move towards floor". The two branches meet at an OR-join. Then Floor Sensor "detect approaching floor", Motor "stop", Door "open door", end point "at destination floor".

    **Handle Emergency plug-in** (no use case in the course, so the steps are assumed). User: "press alarm button". System: an AND-fork runs "stop cabin with emergency brakes" and "notify monitoring centre" in parallel. AND-join. Technician: "arrive and release passengers". System: "set elevator out of service". End point "passengers released".

    **What earns the marks:** every responsibility sits in the component that performs it; every alternative from the use cases appears as an OR-fork with a condition; the main use cases are stubs on the root map, so the root shows only the causal order.

### Exercise 7.4: Test suite for the elevator model

Add scenario variables to your elevator model and write a test suite of scenario definitions (slide 16). For each definition, give the start points, the initial values and the expected end points. Include one scenario that would make the traversal loop forever, and fix the model so it does not.

??? success "Answer (no official solution was posted; this answer follows the lecture rules)"
    **Variables** (all Boolean): `CabinAtFloor`, `InCabin`, `CabinFull`, `OutOfService`, `RequestExists`, `DoorFails`. Each OR-fork condition in Exercise 7.3 becomes code on these, for example `InCabin` for [in cabin] and `!InCabin && !CabinAtFloor` for [else] at the first fork.

    | Test | Start points | Initial values (others false) | Expected end points |
    |---|---|---|---|
    | T1 normal trip | wants to change floors | none | at destination floor |
    | T2 out of service | wants to change floors | OutOfService = true | gave up |
    | T3 already inside | wants to change floors | InCabin = true | at destination floor; Call Elevator never runs |
    | T4 door fails | wants to change floors | DoorFails = true | gave up |
    | T5 cabin full once | wants to change floors | CabinFull = true | at destination floor |
    | T6 emergency | alarm pressed | none | passengers released |

    **The loop trap (T5).** If nothing changes `CabinFull`, the [cabin full] branch loops back to Call Elevator forever. Fix it with **responsibility code**: give "wait for next cabin" the code `CabinFull = false;`. The second pass then takes [else] and T5 reaches "at destination floor". A loop guard must be changed by code inside the loop.

    **Postconditions.** The end point "at destination floor" carries the use case's postcondition, "elevator cabin is now at the destination floor". A test passes only if traversal reaches every expected end point and its postcondition holds ([Section 9](s09-grl-ucm.md#scenario-definitions-and-traversal)).

## Tutorial 8: Goal modeling with URN

**What it practises:** GRL actors, contributions, decompositions, dependencies, strategies and indicators ([Section 9](s09-grl-ucm.md)), and features as GRL tasks ([Section 8](s08-urn-feature-models.md)).

The tutorial builds the commuting goal graphs in jUCMNav and evaluates the four strategies. The scores (Regular Bus 40, Express Bus 28, Hitch a ride 22, Take own car 2) and the KPI interpolation are already on [Section 9](s09-grl-ucm.md#importance-and-ranking). The walkthrough adds three modelling points (tut-008 slides 4-12):

- A **Stakeholders** graph with **dependencies**. Commuter's "Take public transport" depends on City's "Provide public transport" and "Clear streets". "Take private transport" depends on "Clear streets". "Hitch a ride" depends on Colleague's "Available to give ride" (slide 4). Each strategy also sets those dependees to 100 (slides 6-9).
- **GRL and UCM integration.** The commute stub's plug-in selection reads GRL variables. A responsibility, such as "break down" in the office map, can set a GRL variable, so a scenario run feeds back into the goal evaluation (slides 10-11).
- **KPIs** replace hard-coded values. Average Work Time, Average Travel Time, Average Ongoing Cost and Monthly Infrastructure Cost feed the four commuter softgoals (slide 12).

The deck ends with elevator exercises (slides 13-16). No model answer was posted for them.

### Exercise 8.1: Dependencies in the commuting model

The Commuter's time graph (tut-008 slides 3 and 6-9; 08 URN p.46):

- "Minimize time lost by commute" gets 50 from "Work during commute" and 50 from "Minimize travel time".
- "Work during commute" gets 80 from Regular Bus, 45 from Express Bus and -10 from "Take private transport".
- "Minimize travel time" gets -40 from Regular Bus, -30 from Express Bus and 80 from "Take private transport".
- "Take public transport" is an OR of Regular Bus and Express Bus. "Take private transport" is an OR of Take own car and Hitch a ride.

The cost graph:

- "Minimize cost for commute" gets 60 from "Minimize infrastructure cost" and 40 from "Share ongoing cost".
- Infrastructure cost gets 80 (Regular Bus), 80 (Express Bus), -90 (own car) and -20 (Hitch a ride).
- Ongoing cost gets 80, 60, -20 and 20 from the same four tasks.

Importance is 100 for time and 50 for cost. Use the dependencies listed above.

1. Why does every strategy also set "Provide public transport", "Clear streets" and (for Hitch a ride) "Available to give ride" to 100?
2. Strategy Take own car = 100, but the city only half-clears the streets: "Clear streets" = 50. Evaluate the commuter's two softgoals and the overall score.
3. Strategy Regular Bus = 100, with "Provide public transport" = 50. What changes?

??? success "Answer (no official solution was posted; this answer follows the lecture rules)"
    **1.** A dependency puts a ceiling on the depender: it can be no more satisfied than its dependee (08 URN pp.51-52). An element with no value counts as 0, so an unset dependee could cap the commuter's option at 0. Setting the dependees to 100 states the assumption that the city and the colleague deliver.

    **2.** "Take private transport" is the OR (maximum) of its children, so it is 100. The dependency caps it at 50.

    - Work during commute = -10 × 50 / 100 = **-5**.
    - Minimize travel time = 80 × 50 / 100 = **40**.
    - Minimize time lost = (50 × -5 + 50 × 40) / 100 = **17.5** (35 with clear streets).
    - Cost is unchanged at **-62**. Its contributions come straight from "Take own car", which has no dependency: infrastructure -90, ongoing -20, so (60 × -90 + 40 × -20) / 100 = -62.
    - Overall = (100 × 17.5 + 50 × -62) / 150 = (1750 - 3100) / 150 = **-9**, down from 2 (the slides' value with clear streets).

    **3.** Nothing. "Take public transport" is capped at 50, but in this model it has no outgoing contributions. Every contribution comes from Regular Bus itself. The score stays at **40**. A dependency only changes the result where the depender's value flows on. If you want the city's service to matter, the contributions must leave from "Take public transport", not from the bus tasks.

### Exercise 8.2: Goal model of the elevator system

Model in GRL why the elevator system and its features exist (slides 13-14). Cover:

- increased mobility for people who cannot use the stairs;
- increased convenience for people who can;
- procurement, installation and maintenance costs.

Define two strategies, "Elevator" and "Stairs only", evaluate both, and say which one each stakeholder prefers. Then explain how you would connect a strategy to the elevator UCM from Exercise 7.3 so that a scenario run feeds back into the goal model.

??? success "Answer (no official solution was posted; this answer follows the lecture rules)"
    In the diagram a subgraph is an actor, a rounded box a softgoal, and a hexagon a task. Edge labels are contribution weights. "Provide vertical transport" is an XOR of the two alternatives.

    ```mermaid
    flowchart BT
        subgraph OWN["Building Owner"]
            VT(["Provide vertical<br/>transport (XOR)"])
            EL{{"Elevator System"}}
            SO{{"Stairs only"}}
            KC(["Keep building costs low<br/>(importance 100)"])
            PC(["Low procurement and<br/>installation cost"])
            MC(["Low maintenance cost"])
            AR(["Comply with accessibility<br/>rules (importance 100)"])
        end
        subgraph MU["User with limited mobility"]
            RI(["Reach upper floors<br/>independently (importance 100)"])
        end
        subgraph AU["Able-bodied user"]
            MV(["Move between floors<br/>conveniently (importance 100)"])
        end
        EL --> VT
        SO --> VT
        PC -->|"60"| KC
        MC -->|"40"| KC
        EL -->|"-80"| PC
        EL -->|"-60"| MC
        SO -->|"60"| PC
        SO -->|"80"| MC
        EL -->|"100"| AR
        SO -->|"-100"| AR
        EL -->|"100"| RI
        SO -->|"-100"| RI
        EL -->|"80"| MV
        SO -->|"-20"| MV
    ```

    "Elevator System" is the root of the feature model, used as a task (08 URN p.63). Its sub-features (call, ride, emergency handling) could replace it to show finer impacts.

    **Evaluation** (selected task = 100, the other = 0; weighted sums, divided by 100):

    | Element | Elevator | Stairs only |
    |---|---|---|
    | Low procurement and installation cost | -80 | 60 |
    | Low maintenance cost | -60 | 80 |
    | Keep building costs low | (60 × -80 + 40 × -60) / 100 = **-72** | (60 × 60 + 40 × 80) / 100 = **68** |
    | Comply with accessibility rules | **100** | **-100** |
    | Owner score (equal importance) | (-72 + 100) / 2 = **14** | (68 - 100) / 2 = **-16** |
    | Reach upper floors independently | **100** | **-100** |
    | Move between floors conveniently | **80** | **-20** |

    Both user groups prefer the elevator by a wide margin. The owner also prefers it, but only because of the accessibility rules. Drop that softgoal and stairs win on cost alone (68 against -72). The model makes that trade-off visible.

    **Feedback loop with the UCM** (tut-008 slides 10-11, 14). Two links:

    1. The strategy drives the scenario: the selection condition of a dynamic stub "vertical transport" reads the GRL value of "Elevator System". If it is 100, the elevator plug-in runs; if it is 0, the stairs plug-in runs.
    2. The scenario drives the strategy: a responsibility "elevator breaks down" sets the GRL variable "Elevator System" to 0. After the scenario, the goal model is re-evaluated as in the "Stairs only" column.

    Running the test suite of Exercise 7.4 under each strategy checks both directions.

### Exercise 8.3: Indicators for the elevator system

Add a few indicators (KPIs) to your elevator goal model and evaluate them (slide 15). For each, give its unit, its target, threshold and worst values, which softgoal it feeds, and its satisfaction for one measured value.

??? success "Answer (no official solution was posted; this answer follows the lecture rules)"
    Linear interpolation maps the target to 100, the threshold to 0 and the worst value to -100 (08 URN p.90; [Section 9](s09-grl-ucm.md#indicators-kpis)).

    | KPI | Unit | Target / threshold / worst | Feeds | Measured | Satisfaction |
    |---|---|---|---|---|---|
    | Average waiting time | s | 30 / 60 / 120 | Move between floors conveniently | 45 s | 100 × (60 - 45) / (60 - 30) = **50** |
    | Monthly maintenance cost | $ | 500 / 1500 / 3000 | Low maintenance cost | $2000 | -100 × (2000 - 1500) / (3000 - 1500) = **-33** |
    | Availability | % of hours in service | 99.5 / 98 / 95 | Reach upper floors independently | 99.5 % | **100** |
    | Accessibility certified | Yes / No | mapping: Yes = 100, No = 0 | Comply with accessibility rules | Yes | **100** |

    Each KPI contributes to its softgoal like any other element, typically with weight 100, and the strategy is evaluated as usual. The KPI replaces a guessed contribution with a measured one. That is the change from slide 12, where the Regular Bus values (80, 80, 80, -40) come from four KPIs rather than from the bus task.

    Use interpolation for quantities on a number line and a mapping for yes/no or rated judgements.

## Tutorial 9: Requirements modeling

**What it practises:** domain models as class diagrams ([Section 10](s10-uml.md)), context diagrams ([Section 2](s02-inception.md)), feature models ([Section 8](s08-urn-feature-models.md)), and GRL and UCM models ([Section 9](s09-grl-ucm.md)). This tutorial is a full exam-style modelling exercise: one problem description, five models.

**The task (tut-009 Handout p.1).** For each problem description, specify:

- the **domain model** as a class diagram, with all mentioned concepts and their relationships, without operations or attribute types;
- the **context diagram**;
- the **feature model**, with the most important features (at most 15);
- a GRL **goal model** for the two stakeholders named. Give each one main high-level goal, broken into sub-goals (sub-sub-goals optional). Show how features impact the goals and include the dependencies between the two stakeholders;
- a UCM **scenario model** for the scenario named, with alternatives, showing who is responsible for each step.

Official solutions cover all five models for Exercises 1 and 2. They cover only the domain model for Exercises 3 and 5, and only reference use cases for Exercise 4. Nothing was posted for Exercises 6 and 7.

**Notation used in the answers.** Class diagrams use mermaid: `*--` is composition, `<|--` generalization, and a label on a line names the association. Mermaid cannot attach an association class to a line, so association classes are drawn as separate boxes and listed under the diagram. In feature models a hexagon is a feature. In goal models a subgraph is an actor, a rounded box a softgoal, a hexagon a task (a feature), and a dotted arrow a dependency from depender to dependee. UCMs use the legend from Exercise 7.3.

### Exercise 9.1: Emergency Resource Distribution System (ERDS)

The World Health Organization (WHO) wants an ERDS to prepare for future emergencies. Charities and governmental organizations enter offered resources and their locations. A resource is either human personnel or packages of goods:

- For **personnel**: name, age, gender, a description of the person's skill set, and the times the person is available.
- For a **package of goods**: a description, the number of packages offered, the quantity of units per package, dimension and weight.

Transportation companies offer vehicles. For each vehicle they give its mode of transportation, the periods it is available, its cargo capacity in weight and space, and the geographic range it covers.

An ERDS product is set up for each emergency and tailored to it. Sometimes air or sea transport is not needed; sometimes only air can reach the location. Local communities send their resource needs to the WHO: required skills, packages and quantities, required trucks, ships and aircraft, and the crisis location. The WHO matches the needs of an emergency location with the available offered resources and decides which resources go there and when.

Access is also tailored. In some cases everyone uses the phone to reach dedicated call centres; in other cases the system can also be used over the Internet.

**Goal model:** the WHO and the local communities, with their dependencies. **Scenario model:** from a community requesting resources (others, including transportation companies, have offered resources, and the WHO matches them) to the resources being delivered to the community. (tut-009 Handout p.1)

??? success "Official answer: domain model (tut-009 Solutions p.1)"
    ```mermaid
    classDiagram
        class Organization {
            name
        }
        class ResourceType {
            description
            location
        }
        class TransportableResourceType
        class Skill
        class Package {
            quantityUnits
            dimension
            weight
        }
        class VehicleResourceType {
            capacityWeight
            capacitySpace
            mode: TransportationType
        }
        class ReusableResource
        class Person {
            name
            age
            gender
        }
        class Vehicle {
            geographicRange
        }
        class DateRange {
            startDate
            endDate
        }
        class Emergency {
            location
        }
        class Community {
            name
        }
        class Assignment {
            quantity
            startDate
        }
        class ResourceAvailability {
            offeredQuantity
        }
        class ResourceNeed {
            requiredQuantity
        }
        class TimeConstraint {
            endDate
        }
        class TransportationType {
            <<enumeration>>
            Air
            Land
            Sea
        }
        ResourceType <|-- TransportableResourceType
        ResourceType <|-- VehicleResourceType
        TransportableResourceType <|-- Skill
        TransportableResourceType <|-- Package
        ReusableResource <|-- Person
        ReusableResource <|-- Vehicle
        Organization "*" -- "*" ResourceType : ResourceAvailability
        ResourceType "*" -- "*" Emergency : ResourceNeed
        Emergency "*" -- "1..*" Community
        ResourceAvailability "1" -- "*" Assignment
        Assignment "*" -- "1" ResourceNeed
        Assignment "*" -- "*" ReusableResource : TimeConstraint
        Organization "1" -- "*" Person
        Organization "1" -- "*" Vehicle
        Skill "*" -- "*" Person
        VehicleResourceType "1" -- "*" Vehicle
        ReusableResource "1" *-- "*" DateRange
    ```

    **Association classes:**

    - **ResourceAvailability** (offeredQuantity) sits on Organization–ResourceType: what an organization offers, and how much.
    - **ResourceNeed** (requiredQuantity) sits on ResourceType–Emergency: what an emergency needs, and how much.
    - **TimeConstraint** (endDate) sits on Assignment–ReusableResource.

    The official figure draws every class inside an ERDS frame. It marks the classes the system keeps collections of with `*` after the name, for example `Assignment *`.

    **What to learn from it.**

    - **Resource types and actual resources are separate.** ResourceType (a kind of resource) is what organizations offer and emergencies need. Person and Vehicle are the actual reusable things, each with its availability periods as a composed list of DateRange.
    - **An Assignment links one availability to one need.** That is how the model records the WHO's matching decision, with a quantity and a start date.
    - **Quantities on many-to-many links become association classes.** offeredQuantity belongs to neither the organization nor the resource type alone.
    - **A fixed list of values becomes an enumeration** (TransportationType).

??? success "Official answer: context diagram (tut-009 Solutions p.1)"
    ```mermaid
    flowchart LR
        TC["Transportation Company"] -->|"Available transport"| ERDS(("ERDS"))
        ERDS -->|"Used transport"| TC
        LC["Local Community"] -->|"Resource needs"| ERDS
        ERDS -->|"Matched resources"| LC
        CC["Call Centers"] -->|"Resource availabilities and needs"| ERDS
        ERDS -->|"confirmation"| CC
        DO["Donor"] -->|"Available resources"| ERDS
        ERDS -->|"Used resources"| DO
    ```

    One node for the system, external entities around it, and every arrow labelled with the data that flows. The WHO is not an external entity here: it runs the work. Charities and governmental organizations appear together as **Donor**.

??? success "Official answer: feature model (tut-009 Solutions p.2)"
    ```mermaid
    flowchart TD
        R{{"ERDS"}} -->|mandatory| RA{{"ResourceAvailability"}}
        R -->|mandatory| RN{{"ResourceNeeds"}}
        R -->|mandatory| RM{{"ResourceMatch"}}
        R -->|mandatory| AC{{"Accessibility"}}
        RA -->|mandatory| PE{{"Personnel"}}
        RA -->|mandatory| PK{{"Packages"}}
        RA -->|mandatory| TR{{"Transportation<br/>(OR group)"}}
        TR --> AI{{"Air"}}
        TR --> LA{{"Land"}}
        TR --> SE{{"Sea"}}
        AC -->|mandatory| PH{{"Phone"}}
        AC -->|optional| IN{{"Internet"}}
    ```

    Thirteen features. The variability comes from the phrases "tailored to the circumstances" and "in some cases".

    - **Transportation** is an OR group, because an emergency needs at least one mode, possibly several.
    - **Phone** is mandatory, because call centres are always there.
    - **Internet** is optional ("may also be accessed over the Internet").

??? success "Official answer: goal model (tut-009 Solutions p.2)"
    ```mermaid
    flowchart BT
        subgraph WHO["WHO"]
            BP(["Be better prepared<br/>for emergencies"])
            BI(["Be better informed<br/>about resources"])
            AM(["Automate resource<br/>management"])
            SD(["Streamline<br/>resource delivery"])
            T1{{"Resource Availability"}}
            T2{{"Resource Need"}}
            T3{{"Resource Match"}}
        end
        subgraph LC["Local Community"]
            GH(["Get timely help<br/>in a time of crisis"])
            EN(["Be able to<br/>express needs"])
            AD(["Avoid delays<br/>in delivery"])
            CW(["Be able to contact WHO<br/>with various means"])
            T4{{"Resource Need"}}
            T5{{"Phone"}}
            T6{{"Internet"}}
        end
        BI -->|"+"| BP
        AM -->|"+"| BP
        SD -->|"+"| BP
        T1 -->|"+"| BI
        T2 -->|"+"| BI
        T3 -->|"+"| AM
        EN -->|"+"| GH
        AD -->|"+"| GH
        CW -->|"+"| GH
        T4 -->|"+"| EN
        T5 -->|"+"| CW
        T6 -->|"+"| CW
        AD -.->|"depends on"| SD
        AM -.->|"depends on"| EN
    ```

    The model follows the task's recipe:

    - one main softgoal per actor;
    - three sub-softgoals each;
    - features as tasks, all with + (help) contributions.

    The two dependencies run both ways:

    - The community's "Avoid delays in delivery" depends on the WHO's "Streamline resource delivery".
    - The WHO's "Automate resource management" depends on the community's "Be able to express needs".

??? success "Official answer: scenario model (tut-009 Solutions p.2)"
    ```mermaid
    flowchart LR
        subgraph LC["Local Community"]
            S(("emergency occurs")) --> J1((" "))
            J1 --> G["X gather needs from<br/>affected areas"]
            G --> C["X contact WHO"]
            C --> AF1[["AND-fork"]]
            AF1 --> I1["X inform WHO about<br/>needs for skilled labor"]
            AF1 --> I2["X inform WHO about<br/>needs for goods"]
            AF1 --> I3["X inform WHO about<br/>needs to transport"]
            I1 --> AJ1[["AND-join"]]
            I2 --> AJ1
            I3 --> AJ1
            AJ1 --> AF2[["AND-fork"]]
            AF2 --> F1((" "))
            F1 -->|"[all needs gathered]"| E1(["all needs gathered"])
            F1 -->|"[else]"| J1
            AF2 --> J2((" "))
            J2 --> T(("timer"))
            RM(("resources matched")) -->|"trigger"| T
            T -->|"timeout"| E2(["too late for<br/>help to arrive"])
            T --> F2((" "))
            F2 -->|"[all resources arrived]"| D["X distribute resources<br/>to affected areas"]
            D --> E3(["help delivered"])
            F2 -->|"[else]"| J2
        end
    ```

    The notation to note:

    - The three "inform WHO" steps run **in parallel** (AND-fork and AND-join).
    - A second AND-fork splits the path. One branch **loops** back to gather more needs until [all needs gathered]. The other waits for resources.
    - The wait is a **timer**. The start point "resources matched" (the WHO's matching, outside this map) is its trigger, and the **timeout path** ends at "too late for help to arrive".
    - An OR-fork loops back to the timer until [all resources arrived].

    The official map puts everything in one Local Community component. To show who is responsible, as the task asks, you could add a WHO component holding the matching step.

### Exercise 9.2: Helping Hands Pickup and Delivery Service (PADS)

The Helping Hand Store (H2S) collects second-hand articles and non-perishable food from Montreal residents and gives them to people in need. H2S also runs in other cities, each location independently. It wants a pickup and delivery service.

**Scheduling a pickup.** A resident schedules a pickup online with a name, street address, phone number, an optional email address and a description of the items. On the requested weekday morning, the resident puts the items outside the front door.

**Routes.** H2S has a fleet of pickup vehicles. Volunteer drivers state their available days on the website. At the start of each weekday, a route is planned for each vehicle that has a driver, taking into account the vehicle's storage space and the items' dimensions and weights. Pickups happen between 8:00 and 14:00. The driver then drops second-hand articles at the distribution centre and food at the Montreal food bank, which handles the food without H2S.

**At the distribution centre.** An employee examines each article's quality. Usable articles are tagged with an RFID device. The employee corrects the resident's description if needed and assigns one of 134 standard categories.

**Deliveries.** In some cities, clients who cannot visit the centre can register the categories they need. At the end of each day an employee calls them about matching articles. If a client still needs an article, the employee arranges delivery to the client's home, made by a volunteer driver before the day's pickups.

**Goal model:** H2S stores and PADS clients, with their dependencies. **Scenario model:** from a resident placing a pickup request to the article being scheduled for delivery to a client. (tut-009 Handout pp.1-2)

??? success "Official answer: domain model (tut-009 Solutions p.3)"
    ```mermaid
    classDiagram
        class Person {
            name
            address
            phoneNumber
            emailAddress
        }
        class UserRole
        class Client {
            neededCategories: ItemCategory[]
        }
        class Volunteer
        class Resident
        class Date
        class Route {
            date
        }
        class Vehicle {
            dimension
            weightRestriction
        }
        class Item {
            description
            dimension
            weight
            requestedPickupDate
        }
        class SecondHandArticle {
            codeRFID
            discarded
            category: ItemCategory
        }
        class FoodItem
        class ItemCategory {
            <<enumeration>>
            BabyClothing
            Fridge
        }
        Person "1" -- "0..*" UserRole
        UserRole <|-- Client
        UserRole <|-- Volunteer
        UserRole <|-- Resident
        Volunteer "1" *-- "0..*" Date : availableDates
        Volunteer "1" -- "0..*" Route
        Route "0..*" -- "1" Vehicle
        Resident "1" -- "0..*" Item
        Route "0..1" -- "0..*" Item : pickupRoute / pickups
        Route "0..1" -- "0..*" SecondHandArticle : dropOffRoute / dropOffs
        Item <|-- SecondHandArticle
        Item <|-- FoodItem
        Client "0..1" -- "0..*" SecondHandArticle
    ```

    **What to learn from it.**

    - **The role pattern.** One Person can be a client, a volunteer and a resident at once. Person holds the shared contact data, and each role is a subclass of UserRole.
    - **Two associations between the same classes** (Route to Item for pickups, Route to SecondHandArticle for drop-offs). Each needs its own role names.
    - **Only second-hand articles get an RFID code, a category and a discarded flag**, so those attributes sit on the subclass, not on Item.
    - **The 134 categories** become an enumeration. The figure lists two values and "…".

??? success "Official answer: context diagram (tut-009 Solutions p.3)"
    ```mermaid
    flowchart LR
        EMP["Distribution Center Employee"] -->|"Article tagging, delivery schedule"| P(("PADS"))
        P -->|"Article information, article needs"| EMP
        RES["Resident"] -->|"Pickup request"| P
        P -->|"Matched resources"| RES
        CL["Client"] -->|"Article needs"| P
        VOL["Volunteer"] -->|"Availability"| P
        P -->|"Schedule and Route"| VOL
    ```

    The label "Matched resources" to the Resident looks carried over from the ERDS diagram. A "pickup confirmation" fits this problem better. The food bank receives items from the driver but does not exchange data with PADS, so it is not drawn.

??? success "Official answer: feature model (tut-009 Solutions p.4)"
    ```mermaid
    flowchart TD
        R{{"PADS"}} -->|mandatory| SP{{"Schedule Pickup"}}
        R -->|mandatory| RP{{"Route Planning"}}
        R -->|mandatory| IR{{"Item Receiving"}}
        R -->|mandatory| VM{{"Volunteer Management"}}
        R -->|optional| SD{{"Schedule Drop-off"}}
        RP -->|mandatory| VH{{"Vehicle Management"}}
        IR -->|mandatory| RF{{"RFID Device"}}
    ```

    **Schedule Drop-off** is optional because only "some cities" offer delivery to clients. Everything else is in every product.

??? success "Official answer: goal model (tut-009 Solutions p.4)"
    ```mermaid
    flowchart BT
        subgraph H2S["H2S"]
            HN(["Help those in need"])
            NI(["Increase number<br/>of items"])
            QI(["Improve quality<br/>of items"])
            AI(["Improve accessibility<br/>of items"])
            T1{{"Schedule Pickup"}}
            T2{{"Volunteer Management"}}
            T3{{"Route Planning"}}
            T4{{"Item Receiving"}}
            T5{{"Schedule Drop-off"}}
        end
        subgraph CL["Client"]
            RL(["Reduce cost of living"])
            RF(["Reduce cost of<br/>food/clothing"])
            RP(["Reduce pickup cost"])
            RH(["Reduce cost of housing"])
            T6{{"Be available<br/>for pickup"}}
            T7{{"Schedule Drop-off"}}
        end
        NI -->|"+"| HN
        QI -->|"+"| HN
        AI -->|"+"| HN
        T1 -->|"+"| NI
        T2 -->|"+"| NI
        T3 -->|"+"| NI
        T4 -->|"+"| QI
        T5 -->|"+"| AI
        RF -->|"+"| RL
        RP -->|"+"| RL
        RH -->|"+"| RL
        T6 -->|"+"| RP
        T7 -->|"+"| RP
        AI -.->|"depends on"| T6
        RF -.->|"depends on"| QI
    ```

    The same feature (Schedule Drop-off) appears as a task in both actors, because it helps both. "Be available for pickup" is a task of the client, not a feature.

    The two dependencies:

    - H2S can only improve accessibility (deliver) if the client is home to receive the article.
    - The client's "Reduce cost of food/clothing" depends on H2S giving out usable items.

??? success "Official answer: scenario model (tut-009 Solutions p.4)"
    ```mermaid
    flowchart TB
        subgraph RES["Resident"]
            S(("start")) --> J1((" "))
            J1 --> R1["X requestItemPickup"]
            R1 --> F1((" "))
            F1 -->|"[more]"| J1
            F1 -->|"[else]"| R2["X placeItemsForPickup"]
        end
        subgraph H["H2S"]
            R2 --> J2((" "))
            J2 --> H1["X determineRouteForVehicle"]
            H1 --> AF1[["AND-fork"]]
            AF1 --> F2((" "))
            F2 -->|"[more]"| J2
            F2 -->|"[else]"| E1(["no more items"])
            AF1 --> H2["X informDriverOfRoute"]
        end
        subgraph VOL["Volunteer"]
            H2 --> V1["X dropOffItemsAtClient"]
            V1 --> V2["X pickupItems"]
            V2 --> V3["X dropOffItemsAt<br/>DistributionCenter"]
            V3 --> AF2[["AND-fork"]]
            AF2 --> V4["X dropOffItemsAtFoodBank"]
            V4 --> E2(["delivered"])
            VS(("volunteer")) --> VA["X specifyAvailability"]
            VA --> VE(["volunteered"])
        end
        subgraph EMP["H2S Employee"]
            AF2 --> J3((" "))
            J3 --> Q["X checkQuality"]
            Q --> F3((" "))
            F3 -->|"[sufficient]"| TG["X tagItem"]
            TG --> CD["X checkDescription<br/>and Category"]
            F3 -->|"[else]"| DI["X discardItem"]
            CD --> J4((" "))
            DI --> J4
            J4 --> F4((" "))
            F4 -->|"[moreItems]"| J3
            F4 -->|"[else]"| J5((" "))
            J5 --> CC["X contactClient"]
            CC --> F5((" "))
            F5 -->|"[itemNeeded]"| SD["X scheduleDropOff"]
            F5 -->|"[else]"| J6((" "))
            SD --> J6
            J6 --> F6((" "))
            F6 -->|"[moreClients]"| J5
            F6 -->|"[else]"| E3(["end"])
        end
        subgraph CLI["Client"]
            CS(("specify")) --> SC["X specifyCategories"]
            SC --> CE(["specified"])
        end
    ```

    **Components.** Five components, one per role, so every responsibility has an owner.

    **Path structure.**

    - Loops (OR-fork back to an OR-join) cover "several items", "several vehicles", "several articles" and "several clients".
    - AND-forks split the work. After route planning, H2S keeps planning while the driver drives. After the centre drop-off, the food bank run and the quality check proceed independently.

    **Separate paths.** The volunteer's availability and the client's category list are set up before the main scenario, so they have their own start and end points.

### Exercise 9.3: Loyalty program

A company runs loyalty programs for other companies, its **program partners**. The partners give their customers bonuses: often bonus points or air miles, but other bonuses are possible. Each partner gets an independent loyalty program. Anything a company is willing to offer can be a service in a program.

**Cards and accounts.**

- A customer enters a program by obtaining a **membership card**. The card is issued to one person but can be used by a whole family or business.
- A program can let customers save bonus points, with which they "buy" services from the partners.
- A **loyalty account** is issued per customer membership, if the program lets members earn points.

**Transactions.** Transactions on an account involve services from the partners and are performed per card. There are two kinds: **earning** and **burning**.

**Levels.** A program is either single-level or **multi-level**. In a multi-level program the customer is a member at a certain service level, shown by the colour of the card.

**Goal model:** the company and the program partners, with their dependencies. **Scenario model:** a customer enrols in a multi-level program, earns points until reaching a different service level, then redeems the accumulated points for a service. (tut-009 Handout p.2)

??? success "Official answer: domain model (tut-009 Solutions p.5)"
    ```mermaid
    classDiagram
        class LoyaltyProgram
        class ProgramPartner
        class Customer {
            name: String
            title: String
            isMale: Boolean
            dateOfBirth: Date
        }
        class Membership
        class ServiceLevel {
            name: String
        }
        class LoyaltyAccount {
            points: Integer
        }
        class CustomerCard {
            valid: Boolean
            validFrom: Date
            goodThru: Date
            color: Color
            printedName: String
        }
        class Service {
            pointsEarned: Integer
            pointsBurned: Integer
            description: String
        }
        class Transaction {
            points: Integer
            date: Date
        }
        class Burning
        class Earning
        LoyaltyProgram "1..*" -- "1..*" ProgramPartner : partners
        LoyaltyProgram "0..*" -- "0..*" Customer : programs / participants
        LoyaltyProgram "1" -- "1..*" ServiceLevel : levels, ordered
        Membership "0..*" -- "1" ServiceLevel : actualLevel
        Membership "1" -- "0..1" LoyaltyAccount : account
        Membership "1" -- "1" CustomerCard : card
        Customer "1" -- "0..*" CustomerCard : owner / cards
        ProgramPartner "1" -- "0..*" Service : partner / deliveredServices
        ServiceLevel "1" -- "0..*" Service : level / availableServices
        LoyaltyAccount "1" -- "0..*" Transaction : account / transactions
        Service "1" -- "0..*" Transaction : service / transactions
        CustomerCard "1" -- "0..*" Transaction : card / transactions
        Transaction <|-- Burning
        Transaction <|-- Earning
    ```

    **Membership** is the association class on LoyaltyProgram–Customer. The model comes from Warmer and Kleppe's OCL book, so it keeps attribute types, which the task does not require.

    **What to learn from it.**

    - **Membership as an association class** holds what belongs to one customer in one program: the current level, the card, and the optional account. The account is 0..1 because some programs do not earn points.
    - **ServiceLevel is `{ordered}`**, so "reaching a higher level" has a meaning.
    - **Earning and Burning** are subclasses of Transaction because the problem names the two kinds.

??? success "Constructed answer: feature model, goal model and scenario model (no official solution was posted; this answer follows the lecture rules)"
    **Feature model.** Loyalty Program (root) has:

    - Membership Card (mandatory).
    - Program Structure (mandatory), an XOR group of Single-level and Multi-level.
    - Bonus Type (mandatory), an OR group of Bonus Points, Air Miles and Other Bonus.
    - Loyalty Account (optional), with Earning (mandatory) and Burning (optional).
    - Cross-tree constraint: Multi-level requires Loyalty Account, because the level changes with the points earned.

    **Goal model.**

    - **Company.** Main softgoal "Grow the loyalty program business", helped by "Attract program partners" and "Keep operating cost low".
        - Multi-level helps attract partners (+) but hurts operating cost (−).
    - **Program Partner.** Main softgoal "Increase repeat business", helped by "Reward frequent customers" and "Recognise premium customers".
        - Loyalty Account helps the first (+). Multi-level helps the second (+).
    - **Dependencies.**
        - The company depends on the partners for the resource "services offered".
        - The partners depend on the company for the goal "accurate point balances".

    **Scenario model.** Components Customer, Company (the loyalty system) and Program Partner.

    1. Customer "enrol in program". Company "issue membership card", "open loyalty account", "set initial service level".
    2. Loop start (OR-join). Customer "buy service". Partner "provide service". Company "record earning transaction", "add points".
    3. OR-fork:
        - \[new level reached\]: "change service level", "issue card in new colour", then continue to step 4.
        - \[else\]: loop back to step 2.
    4. Customer "redeem points for service". Company "check balance".
    5. OR-fork:
        - \[enough points\]: "record burning transaction", Partner "provide service", end "service redeemed".
        - \[else\]: end "redemption refused".

### Exercise 9.4: OPUS

Commuters buy public transit tickets at two types of ticket vending machine (full and small, same functions) or at home with an OPUS card reader.

**Payment rules.** Vending machines accept only debit or credit cards, for single fare, multi-fare, weekly and monthly tickets. At home, only credit cards are accepted. A payment sub-system runs the card reader and talks to the financial institutions.

**At a vending machine.**

1. The user puts the OPUS card in the smart card reader/encoder.
2. The user can view the tickets stored on the card and sees the recharge options on the console.
3. The user chooses with the selector buttons, then pays through the payment system with the card reader and PIN keyboard.
4. On success, the tickets are uploaded to the card and a receipt is printed. On failure, the reason is shown and no tickets are issued.
5. Before payment completes, the user can cancel with the cancel button or by removing the card.
6. The machine beeps after 30 seconds if the user makes no selection or forgets to remove the card.

**At home.** The same steps, but the USB card reader replaces the reader/encoder, a browser handles input and output, and the receipt can be saved as a PDF. Payment follows the usual procedure for Internet purchases with credit cards.

**Variability.** Each city's system is independent. Some cities use only one kind of vending machine; some have no at-home option.

**Goal model:** the OPUS company and the commuters, with their dependencies. **Scenario model:** a commuter buys an OPUS card, loads it, and travels until the funds are used up. (tut-009 Handout pp.2-3)

??? success "Official answer: reference use cases for the scenario model (tut-009 Solutions p.6)"
    The solution asks you to compare your scenario model against these two use cases.

    **ChargeOpusCard.**

    - **Actors.** Primary: User. Secondary: SmartCardRE, PaymentSystem, Printer, Speaker.
    - **Pre- and postcondition.** TicketVendingMachine is ON and PaymentSystem is ONLINE.

    Main scenario:

    1. User asks to charge the card.
    2. System shows the tickets on the card and the charge options.
    3. User chooses.
    4. System shows the price. (Steps 4 and 5 can happen in any order.)
    5. System gives the price to PaymentSystem.
    6. User **pays for the tickets** with PaymentSystem (a reference to PayForTickets).
    7. System uploads the tickets with SmartCardRE.
    8. System prints the receipt.
    9. System asks the User to collect the receipt.
    10. System asks the User to remove the card.

    Alternatives:

    - **2-6a** User cancels: continue at 10.
    - **3a** Timeout: Speaker beeps, continue at 3.
    - **5-6a** PaymentSystem offline: System says so, continue at 10.
    - **7a** Payment unsuccessful: System says so, continue at 3.
    - **8a** Printer out of paper: System says so, continue at 10.
    - **10a** Timeout: Speaker beeps, continue at 10.

    **PayForTickets.**

    - **Actors.** Primary: User. Secondary: PaymentSystem, credit/debit card reader.
    - **Pre- and postcondition.** The same as ChargeOpusCard.

    Main scenario:

    1. PaymentSystem asks for the card.
    2. User inserts it.
    3. PaymentSystem asks to confirm the price.
    4. User confirms.
    5. PaymentSystem asks for the PIN.
    6. User enters it.
    7. PaymentSystem verifies the PIN and reports success.
    8. PaymentSystem informs the machine.
    9. User removes the card.

    Alternatives:

    - **2/4/6a** Timeout: payment cancelled, the machine is told it was unsuccessful, continue at 9.
    - **7a** Wrong PIN, fewer than three times: continue at 6.
    - **7b** Wrong PIN three times: payment unsuccessful, the machine is told, continue at 9.
    - **9a** Timeout: PaymentSystem keeps the card, use case ends.

    **Turning it into a UCM.** Each "continue at step n" becomes an OR-fork whose branch loops back to an OR-join placed before step n. Each timeout (3a, 10a) becomes a timer whose timeout path runs "beep" and loops back. "Pays for the tickets" becomes a static stub with PayForTickets as its plug-in. Components follow the actors: User, Ticket Vending Machine, SmartCardRE, Payment System, Printer, Speaker.

??? success "Constructed answer: feature model and goal model (no official solution was posted; this answer follows the lecture rules)"
    **Feature model.** OPUS (root) has:

    - **Ticket Vending Machine** (mandatory), an OR group of Full Machine and Small Machine. "Only one kind in some cities" means at least one kind.
    - **At-Home Purchase** (optional), with USB Card Reader (mandatory) and PDF Receipt (mandatory).
    - **Payment** (mandatory) with Credit Card (mandatory) and Debit Card (optional).
    - **Ticket Types** (mandatory), an OR group of Single Fare, Multi-fare, Weekly and Monthly.
    - Cross-tree constraint: Debit Card requires Ticket Vending Machine, since home purchases are credit only.

    **Goal model.**

    - **OPUS company.** "Increase ticket revenue", helped by "Reduce cost of sales" and "Make purchase easy".
        - At-Home Purchase helps both (+).
        - Full Machine hurts "Reduce cost of sales" (−). Small Machine helps it (+).
    - **Commuter.** "Travel without hassle", helped by "Buy tickets quickly" and "Avoid queues".
        - At-Home Purchase helps "Avoid queues" (++).
        - Debit Card helps "Buy tickets quickly" (+) for people without a credit card.
    - **Dependencies.**
        - The commuter depends on the company for "machines in service".
        - The company depends on the commuter for "card kept charged", which keeps queues at the gates short.

### Exercise 9.5: Elections Management System (EMS)

The Ootumlia Elections Commission wants a system to manage elections in several countries.

**Installations and elections.** Each country's installation is independent and supports either a single election or several at once. Some installations include advanced voter behaviour analysis. Elections are held for many kinds of elected bodies (school boards, city councils), each with several positions or seats (mayor, councillor). An election is scheduled for a date. Usually several or all positions are voted on together, but a by-election can fill one seat, for example when the incumbent has resigned.

**Candidates.** The system tracks the candidates for each seat and the incumbent of each seat, because reporters want to know whether incumbents win again. It records the name and address of each candidate and incumbent.

**Voters and polls.** The system tracks the eligible voters. Each voter can vote only for certain positions (the council seat for their area) and is assigned to one poll. A poll has a number and is located in a polling station. The system records each voter's name and address.

**Counting.** The system records the number of votes for each candidate at each poll. It never records who voted for whom, or whether a voter voted at all. (tut-009 Handout p.3)

??? success "Official answer: domain model (tut-009 Solutions p.7)"
    The official model has two parts: containment, then the roles and their n-ary associations.

    ```mermaid
    classDiagram
        class EMS
        class SpecificElection {
            date
        }
        class Election {
            name
            type: ElectionType
        }
        class ElectedBody {
            name
        }
        class Position {
            name
        }
        class Person {
            name
            address
        }
        class ElectionRole {
            <<abstract>>
        }
        class Candidate
        class Voter
        class PollingStation {
            address
        }
        class Poll {
            number
        }
        class Candidacy {
            incumbent
        }
        class Result {
            count
        }
        class ElectionType {
            <<enumeration>>
            General
            ByElection
        }
        EMS "1" *-- "*" SpecificElection
        EMS "1" *-- "*" Election
        EMS "1" *-- "*" ElectedBody
        EMS "1" *-- "*" Person
        EMS "1" *-- "*" ElectionRole
        EMS "1" *-- "*" PollingStation
        ElectedBody "1" *-- "*" Position
        PollingStation "1" *-- "*" Poll
        Person "1" -- "0..2" ElectionRole
        ElectionRole <|-- Candidate
        ElectionRole <|-- Voter
        Voter "0..*" -- "1..*" Poll
        Poll "0..*" -- "1" SpecificElection
        SpecificElection "0..*" -- "1" Election
        Election "1" -- "0..*" ElectedBody
        Election "1" -- "0..*" Position
    ```

    Three **ternary associations** (drawn with a diamond in the official figure):

    | Association class | Ends (multiplicity) | Meaning |
    |---|---|---|
    | **Candidacy** (incumbent) | Candidate 0..*, Position 0..1, SpecificElection 0..* | A candidate runs for at most one position in a specific election; the flag records the incumbent |
    | **Result** (count) | Candidate 0..*, Poll 0..*, Position 0..1 | Votes for a candidate at a poll |
    | (unnamed; the figure suggests VoterRegistration) | Voter 0..*, Position 0..*, SpecificElection 0..* | Which positions a voter may vote for in a specific election |

    **The figure's notes:**

    - A poll is unique to a specific election.
    - A position is shared among specific elections.
    - ElectionType could also be a Boolean.
    - One election can cover several elected bodies (a school board and a mayor at the same time).

    **What to learn from it.**

    - **Roles again.** Person has up to two roles, Candidate and Voter. The same role object is reused across specific elections, as in reality.
    - **Election and SpecificElection are separate.** A general election or a by-election is the kind; a dated occurrence is the instance.
    - **Privacy is a modelling constraint.** Result counts votes per candidate per poll. No association links a Voter to a Candidate or records that a voter voted, which is exactly what the last sentence of the problem demands.
    - **Use a ternary association** when a fact needs three participants at once: the vote count depends on candidate, poll and position together.

??? success "Constructed answer: feature model (no official solution was posted; this answer follows the lecture rules)"
    EMS (root) has:

    - Election Capacity (mandatory), an XOR group of Single Election and Multiple Elections.
    - Candidate Tracking, Incumbent Tracking, Voter List and Vote Counting (all mandatory).
    - By-elections (optional).
    - Voter Behaviour Analysis (optional), because only "some installations" include it.

    No goal or scenario model is asked for in this exercise.

### Exercise 9.6: Grocery self-checkout terminal

From your own experience, describe a self-checkout terminal of the kind now common in grocery stores. **Goal model:** the grocery store and the customer, with their dependencies. **Scenario model:** how a customer uses the terminal. (tut-009 Handout p.4)

??? success "Constructed answer (no official solution was posted; this answer follows the lecture rules)"
    **Feature model.** Self-Checkout (root) has:

    - Barcode Scanner (mandatory).
    - Bagging Area Scale (mandatory).
    - Produce Lookup (mandatory), an OR group of Picture Menu and Code Entry.
    - Payment (mandatory), an OR group of Card, Cash and Mobile Wallet.
    - Attendant Alert (mandatory).
    - Loyalty Card Reader (optional).

    **Goal model.**

    - **Grocery Store.** "Increase profit", helped by:
        - "Reduce staffing cost": Barcode Scanner +, Attendant Alert − (attendants are still needed);
        - "Reduce theft": Bagging Area Scale +;
        - "Serve more customers per hour": Cash − (slow).
    - **Customer.** "Check out quickly and conveniently", helped by:
        - "Short waiting time": Barcode Scanner +, Bagging Area Scale − (false alarms);
        - "Easy to use": Picture Menu +;
        - "Pay my preferred way": Card +, Cash +, Mobile Wallet +.
    - **Dependencies.**
        - The store depends on the customer for the task "scan every item".
        - The customer depends on the store for "attendant help available".

    **Scenario model.** Components Customer, Terminal and Attendant.

    1. Customer "start transaction". OR-fork: [loyalty card] Customer "scan loyalty card"; [else] skip.
    2. Loop start (OR-join). OR-fork on the item:
        - \[barcode\]: Customer "scan item".
        - \[produce\]: Customer "look up produce", Terminal "weigh produce".
    3. Terminal "add item to bill". Customer "place item in bagging area". Terminal "check weight".
    4. OR-fork:
        - \[weight mismatch\]: Terminal "alert attendant", Attendant "resolve problem".
        - \[else\]: continue.
    5. OR-join, then OR-fork: [more items] loops back to step 2.
    6. \[else\]: Customer "choose payment". OR-fork on [card], [cash] or [mobile]: Customer "pay".
    7. OR-fork:
        - \[payment fails\]: loops back to "choose payment".
        - \[else\]: Terminal "print receipt", end "checked out".

### Exercise 9.7: Restaurant Billing System (RBS)

ResZoom sells restaurant billing systems to many restaurants in Ontario and Quebec. Each restaurant gets a web portal for reservations, handheld devices for taking orders, and task screens for the kitchen and bar staff.

**Reservations.**

- A customer reserves a table for a date, time and number of persons. The restaurant needs the customer's name and a phone number or email address, and gives back a reservation number.
- The customer may cancel at any time. A customer who cancels two reservations less than 24 hours ahead, or does not show up twice, cannot reserve for 6 months.
- Some restaurants also accept walk-ins.

**Orders.**

- A waiter takes the order of each customer at a table, identified by its number.
- When an order is placed, the kitchen is notified automatically and starts the dishes. When a dish is ready, the waiter's handheld tells her to pick it up and serve it. Drinks work the same way with the bar.
- A customer can change an order by cancelling or adding an item, and the whole order can be cancelled.

**Bills.**

- Customers choose one bill per table or individual bills. On individual bills, shared items such as a bottle of wine are split equally among the sharers.
- A large party at several tables can get one bill for all of them.
- Prices include all taxes, and taxes are out of scope.

**Retention.** All orders, including cancelled ones, are kept for legal and accounting reasons. By default, reservations are deleted when no longer needed, but the system can be configured to keep cancelled and no-show reservations indefinitely. The system tracks whether each order is paid; payment details are out of scope.

**Goal model:** the waiter and the customer, with their dependencies. **Scenario model:** a customer reserves for a few people, orders a meal at the restaurant, then pays. (tut-009 Handout p.4)

??? success "Constructed answer: domain model (no official solution was posted; this answer follows the lecture rules)"
    ```mermaid
    classDiagram
        class ResZoom
        class Restaurant {
            name
            address
        }
        class Table {
            number
        }
        class Customer {
            name
            phoneNumber
            emailAddress
            bannedUntil
        }
        class Reservation {
            reservationNumber
            date
            time
            numberOfPersons
            status: ReservationStatus
        }
        class Waiter {
            name
        }
        class Order {
            paid
            status: OrderStatus
        }
        class Guest
        class OrderItem {
            status: ItemStatus
        }
        class MenuItem {
            name
            price
            type: ItemType
        }
        class Bill
        class ReservationStatus {
            <<enumeration>>
            Booked
            Cancelled
            LateCancelled
            NoShow
            Honoured
        }
        class ItemStatus {
            <<enumeration>>
            Ordered
            Ready
            Served
            Cancelled
        }
        class OrderStatus {
            <<enumeration>>
            Open
            Cancelled
            Closed
        }
        class ItemType {
            <<enumeration>>
            Food
            Drink
        }
        ResZoom "1" *-- "*" Restaurant
        Restaurant "1" *-- "*" Table
        Restaurant "1" *-- "*" MenuItem
        Restaurant "1" *-- "*" Waiter
        Restaurant "1" *-- "*" Reservation
        Restaurant "1" *-- "*" Order
        Reservation "*" -- "1" Customer
        Reservation "*" -- "1..*" Table
        Order "*" -- "1..*" Table
        Order "*" -- "1" Waiter
        Order "1" *-- "1..*" Guest
        Order "1" *-- "*" OrderItem
        OrderItem "*" -- "1" MenuItem
        OrderItem "*" -- "1..*" Guest : sharedBy
        Order "1" *-- "1..*" Bill
        Bill "1" -- "1..*" Guest
    ```

    **The modelling decisions:**

    - **Guest and Customer are separate.** A Guest is a diner at the table, who may never have made a reservation. Customer is the person on file who reserves.
    - **Bills.** `sharedBy` (1..*) lets one bottle be split among several guests. Bill to Guest covers all three billing options: one bill holding every guest of a table, one bill per guest, or one bill spanning several tables.
    - **Kitchen or bar.** MenuItem.type decides where the item goes.
    - **The 6-month ban.** The status values let the system count late cancellations and no-shows, and `bannedUntil` stores the result.
    - **Out of scope.** Payment details and taxes are left out, as the problem says.

??? success "Constructed answer: context diagram and feature model (no official solution was posted; this answer follows the lecture rules)"
    ```mermaid
    flowchart LR
        CU["Customer"] -->|"Reservation request, cancellation"| R(("RBS"))
        R -->|"Reservation number, refusal"| CU
        WA["Waiter"] -->|"Order, order changes, payment status"| R
        R -->|"Dish or drink ready, bill"| WA
        KI["Kitchen Staff"] -->|"Dish ready"| R
        R -->|"Food items to prepare"| KI
        BA["Bar Staff"] -->|"Drink ready"| R
        R -->|"Drinks to prepare"| BA
    ```

    **Feature model.** RBS (root) has:

    - **Reservation Portal** (mandatory), with Reservation Ban (mandatory) and Retain Cancelled Reservations (optional, "may optionally be configured").
    - **Walk-ins** (optional).
    - **Order Taking** (mandatory), with Handheld Device (mandatory).
    - **Kitchen Notification** and **Bar Notification** (both mandatory).
    - **Billing** (mandatory), an OR group of Bill per Table, Individual Bills and Multi-table Bill.

??? success "Constructed answer: goal model and scenario model (no official solution was posted; this answer follows the lecture rules)"
    ```mermaid
    flowchart BT
        subgraph W["Waiter"]
            SE(["Serve customers well"])
            LW(["Less walking to<br/>kitchen and bar"])
            NM(["No order mistakes"])
            KN{{"Kitchen and Bar<br/>Notification"}}
            HD{{"Handheld Device"}}
            IB{{"Individual Bills"}}
        end
        subgraph C["Customer"]
            PM(["Have a pleasant meal out"])
            GT(["Get a table<br/>without waiting"])
            FP(["Receive food promptly"])
            FS(["Pay a fair share"])
            RP{{"Reservation Portal"}}
            SB{{"Show up as booked"}}
        end
        LW -->|"+"| SE
        NM -->|"+"| SE
        KN -->|"+"| LW
        HD -->|"+"| NM
        IB -->|"-"| SE
        GT -->|"+"| PM
        FP -->|"+"| PM
        FS -->|"+"| PM
        RP -->|"+"| GT
        KN -->|"+"| FP
        IB -->|"+"| FS
        FP -.->|"depends on"| SE
        SE -.->|"depends on"| SB
    ```

    **Contributions.** Individual Bills helps the customer (fair share) but hurts the waiter (more bills to handle). That conflict is the point of the model.

    **Dependencies.**

    - The customer's "Receive food promptly" depends on the waiter serving well.
    - The waiter's "Serve customers well" depends on the customer's task "Show up as booked": no-shows leave tables empty and break the waiter's plan.

    **Scenario model.** Components Customer, RBS, Waiter, Kitchen and Bar.

    1. Customer "request reservation". RBS "check ban". OR-fork:
        - \[banned\]: "refuse reservation", end "no reservation".
        - \[else\]: "record reservation", "send reservation number".
    2. Waiter "seat party", then "take order". RBS "notify kitchen and bar".
    3. AND-fork:
        - Kitchen "prepare dishes", RBS "inform waiter", Waiter "serve dishes".
        - Bar "prepare drinks", RBS "inform waiter", Waiter "serve drinks".
    4. AND-join. OR-fork:
        - \[order changed\]: Waiter "update order", loop back to step 2's notify.
        - \[else\]: continue.
    5. Customer "ask for bill". OR-fork: [one bill per table] RBS "create table bill"; [individual bills] RBS "split shared items", "create individual bills".
    6. OR-join. Customer "pay". Waiter "mark order paid". End "meal paid".

