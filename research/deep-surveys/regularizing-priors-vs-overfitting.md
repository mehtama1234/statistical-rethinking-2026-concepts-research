# Skeptical Priors Curb Noise Memorization and Cut Out-of-Sample Error Without Dropping Parameters

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/07_overfitting_animations.r` (SHA-256: `0ed2bb4be22b60db827426c52664b871b1472c097b1b1a65a262b71dbcffa1c1`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/regularizing-priors-vs-overfitting.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Chapter 7: Overfitting, Regularization, and Information Criteria)

**Why does a flexible curve that fits every training point almost perfectly often make terrible predictions on new data?**

Every finite dataset mixes the real pattern with random sample noise. When a model has many free parameters and flat priors that allow extreme slopes, it bends to chase that noise and swings wildly between observed points. Tightening the prior around zero forces the data to prove an effect is real before the curve can bend, cutting out-of-sample error without deleting model terms.

## Core Technical Findings from Inspected Source

1. **Polynomial Complexity & Leave-One-Out Cross-Validation (`07_overfitting_animations.r`, lines 14–171):**
   - Compares polynomial regressions of degree `nterms = 1` (linear) up to `nterms = 6` on standardized brain volume `B` vs body mass `M` (`NN = 20` simulated points from `Bsim <- rnorm(NN, 430 + 12*(Msim-30), Msim*2)`).
   - Evaluates out-of-sample error by fitting `quap` on `d[-f, ]` (leaving out observation `f`) and predicting `yout[f]` for the held-out point across all `f in 1:nrow(d)`.
2. **Flat Priors vs Regularizing Priors (`lines 46–104`):**
   - With vague flat priors `b ~ dnorm(0, 10)`, higher-degree polynomials (`nterms = 4, 5, 6`) achieve tighter in-sample fit while producing wild out-of-sample oscillations (noted in comments for WAIC/PSIS values).
   - Replacing the slope prior with a skeptical regularizing prior `flist[[4]] <- b ~ dnorm(0, 0.1)` damps extreme polynomial coefficients, curbing out-of-sample variance without removing terms.
3. **Lab Verification (`labs/lab04_regularizing_priors_vs_overfitting.py`):**
   - On `n_train = 20` points and `n_test = 200` points with a degree-5 polynomial, a flat prior gets `0.1747` in-sample MSE but `0.8591` out-of-sample MSE.
   - A regularizing prior accepts `0.198` in-sample MSE and cuts out-of-sample MSE to `0.2454` (`3.5x` lower).

## Fundamental Limit

- **`sample_support`:** When free parameters grow relative to sample size, in-sample fit monotonically improves by memorizing random sample noise. Regularizing priors require strong data evidence before accepting extreme slopes, trading slight bias for much lower out-of-sample variance.
