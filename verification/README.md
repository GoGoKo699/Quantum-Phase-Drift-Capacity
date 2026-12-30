# Finite verification

[check_phase_drift.py](check_phase_drift.py) checks finite instances of the channel identities, covariance decompositions, entropy bounds, and discrimination formulas. The deterministic calculations enumerate small bit-string and reset-pattern spaces, diagonalize matrices, evaluate Gaussian moments, and perform one-dimensional quadrature.

The recorded reference run passed **118 cases**. Full parameters, numerical outputs, tolerances, and software versions are in [expected-results.json](expected-results.json).

## Reproduce the calculations

From the repository root, install the dependencies and run:

~~~bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check_phase_drift.py
~~~

The default command prints a JSON summary and writes no results file. To save every checked case:

~~~bash
python3 verification/check_phase_drift.py --output verification/results.json
~~~

The output path is optional and relative to the current working directory. The script can also be invoked by its absolute path from another directory; it contains no fixed workspace paths. Importing the module does not run the diagnostics or write files.

A failed check raises an explicit exception and returns a nonzero process exit status. Checks remain active when Python optimization is enabled; they do not use Python's removable assertion statements.

### Requirements and recorded environment

[requirements.txt](requirements.txt) specifies NumPy **≥1.24** and SciPy **≥1.10**. The reference output was produced with:

| Component | Version |
|---|---|
| Python | 3.12.14 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |

The dependency ranges are not an exact environment lock. Other compatible installations may produce slightly different final floating-point digits. The script checks the analytical identities and inequalities against explicit tolerances; it does not require a byte-for-byte match with the reference JSON.

## Coverage and parameter sets

Here $n$ is the number of qubit carriers, $\kappa$ is the Brownian increment variance, $L$ is the endpoint spacing in the bridge construction, and $p$ is the reset probability. When the two models are compared at a common $\kappa$, the reset parameter is $p=1-e^{-\kappa/2}$.

| Diagnostic | Cases | Tested parameters | Checked statement |
|---|---:|---|---|
| Channels on at most three selected slots | 9 | $n=1,2,3$; $\kappa=0.001,0.1,0.7$. Integer gap lists are respectively empty, $(2)$, and $(2,3)$. | Every entry of the Brownian and matched-reset Schur matrices agrees. |
| Independent block twirling | 6 | Both models; block sizes $(1,2),(2,2),(2,3)$; $\kappa=0.17$. | Applying separate charge twirls to the joint channel gives the tensor product of standalone block channels. |
| Gaussian entropy upper bound | 12 | $n=2,3,4,6$; $\kappa=0.01,0.1,0.5$. | The uniform-input complementary entropy, obtained from the normalized Gram matrix, is bounded by the binomial weight entropy plus the Gaussian covariance bound. |
| Bridge moments and purity | 4 | $L=2,3,4,6$; $\kappa=1/(L^2-1)$. | Direct bit-string enumeration verifies the mean quadratic form, its second-moment bound, and the resulting purity gap. |
| Four-slot witness | 1 | Four consecutive slots; $\kappa=0.2$. | The $\lvert0011\rangle\langle1100\rvert$ multipliers equal $e^{-3\kappa}$ and $e^{-3\kappa/2}$, respectively. |
| Exact four-slot optimum | 4 | Consecutive and gapped slots at four noise strengths, with three choices of branch weights and passive reference per case. | The full channel difference has only the predicted conjugate pair of entries. Trace norms match the closed formula for balanced and unbalanced probes. |
| Interleaved group phase moments | 5 | Between three and seven groups and up to 40 carriers. | Direct clock covariance and suffix charges give the same Gaussian phase covariance. Exact first and second count moments meet the bounds for balanced cats and product-state singlet readouts. |
| Private-reference overlap | 3 | Fixed trajectories on three group partitions with entangled private references. | The overlap with a common rotation obeys the summed group-variance bound. |
| Entanglement-depth schedule | 15 | Three noise strengths crossed with five depths, including depth one and depth beyond the saturation scale. | Rounding preserves the preparation depth, the phase-count scale, and the claimed carrier-count order. |
| Entropy integral | 1 | Quadrature over $u\in(0,\infty)$. | The integral in the achievable coefficient agrees with $\pi^2/(4\ln2)$. |
| Brownian covariance degradation | 4 | $(n,L,\kappa)=(2,2,0.03),(5,2,0.2),(6,3,0.5),(7,3,0.07)$. | Independent bridge and interpolation/tail covariances reconstruct the original covariance, and their channel composition reproduces the original Schur matrix. |
| Reset-pattern enumeration and pinching | 4 | $(n,p)=(1,0.1),(2,0.05),(4,0.2),(5,0.6)$. | Explicit segment-twirl mixtures agree with the increment formula; coherent environment vectors have the correct Gram matrix; pinching the reset flag gives the stated entropy upper bound. |
| Periodic stencil and jump laws | 18 | $r=1,2,3,8,32,128$ and $\kappa r^2=0.001,0.06,0.25$, at gaps $0.25,1,2.75$. | The stencil has the required spectrum and variation. The two jump and endpoint laws are normalized and nonnegative to tolerance, satisfy the endpoint entropy bound and match the smoothed harmonics through order $r$. |
| Growing selected-slot match | 18 | $r=1,2,3$ and $\kappa=0.001,0.015$, with three gap lists per pair. | The full $(2r+1)$-carrier Schur matrices agree on consecutive slots, on irregular integer gaps and on irregular real gaps. |
| First growing diagnostic | 6 | $r=1,2,3$ and $\kappa=0.001,0.015$. | At $2r+2$ consecutive carriers the channel difference has precisely the predicted conjugate pair of entries to tolerance, with the positive coherence difference given by the formula. |
| Separate charge twirls for the growing family | 8 | Both increment laws with $r=2$ and $\kappa=0.015$, four block partitions and irregular real gaps. | Applying separate charge twirls to the joint channel gives the product of standalone block channels. |
| **Total** | **118** | | |

The largest matched matrix is $128\times128$, at $n=7$. The largest first-distinguishing matrix is $256\times256$, at $n=8$. The reset checks enumerate $1,2,8,$ and $16$ reset patterns, respectively, for **27 patterns in total**. Their explicitly constructed environment dimensions are $2,7,82,$ and $280$.

The degradation cases include both complete block tilings and a one-slot tail. The tail is noiseless in the enhanced bridge channel and acquires its original correlated phase in the postprocessing. The reset-environment calculation retains coherence between reset records before pinching, rather than assuming that the complementary state is initially block diagonal.

## Reference numerical results

These values summarize the full output in [expected-results.json](expected-results.json).

| Quantity | Recorded value |
|---|---:|
| Largest difference in the nine selected-slot comparisons | $0$ |
| Largest difference in the six block-factorization comparisons | $0$ |
| Largest Brownian covariance reconstruction residual | $2.220446049250313\times10^{-16}$ |
| Largest bridge/postprocessing cross covariance | $5.551115123125783\times10^{-17}$ |
| Largest Brownian channel-composition residual | $2.220446049250313\times10^{-16}$ |
| Largest reset enumeration/Schur residual | $2.220446049250313\times10^{-16}$ |
| Largest reset pinching entropy-formula residual | $8.881784197001252\times10^{-16}$ |
| Largest four-slot trace-norm residual | $1.1102230246251565\times10^{-16}$ |
| Largest group phase covariance residual | $1.1102230246251565\times10^{-16}$ |
| Largest relative stencil spectrum residual | $1.1891800079878498\times10^{-16}$ |
| Largest matched-harmonic residual | $1.1102230246251565\times10^{-16}$ |
| Largest growing selected-slot equality residual | $1.1102230246251565\times10^{-16}$ |
| Largest first growing witness formula residual | $1.1102230246251565\times10^{-16}$ |
| Largest growing-family block factorization residual | $1.1102230246251565\times10^{-16}$ |

The algebra tolerance is $10^{-12}$, the entropy tolerance is $10^{-10}$, and the integral comparison tolerance is $10^{-6}$. Numerical positivity checks permit eigenvalues down to $-10^{-12}$, accommodating roundoff at singular matrices. A recorded zero is a floating-point result; the exact identity comes from its proof.

For the four-carrier probe at $\kappa=0.2$, the Brownian and reset coherence multipliers are **0.5488116360940264** and **0.7408182206817179**. Its equal-prior single-trial discrimination success probability is **0.5480016461469228**. The [four-slot proof](../science/discrimination-and-depth.md#exact-four-carrier-optimum) establishes that this probe achieves the optimum.

Writing $g(z)=(z+1)\log_2(z+1)-z\log_2z$, the integral check evaluates

```math
\int_0^\infty
g\!\left(\frac{\sqrt{1+u^{-2}}-1}{2}\right)\,du
=\frac{\pi^2}{4\ln2}.
```

The numerical result is **3.559707331246877**, compared with **3.559707331246876** from the analytical expression. SciPy's estimated quadrature error is $1.1757927964595183\times10^{-10}$; this estimate is not a rigorous error certificate. Dividing the integral by $\pi$ gives **1.1330900354567988**, the coefficient $\pi/(4\ln2)$ in the achievable entropy bound.

## Relationship to the proofs

The authoritative mathematical arguments and operational assumptions are in:

- [Model and exact block reduction](../science/model-and-blocking.md): carrier resources, capacity definition, Schur multipliers, and exact input twirling.
- [Brownian capacity](../science/brownian-capacity.md): the Gaussian entropy bound, analytical integral, bridge degradation, and converse covering arbitrary encoders.
- [Reset capacity](../science/reset-capacity.md): coherent environment pinching, renewal boundary terms, and the finite-length Schmidt-number converse.
- [Selected-slot indistinguishability](../science/indistinguishability.md): equality for arbitrary choices of at most three slots and the explicit four-slot diagnostic.
- [Discrimination and entanglement depth](../science/discrimination-and-depth.md) proves the four-carrier optimum and gives matching fixed-error carrier bounds for each input depth.
- [Growing diagnostic size](../science/growing-diagnostics.md) derives the signed Fourier stencil, exact equality through $2r+1$ selected carriers, the first distinguishing coherence, and the capacity separation.

The finite calculations can expose indexing, normalization, covariance, or entropy-inequality mistakes in the checked cases. They do not establish the universal identities for all train lengths or gaps. In particular, these diagnostics do not numerically test every input distribution or substitute for either channel's coding converse.

No quantum code is simulated, no capacity curve is fitted, and no optimal leading coefficient is inferred. The Gaussian bound can exceed the input entropy for a small block without invalidating the inequality; such a bound need not furnish a positive achievable rate at that block size. The coefficient obtained from the integral belongs to an achievable upper bound on the Brownian deficit, not a claimed exact capacity coefficient.

The capacity theorems first take train length to infinity at fixed positive noise and then study the small-noise limit. The discrimination theorem instead fixes a target error and bounds the train length needed as the noise weakens. Its finite checks exercise the ingredients at selected parameter values. The universal depth law and the arbitrary-receiver lower bounds follow from the analytic proofs.

## Supplied weak qubits

Run `python3 verification/check_weak_train.py` from the root with Python 3.10 or later and NumPy. The [script](check_weak_train.py) constructs the Brownian state from path covariance and enumerates reset patterns independently. It tests six quartet cases and fifteen short trains through eight sites, including common-phase distance bounds and the normalized remainder in [the expansion](../science/weak-train.md). Use `--output` with a filename for details. These finite calculations check the sign, scale and examples. The uniform tail estimate and asymptotic receiver comparison require the proofs.

## Pure equatorial trains and residual energy

Run `python3 verification/check_energy.py` from the repository root with NumPy and SciPy. The [script](check_energy.py) prints five cases as JSON. These checks are separate from the 118 recorded cases above.

For bridge lengths $L=2,3,4,6,8$, the script compares the Gaussian phase average with a coherent-state Gram matrix assembled in sine modes. At $L=2$ and $\kappa=1/4$, the two eigenvalues must agree with $(1\pm e^{-1/16})/2$ to absolute error below $10^{-12}$. It checks the modal covariance, the entropy increase when adding modes and the bridge entropy lower bound for full Brownian trains.

For both laws the script diagonalizes stationary trains of five to eight spins and pairs decreasing probabilities with increasing excitation counts. It checks the purity and binary-entropy bounds to $10^{-10}$ and independently evaluates the fixed-input entropy coefficient by quadrature over $-40\le\ln u\le40$. The finite sorting calculation allows unrestricted unitaries. The large-train limit, Gaussian limit and circuit depth require separate proofs. The fixed-input coefficient does not determine the optimal channel-capacity coefficient.
