"""Finite checks for the supplied weak equatorial qubits. Run with Python and NumPy."""

import argparse
import itertools
import json
import math
from pathlib import Path

import numpy as np

TOL = 1e-12


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def train(gaps, kappa):
    """Return 2**N times each density matrix, in computational basis order."""
    times = np.cumsum((0,) + gaps)
    n = len(times)
    bits = np.array(list(itertools.product((0, 1), repeat=n)))
    diff = bits[:, None, :] - bits[None, :, :]
    hamming = np.abs(diff).sum(axis=-1)
    common = (diff.sum(axis=-1) == 0) * kappa ** (hamming / 2)

    # Gaussian covariance of the lifted path relative to slot zero.
    covariance = kappa * np.minimum.outer(times, times)
    variance = ((diff @ covariance) * diff).sum(axis=-1)
    brownian = common * np.exp(-variance / 2)

    # Enumerate every pattern of gaps containing one or more resets.
    hold = np.exp(-kappa * np.array(gaps) / 2)
    reset = np.zeros_like(common)
    for cuts in itertools.product((0, 1), repeat=n - 1):
        probability = np.prod(np.where(cuts, 1 - hold, hold))
        starts = np.r_[0, np.flatnonzero(cuts) + 1]
        weights = np.add.reduceat(bits, starts, axis=1)
        same = (weights[:, None, :] == weights[None, :, :]).all(axis=-1)
        reset += probability * same
    reset *= common
    return bits, hamming, common, brownian, reset


def distance(delta):
    """Half the trace norm of a difference given in normalized-trace units."""
    weights = np.array([i.bit_count() for i in range(len(delta))])
    # The phase twirl makes the charge blocks independent eigensystems.
    trace_norm = 0.0
    for w in np.unique(weights):
        idx = np.flatnonzero(weights == w)
        trace_norm += np.abs(np.linalg.eigvalsh(delta[np.ix_(idx, idx)])).sum()
    return float(trace_norm / (2 * len(delta)))


def check_qubit(kappa):
    """Compute root fidelity from eigenvalues and singular values."""
    def square_root(angle):
        z = math.sqrt(kappa) * np.exp(1j * angle)
        values, vectors = np.linalg.eigh(np.array([[1, z.conjugate()], [z, 1]]) / 2)
        return (vectors * np.sqrt(values)) @ vectors.conj().T

    reference = square_root(0)
    for angle in (0.0, 0.4, math.pi):
        f = np.linalg.svd(reference @ square_root(angle), compute_uv=False).sum()
        loss = kappa * math.sin(angle / 2) ** 2
        require(abs(f**2 - (1 - loss)) < TOL, "Wrong qubit fidelity")


def check_fidelity(n, kappa, common, brownian, reset):
    """Check the two common-phase couplings against exact mixed-state distances."""
    check_qubit(kappa)
    t = n * kappa
    distances = [distance(state - common) for state in (brownian, reset)]
    advantage = distance(reset - brownian) / 2
    for ref, bound in [(0, t / math.sqrt(8)), (n // 2, t / 4)]:
        # Each marginal on slots ref and j gives E cos(theta_ref - theta_j).
        sites = 1 << np.arange(n - 1, -1, -1)
        lags = np.abs(np.arange(n) - ref)
        loss = kappa * np.sum(-np.expm1(-kappa * lags / 2)) / 2
        require(loss <= bound**2 + TOL, "Common-phase bound exceeded")
        for state, d in zip((brownian, reset), distances):
            # The reference slot contributes zero loss.
            others = np.delete(sites, ref)
            measured_loss = np.sum(kappa - state[sites[ref], others]) / 2
            require(abs(measured_loss - loss) < TOL, "Wrong summed fidelity loss")
            require(d**2 <= loss + TOL, "Reference trace distance too large")
        require(advantage <= bound + TOL, "Success bound exceeded")
    return {"distances_to_common": distances, "advantage": advantage}


def check_quartet(gaps, kappa):
    _, _, _, brownian, reset = train(gaps, kappa)
    a, b, c = gaps
    delta = math.exp(-kappa * (a + b + c) / 2) * -math.expm1(-1.5 * kappa * b)
    expected = np.zeros((16, 16))
    expected[3, 12] = expected[12, 3] = kappa**2 * delta
    residual = float(np.max(np.abs(reset - brownian - expected)))
    require(residual < TOL, "Incorrect four-slot coherence or sign")
    advantage = distance(reset - brownian) / 2
    require(abs(advantage - kappa**2 * delta / 32) < TOL, "Wrong success")
    return {"gaps": gaps, "kappa": kappa, "advantage": advantage, "residual": residual}


def check_train(n, t):
    kappa = t / n
    bits, hamming, common, brownian, reset = train((1,) * (n - 1), kappa)
    data = check_fidelity(n, kappa, common, brownian, reset)
    exact_four = np.zeros_like(common)
    leading = np.zeros_like(common)
    for i, j, k, last in itertools.combinations(range(n), 4):
        # Each spectator string supplies one conjugate pair of matrix entries.
        cols = [i, j, k, last]
        left = np.flatnonzero((bits[:, cols] == [0, 0, 1, 1]).all(axis=1))
        right = np.flatnonzero((bits[:, cols] == [1, 1, 0, 0]).all(axis=1))
        x = 1.5 * kappa * (k - j)
        delta = math.exp(-kappa * (last - i) / 2) * -math.expm1(-x)
        exact_four[left, right] = exact_four[right, left] = kappa**2 * delta
        leading[left, right] = leading[right, left] = kappa**2 * x

    high = reset - brownian - exact_four
    require(np.max(np.abs(high[hamming < 6])) < TOL, "Missing low-order term")
    # In normalized trace each balanced 2m-site word has squared norm 4**(-m).
    # For m >= 3, the multiplier gap is at most m**2 * t / 2.
    tail_bound_sq = sum(
        m**4 / (4 ** (m + 1) * math.factorial(m) ** 2)
        for m in range(3, n // 2 + 1)
    )
    # x - exp(-a)*(1-exp(-x)) <= a*x + x**2/2 <= 15*t**2/8.
    four_bound_sq = (15 / 8) ** 2 / (8 * math.factorial(4))

    def scaled_rms(matrix):
        return float(np.sqrt(np.sum(matrix**2) / 2**n) / t**4)

    tail = scaled_rms(high)
    four_error = scaled_rms(exact_four - leading)
    error = scaled_rms(reset - brownian - leading)
    require(tail**2 <= tail_bound_sq + TOL, "Higher-order bound exceeded")
    require(four_error**2 <= four_bound_sq + TOL, "Quartic bound exceeded")
    require(abs(error**2 - tail**2 - four_error**2) < TOL, "Overlap error")
    require(n < 6 or tail > TOL, "No higher harmonics exercised")
    return {"n": n, "T": t, **data, "tail_over_T4": tail, "error_over_T4": error}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional JSON file of all cases")
    args = parser.parse_args()
    quartets = [
        check_quartet(gaps, kappa)
        for gaps in ((1, 1, 1), (2, 5, 3))
        for kappa in (0.01, 0.2, 0.8)
    ]
    trains = [check_train(n, t) for n in (3, 4, 6, 7, 8) for t in (0.125, 0.5, 1.0)]
    summary = {
        "status": "passed",
        "quartets": len(quartets),
        "trains": len(trains),
        "max_quartet_residual": max(v["residual"] for v in quartets),
        "max_error_over_T4": max(v["error_over_T4"] for v in trains),
    }
    if args.output:
        data = {"summary": summary, "tolerance": TOL, "quartets": quartets, "trains": trains}
        args.output.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
