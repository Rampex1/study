# 15. Guest talks

*RE Talks — Birgit Penzenstadler and Amy J. Ko*

!!! note "Not on the review list"
    The review deck has no questions on the guest talks.

## Birgit Penzenstadler: sustainability in requirements engineering

The keynote, titled "Resilience via socio-technical systems: Projecting sustainability impacts during RE", argues that requirements engineers should look beyond what a system does for its users and ask what it does to the world.

**Motivation.** The talk opens with Grady Booch's remark that every line of code carries a moral and ethical implication. The point is that designers embed their values in the systems they build, so software engineering is responsible for what it releases (Penzenstadler slides p.2).

**What sustainability impacts are.** The talk uses Airbnb. Slide 4 shows the envisioned benefits of its design: a marketplace to rent your house, more availability of cheaper short-term rental options, and local accommodation. These are the things foreseen at design time, and the slide asks whether anything is missing (p.4). Slide 5 is titled "Things gone wrong - we didn't see this coming" and labels the unforeseen effects as economic and social impacts. Examples are New York homeowners earning 55% more than the median long-term rental, an estimated 7,000-13,000 housing units removed, and 72% of the population in the neighbourhoods at highest risk of Airbnb-induced gentrification being non-white (p.5). Slide 6 then asks "Have you experienced impacts?" and lists social and individual impacts: misinformation, loss of crucial abilities, stress, loneliness and addiction, less empathy, propaganda, amplified sexism and racism, and developmental delays in the next generations (p.6).

**Finding impacts systematically.** Because intuition misses things, the talk points to templates: a generic sustainability model with process- and product-specific instances, and the sustainability awareness framework for designing software systems (pp.7-8).

**The framework as an exercise (p.9).** The framework is a radar-style diagram of five dimensions: individual, social, economic, environmental and technical. Three rings run outward from the system at the centre: the immediate effect, the enabling effect and the structural effect. Participants are given three rules.

- Put at least one idea in every cell.
- Phrase each idea as an impact or effect, not as a goal or task.
- For at least some dimensions, show a progression from immediate to enabling to structural, that is, a scaling up.

**Connecting the effects (p.10).** The worked example maps a social platform as a web of causes and effects, with reinforcing loops such as consumerism and company growth. Chains of effects link the system to data collection, server farms and energy demand, rare earths, and resource depletion. Other chains reach social awareness, political influence and mental distress. Master's students produced it in a 20-minute brainstorm. The caveat on the slide is that the impacts are only potential: they are neither quantified nor ranked by likelihood.

**Evidence and adoption.** The method has been used in higher education and in practice, and now also online through Miro (p.11). The talk closes by asking why not everyone does this, and cites an article presenting sustainability as the nonfunctional requirement of the 21st century, after safety and security (p.12).

## Amy J. Ko

The course also assigned a recorded keynote by Amy J. Ko from RE 2021. The course handout contains only the link to the video, so there is no further content to summarize here.

## Quiz

<script type="application/json" class="quiz">
[
  {"type": "mcq", "q": "After showing the envisioned benefits of Airbnb's design, the talk presents a slide titled \"Things gone wrong - we didn't see this coming\". Which impacts does that slide label?", "options": ["Legal and political impacts", "Environmental and technical impacts", "Economic and social impacts", "Performance and maintenance impacts"], "answer": 2, "why": "Slide 4 lists the envisioned benefits; slide 5 labels what went wrong and was not foreseen as economic and social impacts (Penzenstadler slides pp.4-5)."},
  {"type": "mcq", "q": "In the awareness framework exercise, which set lists the three levels of effect?", "options": ["Immediate, structural, strategic", "Immediate, enabling, structural", "Enabling, operational, structural", "Direct, indirect, systemic"], "answer": 1, "why": "The diagram's rings are immediate, enabling and structural effect (Penzenstadler slides p.9)."},
  {"type": "mcq", "q": "How many dimensions does the framework diagram use?", "options": ["Three", "Four", "Six", "Five"], "answer": 3, "why": "The five dimensions are individual, social, economic, environmental and technical (Penzenstadler slides p.9)."},
  {"type": "tf", "q": "The exercise asks participants to phrase each idea as a goal or task to be implemented.", "answer": false, "why": "Ideas should be phrased as impacts and effects, not as goals or tasks (Penzenstadler slides p.9)."},
  {"type": "tf", "q": "The impacts found in the students' brainstorm were quantified and ranked by likelihood.", "answer": false, "why": "The slide says the impacts are only potential and not yet quantified or assessed per likelihood (Penzenstadler slides p.10)."},
  {"type": "open", "q": "Describe how the sustainability awareness framework is used to project the impacts of a system during requirements engineering.", "model": "Place the system at the centre of a diagram with five dimensions: individual, social, economic, environmental and technical. Fill every cell with at least one idea, phrased as an impact or effect, across three levels: immediate, enabling and structural, ideally scaling up from immediate to structural in some dimensions (Penzenstadler slides p.9). The impacts can then be connected into a map of causes and effects (p.10)."}
]
</script>
