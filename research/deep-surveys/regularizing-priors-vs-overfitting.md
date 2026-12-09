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
