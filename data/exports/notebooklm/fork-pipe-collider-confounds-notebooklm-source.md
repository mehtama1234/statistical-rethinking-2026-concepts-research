# statistical-rethinking-2026-concepts-research — Why Controlling for a Shared Effect Invents Fake Correlation Out of Thin Air

# Deep Survey: Elemental Confounds — Forks, Pipes, Colliders, and Descendants

## Provenance & Scope
- **Primary Source:** `raw-material/sources/05_elemental_confounds.r` (SHA-256: `ad6140c05f9d2348eee870b3d179810088c2d3f77df21cf78fe228ece37fb61c`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/fork-pipe-collider-confounds.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Week 6 Beginner: *Elemental Confounds I*, Chapter 6; Week 7 Beginner: *Good and Bad Controls*)

## Core Technical Findings from Inspected Source
1. **Four Elemental Confounds (`05_elemental_confounds.r`, lines 3–46, 188–200):**
   - **Fork ($X \leftarrow Z \rightarrow Y$):** `Z` is a shared cause of both `X` and `Y`. Unconditionally, `X` and `Y` correlate (`cor(X, Y)`), but conditioning on `Z` (`Z==0` or `Z==1`) blocks the non-causal backdoor path.
   - **Pipe ($X \rightarrow Z \rightarrow Y$):** `Z` is a mediator along the causal path from `X` to `Y`. Conditioning on `Z` blocks the causal effect of `X` on `Y`.
   - **Collider ($X \rightarrow Z \leftarrow Y$):** `X` and `Y` are independent causes (`cor(X, Y)` near 0) that both influence `Z` (`rbern(n, ifelse(X+Y>0, 0.9, 0.2))`). Conditioning on `Z` (`Z==0` or `Z==1`) opens a spurious association between `X` and `Y`.
   - **Descendant ($X \rightarrow Z \rightarrow Y$ with $Z \rightarrow A$):** Conditioning on a descendant `A` of `Z` partially conditions on `Z`, leaking the same blocking (or opening) effect as conditioning on `Z` itself.
2. **Applied Examples in `05_elemental_confounds.r`:**
   - **Waffle House & Divorce (`lines 51–127`):** `WaffleDivorce` dataset models `D ~ dnorm(mu, sigma)` with `mu <- a + bM*M + bA*A` (`quap`), showing how controlling for median age of marriage (`A`) changes the apparent link between marriage rate (`M`) and divorce (`D`).
   - **Grant Selection Collider (`lines 143–160`):** `N = 200` proposals with independent `nw <- rnorm(N)` (newsworthiness) and `tw <- rnorm(N)` (trustworthiness). Selecting the top 10% (`s <- nw + tw`, `s >= q`) induces a negative correlation `cor(tw[selected], nw[selected])`.
   - **Age-Happiness-Marriage Simulation (`lines 164–180`):** `sim_happiness(seed=1977, ...)` illustrates how conditioning on marriage (a collider influenced by both age and happiness) creates a spurious negative correlation between age and happiness.

## Fundamental Limit
- **`information`:** Observational joint distributions cannot distinguish a fork from a collider without external causal direction assumptions (encoded in a DAG). Conditioning on a shared effect manufactures spurious correlation rather than removing bias.

---

# Why Controlling for a Shared Effect Invents Fake Correlation Out of Thin Air

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** cause, effect, filter, link, fake

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can adding an extra control column to your study actually make your answer worse instead of better?

When two separate causes both feed into one shared effect, using a filter on that effect creates a fake link between them. Knowing the shared effect happened and one cause was weak forces the other cause to be strong. If the third column is a shared cause instead, leaving it out causes bias and adding it fixes the link.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Causal arrow mapping separates forks (shared causes that must be controlled) and pipes (middle steps) from colliders (shared effects that must stay uncontrolled).
2. **Why it helps:** Conditioning on a collider opens an artificial information path between two independent causes, so leaving colliders out of the model stops manufactured bias.
3. **Why that matters:** Observational data alone cannot tell a fork from a collider because both produce identical raw associations until you state causal direction.
4. **Simple picture:** If both talent and luck help someone get cast in a movie, looking only at hired actors makes talent and luck look negatively linked even when they are unrelated in the public.
5. **What would disprove it:** Randomize one cause directly without filtering on the downstream outcome; the fake negative link between the two independent causes vanishes.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Among cars that will not start, a dead battery and an empty gas tank look negatively related even though battery age and fuel level are independent on the road.
- **Where the analogy breaks:** A mechanic can open the hood to test battery and fuel directly, whereas observational tables often hide which column is a cause and which is an effect.
- **Boundary / counterexample:** Applies when the controlled variable is a shared effect (collider) or its descendant; fails if the variable is a shared cause (fork), where omitting it leaves backdoor bias open.
- **Transfer puzzle:** A hospital studies whether a vitamin prevents infection using only hospitalized patients, and finds a negative link between vitamin use and an unrelated genetic trait. *Why did that negative link appear, and what guard removes it?*
  - *Strong answer:* Identifies hospitalization as a shared effect (collider) of severe illness and other factors, and explains that analyzing the full population without filtering on hospitalization removes the fake link.
  - *Common misconception:* Assumes adding more control columns or restricting to hospitalized cases always improves causal accuracy.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Collider bias** (a fake link created by using a filter on a shared effect of two causes), **Directed Acyclic Graph (DAG)** (a causal arrow map stating which column is a cause and which is an effect)
- **Source:** `research/deep-surveys/fork-pipe-collider-confounds.md` (SHA-256: `623c64750c6d0932…`)
- **What proof does not establish:** Does not prove that any specific observational DAG is complete or free of unmeasured shared causes.
