# Why Controlling for a Shared Effect Invents Fake Correlation Out of Thin Air — Clean Companion Writeup

> **Domain:** `statistical-rethinking-2026-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can adding an extra control column to your study actually make your answer worse instead of better?

When two separate causes both feed into one shared effect, using a filter on that effect creates a fake link between them. Knowing the shared effect happened and one cause was weak forces the other cause to be strong. If the third column is a shared cause instead, leaving it out causes bias and adding it fixes the link.

## 2. 5-Rung Why-Ladder
1. **What changed:** Causal arrow mapping separates forks (shared causes that must be controlled) and pipes (middle steps) from colliders (shared effects that must stay uncontrolled).
2. **Why it helps:** Conditioning on a collider opens an artificial information path between two independent causes, so leaving colliders out of the model stops manufactured bias.
3. **Why that matters:** Observational data alone cannot tell a fork from a collider because both produce identical raw associations until you state causal direction.
4. **Simple picture:** If both talent and luck help someone get cast in a movie, looking only at hired actors makes talent and luck look negatively linked even when they are unrelated in the public.
5. **What would disprove it:** Randomize one cause directly without filtering on the downstream outcome; the fake negative link between the two independent causes vanishes.

## 3. Analogy & Where It Breaks
- **Familiar example:** Among cars that will not start, a dead battery and an empty gas tank look negatively related even though battery age and fuel level are independent on the road.
- **Where it breaks:** A mechanic can open the hood to test battery and fuel directly, whereas observational tables often hide which column is a cause and which is an effect.

## 4. Active-Recall Transfer Check
- **Scenario:** A hospital studies whether a vitamin prevents infection using only hospitalized patients, and finds a negative link between vitamin use and an unrelated genetic trait.
- **Question:** *Why did that negative link appear, and what guard removes it?*
- **Strong answer:** Identifies hospitalization as a shared effect (collider) of severe illness and other factors, and explains that analyzing the full population without filtering on hospitalization removes the fake link.
- **Common misconception:** Assumes adding more control columns or restricting to hospitalized cases always improves causal accuracy.
