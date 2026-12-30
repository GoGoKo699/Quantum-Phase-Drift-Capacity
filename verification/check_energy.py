"""Finite spectral checks for pure equatorial trains. All entropies are in bits."""

from itertools import product
import json
import math

import numpy as np
from scipy.integrate import quad
from scipy.special import entr
from scipy.spatial.distance import cdist


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def strings(n):
    return np.array(list(product((0, 1), repeat=n)))


def entropy(p):
    require(min(p) >= -1e-12 and abs(sum(p) - 1) < 1e-12, "Invalid spectrum")
    return float(entr(np.maximum(p, 0)).sum() / math.log(2))


def bridge(L, kappa):
    """Compare phase averaging and the centered coherent-state ensemble."""
    x = strings(L - 1)
    i = np.arange(1, L)
    cov = kappa * (np.minimum.outer(i, i) - np.outer(i, i) / L)
    diff = x[:, None, :] - x[None, :, :]
    rho = np.exp(-0.5 * ((diff @ cov) * diff).sum(axis=-1)) / len(x)
    spec = np.linalg.eigvalsh(rho)
    if L == 2 and kappa == 0.25:
        exact = (1 + np.array([-1, 1]) * math.exp(-1 / 16)) / 2
        require(max(abs(spec - exact)) < 1e-12, "One-site bridge spectrum")

    modes = np.sqrt(2 / L) * np.sin(np.pi * np.outer(i, i) / L)
    lam = kappa / (4 * np.sin(np.pi * i / (2 * L)) ** 2)
    alpha = ((x - 0.5) @ modes.T) * np.sqrt(lam)
    moment = alpha.T @ alpha / len(x)
    require(np.max(abs(moment - np.diag(lam / 4))) < 1e-12, "Mode covariance")
    previous = 0.0
    for r in range(1, L):
        a = alpha[:, :r]
        gram = np.exp(-0.5 * cdist(a, a, "sqeuclidean")) / len(x)
        values = np.linalg.eigvalsh(gram)
        current = entropy(values)
        require(previous <= current + 1e-10, "Entropy decreased on adding a mode")
        previous = current
    error = float(max(abs(values - spec)))
    require(error < 1e-12 and np.max(abs(rho - gram)) < 1e-12, "Bridge mismatch")
    return entropy(spec), error


def stationary(n, L, kappa):
    bridge_bits, error = bridge(L, kappa)
    x = strings(n)
    suffix = x[:, ::-1].cumsum(axis=1)[:, ::-1]
    charges = suffix[:, None, :] - suffix[None, :, :]
    weights = np.sort(x.sum(axis=1))
    results = {}
    for law in ("brownian", "reset"):
        d = charges[:, :, 1:]
        cost = (d**2 if law == "brownian" else d != 0).sum(axis=-1)
        rho = (charges[:, :, 0] == 0) * np.exp(-0.5 * kappa * cost) / len(x)
        p = np.linalg.eigvalsh(rho)[::-1]
        bits = entropy(p)
        if law == "brownian":
            require(bits + 1e-10 >= (n // L) * bridge_bits, "Bridge lower bound")
        require(bits + 1e-10 >= -math.log2(np.sum(rho**2)), "Purity lower bound")
        energy = float(p @ weights / n)
        require(0 <= energy <= 0.5, "Passive energy out of range")
        require(bits <= n * entropy([energy, 1 - energy]) + 1e-10, "Energy bound")
        results[law] = {"entropy_bits": bits, "energy_per_spin": energy}
    return {"n": n, "L": L, "kappa": kappa, "spectrum_error": error, **results}


def integrand(t):
    # Logarithmic substitution u = exp(t), with stable thermal occupation.
    a = math.exp(-2 * t)
    z = a / (2 * (math.sqrt(1 + a) + 1))
    return math.exp(t) * (math.log1p(z) + z * math.log1p(1 / z)) / math.log(2)


def main():
    cases = [(5, 2, 0.25), (6, 3, 0.1), (8, 4, 0.03), (7, 6, 0.2), (8, 8, 0.125)]
    checks = [stationary(*case) for case in cases]
    coefficient = quad(integrand, -40, 40, epsabs=1e-11, epsrel=1e-11)[0] / math.pi
    require(abs(coefficient - math.pi / (4 * math.log(2))) < 1e-10, "Modal integral")
    print(json.dumps({"coefficient_bits": coefficient, "cases": checks}, indent=2,
                     allow_nan=False))


if __name__ == "__main__":
    main()
