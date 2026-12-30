# Related work and attribution

The contribution is the optimal small-noise capacity deficit for a train of two-dimensional carriers under Brownian phase drift, together with a fully mixing reset comparison having identical complete channels on every selected set of at most three slots. The proof combines established coding and entropy tools with an input-uniform bridge converse. The broad ideas of relational encoding, correlated dephasing, and square-root Brownian entropy flow have antecedents identified below.

The comparisons concern the models and statements in the linked versions. They are a targeted literature comparison, not an exhaustive priority certificate. Bibliographic entries are also available in [BibTeX](references.bib).

## Closest physical and capacity precedents

### W

**Entropy flow of a phase-diffusing laser**

H. M. Wiseman, **Entropy Flow of a Laser Beam**, *Optics Letters* **51**, 3977–3979 (2026). [DOI](https://doi.org/10.1364/OL.599036), [arXiv:2512.01230v3](https://arxiv.org/html/2512.01230v3), especially equations (4)–(11).

Wiseman computes the Rényi-2 entropy flow of a prescribed coherent laser beam with Wiener phase diffusion and obtains a square-root dependence on photon flux times linewidth. This is a substantive precursor to the entropy scale here. The uniform-input complementary state of a dephasing channel has the same nonzero spectrum as its output on the uniform superposition, so the Brownian qubit train is a finite-dimensional relative of that fixed ensemble. A fixed-state Rényi-2 calculation supplies neither the von Neumann entropy upper bound needed for an achievable quantum rate nor a converse covering optimized encoders. Those are the two additional steps in [Brownian capacity](../science/brownian-capacity.md). The square-root entropy mechanism itself is not claimed as new.

### DBF

**Generalized dephasing channels with memory**

A. D'Arrigo, G. Benenti, and G. Falci, **Quantum capacity of dephasing channels with memory**, *New Journal of Physics* **9**, 310 (2007). [DOI](https://doi.org/10.1088/1367-2630/9/9/310), [arXiv:quant-ph/0703014v3](https://arxiv.org/pdf/quant-ph/0703014v3).

Section 2 supplies the generalized-dephasing framework, degradability, concavity and diagonal-input reduction. Section 3.2 gives an exact Markov-Pauli capacity; Section 3.3 treats an oscillator-bath model using numerical and protected-subspace bounds. These are inherited capacity tools. They do not supply the small-diffusion, all-code Brownian qubit deficit proved here. The present account includes short proofs of the specific diagonal reduction and product additivity it uses; it does not assume a general memory-channel capacity formula.

### DKB

**Rotational diffusion along a qubit stream**

R. Demkowicz-Dobrzański, P. Kolenderski, and K. Banaszek, **Effects of imperfect noise correlations on decoherence-free subsystems: SU(2) diffusion model**, *Physical Review A* **76**, 022302 (2007). [DOI](https://doi.org/10.1103/PhysRevA.76.022302), [arXiv:quant-ph/0703193v2](https://arxiv.org/html/quant-ph/0703193v2).

This work already models successive qubits undergoing correlated Markov rotations and derives a general finite-train channel representation. Its detailed coding analysis treats three qubits and noncommuting SU(2) noise. It is an important model ancestor. The present consequence is an asymptotic capacity theorem optimized over arbitrarily long codes, plus a matched temporal-process comparison; changing the rotation group alone would not constitute that contribution.

### Z

**Communication without a phase reference**

Q. Zhuang, **Quantum-Enabled Communication without a Phase Reference**, *Physical Review Letters* **126**, 060502 (2021). [DOI](https://doi.org/10.1103/PhysRevLett.126.060502), [arXiv:2010.11974v2](https://arxiv.org/pdf/2010.11974v2).

The channel applies a common unknown phase to a prescribed block of bosonic modes; total-number sectors support communication, with a logarithm-over-block-length reference penalty. This establishes the collective-phase coding context. A Brownian phase changes within every long block, so substituting its first-harmonic correlation time into a constant-phase block formula is unjustified. The reset proof here treats random segment positions, their unobserved pattern, and a finite-code converse under the same qubit carrier budget.

### LW

**Correlated multimode bosonic dephasing**

L. Lami and M. M. Wilde, **Exact solution for the quantum and private capacities of bosonic dephasing channels**, *Nature Photonics* **17**, 525–530 (2023). [DOI](https://doi.org/10.1038/s41566-023-01190-4), [arXiv:2205.05736v2](https://arxiv.org/html/2205.05736v2), Supplement III.3, Theorem S10.

Theorem S10 genuinely includes arbitrary correlated multimode phase densities. Its exact capacity formula uses unrestricted local Fock dimension; its attaining argument takes every local cutoff to infinity. For the stationary Gaussian-increment law, the unconstrained rate grows logarithmically as the increment noise vanishes. Restricting every carrier to the two levels $0,1$ leaves that upper bound too weak to determine a deficit below one qubit per slot. The present result addresses that fixed local dimension. The source must not be characterized as memoryless or single-mode only.

### PV

**Entropy-rate capacity formulas**

M. B. Plenio and S. Virmani, **Spin chains and channels with memory**, *Physical Review Letters* **99**, 120504 (2007). [DOI](https://doi.org/10.1103/PhysRevLett.99.120504), [arXiv:quant-ph/0702059v3](https://arxiv.org/html/quant-ph/0702059v3).

This work connects correlated channel capacity to environmental entropy rates and many-body models. Its exact phase-error formula uses orthogonal discrete phase unitaries; general random unitaries yield bounds. The continuously distributed qubit phase rotations here are nonorthogonal. Their classical differential entropy cannot simply be inserted into an orthogonal-error capacity formula. The quantum environment entropy and the input-optimized converse must be controlled separately.

### BPM

**Related single-oscillator recovery benchmark**

R. Lin, **Bosonic Phase Memory**, scientific repository, inspected at [aa346e09df1d52381a77ae08ac3677fda8c64b8b](https://github.com/GoGoKo699/Bosonic-Phase-Memory/tree/aa346e09df1d52381a77ae08ac3677fda8c64b8b), particularly its [noise-law comparison](https://github.com/GoGoKo699/Bosonic-Phase-Memory/blob/aa346e09df1d52381a77ae08ac3677fda8c64b8b/science/05-noise-laws-and-architecture.md).

That benchmark concerns one-interval minimax recovery of a fixed logical register from a single oscillator. It already compares noise laws with identical first-harmonic decay and different optimal performance. That broad diagnostic insufficiency is inherited. Here the carrier space is a train of separate qubits with correlated phase coordinates, and the task is asymptotic quantum communication. The new comparison matches complete channels through three selected slots and proves a parametric separation of optimal redundancy, rather than only matching a Ramsey observable.

## Foundational tools used in the proofs

### D

**Ordinary quantum coding**

I. Devetak, **The private classical capacity and quantum capacity of a quantum channel**, *IEEE Transactions on Information Theory* **51**, 44–55 (2005). [DOI](https://doi.org/10.1109/TIT.2004.839515), [arXiv:quant-ph/0304127v6](https://arxiv.org/pdf/quant-ph/0304127v6), Theorem 5 and Proposition 7.

Coherent-information achievability and the equivalence of standard quantum transmission tasks are used only after the exact finite-block factorization. No free bath reset or general forgetful-channel theorem is assumed.

### WGC

**Gaussian maximum entropy**

M. M. Wolf, G. Giedke, and J. I. Cirac, **Extremality of Gaussian quantum states**, *Physical Review Letters* **96**, 080502 (2006). [DOI](https://doi.org/10.1103/PhysRevLett.96.080502), [arXiv:quant-ph/0509154](https://arxiv.org/pdf/quant-ph/0509154).

The maximum von Neumann entropy at fixed covariance bounds the finite-mode mathematical environment. The normalization, covariance eigenvalues and small-noise integral are derived in the Brownian proof.

### HW

**Gaussian entropy from covariance**

A. S. Holevo and R. F. Werner, **Evaluating capacities of bosonic Gaussian channels**, *Physical Review A* **63**, 032312 (2001). [DOI](https://doi.org/10.1103/PhysRevA.63.032312), [arXiv:quant-ph/9912067](https://arxiv.org/pdf/quant-ph/9912067), Section III.C.

The symplectic-eigenvalue entropy formula supplies standard Gaussian-state background. No bosonic communication resource or bosonic capacity theorem is transferred to the qubit carriers.

### S

**Entanglement fidelity and entropy**

B. Schumacher, **Sending entanglement through noisy quantum channels**, *Physical Review A* **54**, 2614–2628 (1996). [DOI](https://doi.org/10.1103/PhysRevA.54.2614), [arXiv:quant-ph/9604023](https://arxiv.org/pdf/quant-ph/9604023).

This is the primary context for entanglement fidelity and the quantum-Fano relation. The finite-dimensional entropy inequality required by the Brownian converse is proved directly in that account.

### TH

**Schmidt-number and singlet-fraction bounds**

B. M. Terhal and P. Horodecki, **Schmidt number for density matrices**, *Physical Review A* **61**, 040301(R) (2000). [DOI](https://doi.org/10.1103/PhysRevA.61.040301), [arXiv:quant-ph/9911117v4](https://arxiv.org/html/quant-ph/9911117v4), Proposition 1 and Lemma 1.

Local operations cannot increase Schmidt number, and overlap with an $M$-dimensional maximally entangled state is at most Schmidt number divided by $M$. The reset converse combines these standard facts with explicit segment charge-sector ranks; it includes a direct proof of the overlap bound.

### BRS

**Reference frames and relational encoding**

S. D. Bartlett, T. Rudolph, and R. W. Spekkens, **Reference frames, superselection rules, and quantum information**, *Reviews of Modern Physics* **79**, 555–609 (2007). [DOI](https://doi.org/10.1103/RevModPhys.79.555), [arXiv:quant-ph/0610030v3](https://arxiv.org/html/quant-ph/0610030v3), Sections II and III.A.

This review explains phase twirling, charge sectors and communication without a shared reference frame. Those concepts are background for the present temporal noise problem. All finite-sector identities needed by the reset proof are derived in the repository.

## Discriminating the noise process

The [fixed-error resource law](../science/discrimination-and-depth.md) uses binary channel discrimination and Gaussian phase moments. It asks how many one-pass qubit carriers are needed when the two processes agree exactly on all three-carrier channels, and how the answer depends on input entanglement depth.

- **Noise spectroscopy.** L. M. Norris, G. A. Paz-Silva and L. Viola, *Qubit Noise Spectroscopy for Non-Gaussian Dephasing Environments*, [Phys. Rev. Lett. 116, 150503 (2016)](https://doi.org/10.1103/PhysRevLett.116.150503). Their frequency-comb procedure reconstructs higher-order spectra using repeated controls on a probe. Here the carriers make one pass at prescribed slots and the endpoint is a fixed-error decision.
- **Dephasing channel discrimination.** M. Rexiti, L. Memarzadeh and S. Mancini, *Discrimination of dephasing channels*, [J. Phys. A 55, 245301 (2022)](https://doi.org/10.1088/1751-8121/ac6d2c), [arXiv:2201.00388](https://arxiv.org/abs/2201.00388). Their low-dimensional optimization includes the role of a passive ancilla. The entanglement resource here is across the transmitted slots in a growing train. The four-slot problem reduces to a single pair of Schur entries, giving a separate exact upper bound even with a passive reference.
- **Bosonic dephasing discrimination.** Z. Huang, L. Lami and M. M. Wilde, *Exact Quantum Sensing Limits for Bosonic Dephasing Channels*, [PRX Quantum 5, 020354 (2024)](https://doi.org/10.1103/PRXQuantum.5.020354), Section VI. Their environment-seizing limit recovers phase draws by increasing bosonic energy or support. In the fixed-qubit train, a single slot has only two levels and its output alone has no information about these matched laws.
- **Estimation under correlated noise.** S. Ghosh, A. Kobus, S. Kurdziałek and R. Demkowicz-Dobrzański, *Optimal phase estimation in the presence of correlated dephasing*, [Quantum 10, 2251 (2026)](https://doi.org/10.22331/q-2026-10-28-2251). Their task estimates a mean phase under a specified correlated dephasing law. The present discriminator selects between two known stochastic laws with identical low-slot channels.

The exact single-pair trace-norm calculation uses the standard binary state discrimination formula. The fixed-error scaling follows from the common-phase channel comparison and the explicit timed probe groups. These distinctions are a targeted comparison of models and results.

## Inferring capacity from selected carriers

The [growing-window theorem](../science/growing-diagnostics.md) extends the fixed three-carrier equality to an arbitrary prescribed odd window. The limit concerns complete reduced channels on each chosen set of slots. Measurements that retain joint data across a larger set can access additional harmonics.

- **Periodic differentiation.** L. N. Trefethen, *Spectral Methods in MATLAB*, [Chapter 3](https://doi.org/10.1137/1.9780898719598.ch3), gives the signed second-differentiation stencil on an even periodic grid. Splitting that stencil into two positive jump measures and adding Brownian diffusion realizes the exact Fourier agreement with physical phase processes. The capacity comparison then uses the Brownian bounds proved in this repository.
- **Capacity estimation with correlated errors.** C. Pfister, M. A. Rol, A. Mantri, M. Tomamichel and S. Wehner, *Capacity estimation and verification of quantum channels with arbitrarily correlated errors*, [Nature Communications 9, 27 (2018)](https://doi.org/10.1038/s41467-017-00961-2), use data pooled across a train to bound one-shot capacity. The growing-window theorem asks what the collection of complete channels on bounded-size selected sets determines about the asymptotic capacity deficit.
- **Coding for memory channels.** D. Kretschmann and R. F. Werner, *Quantum channels with memory*, [Phys. Rev. A 72, 062323 (2005)](https://doi.org/10.1103/PhysRevA.72.062323), give general coding results for forgetful channels. In the independent-increment phase train, exact charge twirls yield product blocks. A classical phase key bounds the coherent information lost in that factorization and gives an explicit finite-block absolute capacity interval.
- **Local carrier dimension.** Lami and Wilde's [multimode result](#lw) and Huang, Lami and Wilde's bosonic sensing result above allow access to local Fock levels beyond the qubit subspace. The charge ceiling for one-pass qubit carriers sets the exact range of harmonics in the growing-window construction.

## Prescribed weak qubits

[Quantum Phase Noise Readout](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/24592c97943908216cfb32895590dfad21e68069/science/model.md) studies fixed step laws and visibility tending to zero. Its chronological [effect bound](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/24592c97943908216cfb32895590dfad21e68069/science/converse.md) also applies to the leading score in a short train. The fixed-law limiting likelihood argument requires uniform mixing unavailable here. The [weak-train calculation](../science/weak-train.md) adapts this project's charge formula and frozen-phase comparison to prescribed states. The [receiver proof](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/99d5f3b47e386052e5a1734c18b7d2b86da5a8f5/science/cubic.md) establishes the cubic separation.

## Reading for discrimination and coding

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, §§2.3, 3.1 and 3.2. The measurement rules, binary discrimination theorem and fidelity inequalities support the shared readout problem.

John Preskill, **Quantum Information, Chapter 10: Quantum Shannon Theory**, updated June 2025. [Official author-hosted PDF](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf).

This earlier source supports the coding part of the [learning route](../learning/README.md). Its entropy and quantum-capacity framework is connected to the project's exact blocking, Gaussian entropy, bridge and renewal arguments in the [source-to-project bridge](../learning/anchor-and-bridge.md). The research citations above retain their roles in attribution and proof dependencies.

## Energy of a supplied pure train

The [pure-train theorem](../science/pure-train.md) uses the bridge and complementary spectrum from the Brownian capacity proof. The [laser entropy lower bound](https://github.com/GoGoKo699/Laser-von-Neumann-Entropy/blob/4f7c3672f3c996c2138657f32dfe2b52ac3d08c7/science/entropy-lower-bound.md) supplies the finite-mode limiting method. Here a discrete Dirichlet covariance and independent fair bits set the qubit coefficient. The asymptotic passive sorting argument for independent copies is due to [R. Alicki and M. Fannes](https://arxiv.org/abs/1211.1209). Exact charge twirling and a deterministic choice of rotations let us use it for one correlated train.

[Phase-Blind Work Extraction](https://github.com/GoGoKo699/Phase-Blind-Work-Extraction/blob/2b18010d0cb118e134ba4a7948cd555ff0709108/science/hidden-cuts.md) supplies the line-depth converse and reversible handling of unknown cuts. Its circuit uses no endpoint phases, reset record or auxiliary spins. The many-copy argument by itself gives no such circuit.
