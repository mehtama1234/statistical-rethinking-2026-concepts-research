#!/usr/bin/env python3
"""Deterministic Zero-GPU verification lab: Elemental Confounds (Fork, Pipe, Collider)."""
from __future__ import annotations

import math
import random


def _corr(xs: list[float], ys: list[float]) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else 0.0


def simulate(seed: int = 1914, n: int = 4000) -> dict:
    rng = random.Random(seed)

    # 1. Collider: X (newsworthiness) and Y (trustworthiness) independent; Z = selected top 10%
    nw = [rng.gauss(0.0, 1.0) for _ in range(n)]
    tw = [rng.gauss(0.0, 1.0) for _ in range(n)]
    scores = [x + y for x, y in zip(nw, tw)]
    threshold = sorted(scores)[int(0.9 * n)]
    sel_pairs = [(x, y) for x, y, s in zip(nw, tw, scores) if s >= threshold]
    r_collider_full = _corr(nw, tw)
    r_collider_conditioned = _corr([p[0] for p in sel_pairs], [p[1] for p in sel_pairs])

    # 2. Fork: Z -> X and Z -> Y (common cause Z in {0, 1})
    z_fork = [1 if rng.random() < 0.5 else 0 for _ in range(n)]
    x_fork = [1 if rng.random() < (0.9 if z else 0.1) else 0 for z in z_fork]
    y_fork = [1 if rng.random() < (0.9 if z else 0.1) else 0 for z in z_fork]
    r_fork_raw = _corr(x_fork, y_fork)
    z1_pairs = [(x, y) for x, y, z in zip(x_fork, y_fork, z_fork) if z == 1]
    r_fork_conditioned_z1 = _corr([p[0] for p in z1_pairs], [p[1] for p in z1_pairs])

    return {
        "lab_id": "lab01_fork_pipe_collider_confounds",
        "topic": "fork-pipe-collider-confounds",
        "fundamental_limit": "information",
        "metrics": {
            "n_samples": n,
            "collider_full_population_corr": round(r_collider_full, 4),
            "collider_selected_top10pct_corr": round(r_collider_conditioned, 4),
            "fork_raw_corr": round(r_fork_raw, 4),
            "fork_conditioned_on_z1_corr": round(r_fork_conditioned_z1, 4),
        },
        "takeaway": (
            f"Conditioning on the collider turns independent causes (r={r_collider_full:+.3f}) into "
            f"a spurious negative correlation (r={r_collider_conditioned:+.3f}), whereas conditioning "
            f"on the fork removes spurious correlation (r={r_fork_raw:+.3f} -> {r_fork_conditioned_z1:+.3f})."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
