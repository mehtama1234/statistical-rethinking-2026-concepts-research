#!/usr/bin/env python3
"""Deterministic Zero-GPU verification lab: Measurement Error Attenuation & Noise Sweep."""
from __future__ import annotations

import random


def _ols_slope(xs: list[float], ys: list[float]) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den > 1e-12 else 0.0


def simulate(seed: int = 17, n: int = 2000, beta_true: float = 0.8) -> dict:
    rng = random.Random(seed)
    x_true = [rng.gauss(0.0, 1.0) for _ in range(n)]
    y = [beta_true * x + rng.gauss(0.0, 0.5) for x in x_true]

    # Parameter sweep over sensor noise sigma_err
    sweep = []
    for sigma_err in [0.0, 0.25, 0.5, 1.0, 1.5, 2.0]:
        x_obs = [x + rng.gauss(0.0, sigma_err) for x in x_true]
        naive_slope = _ols_slope(x_obs, y)

        # Errors-in-variables / latent measurement-error correction using known sigma_err^2
        mx = sum(x_obs) / n
        var_obs = sum((x - mx) ** 2 for x in x_obs) / n
        var_true_est = max(var_obs - sigma_err ** 2, 1e-6)
        reliability = var_obs / var_true_est
        corrected_slope = naive_slope * reliability

        sweep.append({
            "sigma_err": sigma_err,
            "naive_slope": round(naive_slope, 4),
            "corrected_slope": round(corrected_slope, 4),
            "attenuation_ratio": round(naive_slope / beta_true, 4),
            "below_half_true_slope": naive_slope < 0.5 * beta_true,
        })

    crossover_sigma = next(row["sigma_err"] for row in sweep if row["below_half_true_slope"])
    at_sigma_2 = sweep[-1]

    passed = (
        abs(sweep[0]["naive_slope"] - beta_true) < 0.05
        and at_sigma_2["naive_slope"] < 0.25
        and abs(at_sigma_2["corrected_slope"] - beta_true) < 0.08
    )

    return {
        "lab_id": "lab05_measurement_error_attenuation",
        "topic": "measurement-error-attenuation",
        "fundamental_limit": "information",
        "metrics": {
            "n": n,
            "beta_true": beta_true,
            "naive_slope_sigma0": sweep[0]["naive_slope"],
            "naive_slope_sigma2": at_sigma_2["naive_slope"],
            "corrected_slope_sigma2": at_sigma_2["corrected_slope"],
            "crossover_sigma_below_half_slope": crossover_sigma,
        },
        "sweep": sweep,
        "passed": passed,
        "takeaway": (
            f"At sigma_err=2.0, naive OLS shrinks the true slope ({beta_true}) down to "
            f"{at_sigma_2['naive_slope']:.3f}, while modeling sensor error recovers {at_sigma_2['corrected_slope']:.3f}."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
