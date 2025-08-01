from src.tools.rerank import arerank
from src.sop.math import math
from src.sop.theorem import theorem
from src.sop.logic import logic
from src.sop.bbh import bbh


CLASS2QUESTION = {
    "math": [
    ],
    "theorem": [
        r"What is (sin(2x) / x)^(1+x) when x is approaching 0?",
        r"Denote m(\cdot) to be Lebesgue measure. Given a point set E. Suppose for any closed set F and open set G with F \subset E \subset G, it holds $\sup _F {m(F)}<\inf _G {m(G)}$. Is set E Lebesgue measurable? Answer 1 for yes and 0 for no. Return the number",
        r"Use divergence therem to evaluate $\iint_S \vec{F} \cdot d \vec{S}$ where $\vec{F} = sin(\pi x) \vec{i} + (z y^3)\vec{j} + (z^2 + 4x)\vec{k}$ and $S$ is the suface of the box with $-1 \le x \le 2, 0 \le y \le 1$ and $1 \le z \le 4$. Note that all six sides of the box are included in $S$.",
        r"Is differential equation $sin(t)y' + t^2e^yy' - y' = -ycos(t) - 2te^y$ exact or not?",
        r"The open mapping theorem can be proved by (a) Baire category theorem; (b) Cauchy integral theorem; (c) random graph theorem; (d) None of the above. Which option is correct?",
        r"A robotic lander with an earth weight of 3430 N is sent to Mars, which has radius $R_M=3.40 \times 10^6 m$ and mass $m_M=6.42 \times$ $10^{23} kg$. Find the acceleration there due to gravity. (Unit: $m/s^2$)",
        r"A steel rod 2.0 m long has a cross-sectional area of $0.30 cm ^ 2$. It is hung by one end from a support, and a 550-kg milling machine is hung from its other end. Determine the stress on the rod and the resulting strain and elongation. (Unit: mm)",
        r"Comet Halley moves in an elongated elliptical orbit around the sun (Fig. 13.20). Its distances from the sun at perihelion and aphelion are $8.75 \times 10^7 km$ and $5.26 \times 10^9 km$, respectively. The orbital period is X * 10^9 s. What is X?",
    ],
    "logic": [
        r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
    ],
}

QUESTION = {v: k for k, vs in CLASS2QUESTION.items() for v in vs}

PROMPT = {
    "math": math,
    "theorem": theorem,
    "logic": logic,
    "bbh": bbh,
}


async def route(question: str):
    # query = question
    # documents = list(QUESTION.keys())
    # idxs = list(range(len(documents)))
    # docs, scores, idxs = await arerank(query, idxs, documents, k=1, filter=False)
    #
    # question_route = QUESTION[docs[0]]
    question_route = "logic"  # logic theorem bbh
    return question_route, PROMPT[question_route]
