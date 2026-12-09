#!/usr/bin/env python3
"""Deterministic Zero-GPU verification lab: Partial Pooling & Multilevel Shrinkage."""
from __future__ import annotations

import random


def simulate(seed: int = 2026, n_groups: int = 48) -> dict:
    rng = random.Random(seed)
    # Emulate reedfrogs-style varying group sizes: 16 small (n=5), 16 medium (n=15), 16 large (n=35)
    group_sizes = [5] * 16 + [15] * 16 + [35] * 16
    true_rates = [min(0.95, max(0.05, rng.gauss(0.65, 0.10))) for _ in range(n_groups)]
    successes = [sum(1 for _ in range(n) if rng.random() < p) for n, p in zip(group_sizes, true_rates)]
    raw_rates = [s / n for s, n in zip(successes, group_sizes)]

    grand_mean = sum(raw_rates) / len(raw_rates)
    # Empirical-Bayes shrinkage: weight = n / (n + kappa), kappa = between-group/within-group variance ratio
    kappa = 8.0
    pooled_rates = [(n / (n + kappa)) * r + (kappa / (n + kappa)) * grand_mean for n, r in zip(group_sizes, raw_rates)]

    mse_no_pool = sum((r - t) ** 2 for r, t in zip(raw_rates, true_rates)) / n_groups
    mse_partial_pool = sum((p - t) ** 2 for p, t in zip(pooled_rates, true_rates)) / n_groups
    mse_complete_pool = sum((grand_mean - t) ** 2 for t in true_rates) / n_groups

    small_raw_spread = max(raw_rates[:16]) - min(raw_rates[:16])
    small_pooled_spread = max(pooled_rates[:16]) - min(pooled_rates[:16])

    return {
        "lab_id": "lab03_partial_pooling_multilevel_shrinkage",
        "topic": "partial-pooling-multilevel-shrinkage",
        "fundamental_limit": "sample_support",
        "metrics": {
            "n_groups": n_groups,
            "mse_no_pooling": round(mse_no_pool, 5),
            "mse_partial_pooling": round(mse_partial_pool, 5),
            "mse_complete_pooling": round(mse_complete_pool, 5),
            "error_reduction_ratio_vs_no_pooling": round(mse_no_pool / mse_partial_pool, 3),
            "small_group_raw_range": round(small_raw_spread, 4),
            "small_group_pooled_range": round(small_pooled_spread, 4),
        },
        "takeaway": (
            f"Partial pooling cuts total MSE across 48 groups from {mse_no_pool:.4f} (no pooling) "
            f"to {mse_partial_pool:.4f} ({mse_no_pool / mse_partial_pool:.2f}x lower), shrinking noisy "
            f"n=5 group range from {small_raw_spread:.2f} to {small_pooled_spread:.2f}."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
