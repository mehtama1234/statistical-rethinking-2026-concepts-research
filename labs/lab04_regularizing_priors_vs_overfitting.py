#!/usr/bin/env python3
"""Deterministic Zero-GPU verification lab: Regularizing Priors vs Overfitting."""
from __future__ import annotations

import random


def _solve_linear_system(A: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        diag = M[col][col]
        if abs(diag) < 1e-12:
            continue
        for j in range(col, n + 1):
            M[col][j] /= diag
        for r in range(n):
            if r != col:
                factor = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= factor * M[col][j]
    return [M[i][n] for i in range(n)]


def _fit_poly_ridge(xs: list[float], ys: list[float], degree: int, penalty: float) -> list[float]:
    d = degree + 1
    XtX = [[0.0] * d for _ in range(d)]
    Xty = [0.0] * d
    for x, y in zip(xs, ys):
        feats = [x ** k for k in range(d)]
        for i in range(d):
            Xty[i] += feats[i] * y
            for j in range(d):
                XtX[i][j] += feats[i] * feats[j]
    for i in range(1, d):
        XtX[i][i] += penalty
    return _solve_linear_system(XtX, Xty)


def _predict_poly(coefs: list[float], x: float) -> float:
    return sum(c * (x ** k) for k, c in enumerate(coefs))


def simulate(seed: int = 13, n_train: int = 20, n_test: int = 200) -> dict:
    rng = random.Random(seed)
    # True linear relationship with noise, standardized x in [-1.5, 1.5]
    x_train = [rng.uniform(-1.5, 1.5) for _ in range(n_train)]
    y_train = [0.6 * x + rng.gauss(0.0, 0.45) for x in x_train]
    x_test = [rng.uniform(-1.5, 1.5) for _ in range(n_test)]
    y_test = [0.6 * x + rng.gauss(0.0, 0.45) for x in x_test]

    # Degree-5 polynomial: flat prior (tiny penalty=1e-4) vs skeptical regularizing prior (penalty=10.0)
    coefs_flat = _fit_poly_ridge(x_train, y_train, degree=5, penalty=1e-4)
    coefs_reg = _fit_poly_ridge(x_train, y_train, degree=5, penalty=10.0)

    in_mse_flat = sum((_predict_poly(coefs_flat, x) - y) ** 2 for x, y in zip(x_train, y_train)) / n_train
    out_mse_flat = sum((_predict_poly(coefs_flat, x) - y) ** 2 for x, y in zip(x_test, y_test)) / n_test

    in_mse_reg = sum((_predict_poly(coefs_reg, x) - y) ** 2 for x, y in zip(x_train, y_train)) / n_train
    out_mse_reg = sum((_predict_poly(coefs_reg, x) - y) ** 2 for x, y in zip(x_test, y_test)) / n_test

    return {
        "lab_id": "lab04_regularizing_priors_vs_overfitting",
        "topic": "regularizing-priors-vs-overfitting",
        "fundamental_limit": "sample_support",
        "metrics": {
            "n_train": n_train,
            "n_test": n_test,
            "degree": 5,
            "flat_prior_in_sample_mse": round(in_mse_flat, 4),
            "flat_prior_out_of_sample_mse": round(out_mse_flat, 4),
            "regularizing_prior_in_sample_mse": round(in_mse_reg, 4),
            "regularizing_prior_out_of_sample_mse": round(out_mse_reg, 4),
            "out_of_sample_error_reduction_ratio": round(out_mse_flat / out_mse_reg, 3),
        },
        "takeaway": (
            f"On n={n_train} points, a degree-5 curve with a flat prior achieves lower training MSE ({in_mse_flat:.3f}) "
            f"but worse out-of-sample MSE ({out_mse_flat:.3f}) than a regularizing prior ({out_mse_reg:.3f}, "
            f"{out_mse_flat / out_mse_reg:.2f}x lower)."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
