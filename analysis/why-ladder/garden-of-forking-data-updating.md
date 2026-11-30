# Why Counting Ways Data Can Happen Updates Beliefs Without Arbitrary Cutoffs

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:sr2026-bayesian-updating`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/02_globe_tossing_updating.r`
- **SHA-256:** `0fa1f1650fe33d17d9004dd3d6638d496b8fb5fe07f8d6a058806faa1263e15b`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Bayesian updating multiplies prior plausibility by the exact count of ways each hypothesis could produce the observed sample, then renormalizes.
2. **Why it helps:** Every new observation updates the full plausibility curve sequentially without losing uncertainty or collapsing small samples into fragile yes-or-no thresholds.
3. **Why that matters (`sample_support` limit):** With small sample support, single point estimates hide how many competing explanations remain nearly equally consistent with the evidence.
4. **Simple picture:** Counting how many paths through a branching garden lead to the exact pebbles you drew from a bag, and weighting each bag hypothesis by its share of valid paths.
5. **Disproof test:** If your prior assigns literal zero plausibility to the true state of nature, no finite amount of new evidence can ever revive it because zero times anything stays zero.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `clue`, `count`, `path`, `share`, `zero`
- **Question & purpose:** How should your confidence change when you only get to see a tiny handful of clues?
- **Plain answer:** List every explanation that could have produced your clues and count how many ways each one matches what you saw. Multiply each explanation's old share by its new path count and rescale so shares add to one. With few clues, many explanations keep real share; as clues pile up, the truth narrows cleanly.
- **Answer-changing condition:** If you start by giving the true explanation a literal zero share, no number of future clues can ever bring it back.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Eliminating suspects in a board game by counting how many card deals are still consistent with every clue revealed so far.
- **What the analogy does NOT preserve:** Board-game clues are deterministic yes/no eliminations, whereas real statistical observations leave noisy hypotheses with small positive weights rather than instant elimination.
- **Unfamiliar transfer puzzle:** A factory tests 3 microchips from a new vendor and all 3 pass. Why should the quality team keep a wide uncertainty curve instead of declaring a 100% defect-free process?
- **Same mechanism:** Three passing chips are consistent with many imperfect defect rates, so counting compatible ways preserves honest uncertainty.

### Transfer Rubric

- **Strong:** Updates a full plausibility curve over defect rates, showing that 3 passes rules out 100% failure while still giving substantial plausibility to 10%–30% defect rates.
- **Partial:** Says 3 samples is too small without showing how plausibility shifts smoothly across candidate rates.
- **Misconception:** Takes 3/3 passes as proof that the true defect rate is 0%.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Posterior distribution** | The updated plausibility share across all candidate explanations after counting the observed clues. |
| **Prior plausibility** | The starting share assigned to each explanation before seeing the new sample. |

### Evidence Boundaries

- **Boundaries:** Covers discrete and conjugate sequential updating from Statistical Rethinking 2026 Lecture 2.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/02_globe_tossing_updating.r: Sequential globe-tossing posterior updating
