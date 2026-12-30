# From quantum information to phase-drift capacity and readout

A sender wants to transmit an unknown quantum state through a phase that drifts between successive carriers. Each individual qubit sees a completely unknown phase, but nearby carriers share enough of that uncertainty to preserve relative information. The question is how efficiently a long train can use those correlations, and whether experiments on a few carriers reveal the resulting communication cost.

The [30-milestone map](milestones.md) connects two educational sources to the [scientific account](../science/README.md). Preskill develops the coding framework. Watrous gives the tools for comparing measurements on a supplied state.

## 1. Two focused readings

For coding, read **John Preskill, *Quantum Information*, Chapter 10, *Quantum Shannon Theory*, updated June 2025**. Use the [official author-hosted PDF](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf). The links below open relevant parts of that version. Page ranges refer to the chapter’s printed numbering.

| Preskill sections | Printed pages | Connection to this project |
|---|---:|---|
| [10.1.1–10.1.2](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf#page=8) | 2–6 | Classical entropy, correlations, and logarithmic segment costs. |
| [10.2.1–10.2.4](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf#page=21) | 15–20 | Entropy inequalities behind pinching, subadditivity, and information processing. |
| [10.6.6](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf#page=56) | 50–51 | Measuring and preparing as a way to recognize the complementary channel’s structure. |
| [10.7.1–10.7.2](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf#page=57) | 51–56 | Coherent information, recoverability, and capacity converses. |
| [10.7.3](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf#page=62) | 56–58 | Degradability and additivity for the finite channels used here. |
| [10.9.4](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf#page=81) | 75–76 | The unassisted coding step after independent blocks have been obtained. |

For readout, use **John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018**. In the author’s manuscript, read §2.3 for measurements, §3.1 for binary state discrimination and §3.2 for fidelity. The four-slot calculation below uses all three ideas when extended to a train.

These readings provide the information-theoretic framework. The phase-process identities, Gaussian environment estimate, Brownian-bridge converse, reset renewal argument, finite-block capacity certificate and weak-train readout bounds are supplied by this repository. The [primary research references](../references/related-work.md) document their separate mathematical ingredients and antecedents.

## 2. Translate notation and resources

| In the reading | In this repository | Meaning to preserve |
|---|---|---|
| Quantum entropy written as $H$ | Quantum entropy $S$; classical entropy $H$ | All are in bits. Binary entropy is $h_2$. |
| Reference $R$, input $A$, output $B$, environment $E$ | The same system roles | A reference tests preservation of entanglement; it is not preshared assistance. |
| Input-dependent coherent information | $I_c(\rho,\mathcal M)=S(\mathcal M(\rho))-S(\mathcal M^c(\rho))$ | The sign is receiver entropy minus environment entropy. |
| Optimized coherent information $Q_1(\mathcal M)$ | $J(\mathcal M)=\max_\rho I_c(\rho,\mathcal M)$ | An optimization for a finite channel; its operational use still requires a coding argument. |
| Repeated independent uses of one channel | $b$ independent uses of an $n$-carrier block channel | Each block costs $n$ physical slots, so block rates must be divided by $n$. |

For two states $\rho,\sigma$, write $D=\lVert \rho-\sigma\rVert_1/2$ for trace distance and $F=\lVert \sqrt\rho\sqrt\sigma\rVert_1$ for root fidelity. Equal priors give optimal success $(1+D)/2$, and $D\le\sqrt{1-F^2}$. Keep the square in the last expression when comparing products of qubits.

The temporal notation is specific to the project. Carrier $j$ acquires phase $\theta_j$, and the increments $\xi_j$ are independent. The phases themselves are correlated because each contains earlier increments. Brownian increments have variance $\kappa$; resets occur with probability $p$ per transition. These are different parameters from any similarly named example in the source.

The [operational definition](../science/model-and-blocking.md#2-operational-entanglement-transmission-capacity) permits arbitrary collective CPTP encoders and decoders, including local ancillas and discarded local systems. Every transmitted qubit counts, including a pilot or dummy. The parties know the noise law but receive neither its phase trajectory nor a reset record. A mathematical environment used to prove a bound is not an additional communication resource.

## 3. A complete two-carrier example

Encode one logical qubit in the weight-one subspace:

```math
|0\rangle_L=|01\rangle,\qquad
|1\rangle_L=|10\rangle.
```

For an input $\alpha|0\rangle+\beta|1\rangle$, prepare an ancillary qubit in $|1\rangle$ and apply a controlled-NOT from the input to the ancilla. This produces $\alpha|01\rangle+\beta|10\rangle$. Transmit both carriers in consecutive slots. Their state, for a particular phase realization, becomes

```math
\alpha e^{i\theta_2}|01\rangle
+\beta e^{i\theta_1}|10\rangle
=e^{i\theta_1}
\left(\alpha e^{i\xi_2}|01\rangle+\beta|10\rangle\right).
```

The unknown common phase appears only as a global factor. The relative phase is the single increment $\xi_2$. At the receiver, applying the same controlled-NOT decodes the first qubit and returns the second to $|1\rangle$, which can be discarded.

For both noise laws considered here, $\lambda:=\mathbb E e^{i\xi_2}$ is real. Averaging and decoding therefore give

```math
\rho_L^{\mathrm{out}}=
\begin{pmatrix}
|\alpha|^2&\lambda\alpha\beta^*\\
\lambda\alpha^*\beta&|\beta|^2
\end{pmatrix},
\qquad
\lambda_{\mathrm B}=e^{-\kappa/2},\quad
\lambda_{\mathrm R}=1-p.
```

Equivalently, this logical channel applies $Z$ with probability $\eta=(1-\lambda)/2$ and the identity with probability $1-\eta$. Its entanglement fidelity is $(1+\lambda)/2$: sending half of a maximally entangled pair preserves the pair in the identity branch, while the $Z$ branch produces an orthogonal Bell state. This calculation includes reference-entangled inputs.

A directly observable check prepares the logical plus state $(|01\rangle+|10\rangle)/\sqrt2$. Measuring the decoded qubit in the $X$ basis gives probabilities $(1+\lambda)/2$ and $(1-\lambda)/2$. Both carriers were used once and counted. The logical preparation and measurement are invariant under a common phase rotation.

At zero increment noise, the encoding transmits one qubit perfectly through two slots. At positive noise, the unknown increment still dephases it. This example explains how correlations preserve quantum information and why matching $p=1-e^{-\kappa/2}$ makes the two models look identical to this experiment. Its fixed one-qubit-per-pair budget also shows why longer collective encodings are needed to obtain rates approaching one per carrier. The general channel formula is derived in [model Section 3](../science/model-and-blocking.md#3-exact-matrix-elements-of-the-correlated-channel).

## 4. From a correlated train to independent coding blocks

The single-carrier channel completely removes off-diagonal matrix elements. Taking its tensor powers would discard the temporal correlations that made the two-carrier example work. The relevant finite object is the entire $n$-carrier channel $\mathcal N_n$.

Before transmission, independently twirl the total charge in each block. This operation preserves coherence within each weight sector and removes coherence between different sectors. The sender can implement it using $n+1$ equally spaced phase choices and then forget the choice. The [exact factorization](../science/model-and-blocking.md#5-exact-factorization-over-coding-blocks) is

```math
\mathcal N_{bn}\circ\mathcal T_n^{\otimes b}
=\mathcal N_n^{\otimes b}.
```

The reason is visible in the matrix elements. A surviving element has zero total ket-minus-bra charge in every block. Its suffix charge at a boundary is consequently zero, so increments outside a block cannot couple its surviving coherence to another block. Independence of the increments then factors the multiplier exactly. This holds even when the input is entangled across blocks.

This identity is the bridge to Preskill’s independent-channel coding framework. At fixed noise and fixed block size $n$, an ordinary outer code uses the block channel $b$ times. Its coherent-information rate per block becomes a rate per physical carrier after division by $n$. The twirl is part of the allowed encoder; the physical phase process continues throughout the train.

Keep the limits in this order: fix the noise and $n$, let the outer code length $b$ grow, then optimize over $n$. Only after defining capacity in this way is the weak-noise behavior studied. [Model Section 6](../science/model-and-blocking.md#6-consequence-for-coding) also handles a final incomplete block while counting every slot.

## 5. The Brownian law needs two different arguments

### Achievability: bound the environment entropy

For generalized dephasing, an isometry can be written as

```math
V|x\rangle=|x\rangle_B|e_x\rangle_E.
```

The overlaps of the environment vectors equal the channel’s coherence multipliers. The vectors need not be orthogonal, so their mixture’s quantum entropy matters; the entropy of a classical list of phase histories cannot simply replace it.

For the uniform input $\tau_n=I/2^n$, the receiver output is again $\tau_n$. Hence

```math
I_c(\tau_n,\mathcal N_n)
=n-S(\rho_{E,n}),
\qquad
\rho_{E,n}=2^{-n}\sum_x|e_x\rangle\langle e_x|.
```

An upper bound on $S(\rho_{E,n})$ therefore produces a lower bound on an achievable communication rate, through exact blocking. Choosing this input proves achievability without assuming that it maximizes coherent information.

The Brownian proof constructs the correct overlaps using a charge register and oscillator coherent states. Those oscillators exist only in the mathematical dilation. Their covariance reduces the entropy estimate to a matrix with entries $K_{ij}=\min(i,j)$. A Gaussian state with that covariance supplies an entropy upper bound. The covariance spectrum and a controlled limiting integral give an upper bound of order $\sqrt\kappa$ on the environment entropy per carrier. Follow [Brownian Section 3](../science/brownian-capacity.md#3-achievability-from-complementary-entropy) for the normalization, spectral calculation, and treatment of the integral’s endpoint.

### Converse: control every input and every encoder

An achievable rate leaves open the possibility of a better encoding. The converse starts with a cleaner channel consisting of independent Brownian bridges, noiseless endpoint carriers, and a noiseless remainder. Additional correlated phase rotations reconstruct the actual train. Every code for the actual train can therefore be run on this cleaner channel by including those rotations in its decoder. The [degradation construction](../science/brownian-capacity.md#41-exact-degradation-to-a-product-of-bridge-channels) accounts for each endpoint carrier exactly once.

A bridge with endpoint spacing $L$ has an accumulated quadratic phase difference whose mean is $\kappa(L^2-1)/12$ for the uniform comparison ensemble. Taking $L$ proportional to $\kappa^{-1/2}$ makes this quantity of constant order. For generalized dephasing, [output pinching reduces the coherent-information optimization](../science/brownian-capacity.md#21-generalized-dephasing-its-complement-and-diagonal-inputs) to arbitrary diagonal input distributions, without assuming uniformity. The proof first obtains a fixed environment-purity gap at the chosen bridge scale, then covers all those distributions:

- An input distribution with a substantial entropy deficit has already lost coherent information through that deficit.
- A distribution with little entropy deficit is close enough to uniform for the environment-purity gap to persist.

Thus every bridge loses a fixed positive amount of optimized coherent information. Degradability makes the optimized quantity additive over the independent bridge factors, including inputs entangled across them. There are order $N/L$ such factors in $N$ slots, giving a deficit per carrier of order $1/L=\sqrt\kappa$.

The final step is the [finite-code inequality for arbitrary CPTP encoders](../science/brownian-capacity.md#23-a-finite-code-bound-for-arbitrary-cptp-encoders). It handles mixed encoded reference–carrier states and converts the channel bound into a constraint on entanglement fidelity. Together, the two directions establish the exponent in [Theorem B1](../science/brownian-capacity.md#1-main-theorem-and-explicit-bounds). The achievable coefficient $\pi/(4\ln2)$ does not determine an optimal leading coefficient; the theorem does not assert that the normalized deficit has a limit.

## 6. Why resets have a different cost

Between uniform resets, every carrier in a segment sees the same phase. On a segment of length $\ell$, that phase separates total-weight sectors while preserving each sector internally. The largest sector has dimension

```math
\binom{\ell}{\lfloor\ell/2\rfloor},
```

whose logarithm is $\ell-\tfrac12\log_2\ell+O(1)$. A segment can therefore retain almost all of its Hilbert-space dimension, with a logarithmic charge-sector penalty. Resets typically leave segments of length of order $1/p$, at a density of order $p$ per carrier. This identifies the scale $p\log(1/p)$, but the unknown boundaries must still be treated.

For achievability, the complement retains a coherent superposition of reset patterns. Pinching its pattern register increases entropy, giving an upper bound consisting of the pattern entropy and the average segment-weight entropy. The pattern entropy itself is of order $p\log(1/p)$ per carrier. Neither the actual sender nor receiver is handed this record. See [reset Section 3](../science/reset-capacity.md#3-achievability-a-coherent-reset-flag-and-an-entropy-upper-bound).

For the converse, revealing the reset pattern to the receiver defines an easier comparison task. Conditional on that pattern, the charge-sector projectors bound the Schmidt rank of every encoder–channel–decoder branch. This yields the finite-code fidelity bound in [reset Section 4](../science/reset-capacity.md#4-a-finite-length-converse-for-arbitrary-cptp-encoders), with arbitrary CPTP encoding included. The [renewal argument](../science/reset-capacity.md#5-renewal-averages-boundary-segments-and-small-noise-estimates) averages complete geometric segments and controls the last, truncated segment separately.

The upper and lower rate bounds consequently give $1-Q_{\mathrm R}(p)=\Theta(p\log(1/p))$. Their leading logarithmic coefficients differ. The stated fidelity-decay threshold is a proved upper bound on capacity, rather than a known exact strong-converse threshold.

## 7. What a few carriers can identify

Matching the two-carrier example fixes the first phase harmonic. A stronger fact explains the equality of all selected-slot channels through three carriers. A matrix element surviving the unknown common phase must have zero total ket-minus-bra charge. With at most three qubits, every suffix charge of such an element has magnitude at most one. These are exactly the charges where the matched increment characteristic functions agree. Arbitrary integer gaps only raise the same factors to integer powers. The [selected-slot proof](../science/indistinguishability.md#1-exact-equality-for-any-choice-of-at-most-three-slots) therefore establishes channel equality, including passive reference systems.

Four carriers can support a neutral coherence with a larger intermediate charge:

```math
|0011\rangle\langle1100|
\quad\text{has suffix charges}\quad (0,1,2,1).
```

The charge-two factor differs between the models. For consecutive slots the multipliers are $e^{-3\kappa}$ and $e^{-3\kappa/2}$. Preparing the plus superposition of these two strings and measuring in the plus/minus basis exposes that difference. The [four-carrier diagnostic](../science/indistinguishability.md#2-four-carriers-provide-an-explicit-diagnostic) supplies the probabilities and a gate implementation.

The [exact four-carrier optimum](../science/discrimination-and-depth.md#exact-four-carrier-optimum) follows because no other pair of strings produces a distinct multiplier. The two-string superposition has the largest allowed coherence between that pair. For consecutive slots the single-trial advantage decreases with weak noise.

Fixing a target discrimination error changes the question. At depth one the sender can prepare product inputs and the receiver can use singlet tests on early–late pairs. The probability of an observable phase change accumulates across the pairs, yielding a carrier count of order $\kappa^{-1/2}$. At higher depth the sender can prepare balanced superpositions whose different time distributions of excitations amplify gradual drift. The [fixed-error law](../science/discrimination-and-depth.md#fixed-error-resource-law) gives order $\max\left(\kappa^{-1/3},(\kappa d)^{-1/2}\right)$ at depth $d$, including the unrestricted scale $\kappa^{-1/3}$. The [lower bounds](../science/discrimination-and-depth.md#lower-bounds) compare each hypothesis with the same common-phase channel. The [probe constructions](../science/discrimination-and-depth.md#attaining-the-law) use no shared global phase reference.

### What changes when the source supplies the qubits?

Each slot now supplies $[I+\sqrt\kappa(X\cos\theta+Y\sin\theta)]/2$. There is no input choice or retained reference. Let $\Delta$ be the reset multiplier minus the Brownian multiplier on $|0011\rangle\langle1100|$. On four consecutive slots, $\Delta=e^{-3\kappa/2}-e^{-3\kappa}$. The four off-diagonal factors in the supplied product contribute $(\sqrt\kappa/2)^4=\kappa^2/16$. The difference of the averaged states therefore has eigenvalues $\pm\kappa^2\Delta/16$ and fourteen zeros. The optimal success is

```math
P_{\rm four}=\frac12+\frac{\kappa^2\Delta}{32}.
```

For a longer train, compare each trajectory to one that holds a single phase fixed. Two equatorial qubits separated by angle $u$ have $F^2=1-\kappa\sin^2(u/2)$. Multiplied across slots, this gives an upper bound on trace distance after averaging. With $N=\lfloor T/\kappa\rfloor$, using the first phase gives success at most $1/2+T/\sqrt8$. Using a middle phase shortens the total lag and gives $1/2+T/4$.

Why is the actual advantage smaller for short windows? Every contribution through three sites cancels. In the difference of the averaged states, scaled by $2^N$, the leading term sums the four-site coherences over **all** $i\lt j\lt k\lt\ell$ with coefficient $3\kappa^3(k-j)/2$. The normalized trace $2^{-N}\mathrm{Tr}$ makes different site patterns orthogonal. This gives a cubic scale and a remainder of order $T^4$ in root mean square.

First take $\kappa\downarrow0$ at fixed $T$, then $T\downarrow0$. The [weak-train proof](../science/weak-train.md) bounds the joint excess over guessing divided by $T^3$ from below by $1/(128\pi)$ in the lower limit. For immediate adaptive measurements with only classical memory, the upper limit is at most $1/(128\sqrt{10})$. Since $\pi\lt\sqrt{10}$, these bounds separate the receivers even without knowing either optimum. Both still need order $\kappa^{-1}$ slots at fixed error. Independently rotating the measurement axes in disjoint windows makes their statistics depend only on internal increments. This permits repetition on one continuous train.

### Growing the number of matched carriers

For $m$ qubit carriers, a neutral ket-minus-bra difference is made of equally many $+1$ and $-1$ entries, with the remaining entries zero. A suffix charge can therefore have magnitude at most $\lfloor m/2\rfloor$. If two increment laws have the same harmonics of magnitudes $0$ through $r$ for each time gap, every matrix unit has the same multiplier through $2r+1$ selected carriers. Equality of the resulting channels also covers passive reference systems.

The [pair with smooth increment densities](../science/growing-diagnostics.md#2-matching-the-increment-harmonics) uses a signed finite-grid identity. Splitting the positive and negative coefficients into separate jump laws makes both increment processes physical. Adding a small independent Gaussian variance to both laws gives smooth transition densities and preserves their harmonic equality at arbitrary positive real gaps. The first unequal harmonic in this construction is $r+1$. The coherence between $0^{r+1}1^{r+1}$ and $1^{r+1}0^{r+1}$ on $2r+2$ selected carriers reaches that charge once, while all other factors are common and nonzero. This gives an explicit first distinguishing experiment. [First differing carrier count](../science/growing-diagnostics.md#3-the-first-differing-carrier-count)

At unit cadence, the process with an additional Brownian component of variance $\kappa$ per step loses capacity of order $\sqrt{\kappa}$ in the separation regime. For the jump-dominated process, small net-jump entropy bounds the deficit by order $\kappa r^2\log_2(e/(\kappa r^2))$ plus the order $\kappa^2$ cost of Gaussian smoothing. The deficit ratio diverges for $r=o(\kappa^{-1/4}/\sqrt{\log_2(1/\kappa)})$, so the number of carriers on which the two laws match can grow as the noise weakens. The first differing carrier count marks the point where a test can have nonzero advantage. Reliable testing of this pair at fixed error would require its own carrier estimate. [Capacity deficit bounds](../science/growing-diagnostics.md#4-bounding-the-capacity-deficits)

### Certifying capacity with a consecutive block

Let $\mathcal N_n$ be the consecutive $n$-carrier channel and $J(\mathcal N_n)$ its optimized coherent information, written $a_n$ in the proof. Exact charge twirling turns consecutive coding blocks into independent copies of $\mathcal N_n$, which makes $J(\mathcal N_n)/n$ achievable. For the upper bound, the corresponding output twirl uses one classical phase key with $n+1$ possible values per block. Each keyed rotation is reversible given that key. Discarding it reduces coherent information by at most its entropy, $\log_2(n+1)$ bits per block. Additivity for the independent dephasing blocks and the finite-code converse give

```math
\frac{J(\mathcal N_n)}{n}
\le Q\le
\frac{J(\mathcal N_n)+\log_2(n+1)}{n}.
```

The resulting interval certifies an absolute error of at most $\log_2(n+1)/n$ in logical qubits per carrier. The deficit $1-Q$ can be much smaller than that error. Identical small-block channels yield identical certificates at that block size, even when their deficits are far apart in relative terms. [Finite-block capacity certificate](../science/growing-diagnostics.md#5-an-absolute-capacity-certificate-from-a-finite-channel)

### From carrier channels to timestamped links

For the smooth pair at $r=1$, replace the chosen qubit input with the clean entangled source. After a local bit flip, the raw state is the Choi state of the same selected-carrier phase channel. The first harmonic determines every state through three heralds. The same two strings that identify charge two on four carrier slots now give a test by local projection and a comparison of logical measurement outcomes. [Matched phase laws for timestamped entanglement](../science/timestamped-entanglement.md)

In the communication problem, the sender chooses the input and capacity counts logical qubits per transmitted qubit. In the Poisson source problem, the raw states are supplied and the parties distill ebits per unit time. For clean raw links the block has a uniform local marginal, so its hashing yield is the click count minus the joint entropy. Brownian bridges and rare jump parities give different entropy losses per unit time, even though the small timestamped blocks agree. [Poisson distillation proof](https://github.com/GoGoKo699/Quantum-Timestamped-Entanglement/blob/main/science/matched-phase-diagnostics.md)

### From phase averaging to a unit of energy

In [Watrous's manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), Theorem 5.24 in §5.2.2 bounds joint entropy by the sum of marginal entropies. Proposition 7.1 in §7.1 identifies the permutation average as the symmetric projector. These tools apply at different steps. A symmetric block can be compressed into vacuum and single excitations. The entropy of an entire phase mixture limits how many excitations any compression can remove.

For a two-step bridge of variance κ per step, the single interior phase has variance κ/2. Its coherence relative to the diagonal is $e^{-\kappa/4}$ and its eigenvalues are $(1\pm e^{-\kappa/4})/2$. The smaller eigenvalue is the least possible excitation for this isolated spin. In a long train the entropy bound applies after every global rotation as well. The [bridge modes](../science/pure-train.md) convert it to a bound per site. The phase at either endpoint remains hidden. At the work stage there is no encoder or receiver with fresh memory.

## 8. A connected reading path

Use the [milestone map](milestones.md) to connect the local objects of phase rotations, charge sectors, entropy, and channel complements to the full result. The narrative then passes through exact blocking, the two Brownian bounds, reset segments, and the channel comparison. The [science overview](../science/README.md) gives a shorter route directly to the authoritative arguments.

The final synthesis uses the same carrier interface to identify a noise law and estimate its communication cost. The Brownian/reset pair separates three questions. When does a coherence first differ? How much can a chosen input amplify it? When the source fixes the input, how much can a joint receiver gain? The smooth pair shows that the selected-channel agreement can grow. The finite-block certificate explains what a fully characterized consecutive block still determines about the rate.

The [verification guide](../verification/README.md) identifies the finite calculations that check the channel formulas and entropy estimates. Those calculations help expose algebraic mistakes at the tested sizes. The linked analytical arguments establish the universal statements.
