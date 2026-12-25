# Unmodeled Sensor Noise Flattens True Relationships Even as Sample Size Grows

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/17_measurement_error.r` (SHA-256: `ff9f67f0aafb5c2fc08a5e84472a30241824411507134b40e82511e783e97ffb`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/measurement-error-attenuation.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Lecture 17: Measurement Error & Misclassification)

**Why does adding more noisy measurements fail to fix a flattened slope unless the measurement error itself is modeled?**

When a measurement tool adds random error to an input variable, extreme high and low values get mixed toward the middle. Because that mixing happens on every single row, collecting millions more rows does not undo the flattening. Only modeling the true unobserved value alongside the known measurement error restores the real slope.

## Core Technical Findings from Inspected Source

1. **Recall Bias & Attenuation (`17_measurement_error.r`, lines 11–32):**
   - Simulates parent-child income with true effect `C ~ rnorm(N, 0.75 * P)` and noisy recall `Pstar ~ rnorm(N, 0.8 * P + 0.2 * C)`.
   - Plugging `Pstar` directly into `lm(C ~ Pstar)` or `ulam` (`mCP`) distorts the estimated slope of `P` on `C`.
2. **Latent Variable Measurement-Error Submodels (`lines 65–206`):**
   - In `WaffleDivorce`, `m15.1` models outcome error `D_obs ~ dnorm(D_true, D_sd)` and `m15.2` adds predictor error `M_obs ~ dnorm(M_true, M_sd)` with `M_true ~ dnorm(nu, tau)`.
   - Modeling the true latent variables shrinks noisy observations toward the regression trend and restores the unattenuated relationship (`bA`, `bM`) while propagating sensor uncertainty.
3. **Misclassification (`lines 216–245`):**
   - Models binary false-positive rate `f = 0.05` via custom log-likelihood `X|X==1 ~ custom(log(p + (1-p)*f))` and `X|X==0 ~ custom(log((1-p)*(1-f)))`.
4. **Lab Verification (`labs/lab05_measurement_error_attenuation.py`):**
   - With `n = 2,000` and `beta_true = 0.8`, naive regression falls from `0.8004` at `sigma_err = 0.0` to `0.4034` at `sigma_err = 1.0`, `0.2397` at `sigma_err = 1.5` (crossing below half the true slope), and `0.1646` at `sigma_err = 2.0`.
   - Modeling sensor error variance recovers `0.7946` at `sigma_err = 2.0`.

## Fundamental Limit

- **`information`:** Random noise in an observed predictor smears high and low values together, systematically flattening naive regression slopes toward zero (attenuation bias) even as sample size grows to infinity, unless sensor error variance is modeled.
