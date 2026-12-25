# Sharing Population Variance Shrinks Noisy Small-Group Estimates Toward the Truth

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/12_intro_multilevel_models.r` (SHA-256: `ad6d208a25954276c9bff11f5110ddcb8051df805de2175af24248350161c6bf`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/partial-pooling-multilevel-shrinkage.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Week 1 Experienced: *Multilevel Models*, Chapter 12)

**Why do small groups produce the most extreme raw averages, and how does borrowing from other groups fix them?**

A group with only a handful of observations swings wildly by chance alone, while a large group has enough data to stand on its own. Treating every group as completely separate ignores what all the other groups tell us about how much groups normally vary. Learning that population spread from all groups at once pulls noisy small-group estimates toward the overall average while leaving well-sampled groups close to their own data.

## Core Technical Findings from Inspected Source

1. **Group Heterogeneity in Observational Data (`12_intro_multilevel_models.r`, lines 11–36):**
   - `Trolley` dataset (`12` stories, `330` participants) demonstrates wide variation in mean response and 50% percentile intervals (`PI`) across stories and individuals.
2. **Sequential Multilevel Updating — Coffee Golem (`lines 42–148`):**
   - Simulates `n_cafes = 5` cafes with `n_visits = 20` total visits (`y ~ poisson(lambda)` where `log(lambda) = a[cafe[i]]`).
   - Uses a non-centered hierarchical parameterization: `a = a_bar + z * sigma`, with population-level priors `a_bar ~ normal(2, 0.5)`, `sigma ~ exponential(10)`, and `z ~ normal(0, 1)`.
   - As visits arrive sequentially (`f in 0:n_visits`), both the population distribution `dlnorm(x, mean(a_bar), mean(sigma))` and individual cafe posteriors `a[, j]` update together: cafes with few visits borrow strength from the learned population distribution, while frequently visited cafes rely primarily on their own data.
3. **Reedfrogs Tank Survival (`lines 161–200`):**
   - `reedfrogs` dataset (`48` tanks across small, medium, and large initial densities) models survival counts `S` out of `D` with varying intercepts `a_j` drawn from `normal(a_bar, sigma)` (`a_bar ~ dnorm(0, 1.5)`, `sigma ~ dexp(1)`), illustrating how partial pooling shrinks noisy small-tank proportions toward the population mean.
4. **Lab Verification (`labs/lab03_partial_pooling_multilevel_shrinkage.py`):**
   - Across `48` groups, partial pooling cuts total MSE from `0.02609` (no pooling) and `0.0122` (complete pooling) down to `0.00879` (`2.969x` lower error than no pooling).
   - For small groups (`n = 5`), the raw proportion range shrinks from `1.0` down to `0.3846`.

## Fundamental Limit

- **`sample_support`:** Small groups with few observations exhibit high sampling variance and extreme raw rates. Partial pooling learns the between-group variance `sigma` from all groups simultaneously, shrinking noisy small-group estimates toward the population average proportional to sample size.
