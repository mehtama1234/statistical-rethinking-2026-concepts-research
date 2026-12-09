# Why Counting Ways Data Can Happen Updates Beliefs Without Arbitrary Cutoffs

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** clue, count, path, share, zero

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How should your confidence change when you only get to see a tiny handful of clues?

List every explanation that could have produced your clues and count how many ways each one matches what you saw. Multiply each explanation's old share by its new path count and rescale so shares add to one. If you start by giving the true explanation a zero share, no number of future clues can bring it back.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Sequential updating multiplies starting plausibility by the exact count of paths through which each hypothesis could generate the observed sample, then rescales.
2. **Why it helps:** Each new clue updates the entire plausibility curve smoothly without discarding uncertainty or forcing small samples into brittle yes-or-no cutoffs.
3. **Why that matters:** With small sample support, single point estimates hide how many competing explanations remain nearly equally consistent with the observed clues.
4. **Simple picture:** Counting how many paths through a branching garden lead to the exact pebbles drawn from a bag, and weighting each bag by its share of valid paths.
5. **What would disprove it:** Assigning a literal zero starting share to the true proportion guarantees it stays at zero no matter how many matching observations arrive later.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Eliminating suspects in a board game by counting how many card deals are still consistent with every clue revealed so far.
- **Where the analogy breaks:** Board-game clues are deterministic yes-or-no eliminations, whereas statistical observations leave noisy hypotheses with small positive shares rather than instant elimination.
- **Boundary / counterexample:** Breaks down if the true explanation is excluded from the candidate set with a literal zero prior, or if the data-generating process changes mid-sequence.
- **Transfer puzzle:** A factory tests 3 microchips from a new vendor and all 3 pass. *Why should the quality team keep a wide uncertainty range instead of declaring a 0% defect rate, and what prior mistake must they avoid?*
  - *Strong answer:* Updates a full plausibility curve over defect rates, showing 3 passes rule out 100% failure while leaving real share on 10% to 30% defect rates, and avoids zeroing out plausible rates.
  - *Common misconception:* Treats 3 out of 3 passes as proof that the true defect rate is 0%.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Posterior distribution** (the updated plausibility share across all candidate explanations after counting the observed clues), **Prior plausibility** (the starting share assigned to each explanation before seeing the new clue)
- **Source:** `research/deep-surveys/garden-of-forking-data-updating.md` (SHA-256: `eb1d0f26081860eb…`)
- **What proof does not establish:** Does not guarantee fast convergence if the observation likelihood model is misspecified.
