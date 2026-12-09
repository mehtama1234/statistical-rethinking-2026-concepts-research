# Deep Survey: Measurement Error Attenuation

## Provenance & Scope
- **Primary Source:** `raw-material/sources/17_measurement_error.r` (SHA-256: `ff9f67f0aafb5c2fc08a5e84472a30241824411507134b40e82511e783e97ffb`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/measurement-error-attenuation.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Lecture 17: Measurement Error & Misclassification)

## Core Technical Findings from Inspected Source
1. **Recall Bias & Attenuation (`17_measurement_error.r`, lines 11–32):**
   - Simulates parent-child income with true effect `C ~ rnorm(N, 0.75 * P)` and noisy recall `Pstar ~ rnorm(N, 0.8 * P + 0.2 * C)`.
   - Plugging `Pstar` directly into `lm(C ~ Pstar)` or `ulam` (`mCP`) distorts the estimated slope of `P` on `C`.
2. **Latent Variable Measurement-Error Submodels (`lines 65–206`):**
   - In `WaffleDivorce`, `m15.1` models outcome error `D_obs ~ dnorm(D_true, D_sd)` and `m15.2` adds predictor error `M_obs ~ dnorm(M_true, M_sd)` with `M_true ~ dnorm(nu, tau)`.
   - Modeling the true latent variables shrinks noisy observations toward the regression trend and restores the unattenuated relationship (`bA`, `bM`) while propagating sensor uncertainty.
3. **Misclassification (`lines 216–245`):**
   - Models binary false-positive rate `f = 0.05` via custom log-likelihood `X|X==1 ~ custom(log(p + (1-p)*f))` and `X|X==0 ~ custom(log((1-p)*(1-f)))`.

## Fundamental Limit
- **`information`:** Random noise in an observed predictor smears high and low values together, systematically flattening naive regression slopes toward zero (attenuation bias) even as sample size grows to infinity, unless sensor error variance is modeled.
