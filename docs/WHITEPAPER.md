# Causal Structure and Generative Modeling Prevent Data Analysis From Turning Noise Into False Certainty

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Scope:** Canonical synthesis of deep-survey notes in `research/deep-surveys/` and deterministic verification experiments in `labs/` (`data/exports/lab-verification-results.json`).

**Why do standard statistical routines so often produce confident, wrong answers even when given clean code and large tables of numbers?**

Tables of numbers do not carry instructions explaining how the measurements were generated. Without an explicit causal model of how variables influence one another, how sensors add noise, and why certain rows are missing, adding more data or more parameters amplifies bias instead of removing it. Across six core topics from Statistical Rethinking 2026, every failure traces back to one of two fundamental limits: **`information`** (what a raw table cannot identify without causal or sensor structure) and **`sample_support`** (how finite or unevenly sampled observations behave under noise).

---

## 1. The Information Limit: Causal Direction and Sensor Noise

### Conditioning on a Shared Effect vs. a Shared Cause (`fork-pipe-collider-confounds.md`)
Observational correlations cannot tell a shared cause (fork) apart from a shared effect (collider). Conditioning on a fork removes a false backdoor link, whereas conditioning on a collider manufactures a false link between independent causes. Conditioning on a pipe blocks the true causal path, and conditioning on a descendant leaks the same effect as conditioning on its parent.
- **Source Pin:** `raw-material/sources/05_elemental_confounds.r` (SHA-256: `ad6140c05f9d2348eee870b3d179810088c2d3f77df21cf78fe228ece37fb61c`)
- **Lab Evidence (`lab01_fork_pipe_collider_confounds.py`):** Across `4,000` samples, selecting the top 10% on a collider turns independent causes (`r = +0.0252`) into a spurious negative correlation (`r = -0.6649`). Conditioning on a fork (`Z = 1`) drops raw correlation from `+0.6549` to `+0.0444`.

### Sensor Noise Attenuation (`measurement-error-attenuation.md`)
Random error in an observed predictor smears high and low values together, flattening naive regression slopes toward zero. Adding more rows does not undo this flattening because every new row suffers the same smearing. Modeling the true latent variable alongside the known sensor error variance restores the unattenuated slope.
- **Source Pin:** `raw-material/sources/17_measurement_error.r` (SHA-256: `ff9f67f0aafb5c2fc08a5e84472a30241824411507134b40e82511e783e97ffb`)
- **Lab Evidence (`lab05_measurement_error_attenuation.py`):** With `n = 2,000` and `beta_true = 0.8`, naive regression drops to `0.4034` at `sigma_err = 1.0`, `0.2397` at `sigma_err = 1.5` (below half the true slope), and `0.1646` at `sigma_err = 2.0`. Modeling sensor error recovers `0.7946`.

---

## 2. The Sample Support Limit: Small Samples, Shrinkage, Regularization, and Missingness

### Sequential Counting Over Small Samples (`garden-of-forking-data-updating.md`)
When sample size is small, many candidate parameter values remain consistent with the data. Counting all consistent paths and updating Beta-Binomial counts sequentially (`a <- a + toss`, `b <- b + (1 - toss)`) preserves the full plausibility distribution rather than collapsing to a premature binary choice. Assigning zero prior plausibility prevents any finite amount of data from reviving that hypothesis.
- **Source Pin:** `raw-material/sources/02_globe_tossing_updating.r` (SHA-256: `0fa1f1650fe33d17d9004dd3d6638d496b8fb5fe07f8d6a058806faa1263e15b`)
- **Lab Evidence (`lab02_garden_of_forking_data_updating.py`):** After `3` tosses, the 90% plausible range is `0.51` (mean `0.804`), narrowing to `0.28` after `30` tosses (`19` water, mean `0.625`). A zero prior at `true_p = 0.7` stays at `0.0` after `30` tosses.

### Partial Pooling Across Groups (`partial-pooling-multilevel-shrinkage.md`)
Small groups show extreme raw averages due to high sampling variance. Treating groups as isolated throws away population-level information, while merging all groups erases real differences. Learning the between-group variance `sigma` jointly (`a = a_bar + z * sigma`) pulls noisy small-group estimates toward the population mean while letting well-sampled groups follow their own data.
- **Source Pin:** `raw-material/sources/12_intro_multilevel_models.r` (SHA-256: `ad6d208a25954276c9bff11f5110ddcb8051df805de2175af24248350161c6bf`)
- **Lab Evidence (`lab03_partial_pooling_multilevel_shrinkage.py`):** Across `48` groups, partial pooling cuts MSE from `0.02609` (no pooling) and `0.0122` (complete pooling) to `0.00879` (`2.969x` lower than no pooling), shrinking small-group (`n = 5`) range from `1.0` to `0.3846`.

### Skeptical Priors Against Noise Memorization (`regularizing-priors-vs-overfitting.md`)
Flexible curves with flat priors fit training data tightly by memorizing random sample noise, which causes wild oscillations on new observations. Skeptical regularizing priors (`b ~ dnorm(0, 0.1)`) require strong data support before accepting extreme slopes, trading slight in-sample fit for much lower out-of-sample error without dropping model terms.
- **Source Pin:** `raw-material/sources/07_overfitting_animations.r` (SHA-256: `0ed2bb4be22b60db827426c52664b871b1472c097b1b1a65a262b71dbcffa1c1`)
- **Lab Evidence (`lab04_regularizing_priors_vs_overfitting.py`):** On `n_train = 20` and `n_test = 200` with a degree-5 curve, a flat prior gets `0.1747` training MSE but `0.8591` test MSE. A regularizing prior gets `0.198` training MSE and `0.2454` test MSE (`3.5x` lower).

### Generative Imputation for Missing Data (`missing-data-generative-imputation.md`)
Deleting every row with a blank cell discards valid measurements in other columns and creates selection bias whenever missingness depends on variables in the causal graph (MAR or MNAR). Modeling the missingness mechanism jointly with the generative model retains partial rows and corrects slope and intercept distortion.
- **Source Pin:** `raw-material/sources/18_missing_data.r` (SHA-256: `7ea5ea3c648ed99aad712309ed0d3da5ad64b30cefead24b7467e18cfd79fac7`)
- **Lab Evidence (`lab06_missing_data_generative_imputation.py`):** With `n = 1,500` and `true_slope = 0.6`, under MNAR dropout (`p = 0.9`), complete-case deletion flattens the slope to `0.427` and inflates the intercept to `0.3001`, while modeling missingness restores `0.5487` slope and `0.0273` intercept.

---

## 3. Summary Verification Matrix

| Topic | Fundamental Limit | Key Metric Change (Lab Verified) |
| :--- | :--- | :--- |
| Elemental Confounds | `information` | Collider selection shifts `r` from `+0.0252` to `-0.6649`; fork control cuts `+0.6549` to `+0.0444` |
| Garden of Forking Data | `sample_support` | 90% plausible width narrows from `0.51` (`n=3`) to `0.28` (`n=30`); zero prior stays `0.0` |
| Partial Pooling | `sample_support` | 48-group MSE drops from `0.02609` (no pool) to `0.00879` (partial pool, `2.969x` lower) |
| Regularizing Priors | `sample_support` | Degree-5 out-of-sample MSE drops from `0.8591` (flat) to `0.2454` (regularized, `3.5x` lower) |
| Measurement Error | `information` | At `sigma_err=2.0`, naive slope drops to `0.1646` vs. `0.7946` modeled (`beta_true=0.8`) |
| Missing Data Imputation | `sample_support` | At MNAR `p=0.9`, complete-case slope drops to `0.427` vs. `0.5487` modeled (`true=0.6`) |
