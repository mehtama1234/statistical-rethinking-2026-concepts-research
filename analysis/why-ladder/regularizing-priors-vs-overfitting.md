# Why Skeptical Starting Beliefs Stop Models From Memorizing Sample Noise

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:sr2026-overfitting-regularization`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/07_overfitting_animations.r`
- **SHA-256:** `0ed2bb4be22b60db827426c52664b871b1472c097b1b1a65a262b71dbcffa1c1`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Regularizing priors concentrate starting plausibility around modest effect sizes instead of flat infinite ranges, evaluated by out-of-sample predictive score.
2. **Why it helps:** Skeptical priors require strong evidence before accepting extreme slopes, preventing flexible models from bending wildly to chase random noise in the training sample.
3. **Why that matters (`sample_support` limit):** In-sample fit always improves when you add extra terms, so without regularization and out-of-sample checks a model learns noise that hurts future predictions.
4. **Simple picture:** Holding a flexible wire gently with a slight spring tension so it bends along the real curve of nails without kinking wildly around every stray wobble.
5. **Disproof test:** If the skeptical prior is far narrower than the true effect size and data is scarce, it underfits real signal and increases out-of-sample error.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `wiggle`, `past`, `future`, `skeptical`, `noise`
- **Question & purpose:** Why does a curve that passes through every single past data point usually predict the future poorly?
- **Plain answer:** Every dataset mixes real patterns with random noise. A wildly flexible curve can wiggle through every past point by memorizing that noise, which ruins its future guesses. Starting with a skeptical belief that favors modest slopes stops the curve from chasing random wiggles.
- **Answer-changing condition:** If the skeptical belief is too tight when a huge real effect exists, it can flatten real signal until enough data arrives.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Ignoring a single abnormally cold Tuesday when packing for a week-long trip instead of rewriting your entire seasonal wardrobe around it.
- **What the analogy does NOT preserve:** Packing is a single human judgment, whereas regularizing priors mathematically damp every slope continuously and automatically yield to strong data.
- **Unfamiliar transfer puzzle:** A startup fits a 12-feature pricing formula to 18 past deals and gets 99% past accuracy, then loses money on the next 10 deals. What happened and what fixes it?
- **Same mechanism:** Too many free slopes on scarce samples memorize deal noise; skeptical priors and out-of-sample scoring curb variance.

### Transfer Rubric

- **Strong:** Identifies noise memorization from small sample support and recommends skeptical regularizing priors plus out-of-sample validation.
- **Partial:** Says 12 features is too many without linking to out-of-sample predictive error or regularizing priors.
- **Misconception:** Uses the 99% past accuracy as proof that the pricing formula is ready for deployment.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Regularizing prior** | A skeptical starting distribution centered near zero that damps extreme noise-driven slopes. |
| **Out-of-sample deviance (PSIS/WAIC)** | An estimate of how well a model predicts fresh unseen observations rather than the training sample. |

### Evidence Boundaries

- **Boundaries:** Covers predictive overfitting and regularization from Statistical Rethinking 2026 Lecture 7; predictive accuracy does not by itself identify causal effects.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/07_overfitting_animations.r: In-sample vs out-of-sample deviance
