# Deep Survey: Elemental Confounds — Forks, Pipes, Colliders, and Descendants

## Provenance & Scope
- **Primary Source:** `raw-material/sources/05_elemental_confounds.r` (SHA-256: `ad6140c05f9d2348eee870b3d179810088c2d3f77df21cf78fe228ece37fb61c`, `selected_sections_read`)
- **Prior Brief:** `analysis/why-ladder/fork-pipe-collider-confounds.json`
- **Course Context:** `raw-material/sources/stat-rethinking-2026-readme.md` (Week 6 Beginner: *Elemental Confounds I*, Chapter 6; Week 7 Beginner: *Good and Bad Controls*)

## Core Technical Findings from Inspected Source
1. **Four Elemental Confounds (`05_elemental_confounds.r`, lines 3–46, 188–200):**
   - **Fork ($X \leftarrow Z \rightarrow Y$):** `Z` is a shared cause of both `X` and `Y`. Unconditionally, `X` and `Y` correlate (`cor(X, Y)`), but conditioning on `Z` (`Z==0` or `Z==1`) blocks the non-causal backdoor path.
   - **Pipe ($X \rightarrow Z \rightarrow Y$):** `Z` is a mediator along the causal path from `X` to `Y`. Conditioning on `Z` blocks the causal effect of `X` on `Y`.
   - **Collider ($X \rightarrow Z \leftarrow Y$):** `X` and `Y` are independent causes (`cor(X, Y)` near 0) that both influence `Z` (`rbern(n, ifelse(X+Y>0, 0.9, 0.2))`). Conditioning on `Z` (`Z==0` or `Z==1`) opens a spurious association between `X` and `Y`.
   - **Descendant ($X \rightarrow Z \rightarrow Y$ with $Z \rightarrow A$):** Conditioning on a descendant `A` of `Z` partially conditions on `Z`, leaking the same blocking (or opening) effect as conditioning on `Z` itself.
2. **Applied Examples in `05_elemental_confounds.r`:**
   - **Waffle House & Divorce (`lines 51–127`):** `WaffleDivorce` dataset models `D ~ dnorm(mu, sigma)` with `mu <- a + bM*M + bA*A` (`quap`), showing how controlling for median age of marriage (`A`) changes the apparent link between marriage rate (`M`) and divorce (`D`).
   - **Grant Selection Collider (`lines 143–160`):** `N = 200` proposals with independent `nw <- rnorm(N)` (newsworthiness) and `tw <- rnorm(N)` (trustworthiness). Selecting the top 10% (`s <- nw + tw`, `s >= q`) induces a negative correlation `cor(tw[selected], nw[selected])`.
   - **Age-Happiness-Marriage Simulation (`lines 164–180`):** `sim_happiness(seed=1977, ...)` illustrates how conditioning on marriage (a collider influenced by both age and happiness) creates a spurious negative correlation between age and happiness.

## Fundamental Limit
- **`information`:** Observational joint distributions cannot distinguish a fork from a collider without external causal direction assumptions (encoded in a DAG). Conditioning on a shared effect manufactures spurious correlation rather than removing bias.
