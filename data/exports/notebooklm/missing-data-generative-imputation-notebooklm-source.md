# statistical-rethinking-2026-concepts-research — Why Dropping Incomplete Rows Biases Estimates When Missingness Has a Cause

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

---

# Why Dropping Incomplete Rows Biases Estimates When Missingness Has a Cause

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** blank, drop, reason, skew, keep

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** What goes wrong when you simply delete every row in a spreadsheet that has a blank cell?

When cells go blank for a real reason, such as sick patients dropping out, deleting those rows leaves a skewed survivor group. Even worse, dropping a whole row throws away every good number still present in the other columns. Modeling why cells go blank lets you keep the valid evidence.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Generative Bayesian imputation models the missingness mechanism in the causal graph and infers plausible missing values jointly with target parameters instead of deleting incomplete rows.
2. **Why it helps:** Joint imputation retains all observed columns in partially complete rows and accounts for non-random dropout processes that complete-case deletion distorts.
3. **Why that matters:** Deleting rows whenever a single column is blank discards valid evidence and introduces severe selection bias whenever missingness depends on the outcome or causes.
4. **Simple picture:** Estimating average exam scores by throwing away every student who skipped the hardest question—you lose both students and the truth about how hard the test was.
5. **What would disprove it:** If missingness is completely independent of every variable (pure random ink blots), deleting incomplete rows loses precision but does not introduce systematic bias.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Judging the durability of WW2 airplanes only from planes that made it back to base while ignoring where missing planes were hit.
- **Where the analogy breaks:** Missing planes are completely unobserved, whereas partial rows in a dataset still provide real measurements in their non-blank columns.
- **Boundary / counterexample:** Missing-not-at-random (MNAR) mechanisms cannot be identified from observed data alone without explicit domain assumptions about how the outcome drives missingness.
- **Transfer puzzle:** A wearable sensor stops recording heart rate during intense sprints because of sweat, and an analyst deletes all rows with blank heart rates and concludes users rarely sprint. *What went wrong with deleting the blank rows, and what fix preserves the truth?*
  - *Strong answer:* Identifies the causal missingness link (sprint -> sweat -> blank), explains why complete-case deletion biases sprint frequency downward, and recommends modeling the missingness process while keeping other columns.
  - *Common misconception:* Thinks replacing blank heart rates with the column average fixes non-random missingness.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Complete-case bias** (skew caused by dropping partially blank rows when missingness has a cause in the graph), **Bayesian joint imputation** (treating blank cells as unknown variables inferred jointly with the model while keeping all observed columns)
- **Source:** `research/deep-surveys/missing-data-generative-imputation.md` (SHA-256: `54907c72a1979b15…`)
- **What proof does not establish:** Does not identify MNAR mechanisms automatically without explicit domain assumptions on the dropout process.
