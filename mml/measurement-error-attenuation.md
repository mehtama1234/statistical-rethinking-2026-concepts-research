# Why Ignoring Noisy Sensors Silently Shrinks Real Relationships Toward Zero

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** ruler, blur, true, flat, error

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Does random shaking in your measuring tool just add harmless fuzz, or does it actively distort your conclusions?

Random blur in an input measurement does not merely add harmless fuzz. Because extreme readings often come from upward or downward ruler error, the fitted trend line tilts flat toward zero. Modeling the true hidden value separately from sensor error recovers the real slope.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Explicit measurement-error models treat the true quantity as a hidden variable generating the noisy observed readings rather than plugging raw noisy numbers straight into regression.
2. **Why it helps:** Separating sensor error from true variation restores the underlying slope and widens uncertainty where instruments are sloppy.
3. **Why that matters:** Random noise in an input predictor systematically flattens estimated slopes toward zero (attenuation bias), hiding real physical or clinical effects.
4. **Simple picture:** Reading a blurry ruler makes tall and short bars look closer in height than they really are, making the link between height and weight look weaker than it truly is.
5. **What would disprove it:** If you double random measurement noise on an input column while keeping the true relationship unchanged, a naive regression slope shrinks toward zero even with infinite rows.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Comparing runner speed against age when ages are guessed roughly by eye—sloppy guesses smear the speed-versus-age curve flatter than it really is.
- **Where the analogy breaks:** Eye guesses can also be systematically biased, whereas a classical measurement-error model requires knowing or calibrating the distribution of instrument error.
- **Boundary / counterexample:** Classical random measurement-error correction requires known or calibrated error variance; systematic recall bias correlated with the outcome requires modeling that causal link explicitly.
- **Transfer puzzle:** A nutrition study asks people to recall last week's sodium intake from memory and finds a surprisingly weak link to blood pressure across 50,000 participants. *Why might the true effect of sodium on blood pressure be much stronger than the naive slope?*
  - *Strong answer:* Explains attenuation bias from noisy self-reported intake, notes that large sample size does not remove predictor dilution, and recommends a calibrated latent measurement-error submodel.
  - *Common misconception:* Assumes collecting 50,000 noisy surveys averages out input measurement bias.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Attenuation bias (regression dilution)** (systematic flattening of an estimated slope toward zero caused by blur in the predictor), **Latent measurement model** (a generative model treating true values as hidden variables linked to noisy readings by known ruler error)
- **Source:** `research/deep-surveys/measurement-error-attenuation.md` (SHA-256: `800074ba1b416d47…`)
- **What proof does not establish:** Requires calibrated sensor error variance or repeated measurements to identify the latent true variance.
