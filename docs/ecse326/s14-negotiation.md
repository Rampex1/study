# 14. Negotiation and prioritization

*Lecture 13 — Requirements Negotiation and Prioritization*

!!! note "Not on the review list"
    The review deck does not list this lecture, so it is lower priority for the final.

## Negotiation and conflict

Stakeholders rarely want the same things, so the analyst has to resolve conflicts among requirements (13 Negotiation and Prioritization pp.4-5). The lecture lists many sources of conflict: subjects, interests, values and relationships; supplier versus customer over costs, benefits and risks; power struggles inside the customer organization; competition with other projects for resources; conflicting goals, features and requirements; and misuse cases. In practice the causes are usually intermixed.

Resolution strategies (p.5): agreement, compromise, voting, definition of variants, overruling, mediation (a neutral third party facilitates), arbitration (a neutral third party judges), and goal analysis (the GRL models from earlier sections).

The lecture describes negotiation as four moves (p.6):

1. Detect that requirements are inconsistent.
2. Get each party to explain what it believes the other wants and why, so everyone understands the others' essential point of view.
3. Agree on a coherent set that meets the needs of as many stakeholders as possible, ideally by finding solutions that support everybody's goals.
4. Document the resolution: stakeholders, alternatives considered, the decision and its rationale (GRL helps here).

### Let schedule drive requirements

A typical bad scenario: the customer hands over the requirements and asks how long they take, the developers say nine months, and the customer says six. The better scenario builds in fixed increments (the example uses three months). The team states which requirements fit in an increment, the customer asks to swap one in for another, and both sides trade until the set fits the time box (pp.7-9). The schedule is fixed and the requirements are negotiated to fit, not the reverse.

## Triage and the 80-20 rule

Prioritization is also called triage (p.13). It is needed because there are usually more requirements than can be built, all of them are claimed to be essential, and resources are limited (pp.11-12). Developers may not know a requirement's business value, and clients may not know its implementation cost. Stakeholders disagree, some carry more weight, priorities change, and companies often lack data and tools, so prioritization is done informally.

!!! exam "On the exam"
    Key idea: triage decides which requirements really matter and belong in the current release (the minimum viable product), by trading benefits against cost, time-to-market and limited staff and budget (13 Negotiation and Prioritization p.13). The 80-20 rule says about 20% of the functionality gives 80% of the revenue; the other 80% adds delay and development and maintenance cost for lower return (p.14).

A useful view is a value-against-cost plot of requirements (p.15): the requirements worth focusing on are high value and low cost, and those to avoid are high cost and low value. Most companies prioritize by value (potential contribution to customer satisfaction) and cost, often as a cost-value ratio, though absolute values are hard to obtain, relative ones are easier, and interdependent requirements resist individual treatment (p.17). A triage process should be simple and fast, accurate, and weigh business value (maximize), penalty or harm avoided, risk, implementation cost (minimize) and time to market (minimize), at an agreed granularity such as use cases or features (p.18).

```mermaid
flowchart TD
    A["Too many requirements, limited budget and time"] --> B["Agree on granularity (use cases / features)"]
    B --> C["Estimate value, cost, risk, penalty, time"]
    C --> D["Apply a prioritization technique"]
    D --> E{"Fits the release?"}
    E -->|yes| F["Plan release (minimum viable product)"]
    E -->|no| G["Negotiate: drop or defer requirements"]
    G --> D
```

## The seven techniques

| Technique (page) | How it works |
|---|---|
| Priority ranking (p.19) | Each requirement gets a unique rank 1, 2, ... |
| 100-dollar test (p.20) | Each stakeholder spreads 100 points over the requirements; most points win |
| Scales (p.21) | Group requirements by urgency (high, medium, low) or importance (essential, conditional, optional) |
| Kano surveys (pp.22-24) | Survey customers on how they react if a feature is present or absent |
| Wiegers (pp.25-26) | Rate benefit, penalty, cost and risk (e.g. 0 to 9) with weights; compute a priority |
| Volere (p.28) | Spreadsheet scoring factors out of 10 with percentage weights, summed to a priority rating |
| AHP (pp.29-39) | Pairwise comparisons yield relative priorities |

Wiegers' formula (p.25) is priority = value % / (cost % x cost weight + risk % x risk weight), where value combines relative benefit and penalty. Volere (p.28) in the slide's example weights value to customer 40, value to business 20, minimize implementation cost 10 and ease of implementation 30; Requirement 1 scores 2, 7, 3, 8, so its total is 0.8 + 1.4 + 0.3 + 2.4 = 4.9. Requirement 6 has the highest rating, 6.9. The lecture also lists other criteria to weigh (p.27): time to implement, ease at the technical and organizational level, value to the company, and obligation to an external authority such as laws and standards.

### Kano categories

Kano groups requirements by customer perception (p.22). For each requirement the customer answers a functional question (reaction if it is included) and a dysfunctional question (reaction if it is not), each with the answers like, expect, neutral, tolerate or dislike (p.23).

| Category | Meaning |
|---|---|
| Basic | The customer takes it for granted |
| Performance | The customer specifically asked for it |
| Excitement | The customer neither requests nor expects it |
| Indifferent | The customer does not care |
| Reverse | The customer hates it |

The answer grid (p.24) maps each pair of answers to a category or to "questionable" for contradictory answers. For instance, like with dislike is Performance, like with neutral is Excitement, expect with dislike is Basic, and dislike with like is Reverse. The resulting priority order is Basic > Performance > Excitement > Indifferent.

!!! exam "On the exam"
    Key idea: Kano asks two questions per requirement, with and without it, and classifies the answer pair into Basic, Performance, Excitement, Indifferent or Reverse; Basic ranks highest and Indifferent lowest (13 Negotiation and Prioritization pp.22-24).

## AHP: Analytic Hierarchy Process

AHP, from Karlsson and Ryan based on Saaty's work, starts from the observation that absolute values and costs are hard to estimate but relative comparisons are easy (p.29). Stakeholders compare requirements in pairs, and the process produces a relative ranking. Comparisons use 1 (equal value), 3 (slightly preferred), 5 (strongly), 7 (very strongly) and 9 (extremely), with 2, 4, 6, 8 as compromises; if (x, y) has value n then (y, x) has 1/n (p.31). The lecture's example uses four requirements (p.32); here is a three-requirement version using the same steps.

Say R1 is slightly preferred to R2 (3), strongly preferred to R3 (5), and R2 is preferred to R3 at 2.

| | R1 | R2 | R3 |
|---|---|---|---|
| R1 | 1 | 3 | 5 |
| R2 | 1/3 | 1 | 2 |
| R3 | 1/5 | 1/2 | 1 |

1. Column sums are 1.53, 4.5 and 8.
2. Normalize each column by dividing each entry by its column sum. Row R1 becomes 0.65, 0.67, 0.63; R2 becomes 0.22, 0.22, 0.25; R3 becomes 0.13, 0.11, 0.13.
3. Sum each row: 1.94, 0.69, 0.37.
4. Normalize those sums (divide by 3, the number of requirements): 0.65, 0.23, 0.12.
5. Report: R1 is 65%, R2 is 23%, R3 is 12%.

The lecture's four-requirement example ends at 26%, 50%, 9% and 16% (p.32).

!!! exam "On the exam"
    Key idea: AHP estimates priorities by averaging the normalized columns of a reciprocal pairwise-comparison matrix: normalize columns, sum rows, normalize again, report percentages (13 Negotiation and Prioritization p.32).

### Consistency

Because people can contradict themselves (A over B, B over C, C over A), AHP checks consistency (p.33). Multiply the comparison matrix by the priority vector, divide each result by the matching priority, and average those ratios to get the principal eigenvalue. Then the consistency index is CI = (eigenvalue - n) / (n - 1), and it is compared with the index of a random matrix, giving a ratio that should stay under 0.10. The slide's 4x4 example gets an eigenvalue of 4.37, CI = 0.12 and a ratio of 0.12 / 0.90 = 0.14, which is above the threshold and so too inconsistent. For the three-requirement example the ratios are about 3.01, 3.00 and 3.00, so the eigenvalue is about 3.00 and CI is about 0.002, almost perfectly consistent.

### Cost-value diagrams and scale

The same pairwise method estimates cost (experienced engineers do this) as well as value, and the results are plotted on a cost-value diagram, both axes in percent (p.34). Requirements near the top left (high value, low cost) are the priorities; those at the bottom right (low value, high cost) are likely to be removed (p.30).

The drawback is the number of pairs (p.36). Remedies: use transitivity (if A is far above B and B above C, skip A versus C), use dependencies to cut pairs, and compare grouped features instead of 100 individual requirements. Stakeholder groups can also be weighted, for instance markets weighted by revenue, profit, licenses sold, lost contracts and growth potential, which changes the final priorities (pp.37-39). Commercial tools such as Focal Point automate pairwise questionnaires, reduce pairs dynamically and detect inconsistent answers (p.43).

## Risk management

Under ISO 31000 a risk is the effect of uncertainty on objectives, so it can be positive or negative (p.46). The steps: identify uncertainty, assess how susceptible critical assets are, determine the risk (potential damage or gain plus likelihood), find ways to reduce negative risks, and prioritize those measures. Risks can be product or process related.

Risk exposure is RiEx = prob(occurrence) x cost(consequences), and it tells whether taking action to reduce the risk or mitigate its consequences makes sense (p.47).

Worked example. Risk A: a key supplier delivers late, probability 0.30, cost $50,000. Risk B: a security flaw is found late, probability 0.10, cost $200,000.

- RiEx(A) = 0.30 x 50,000 = $15,000.
- RiEx(B) = 0.10 x 200,000 = $20,000.

Risk B is less likely but has the higher exposure, so it deserves attention first.

!!! exam "On the exam"
    Key idea: risk exposure is probability of occurrence times cost of consequences, used to decide where mitigation is worthwhile (13 Negotiation and Prioritization p.47).

### Defect Detection and Prevention (appendix)

DDP is a NASA process for systematic risk assessment and mitigation (p.50). It identifies critical requirements and their weights, potential risks and likelihoods, the impact of each risk on each requirement (0 means no loss, 1 total loss), and countermeasures, then picks the most effective ones. The loss to a requirement is its weight times the sum over risks of impact times likelihood (pp.51-52). The result is an optimized set of mitigating actions.

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "In the 100-dollar test, how is the set of winning requirements decided?", "options": ["Each stakeholder gives every requirement a unique rank", "Each stakeholder answers how they would react if the feature is present or absent", "The requirements receiving the most points from the stakeholders win", "Requirements are grouped into essential, conditional and optional"], "answer": 2, "why": "Stakeholders distribute 100 points (votes) among the requirements, and those with the most points win; the other options describe ranking, Kano and scales (13 Negotiation and Prioritization p.20)."},
  {"type": "mcq", "q": "A risk has probability 0.20 and consequence cost of $80,000. What is its risk exposure?", "options": ["$8,000", "$16,000", "$40,000", "$80,000"], "answer": 1, "why": "RiEx = probability x cost = 0.20 x 80,000 = 16,000 (13 Negotiation and Prioritization p.47)."},
  {"type": "tf", "q": "The 80-20 rule says roughly 20% of the functionality provides 80% of the revenue.", "answer": true, "why": "The remaining functionality offers lower return while adding delay and development and maintenance cost (13 Negotiation and Prioritization p.14)."},
  {"type": "mcq", "q": "In a Kano survey, which kind of requirement does the customer take for granted?", "options": ["Excitement", "Reverse", "Performance", "Basic"], "answer": 3, "why": "Basic requirements are taken for granted; Performance ones are asked for, Excitement ones are not expected, Reverse ones are disliked (13 Negotiation and Prioritization p.22)."},
  {"type": "mcq", "q": "In AHP, if requirement x is rated 5 against y, what is the entry for y against x?", "options": ["5", "1/5", "-5", "1/3"], "answer": 1, "why": "If pair (x, y) has value n, the complementary pair (y, x) has the reciprocal 1/n (13 Negotiation and Prioritization p.31)."},
  {"type": "tf", "q": "Priority ranking shows how much more important one requirement is than another.", "answer": false, "why": "Ranking assigns unique ranks but does not reveal the relative difference between requirements (13 Negotiation and Prioritization p.19)."},
  {"type": "mcq", "q": "What is the main purpose of the AHP consistency check?", "options": ["Normalize each column of the comparison matrix", "Reduce the number of pairs to compare", "Detect contradictory pairwise judgments", "Weight stakeholder groups by revenue"], "answer": 2, "why": "The consistency index and ratio compare the matrix against a random one, with a ratio under 0.10 being acceptable (13 Negotiation and Prioritization p.33)."},
  {"type": "open", "q": "Explain how AHP turns a pairwise comparison matrix into priorities, and name one problem with using AHP on many requirements.", "model": "Compare requirements in pairs on a 1 to 9 scale, with reciprocals for the reverse pair. Divide each entry by its column sum, sum each row, and normalize those sums to get relative values (13 Negotiation and Prioritization pp.31-32). The number of pairs grows quickly and becomes tedious; transitivity, dependencies and grouping requirements into features reduce it (p.36)."}
]
</script>
