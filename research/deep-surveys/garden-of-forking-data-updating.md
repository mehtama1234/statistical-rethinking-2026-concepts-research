# Deep Survey: Garden of Forking Data & Sequential Bayesian Updating

## Provenance & Scope
- **Primary Source:** `raw-material/sources/02_globe_tossing_updating.r` (SHA-256: `0fa1f1650fe33d17d9004dd3d6638d496b8fb5fe07f8d6a058806faa1263e15b`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/garden-of-forking-data-updating.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Week 2 Beginner: *Garden of Forking Data*, Chapters 2 & 3)

## Core Technical Findings from Inspected Source
1. **Generative Globe-Tossing Sampling (`02_globe_tossing_updating.r`, lines 86–92, 123–124):**
   - `globe_toss()` samples random `(lon, lat)` coordinates on the Earth (`lat` in `[-70, 70]`, `lon` in `[-180, 180]`) and tests intersection with land polygons (`st_intersects(pts, world)`), returning `1` for water (`"W"`) and `0` for land (`"L"`).
2. **Sequential Conjugate Updating (`lines 127–161`):**
   - Starting from a uniform Beta prior `a = 1, b = 1` (`dbeta(x, 1, 1)`), each observation `toss` (`1` for water, `0` for land) updates the parameters additively: `a <- a + toss`, `b <- b + (1 - toss)`.
   - The posterior density `f(x, a, b) = dbeta(x, a, b)` shifts smoothly after every single toss (`n = 10` tosses in the animation loop), retaining full uncertainty over the proportion of water `x` in `[0, 1]` rather than collapsing to a point estimate or arbitrary threshold.
3. **Path-Counting Principle (Garden of Forking Data):**
   - Multiplying prior plausibility by the count of ways a hypothesis can generate the observed sequence and renormalizing is mathematically equivalent to sequential Beta-Binomial updating: order of observations does not change the final posterior, and zero prior plausibility (`0`) can never be revived by finite data.

## Fundamental Limit
- **`sample_support`:** With small samples (`n` tosses), many competing hypotheses remain plausible. Sequential Bayesian updating preserves the full plausibility distribution across candidate proportions instead of forcing premature binary decisions.
