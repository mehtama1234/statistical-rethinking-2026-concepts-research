# Sequential Counting Preserves Full Uncertainty Across Small Samples Without Premature Elimination

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/02_globe_tossing_updating.r` (SHA-256: `0fa1f1650fe33d17d9004dd3d6638d496b8fb5fe07f8d6a058806faa1263e15b`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/garden-of-forking-data-updating.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Week 2 Beginner: *Garden of Forking Data*, Chapters 2 & 3)

**Why does counting every path a model could take beat picking a single best guess when data is scarce?**

When only a few observations have arrived, many different explanations can produce the exact same data. Picking one winner too early throws away how uncertain you still are. Counting all consistent paths and updating those counts after each observation keeps every live possibility in play until the evidence rules it out.

## Core Technical Findings from Inspected Source

1. **Generative Globe-Tossing Sampling (`02_globe_tossing_updating.r`, lines 86–92, 123–124):**
   - `globe_toss()` samples random `(lon, lat)` coordinates on the Earth (`lat` in `[-70, 70]`, `lon` in `[-180, 180]`) and tests intersection with land polygons (`st_intersects(pts, world)`), returning `1` for water (`"W"`) and `0` for land (`"L"`).
2. **Sequential Conjugate Updating (`lines 127–161`):**
   - Starting from a uniform Beta prior `a = 1, b = 1` (`dbeta(x, 1, 1)`), each observation `toss` (`1` for water, `0` for land) updates the parameters additively: `a <- a + toss`, `b <- b + (1 - toss)`.
   - The posterior density `f(x, a, b) = dbeta(x, a, b)` shifts smoothly after every single toss (`n = 10` tosses in the animation loop), retaining full uncertainty over the proportion of water `x` in `[0, 1]` rather than collapsing to a point estimate or arbitrary threshold.
3. **Path-Counting Principle (Garden of Forking Data):**
   - Multiplying prior plausibility by the count of ways a hypothesis can generate the observed sequence and renormalizing is mathematically equivalent to sequential Beta-Binomial updating: order of observations does not change the final posterior, and zero prior plausibility (`0`) can never be revived by finite data.
4. **Lab Verification (`labs/lab02_garden_of_forking_data_updating.py`):**
   - After `3` tosses, the 90% plausible range remains wide (`0.51`, posterior mean `0.804`), narrowing to `0.28` after `30` tosses (`19` water, posterior mean `0.625`).
   - Assigning a literal `0` prior share to `true_p = 0.7` keeps its plausibility stuck at `0.0` even after `30` tosses.

## Fundamental Limit

- **`sample_support`:** With small samples (`n` tosses), many competing hypotheses remain plausible. Sequential Bayesian updating preserves the full plausibility distribution across candidate proportions instead of forcing premature binary decisions.
