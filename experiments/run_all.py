#!/usr/bin/env python3
"""Zero-GPU deterministic verification lab for Statistical Rethinking 2026."""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results" / "summary.json"


def corr(xs: list[float], ys: list[float]) -> float:
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else 0.0


def exp_collider_bias() -> dict:
    # Talent ~ N(0,1), Luck ~ N(0,1) independent; Selected = (Talent + Luck > 1.5)
    rng = random.Random(101)
    T = [rng.gauss(0, 1) for _ in range(5000)]
    L = [rng.gauss(0, 1) for _ in range(5000)]
    r_all = corr(T, L)
    sel = [(t, l) for t, l in zip(T, L) if t + l > 1.5]
    r_sel = corr([p[0] for p in sel], [p[1] for p in sel])
    return {
        "id": "collider_bias",
        "title": "Experiment 1: Conditioning on a Collider Creates Fake Negative Correlation",
        "limit": "information",
        "finding": f"In the full population, Talent and Luck have correlation r={r_all:+.3f}. Filtering on Selected (T+L>1.5) manufactures a fake correlation of r={r_sel:+.3f}.",
        "chart_title": "Absolute Correlation |r(Talent, Luck)| Before vs After Collider Filter",
        "bars": [
            {"label": "Full population (true)", "value": round(abs(r_all), 3), "display": f"r = {r_all:+.3f}", "highlight": True},
            {"label": "Selected only (collider)", "value": round(abs(r_sel), 3), "display": f"r = {r_sel:+.3f}", "highlight": False},
        ],
    }


def exp_partial_pooling() -> dict:
    # 20 small groups (n=5 trials each) with true rates drawn around 0.50 (sd=0.08)
    rng = random.Random(2026)
    true_p = [min(0.9, max(0.1, rng.gauss(0.5, 0.08))) for _ in range(20)]
    counts = [sum(1 for _ in range(5) if rng.random() < p) for p in true_p]
    raw_est = [c / 5.0 for c in counts]
    grand = sum(raw_est) / len(raw_est)
    # Empirical-Bayes partial pooling (shrinkage weight 0.6 toward grand mean)
    pool_est = [0.4 * r + 0.6 * grand for r in raw_est]
    mse_raw = sum((r - t) ** 2 for r, t in zip(raw_est, true_p)) / len(true_p)
    mse_pool = sum((p - t) ** 2 for p, t in zip(pool_est, true_p)) / len(true_p)
    return {
        "id": "partial_pooling",
        "title": "Experiment 2: Partial Pooling Cuts Small-Group Estimation Error",
        "limit": "sample_support",
        "finding": f"Across 20 small groups (n=5 each), partial pooling cuts MSE from {mse_raw:.4f} (raw isolated averages) to {mse_pool:.4f} ({mse_raw/mse_pool:.2f}x lower error).",
        "chart_title": "Mean Squared Error Across 20 Small Groups (lower is better)",
        "bars": [
            {"label": "No pooling (raw group rate)", "value": round(mse_raw, 4), "display": f"MSE = {mse_raw:.4f}", "highlight": False},
            {"label": "Partial pooling (shrunk)", "value": round(mse_pool, 4), "display": f"MSE = {mse_pool:.4f}", "highlight": True},
        ],
    }


def exp_attenuation_bias() -> dict:
    # True y = 2.0 * x_true + noise; observed x_obs = x_true + meas_err (sd=1.0)
    rng = random.Random(77)
    x_true = [rng.gauss(0, 1) for _ in range(3000)]
    y = [2.0 * x + rng.gauss(0, 0.5) for x in x_true]
    x_obs = [x + rng.gauss(0, 1.0) for x in x_true]

    def ols_slope(xs, ys):
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)

    s_clean = ols_slope(x_true, y)
    s_noisy = ols_slope(x_obs, y)
    return {
        "id": "attenuation_bias",
        "title": "Experiment 3: Predictor Measurement Noise Halves the Estimated Slope",
        "limit": "information",
        "finding": f"True slope is 2.00 (clean estimate {s_clean:.2f}). Adding random noise (sd=1) to the predictor flattens the naive OLS slope to {s_noisy:.2f} despite 3,000 rows.",
        "chart_title": "Estimated Slope (true slope = 2.00)",
        "bars": [
            {"label": "Clean predictor (true)", "value": round(s_clean, 2), "display": f"slope = {s_clean:.2f}", "highlight": True},
            {"label": "Noisy predictor (attenuated)", "value": round(s_noisy, 2), "display": f"slope = {s_noisy:.2f}", "highlight": False},
        ],
    }


def main() -> int:
    results = {"experiments": [exp_collider_bias(), exp_partial_pooling(), exp_attenuation_bias()]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results['experiments'])} Statistical Rethinking 2026 lab results -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
