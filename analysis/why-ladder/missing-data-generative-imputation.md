# Why Dropping Incomplete Rows Biases Estimates When Missingness Has a Cause

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:sr2026-missing-data-imputation`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/18_missing_data.r`
- **SHA-256:** `7ea5ea3c648ed99aad712309ed0d3da5ad64b30cefead24b7467e18cfd79fac7`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Generative Bayesian imputation models the missingness mechanism in the DAG and samples plausible missing values jointly with the target parameters instead of deleting incomplete rows.
2. **Why it helps:** Joint imputation retains all observed columns in partially complete rows and accounts for non-random dropout processes that complete-case deletion distorts.
3. **Why that matters (`sample_support` limit):** Deleting rows whenever a single column is blank discards valid evidence and introduces severe selection bias whenever the missingness depends on the outcome or causes.
4. **Simple picture:** Estimating average exam scores by throwing away every student who skipped the hardest question—you lose both students and the truth about how hard the test was.
5. **Disproof test:** If missingness is completely independent of every variable (pure random ink blots), deleting incomplete rows loses precision but does not introduce systematic bias.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `blank`, `drop`, `reason`, `skew`, `keep`
- **Question & purpose:** What goes wrong when you simply delete every row in a spreadsheet that has a blank cell?
- **Plain answer:** When cells go blank for a real reason—like sick patients dropping out or busy sites skipping logs—dropping those rows leaves a skewed survivor group. Even worse, dropping a whole row throws away every good number still present in the other columns. Modeling why cells go blank lets you keep the valid evidence.
- **Answer-changing condition:** If blanks happen purely by coin flip with zero link to any outcome or cause, dropping rows wastes data but does not skew the average.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Judging the durability of WW2 airplanes only from planes that made it back to base while ignoring where missing planes were hit.
- **What the analogy does NOT preserve:** Missing planes are completely unobserved, whereas partial rows in a dataset still provide real measurements in their non-blank columns.
- **Unfamiliar transfer puzzle:** A wearable sensor stops recording heart rate during intense sprints because of sweat. An analyst deletes all rows with blank heart rates and concludes users rarely sprint. What went wrong?
- **Same mechanism:** Missingness is caused by the high-intensity state itself, so complete-case deletion systematically erases the exact regime under study.

### Transfer Rubric

- **Strong:** Draws the missingness cause (sprint -> sweat -> blank), shows why deleting blanks biases sprint frequency downward, and recommends modeling the missingness process.
- **Partial:** Notes the sensor fails during sprints without generalizing to how causal missingness breaks complete-case deletion.
- **Misconception:** Thinks replacing blank heart rates with the column average fixes non-random missingness.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Complete-case bias** | Distortion caused by deleting partially missing rows when missingness depends on variables in the causal graph. |
| **Bayesian joint imputation** | Treating missing cells as unknown variables inferred jointly with the model rather than plugging in one fixed guess. |

### Evidence Boundaries

- **Boundaries:** Covers causal missing-data analysis from Statistical Rethinking 2026 Lecture 18; missing-not-at-random cases require explicit domain assumptions.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/18_missing_data.r: Causal graphs of missingness and imputation
