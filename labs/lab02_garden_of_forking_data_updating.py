#!/usr/bin/env python3
"""Deterministic Zero-GPU verification lab: Garden of Forking Data Sequential Updating."""
from __future__ import annotations

import math
import random


def _beta_grid_posterior(grid: list[float], prior: list[float], tosses: list[int]) -> list[float]:
    post = list(prior)
    for w in tosses:
        likelihood = [p if w == 1 else (1.0 - p) for p in grid]
        unnorm = [pr * lk for pr, lk in zip(post, likelihood)]
        total = sum(unnorm)
        post = [u / total for u in unnorm] if total > 0 else [0.0 for _ in unnorm]
    return post


def _credible_width_90(grid: list[float], post: list[float]) -> float:
    cdf = 0.0
    low, high = grid[0], grid[-1]
    found_low = False
    for p, w in zip(grid, post):
        cdf += w
        if not found_low and cdf >= 0.05:
            low = p
            found_low = True
        if cdf >= 0.95:
            high = p
            break
    return high - low


def simulate(seed: int = 2026, true_p: float = 0.70) -> dict:
    rng = random.Random(seed)
    grid = [i / 100.0 for i in range(101)]
    uniform_prior = [1.0 / len(grid) for _ in grid]

    # 3-toss small sample (all water) vs 30-toss larger sample
    small_tosses = [1, 1, 1]
    large_tosses = [1 if rng.random() < true_p else 0 for _ in range(30)]

    post_small = _beta_grid_posterior(grid, uniform_prior, small_tosses)
    post_large = _beta_grid_posterior(grid, uniform_prior, large_tosses)

    # Zero-prior disproof check: zero out true_p = 0.70
    broken_prior = [0.0 if abs(p - true_p) < 1e-9 else 1.0 for p in grid]
    broken_total = sum(broken_prior)
    broken_prior = [x / broken_total for x in broken_prior]
    post_broken = _beta_grid_posterior(grid, broken_prior, large_tosses)
    true_idx = grid.index(true_p)

    mean_small = sum(p * w for p, w in zip(grid, post_small))
    mean_large = sum(p * w for p, w in zip(grid, post_large))

    return {
        "lab_id": "lab02_garden_of_forking_data_updating",
        "topic": "garden-of-forking-data-updating",
        "fundamental_limit": "sample_support",
        "metrics": {
            "small_sample_n": len(small_tosses),
            "small_sample_posterior_mean": round(mean_small, 4),
            "small_sample_90pct_width": round(_credible_width_90(grid, post_small), 4),
            "large_sample_n": len(large_tosses),
            "large_sample_water_count": sum(large_tosses),
            "large_sample_posterior_mean": round(mean_large, 4),
            "large_sample_90pct_width": round(_credible_width_90(grid, post_large), 4),
            "zero_prior_share_at_true_p_after_30_tosses": round(post_broken[true_idx], 6),
        },
        "takeaway": (
            f"After 3 passing tosses, the 90% plausible range remains wide ({_credible_width_90(grid, post_small):.2f}), "
            f"narrowing to {_credible_width_90(grid, post_large):.2f} after 30 tosses; a literal zero prior "
            f"keeps true_p={true_p} at {post_broken[true_idx]:.1f} forever."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
