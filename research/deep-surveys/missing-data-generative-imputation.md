# Deep Survey: Missing Data Generative Imputation

## Provenance & Scope
- **Primary Source:** `raw-material/sources/18_missing_data.r` (SHA-256: `7ea5ea3c648ed99aad712309ed0d3da5ad64b30cefead24b7467e18cfd79fac7`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/missing-data-generative-imputation.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Lecture 18: Missing Data & Causal Imputation)

## Core Technical Findings from Inspected Source
1. **Three Causal Missingness Regimes (`18_missing_data.r`, lines 11–74):**
   - **MCAR ("Dog eats random homework", `lines 11–25`):** `D <- rbern(N, 0.5)`. Complete-case `lm(Hstar ~ S)` remains unbiased in expectation but loses half the sample support.
   - **MAR ("Dog eats homework of students who study too much", `lines 27–57`):** `D <- rbern(N, ifelse(S > 0, 0.8, 0))` (and 100% missing at `S > 0` under nonlinear ceiling `H ~ rnorm(N, 1 - exp(-0.7*S))`). Complete-case deletion fails when the functional form is nonlinear across the missing region.
   - **MNAR ("Dog eats bad homework", `lines 59–74`):** `D <- rbern(N, ifelse(H < 0, 0.9, 0))`. Missingness depends directly on the outcome `H`, severely biasing complete-case regression slopes and intercepts.
2. **Phylogenetic Joint Imputation (`lines 154–245`):**
   - In `Primates301`, complete-case filtering (`d[complete.cases(d$group_size, d$body, d$brain),]`) discards species that have valid `brain` measurements but missing `body` (`M`) or `group_size` (`G`).
   - Joint Bayesian imputation (`mBMG_OU`, `mBMG_OU_G`) retains all `B`-observed species and models `M -> G` (`nu <- aG + bMG * M`) to infer missing covariates jointly with posterior uncertainty.

## Fundamental Limit
- **`sample_support`:** Deleting rows whenever a single column is blank discards valid observations in other columns and introduces selection bias whenever missingness is causally linked to variables in the graph.
