# Why Controlling for a Shared Effect Invents Fake Correlation Out of Thin Air

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:sr2026-elemental-confounds`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/05_elemental_confounds.r`
- **SHA-256:** `ad6140c05f9d2348eee870b3d179810088c2d3f77df21cf78fe228ece37fb61c`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Causal DAG analysis distinguishes forks (shared causes that must be controlled) from colliders (shared effects that must NOT be controlled).
2. **Why it helps:** Conditioning on a collider opens a spurious information path between two independent causes, so keeping colliders out of the regression prevents manufactured bias.
3. **Why that matters (`information` limit):** Observational data alone cannot tell a fork from a collider because both produce identical statistical associations until you specify causal direction.
4. **Simple picture:** If both talent and luck help someone get selected for a movie role, looking only inside the cast makes talent and luck look negatively linked even though they are completely independent in the public.
5. **Disproof test:** If you randomize treatment directly instead of filtering on a downstream outcome, the spurious negative link between independent causes vanishes completely.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `cause`, `effect`, `filter`, `link`, `fake`
- **Question & purpose:** Why can adding an extra control variable to your study actually make your answer worse instead of better?
- **Plain answer:** When two separate causes both feed into one shared effect, filtering your data by that effect creates a fake link between them. Knowing the shared effect happened and one cause was weak forces the other cause to be strong. Controlling for a shared effect therefore invents bias instead of removing it.
- **Answer-changing condition:** If the third variable is a shared cause rather than a shared effect, leaving it out causes bias and controlling for it fixes the link.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Among cars that refuse to start, a dead battery and an empty gas tank look negatively related even though battery age and fuel level are independent on the road.
- **What the analogy does NOT preserve:** Car mechanics can open the hood to test battery and fuel directly, whereas observational datasets often hide whether a measured column is a cause or an effect.
- **Unfamiliar transfer puzzle:** A hospital studies whether a new vitamin prevents infection using only hospitalized patients, and finds a weird negative link between vitamin use and a completely unrelated genetic trait. Why?
- **Same mechanism:** Hospitalization is a shared effect (collider) of both severe illness and other conditions; restricting to hospitalized patients opens a fake link.

### Transfer Rubric

- **Strong:** Identifies hospitalization as a shared effect (collider) and explains that conditioning on it induces spurious selection bias between independent causes.
- **Partial:** Calls it selection bias without explaining why conditioning on a common effect flips independent variables into correlated ones.
- **Misconception:** Believes adding more control columns to a regression always makes causal estimates safer.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Collider bias** | Spurious association created by conditioning on a common effect of two causes. |
| **Directed Acyclic Graph (DAG)** | A causal arrow map declaring which variables influence which before fitting any model. |

### Evidence Boundaries

- **Boundaries:** Covers the four elemental causal confounds from Statistical Rethinking 2026; assumes the proposed DAG omits no major unmeasured confounders.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/05_elemental_confounds.r: Fork, pipe, collider, and descendant simulations
