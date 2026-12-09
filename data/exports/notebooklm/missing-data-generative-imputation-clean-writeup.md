# Why Dropping Incomplete Rows Biases Estimates When Missingness Has a Cause — Clean Companion Writeup

> **Domain:** `statistical-rethinking-2026-concepts-research` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** What goes wrong when you simply delete every row in a spreadsheet that has a blank cell?

When cells go blank for a real reason, such as sick patients dropping out, deleting those rows leaves a skewed survivor group. Even worse, dropping a whole row throws away every good number still present in the other columns. Modeling why cells go blank lets you keep the valid evidence.

## 2. 5-Rung Why-Ladder
1. **What changed:** Generative Bayesian imputation models the missingness mechanism in the causal graph and infers plausible missing values jointly with target parameters instead of deleting incomplete rows.
2. **Why it helps:** Joint imputation retains all observed columns in partially complete rows and accounts for non-random dropout processes that complete-case deletion distorts.
3. **Why that matters:** Deleting rows whenever a single column is blank discards valid evidence and introduces severe selection bias whenever missingness depends on the outcome or causes.
4. **Simple picture:** Estimating average exam scores by throwing away every student who skipped the hardest question—you lose both students and the truth about how hard the test was.
5. **What would disprove it:** If missingness is completely independent of every variable (pure random ink blots), deleting incomplete rows loses precision but does not introduce systematic bias.

## 3. Analogy & Where It Breaks
- **Familiar example:** Judging the durability of WW2 airplanes only from planes that made it back to base while ignoring where missing planes were hit.
- **Where it breaks:** Missing planes are completely unobserved, whereas partial rows in a dataset still provide real measurements in their non-blank columns.

## 4. Active-Recall Transfer Check
- **Scenario:** A wearable sensor stops recording heart rate during intense sprints because of sweat, and an analyst deletes all rows with blank heart rates and concludes users rarely sprint.
- **Question:** *What went wrong with deleting the blank rows, and what fix preserves the truth?*
- **Strong answer:** Identifies the causal missingness link (sprint -> sweat -> blank), explains why complete-case deletion biases sprint frequency downward, and recommends modeling the missingness process while keeping other columns.
- **Common misconception:** Thinks replacing blank heart rates with the column average fixes non-random missingness.
