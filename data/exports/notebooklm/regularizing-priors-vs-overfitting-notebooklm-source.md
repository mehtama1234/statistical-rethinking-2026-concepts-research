# statistical-rethinking-2026-concepts-research — Why Skeptical Starting Beliefs Stop Models From Memorizing Sample Noise

# Deep Survey: Regularizing Priors vs Overfitting

## Provenance & Scope
- **Primary Source:** `raw-material/sources/07_overfitting_animations.r` (SHA-256: `0ed2bb4be22b60db827426c52664b871b1472c097b1b1a65a262b71dbcffa1c1`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/regularizing-priors-vs-overfitting.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Chapter 7: Overfitting, Regularization, and Information Criteria)

## Core Technical Findings from Inspected Source
1. **Polynomial Complexity & Leave-One-Out Cross-Validation (`07_overfitting_animations.r`, lines 14–171):**
   - Compares polynomial regressions of degree `nterms = 1` (linear) up to `nterms = 6` on standardized brain volume `B` vs body mass `M` (`NN = 20` simulated points from `Bsim <- rnorm(NN, 430 + 12*(Msim-30), Msim*2)`).
   - Evaluates out-of-sample error by fitting `quap` on `d[-f, ]` (leaving out observation `f`) and predicting `yout[f]` for the held-out point across all `f in 1:nrow(d)`.
2. **Flat Priors vs Regularizing Priors (`lines 46–104`):**
   - With vague flat priors `b ~ dnorm(0, 10)`, higher-degree polynomials (`nterms = 4, 5, 6`) achieve tighter in-sample fit while producing wild out-of-sample oscillations (noted in comments for WAIC/PSIS values).
   - Replacing the slope prior with a skeptical regularizing prior `flist[[4]] <- b ~ dnorm(0, 0.1)` damps extreme polynomial coefficients, curbing out-of-sample variance without removing terms.

## Fundamental Limit
- **`sample_support`:** When free parameters grow relative to sample size, in-sample fit monotonically improves by memorizing random sample noise. Regularizing priors require strong data evidence before accepting extreme slopes, trading slight bias for much lower out-of-sample variance.

---

# Why Skeptical Starting Beliefs Stop Models From Memorizing Sample Noise

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wiggle, past, future, skeptical, noise

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does a curve that passes through every single past data point usually predict the future poorly?

Every dataset mixes real patterns with random noise. A wildly flexible curve can wiggle through every past point by memorizing that noise, which ruins its future guesses. Starting with a skeptical belief favors modest slopes, though making it too tight can flatten a huge real effect when data is scarce.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Regularizing priors center starting plausibility around modest slopes instead of flat infinite ranges, checked by out-of-sample predictive error.
2. **Why it helps:** Skeptical priors demand strong data evidence before accepting extreme slopes, stopping flexible curves from bending around random noise in the training sample.
3. **Why that matters:** In-sample fit always improves when you add extra terms, so without regularization and out-of-sample checks a model learns noise that hurts future predictions.
4. **Simple picture:** Holding a flexible wire with gentle spring tension so it follows the real curve of nails without kinking wildly around every stray wobble.
5. **What would disprove it:** When the true slope is large and the skeptical prior is far narrower than the signal on tiny samples, out-of-sample error rises from underfitting.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Ignoring one abnormally cold Tuesday when packing for a week-long trip instead of rewriting your entire seasonal wardrobe around it.
- **Where the analogy breaks:** Packing is a single human judgment call, whereas regularizing priors mathematically damp every slope continuously and automatically yield to strong data.
- **Boundary / counterexample:** Regularization improves predictive accuracy, not causal identification; a well-regularized model can still estimate a biased causal effect if the DAG is wrong.
- **Transfer puzzle:** A startup fits a 12-feature pricing formula to 18 past deals and gets 99% past accuracy, then loses money on the next 10 deals. *What caused the failure on new deals, and what guard fixes it?*
  - *Strong answer:* Identifies noise memorization from small sample support relative to 12 free slopes, and recommends skeptical regularizing priors plus out-of-sample validation.
  - *Common misconception:* Uses the 99% past accuracy as proof that the pricing formula is ready for deployment.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Regularizing prior** (a skeptical starting belief centered near zero that damps extreme noise-driven slopes), **Out-of-sample deviance (PSIS/WAIC)** (a score measuring how well a model predicts fresh unseen future points)
- **Source:** `research/deep-surveys/regularizing-priors-vs-overfitting.md` (SHA-256: `9808b862bcc6b695…`)
- **What proof does not establish:** Does not establish causal validity; out-of-sample predictive criteria can prefer confounded models that predict well.
