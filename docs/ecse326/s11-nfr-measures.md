# 11. Non-functional requirements and quality measures

*Lecture 10 — Non-Functional Requirements and Quality Measures (with the lecture exercises handout)*

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and slide references; the example cards sit under the map. [Open full screen](maps/s11-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s11-concepts.html" title="Section 11 concept map" loading="lazy"></iframe>

## Why quality needs numbers

Section 11 builds on the NFR taxonomy from [Section 1](s01-fundamentals.md). The lecture repeats the Kotonya and Sommerville classification (10 NFRs p.7): product requirements (efficiency, with performance and space; usability; reliability; portability), organizational requirements (delivery, implementation, standards) and external requirements (interoperability, ethical, legislative, with privacy and safety). The lecture then asks how to turn such categories into something a team can verify.

The answer is quantification. An NFR must be measurable, so subjective words such as "good", "optimal" or "better" are not acceptable. A **fit criterion** states how far a quality requirement must be met. Richer fit criteria give three levels rather than one number (p.11):

| Requirement | Outstanding | Target | Minimum |
|---|---|---|---|
| Response time | 0.1 s | 0.5 s | 1 s |
| CPU utilization | 20% | 25% | 30% |
| Usability | 40 tasks/hr | 30 tasks/hr | 20 tasks/hr |

Three cautions apply to the numbers (p.12):

- A value is never picked at random. It needs a rationale, and stakeholders must understand the trade-offs, so requirements should be ranked and prioritized.
- Exact numbers are rarely known at the start. Do not slow down early elicitation: make sure the quality attributes are identified, and negotiate precise values later.
- A **measure** and a **metric** differ (p.13). For availability, the metric is mean time between failures, while the measure is a specific observation such as 23 days between failures.

```mermaid
flowchart TD
    G["Quality goal (e.g. easy to use)"] --> A["Pick the attribute (usability)"]
    A --> M["Choose a measure (task time, error rate)"]
    M --> T["Set fit criterion (outstanding / target / minimum)"]
    T --> R["Record rationale and trade-offs"]
    R --> V["Plan verification (test, prototype, estimate)"]
    V -.->|"cannot test before delivery"| S["Secondary indicators or penalty clause"]
```

!!! exam "On the exam"
    "Why should requirements engineers explicitly quantify requirements?" (Review p.20). Quality requirements must be measurable and verifiable. A fit criterion says how much of a quality is needed, and levels such as outstanding, target and minimum make the trade-offs explicit (10 NFRs pp.11-12). Vague words cannot be tested, and the values need a rationale and are negotiated as the process proceeds.

## ISO 9126 quality characteristics

The lecture shows the ISO/IEC 9126 internal and external quality model (p.9), noting that it has been replaced by ISO/IEC 25002, 25010 and 25019, which add compatibility and security as main characteristics. The six characteristics and their subcharacteristics are:

| Characteristic | Subcharacteristics |
|---|---|
| Functionality | Suitability, accuracy, interoperability, security |
| Reliability | Maturity, fault tolerance, recoverability |
| Usability | Understandability, learnability, operability, attractiveness |
| Efficiency | Time behavior, resource utilization |
| Maintainability | Analyzability, changeability, stability, testability |
| Portability | Adaptability, installability, co-existence, replaceability |

Each characteristic also has a compliance subcharacteristic.

## Confusion matrix: precision, recall, accuracy

Some quality measures come from comparing a test's outcome with a gold standard that says what the condition really is. The 2-by-2 confusion matrix has four cells (p.14):

| | Condition positive | Condition negative |
|---|---|---|
| **Test outcome positive** | True positive (TP) | False positive (FP, type I error) |
| **Test outcome negative** | False negative (FN, type II error) | True negative (TN) |

- **Precision** = TP / (all positive test outcomes) = TP / (TP + FP).
- **Recall** = TP / (all condition positives) = TP / (TP + FN).
- **Accuracy** = (TP + TN) / total population.

**Worked example.** A defect detector is run on 200 modules. It flags 50 of them, and 40 of those really are defective, so TP = 40 and FP = 10. Of the 150 modules not flagged, 20 are defective (FN = 20) and 130 are fine (TN = 130). Then 60 modules are truly defective.

- Precision = 40 / 50 = 0.80.
- Recall = 40 / 60 = 0.667 (about 67%).
- Accuracy = (40 + 130) / 200 = 0.85.

Precision asks how many flagged items were right. Recall asks how many real items were found.

!!! exam "On the exam"
    "What is meant with the precision, recall, and accuracy of a test?" (Review p.20). Give the three formulas above, defined on the confusion matrix of true and false positives and negatives (10 NFRs p.14).

## Measures by quality attribute

Each attribute has its own measures, and the lecture ends with a summary of common quality requirements. The table collects the measures given for every attribute in the deck.

| Attribute | Example measures | Page |
|---|---|---|
| Performance | Response time, events processed or denied per interval, throughput, capacity, usage ratio, information loss, latency | 15 |
| Reliability | Defect rate, precision of computations, mean time to failure | 20, 34 |
| Availability | Percentage of uptime, MTBF and MTTR | 21-22 |
| Security | Authentication success rate, resistance to known attacks, effort to find a key, detection probability and time, share of services kept during an attack, share of successful attacks, password or session lifespan, encryption level | 23 |
| Usability | Learnability (tasks mastered after training), efficiency (task time, tasks per hour, clicks), memorability, error avoidance (errors per period and user class, support calls), user satisfaction | 25-26 |
| Maintainability | Coupling and cohesion, anti-patterns, cyclomatic complexity, mean time to fix a defect or add a function, documentation quality | 27 |
| Testability | Test run time, test-environment setup time, probability a defect shows as a failure, test coverage | 29 |
| Portability | Number of targeted platforms, share of platform-specific code, mean time to port | 30 |
| Integrability | Mean time to integrate with a new interfacing system | 31 |
| Reusability | Percentage of reused requirements, design, code and tests; coupling; use of frameworks | 31 |
| Robustness | Percentage of failures on invalid input, degree of degradation, minimum performance under extreme load, active services during faults, time managing stress | 32 |

The summary slides also list scalability (workload, number of users, data size, peak use), accuracy and precision (tolerance of computation errors), and adaptability (ease of adding functions, reuse elsewhere, self-optimizing, self-healing) (pp.38-39). Other constraints include design constraints (interfaces, COTS, language), operating constraints (location, size, power, temperature), product-family requirements, process requirements (cost, schedule, documentation) and standards compliance (p.40).

Three further points apply across attributes:

- Measures depend on the domain. Performance is requests per second for a web system and 3D images per second for a video game. Accessibility is WCAG compliance for the web and age or content ratings for games (p.33).
- Performance requirements are incomplete without context. The lecture lists cross-cutting items to state: load, measurement location, measurement period, platform, scope (what is included or excluded) and assumptions (p.19).
- Performance can be predicted early by modelling and simulation, such as queueing models using arrival rates and service-request distributions, plus sensitivity and scalability analysis (p.15).

## Reliability and availability

**Reliability** is the ability to perform a required function under stated conditions for a specified time. It matters most for critical, continuous or scientific systems. The slides measure it with the defect rate and the degree of precision of computations (p.20). The slides' examples are a precision of at least 1/10^6 and fewer than 1 failure per 1000 hours of operation. Mean time to failure also appears as a measure, for example at least 1 year (pp.34, 38). The deck does not define further reliability metrics.

**Availability** is the percentage of time the system is up and running correctly, or the probability that it is up when needed. It is computed from the two means below (p.21):

- MTBF is the length of time between failures.
- MTTR is the time needed to resume operation after a failure.
- Availability = MTBF / (MTBF + MTTR).

**Worked example.** If failures occur on average every 99 hours (MTBF) and each repair takes 1 hour (MTTR), availability = 99 / (99 + 1) = 0.99, or 99%. That corresponds to about 3.65 days of downtime a year (p.22).

Redundant components raise MTBF, and modifiable components lower MTTR. Self-diagnostic components are another architectural consequence (p.21). The slide's downtime table (p.22):

| Availability | Downtime per year |
|---|---|
| 90% | 36.5 days |
| 99% | 3.65 days |
| 99.9% | 8.76 hours |
| 99.99% | 52 minutes |
| 99.999% | 5 minutes |
| 99.9999% | 31 seconds |

!!! exam "On the exam"
    "How can reliability and availability be measured?" (Review p.20). Reliability uses defect or failure rate (for example fewer than 1 failure per 1000 hours), computation precision, and mean time to failure (10 NFRs pp.20, 34). Availability is MTBF / (MTBF + MTTR), the share of time the system is up, and it is stated as an uptime percentage (pp.21-22).

## Writing measurable requirements

Each requirement below names the measure, the target value and the condition. They follow the slides' patterns (pp.16, 24, 26-30, 32).

| Attribute | Requirement |
|---|---|
| Usability | At least 90% of first-time users shall complete a ticket purchase within 3 minutes after a 30-minute introduction. |
| Security | The system shall detect at least 97% of simulated credential-stuffing attacks within 30 seconds. |
| Maintainability | No function shall have a cyclomatic complexity above 15, and a developer new to the code shall fix a typical defect in under 4 hours on average. |
| Availability | The system shall be up at least 99.5% of the time in each calendar month. After a failure, it shall resume operation within 5 minutes in at least 90% of cases. |
| Testability | The automated tests shall cover at least 85% of statements, and setting up the test environment from scratch shall take under 30 minutes. |
| Performance | With 500 concurrent users, the search page shall return results within 2 seconds for at least 90% of queries. |
| Portability | No more than 12% of the source files shall contain code specific to one operating system, and porting to a new operating system shall take under 3 person-weeks on average. |
| Robustness | The service shall reject at least 99.5% of malformed requests with an error response and no crash, and keep checkout running at up to three times the normal peak load. |

Each one is verifiable: someone can run a test, a user study or a code analysis tool and say pass or fail.

!!! exam "On the exam"
    "Write a usability/security/maintainability/availability/testability/performance requirement" (Review p.20). Use the pattern attribute, measure, threshold, condition, as in the table above. The key topic is to name the key NFR categories and write NFRs with meaningful measures (Review p.7).

## When quality cannot be tested before delivery

Some criteria cannot be checked before the product is delivered, such as no more than 3 minutes of cumulative unavailability per 365 days, or an MTTF of at least a year. The slides suggest four approaches (p.34): measure a prototype, measure secondary indicators (such as user errors to judge usability), estimate the quality attributes, or deliver and pay a penalty if the requirement is missed.

**Monte Carlo estimation** uses a known quantity to estimate an unknown one (p.35). For reliability, a team plants a known number of seeded errors without telling testers, then compares how many seeded errors the testers detect with the total they detect to estimate the number of bugs (p.36):

detected seeded / seeded ≈ detected total / total bugs.

For example, 20 errors are seeded. Testers find 15 of the seeded ones and detect 60 errors in total, including those 15 seeded ones, so the estimate is 60 × 20 / 15 = 80 bugs in the program.

## Conflicts and other quality attributes

Quality requirements often conflict, so they must be prioritized (p.37). Maintainability conflicts with robustness (a simple design against one that monitors run time and recovers). Performance conflicts with security, reuse and portability. Quality can also conflict with functional requirements, such as performance against unlimited undo.

### Fun, cool, beautiful, exciting

The existing attribute lists are not complete. The lecture exercise asks about NFRs for being fun, cool, beautiful or exciting: in which application domains they matter, and how to measure them. Its advice is to let customers brainstorm such qualities before proposing the conventional NFR categories, and in any case to refine them into measurable requirements (10 NFRs handout p.2).

**No official answer was posted.** The answer below is built from the lecture deck.

**Domains.** These NFRs matter where the experience is the product or decides whether people use it: video games and entertainment, consumer apps and websites, toys and consumer devices. The deck itself uses video games as its example of a domain with its own measures (p.33). ISO 9126 already lists attractiveness as a usability subcharacteristic, which is the nearest standard home for "beautiful" (p.9).

**Measurement.** Replace the subjective word with a measure and a fit criterion (p.11). The deck's tools carry over:

| Approach | Deck basis | Applied to "fun" |
|---|---|---|
| User ratings and surveys on a scale | Satisfaction ratio per user class; "very good" or better for at least 80% of customers polled after 3 months (p.26) | At least 80% of polled players rate the game 4 or more on a 1 to 5 fun scale after one month |
| Comparison with a reference | "As usable as the existing system" for at least 75% of users (p.26) | At least 70% of a test panel judge the new design at least as attractive as the current one |
| Proxy (secondary) indicators | Secondary indicators such as user errors; usage ratio (pp.26, 34) | Average session length, share of players who return within a week |
| Prototype measurement | Measure the attributes of a prototype before delivery (p.34) | Rate a playable prototype with target users |
| Three-level fit criterion | Outstanding, target, minimum (p.11) | Share of players rating it fun: 90% / 80% / 70% |

The deck gives the patterns; the domains and the "applied" column are synthesized from them.

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "What does a fit criterion do for a quality requirement?", "options": ["It quantifies how far the requirement must be met", "It lists the tests that must be written", "It names the stakeholder who owns the requirement", "It describes the design that will satisfy it"], "answer": 0, "why": "A fit criterion quantifies the extent to which a quality requirement must be met, often as outstanding, target and minimum values (10 NFRs p.11)."},
  {"type": "mcq", "q": "A test flags 50 items, 40 of which are truly positive, and 60 items are truly positive in total. What are its precision and recall?", "options": ["Precision 0.67, recall 0.80", "Precision 0.80, recall 0.67", "Precision 0.80, recall 0.80", "Precision 0.67, recall 0.67"], "answer": 1, "why": "Precision = TP / test-positive = 40/50 = 0.80. Recall = TP / condition-positive = 40/60 = 0.67 (10 NFRs p.14)."},
  {"type": "mcq", "q": "A system has an MTBF of 99 hours and an MTTR of 1 hour. What is its availability?", "options": ["90%", "98%", "99%", "99.9%"], "answer": 2, "why": "Availability = MTBF / (MTBF + MTTR) = 99 / 100 = 99% (10 NFRs p.21)."},
  {"type": "tf", "q": "Accuracy is defined as true positives divided by the number of condition positives.", "answer": false, "why": "That is recall. Accuracy is (true positives + true negatives) divided by the total population (10 NFRs p.14)."},
  {"type": "mcq", "q": "Which statement correctly separates a metric from a measure?", "options": ["A metric is a specific observation, such as 23 days between failures", "Metric and measure are two words for the numeric threshold in a fit criterion", "A metric is MTBF, a measure is an observed value", "A metric applies to usability and a measure to reliability"], "answer": 2, "why": "The slides give MTBF as the metric and 23 days between failures as the measure, a specific observation (10 NFRs p.13)."},
  {"type": "mcq", "q": "40 errors are seeded into a program. Testers find 16 of the seeded errors and detect 50 errors in total, including the seeded ones. What is the Monte Carlo estimate of the total number of bugs?", "options": ["20", "125", "13", "200"], "answer": 1, "why": "detected seeded / seeded = detected total / total bugs, so total = 50 x 40 / 16 = 125 (10 NFRs p.36)."},
  {"type": "mcq", "q": "Which is a security measure named in the lecture?", "options": ["Percentage of successful attacks", "Cyclomatic complexity", "Mean time to port", "Number of mouse clicks to a function"], "answer": 0, "why": "Percentage of successful attacks is listed with other security measures; the others belong to maintainability, portability and usability (10 NFRs pp.23, 25, 27, 30)."},
  {"type": "tf", "q": "Redundant components improve availability by lowering the MTTR.", "answer": false, "why": "Redundant components improve MTBF; modifiability of components is what improves MTTR (10 NFRs p.21)."},
  {"type": "open", "q": "Rewrite the vague requirement \"the system shall be fast and user friendly\" as measurable requirements.", "model": "Performance: with 500 concurrent users, the search page shall return results within 2 seconds for at least 90% of queries (p.16), stating load, platform and scope (p.19). Usability: at least 90% of first-time users shall complete a ticket purchase within 3 minutes after a 30-minute introduction (p.26). Each has a measure, a threshold and a condition, so it can be tested, and the values should be negotiated with a rationale (pp.11-12)."},
  {"type": "open", "q": "In which application domains do NFRs about being fun, cool, beautiful or exciting matter, and how can they be measured?", "model": "No official answer was posted (10 NFRs handout p.2). Domains: video games and entertainment, consumer apps and websites, toys and consumer devices, where the experience drives use; the deck uses video games as its domain-specific example (p.33). Measure them by refining the word into a fit criterion (p.11): user ratings on a scale, e.g. at least 80% of polled players rate the game 4 or more out of 5 for fun after one month (pattern from p.26), comparison with an existing product, proxy indicators such as session length or return rate, or measuring a prototype (p.34)."}
]
</script>
