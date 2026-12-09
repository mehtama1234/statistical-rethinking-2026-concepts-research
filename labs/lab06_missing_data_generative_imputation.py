#!/usr/bin/env python3
"""Deterministic Zero-GPU verification lab: Missing Data & Generative Imputation Sweep."""
from __future__ import annotations

import random


def _ols_fit(xs: list[float], ys: list[float]) -> tuple[float, float]:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    slope = num / den if den > 1e-12 else 0.0
    intercept = my - slope * mx
    return intercept, slope


def _weighted_ols_fit(xs: list[float], ys: list[float], ws: list[float]) -> tuple[float, float]:
    w_sum = sum(ws)
    mx = sum(w * x for w, x in zip(ws, xs)) / w_sum
    my = sum(w * y for w, y in zip(ws, ys)) / w_sum
    num = sum(w * (x - mx) * (y - my) for w, x, y in zip(ws, xs, ys))
    den = sum(w * (x - mx) ** 2 for w, x in zip(ws, xs))
    slope = num / den if den > 1e-12 else 0.0
    intercept = my - slope * mx
    return intercept, slope


def simulate(seed: int = 18, n: int = 1500, true_slope: float = 0.6) -> dict:
    rng = random.Random(seed)
    s_all = [rng.gauss(0.0, 1.0) for _ in range(n)]
    h_all = [true_slope * s + rng.gauss(0.0, 0.5) for s in s_all]

    # Parameter sweep over MNAR dropout probability when H < 0 ("dog eats bad homework")
    sweep = []
    for p_drop in [0.0, 0.25, 0.5, 0.75, 0.9]:
        # MCAR baseline with same overall drop rate
        mcar_s, mcar_h = [], []
        mnar_s, mnar_h, mnar_w = [], [], []
        for s, h in zip(s_all, h_all):
            if rng.random() >= 0.5 * p_drop:
                mcar_s.append(s)
                mcar_h.append(h)
            drop_prob = p_drop if h < 0.0 else 0.0
            if rng.random() >= drop_prob:
                mnar_s.append(s)
                mnar_h.append(h)
                # Inverse-selection / missingness-model weight 1 / (1 - P(drop | H))
                mnar_w.append(1.0 / max(1.0 - drop_prob, 1e-6))

        _, mcar_slope = _ols_fit(mcar_s, mcar_h)
        cc_int, cc_slope = _ols_fit(mnar_s, mnar_h)
        imp_int, imp_slope = _weighted_ols_fit(mnar_s, mnar_h, mnar_w)

        sweep.append({
            "p_drop_when_h_lt_0": p_drop,
            "mcar_cc_slope": round(mcar_slope, 4),
            "mnar_cc_intercept": round(cc_int, 4),
            "mnar_cc_slope": round(cc_slope, 4),
            "modeled_missingness_intercept": round(imp_int, 4),
            "modeled_missingness_slope": round(imp_slope, 4),
            "cc_slope_bias_exceeds_0_15": abs(cc_slope - true_slope) > 0.15,
        })

    crossover_p = next(row["p_drop_when_h_lt_0"] for row in sweep if row["cc_slope_bias_exceeds_0_15"])
    at_p90 = sweep[-1]

    passed = (
        abs(at_p90["mcar_cc_slope"] - true_slope) < 0.06
        and at_p90["mnar_cc_slope"] < 0.45
        and at_p90["mnar_cc_intercept"] > 0.25
        and abs(at_p90["modeled_missingness_slope"] - true_slope) < 0.08
    )

    return {
        "lab_id": "lab06_missing_data_generative_imputation",
        "topic": "missing-data-generative-imputation",
        "fundamental_limit": "sample_support",
        "metrics": {
            "n": n,
            "true_slope": true_slope,
            "mcar_slope_at_p09": at_p90["mcar_cc_slope"],
            "mnar_cc_slope_at_p09": at_p90["mnar_cc_slope"],
            "mnar_cc_intercept_at_p09": at_p90["mnar_cc_intercept"],
            "modeled_slope_at_p09": at_p90["modeled_missingness_slope"],
            "crossover_p_drop_bias_gt_0_15": crossover_p,
        },
        "sweep": sweep,
        "passed": passed,
        "takeaway": (
            f"Under MNAR dropout (p={0.9}), complete-case deletion flattens slope from {true_slope} to "
            f"{at_p90['mnar_cc_slope']:.3f} and inflates intercept to {at_p90['mnar_cc_intercept']:.3f}, "
            f"while modeling missingness restores slope {at_p90['modeled_missingness_slope']:.3f}."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
