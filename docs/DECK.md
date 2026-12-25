# Generative Causal Models Beat Blind Curve Fitting Across Every Stage of Data Analysis

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Scope:** Presentation deck grounded in `research/deep-surveys/*.md` and `labs/` (`data/exports/lab-verification-results.json`).

**Why do standard regressions break even on large datasets when causal structure, sensor error, and missingness are ignored?**

Every dataset is shaped by how its numbers were produced. Running a regression without modeling causal direction, measurement noise, group structure, and missingness turns random noise and selection rules into confident mistakes.

---

## Slide 1: Two Fundamental Limits Govern Every Modeling Failure
- **`information`:** Raw joint distributions cannot reveal causal direction (fork vs. collider) or separate true signal from unmodeled sensor noise.
- **`sample_support`:** Finite samples, small groups, over-parameterized curves, and dropped rows leave estimates exposed to variance and selection bias.

---

## Slide 2: Elemental Confounds — Conditioning Can Help or Hurt (`information`)
- **Fork ($X \leftarrow Z \rightarrow Y$):** Conditioning on shared cause `Z` blocks a false link (`lab01`: `r` drops from `+0.6549` to `+0.0444`).
- **Pipe ($X \rightarrow Z \rightarrow Y$):** Conditioning on mediator `Z` blocks the true causal effect.
- **Collider ($X \rightarrow Z \leftarrow Y$):** Conditioning on shared effect `Z` manufactures a false link (`lab01`: `r` jumps from `+0.0252` to `-0.6649` in top 10% selection).
- **Source:** `raw-material/sources/05_elemental_confounds.r`

---

## Slide 3: Garden of Forking Data — Keep All Plausible Paths Alive (`sample_support`)
- **Mechanism:** Count every path consistent with each toss and update sequentially (`a <- a + toss`, `b <- b + (1 - toss)`).
- **Result (`lab02`):** After `3` tosses, 90% plausible range is `0.51`; after `30` tosses (`19` water), it narrows to `0.28`.
- **Trap:** Assigning `0` prior plausibility to `true_p = 0.7` keeps its posterior share stuck at `0.0` forever.
- **Source:** `raw-material/sources/02_globe_tossing_updating.r`

---

## Slide 4: Partial Pooling — Share Population Spread Across Groups (`sample_support`)
- **Problem:** Small groups (`n = 5`) swing to extreme raw rates (`1.0` range).
- **Mechanism:** Learn between-group spread `sigma` across all groups (`a = a_bar + z * sigma`) so small groups borrow strength from the population.
- **Result (`lab03`):** Across `48` groups, MSE drops from `0.02609` (no pooling) to `0.00879` (`2.969x` lower), and small-group range shrinks from `1.0` to `0.3846`.
- **Source:** `raw-material/sources/12_intro_multilevel_models.r`

---

## Slide 5: Regularizing Priors — Curb Noise Memorization (`sample_support`)
- **Problem:** Flat priors (`b ~ dnorm(0, 10)`) let degree-5 curves chase training noise (`n_train = 20`).
- **Mechanism:** Skeptical priors (`b ~ dnorm(0, 0.1)`) demand strong data evidence before allowing steep slopes.
- **Result (`lab04`):** Flat prior gets `0.1747` training MSE but `0.8591` test MSE; regularizing prior cuts test MSE to `0.2454` (`3.5x` lower).
- **Source:** `raw-material/sources/07_overfitting_animations.r`

---

## Slide 6: Measurement Error — More Rows Cannot Fix Smeared Predictors (`information`)
- **Problem:** Random sensor noise smears high and low values together, flattening naive slopes toward zero even at `n = 2,000`.
- **Mechanism:** Model true latent variables (`D_true`, `M_true`) alongside known measurement error variance.
- **Result (`lab05`):** With `beta_true = 0.8`, naive slope falls to `0.1646` at `sigma_err = 2.0`, while modeling sensor error recovers `0.7946`.
- **Source:** `raw-material/sources/17_measurement_error.r`

---

## Slide 7: Missing Data — Deleting Incomplete Rows Biases Estimates (`sample_support`)
- **Problem:** Complete-case deletion throws away valid columns and biases estimates when missingness depends on the outcome (MNAR).
- **Mechanism:** Model the missingness process jointly with the generative model.
- **Result (`lab06`):** Under MNAR dropout (`p = 0.9`, `true_slope = 0.6`), complete-case slope drops to `0.427` (intercept `0.3001`), while modeling missingness restores `0.5487` slope (intercept `0.0273`).
- **Source:** `raw-material/sources/18_missing_data.r`

---

## Slide 8: Verification Status
- All `6` deterministic labs pass via `python3 labs/run_all_labs.py` (`data/exports/lab-verification-results.json`).
- All surveys and docs remain at `review_status: draft_awaiting_meaning_review` with `claims_allowed: false` pending human Meaning Review.
