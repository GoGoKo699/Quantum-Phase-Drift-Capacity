# When the source supplies weak qubits

[Chosen inputs](discrimination-and-depth.md) · [Charge paths](indistinguishability.md) · [Receiver comparison](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/99d5f3b47e386052e5a1734c18b7d2b86da5a8f5/science/cubic.md)

The two phase processes agree on every three slots. A fourth slot makes the second harmonic visible. What can a receiver do when the source fixes both the states and their decreasing polarization?

## A prescribed input changes the cost

Take the stationary Brownian and uniform-reset processes of [the channel comparison](indistinguishability.md), with variance $`\kappa`$ per Gaussian step and reset probability $`1-e^{-\kappa/2}`$. Each reset draws a fresh uniform angle. A fair coin selects the law once. Given the hidden path, the $`N`$ qubits are independent with states

```math
R(\theta)=\tfrac12[I+\sqrt{\kappa}(X\cos\theta+Y\sin\theta)].
```

Here $`0\lt\kappa\le1`$. No input choice, purification, label, trajectory or second pass is available. Count all consecutive slots. Joint readout permits any terminal measurement. Immediate readout consumes each qubit on arrival and can keep any classical transcript.

For **both** classes the number of slots for any fixed error strictly between zero and one half is $`\Theta_\varepsilon(1/\kappa)`$. The depth-one law for freely chosen product probes has cost $`\Theta_\varepsilon(1/\sqrt\kappa)`$. Its full-visibility product construction spends a resource missing here.

There is a finer distinction. Set $`N=\lfloor T/\kappa\rfloor`$, first let $`\kappa`$ tend to zero and then take $`T`$ small. In the limiting experiment optimal success has the form $`1/2+cT^3+O(T^4)`$. The [joint readout analysis](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/99d5f3b47e386052e5a1734c18b7d2b86da5a8f5/science/cubic.md) proves

```math
0\lt c_{\mathrm{imm}}\le\frac1{128\sqrt{10}}
\lt\frac1{128\pi}\le c_{\mathrm{joint}}.
```

This page derives the uniform expansion and the fixed-error order. The companion account proves the receiver bounds, existence of the limits and a stronger joint bound. Both results use the same supplied states. Neither changes the quantum capacity of the channel.

## Compare with a frozen phase

Write $`D`$ for half trace norm of a difference and $`F`$ for root fidelity. For angle difference $`u`$, direct evaluation of the qubit determinant gives

```math
F^2=1-\tfrac{\kappa}{2}(1-\cos u).
```

Couple either path to one frozen at its uniform initial angle. Tensor multiplicativity, $`D\le\sqrt{1-F^2}`$, convexity of distance and Jensen's inequality give, for either averaged train and the frozen train,

```math
D^2\le \frac{\kappa}{2}\sum_{s=0}^{N-1}(1-e^{-\kappa s/2})
\le \frac{\kappa^2N(N-1)}8.
```

The product fidelity loss is at most the sum of the individual losses. The cosine expectation uses only the common first harmonic. The triangle inequality and equal priors give $`P\le1/2+T/\sqrt8`$. One can couple the two hypotheses directly by sharing the first angle and taking independent subsequent steps. The mean cosine of their difference at lag $`s`$ is then $`e^{-\kappa s}`$. The same calculation gives $`D^2\le\kappa^2N(N-1)/4`$ between hypotheses, hence $`P\le1/2+T/4`$. Equivalently, freeze each trajectory at a middle slot. The sum of absolute lags is at most $\lfloor N^2/4\rfloor$, so the triangle argument also gives $T/4$ for the excess. None of the couplings reveals an angle to the receiver.

## From one matrix entry to the whole train

For $`i\lt j\lt k\lt l`$ the [four-slot multiplier difference](discrimination-and-depth.md#exact-four-carrier-optimum), reset minus Brownian, is

```math
\Delta_{ijkl}=e^{-\kappa(l-i)/2}
\left(1-e^{-3\kappa(k-j)/2}\right).
```

With the prescribed input the physical matrix entry of the difference on these four sites is $`\kappa^2\Delta_{ijkl}/16`$. Only this entry and its conjugate differ. Thus the reduced-state optimum is $`1/2+\kappa^2\Delta_{ijkl}/32`$. Reusing the optimized probe answer $`1/2+\Delta_{ijkl}/4`$ would erase the cost of weak polarization.

For the full train put $`\tau=2^{-N}\mathrm{Tr}`$, $`L=|0\rangle\langle1|`$ and define

```math
\begin{aligned}
W_{ijkl}&=L_iL_jL_k^\dagger L_l^\dagger+\mathrm{h.c.},\\
J_N&=N^{-3}\sum_{i\lt j\lt k\lt l}(k-j)W_{ijkl},\\
B&=2^N(\rho_{\mathrm R}-\rho_{\mathrm B}).
\end{aligned}
```

For $`0\lt N\kappa\le T\le1`$ the following error is uniform in the number of slots,

```math
\left\|B-\tfrac{3}{2}(N\kappa)^3 J_N\right\|_{2,\tau}
\le C T^4,\qquad
\|A\|_{2,\tau}^2=\tau(A^\dagger A).
```

Expand the product in identity and ladder factors. Only balanced words survive the initial angle average. A word on $`m`$ sites has squared normalized norm $`2^{-m}`$ and is orthogonal to every other word, even for overlapping supports. Its coefficient is $`\kappa^{m/2}`$ times the difference of two multipliers. The exponents sum gap lengths times $`\kappa/2`$ times either squared suffix charge or the indicator of nonzero charge. Their difference is at most $`m^2 T/2`$, which also bounds the multiplier difference.

All degrees below four cancel. Degree four consists of the displayed words with coefficient $`\kappa^2\Delta_{ijkl}`$. Replacing the multiplier by $`3\kappa(k-j)/2`$ costs $`O(T^2)`$ uniformly per multiplier. Its total squared error is $`O(N^4\kappa^4 T^4)`$. All degrees from six on contribute at most

```math
\sum_{m\ge6}\binom Nm\kappa^m m^4 T^2/4
\le\frac{T^2}4\sum_{m\ge6}\frac{m^4T^m}{m!}=O(T^8)
```

to squared error, since there are at most $`2^m`$ orientations. Taking square roots proves the claim. For every signed decision observable of norm at most one, normalized Cauchy–Schwarz bounds its error by the same amount. This includes adaptive decisions after the record is averaged. The factor for equal-prior success is $`1/4`$.

## An immediate test and repetition

Measure each qubit in $`X`$. Split the observations into four consecutive quarters of sizes differing by at most one. Guess reset when the product of the four majority signs is positive, using independent fair ties. At normalized trace the signs are independent and fair. A quarter of size $`m`$ has correlation $`\mathbb E|S_m|/m`$ between any one sign and its majority, where $`S_m`$ is the sum. This is asymptotic to $`\sqrt{2/(\pi m)}`$ by the central limit theorem and bounded second moments after normalization.

Only quartets with one site per quarter survive. The diagonal of each $`W`$ in this basis is the product of its signs divided by eight. The sum of middle gaps divided by $`N^5`$ tends to $`4^{-5}`$, from four quarter lengths and mean middle gap $`1/4`$ on the unit interval. Thus the limiting cubic coefficient of this test is

```math
\frac38\cdot\frac18\cdot\frac{64}{\pi^2}\cdot4^{-5}
=\frac{3}{1024\pi^2}.
```

Fix a sufficiently small positive $`T`$. For all sufficiently small $`\kappa`$ the probabilities of declaring reset differ by a positive constant between hypotheses. Repeat on consecutive windows, choosing an independent uniform equatorial axis per window and forgetting the angle. The [block twirl](model-and-blocking.md) makes these decisions independent conditional on the law. Threshold their frequency halfway between the two known probabilities. A constant number of windows depending on the target error suffices by concentration. The frozen-phase comparison supplies the matching lower order. No restart of the process is needed.

[Finite checks](../verification/README.md) · [All overlapping quartets and adaptive limits](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/99d5f3b47e386052e5a1734c18b7d2b86da5a8f5/science/cubic.md)
