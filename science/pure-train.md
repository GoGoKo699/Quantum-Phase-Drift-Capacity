# How much entropy does a pure equatorial train acquire?

The source supplies one pure equatorial spin per slot, conditioned on a hidden path. Its first phase is uniform. Use the [stationary increments](model-and-blocking.md) with Gaussian variance κ or a reset to a fresh uniform phase with probability $p=1-e^{-\kappa/2}$. The law is known. We ask how much energy remains after a unitary independent of that path. The gap is one and the ground state is 0. There is no side system, measurement or bath.

Let $\rho_n$ be the phase average, equivalently the output on $|+\rangle^{\otimes n}$. Use entropy in **bits** and let $s=\lim_{n\to\infty} S(\rho_n)/n$. This limit exists by stationarity and subadditivity. A path-conditioned input has entropy zero. Only the average state is relevant because the same circuit acts on every path.

## Result

Take the length limit first at fixed positive noise. For Brownian drift the entropy density and unrestricted optimal residual energy per spin satisfy

```math
\begin{aligned}
 s_{\rm B}&\sim \frac{\pi}{4\ln 2}\sqrt{\kappa},\\
 e_{\rm B}(\infty)&\sim
 \frac{\pi}{2}\frac{\sqrt{\kappa}}{\ln(1/\kappa)}.
\end{aligned}
```

For resets $s_{\rm R}=\Theta(p\log_2(1/p))$ and $e_{\rm R}(\infty)=\Theta(p)$. These are fixed-source quantities. Optimizing a communication code is a different problem, and the leading capacity coefficients remain open.

Now restrict the unitary to disjoint one-spin and adjacent two-spin layers on an open line. At depth proportional to $b=\lceil\kappa^{-2/3}\rceil$ the [hidden-cut circuit and converse](https://github.com/GoGoKo699/Phase-Blind-Work-Extraction/blob/2b18010d0cb118e134ba4a7948cd555ff0709108/science/hidden-cuts.md) give $e_{\rm R}=\Theta(1/b)$. Even this constrained energy is a vanishing fraction of the unrestricted Brownian value. The Brownian minimum at that depth may be larger than its unrestricted benchmark. Both models give [the same states through three selected spins](indistinguishability.md).

## The entropy upper bound is already available

For a dephasing dilation $|x\rangle\mapsto|x\rangle|e_x\rangle$, the pure uniform superposition and the maximally mixed input yield the same complementary state, the uniform mixture of the environment vectors. The joint output in the first experiment is pure. Thus the complementary entropy in the second experiment equals $S(\rho_n)$. This identity does not assume optimality of the uniform distribution for coding.

Write $g(z)=(z+1)\log_2(z+1)-z\log_2 z$ with $g(0)=0$, and put $F(v)=g((\sqrt{1+v}-1)/2)$. The [Gaussian covariance calculation](brownian-capacity.md#3-achievability-from-complementary-entropy), (B27)–(B42), therefore gives

```math
 \limsup_{\kappa\downarrow0}\frac{s_{\rm B}}{\sqrt\kappa}
 \le \frac1\pi\int_0^\infty F(u^{-2})\,du
 =\frac{\pi}{4\ln 2}.
```

For resets, the [pattern and charge bound](reset-capacity.md) gives $s_{\rm R}\le h_2(p)+p\,\mathbb E H(\mathrm{Bin}(G,1/2))$ with geometric run length G and binary entropy $h_2$. This is at most $h_2(p)+p\log_2(1+1/p)$ by concavity. Conversely, (M17) in [exact blocking](model-and-blocking.md#6-consequence-for-coding) gives $Q\ge 1-S(\rho_n)/n$ for each n by the same complementary-state identity. The reset converse (R5)–(R6) gives the matching order from $s_{\rm R}\ge 1-Q_{\rm R}$. This direction alone cannot produce a low-energy circuit.

## Brownian lower bound from independent bridges

Take any integer $L\ge2$. In the real lift of the path condition on the phases at times 0, L, 2L and so on. Within each complete block remove the linear interpolation by local rotations for the purpose of computing its conditional entropy. By [(B43)–(B47)](brownian-capacity.md#41-exact-degradation-to-a-product-of-bridge-channels), the first L−1 spins carry an independent centered Gaussian bridge, the last spin is pure, and the tail is conditionally independent of the bridges. Restoring and averaging the rotations can only raise entropy. Hence

```math
 S(\rho_n)\ge\lfloor n/L\rfloor S_{\rm br}(L),
 \qquad s_{\rm B}\ge S_{\rm br}(L)/L .
```

The endpoints are never supplied to the circuit. For just a positive coefficient, take $L=\lceil\sqrt{1+1/\kappa}\rceil$ at $0\lt\kappa\le1$. The bridge matrix in the computational basis is $2^{1-L}\exp[-(x-y)^\mathsf{T}V(x-y)/2]$ with $V_{ij}=\kappa(\min(i,j)-ij/L)$. Thus its purity is exactly (B49) and [the bound (B53)](brownian-capacity.md#42-uniform-input-purity-of-one-bridge) gives $S_{\rm br}(L)\ge\log_2(96/89)$.

### Keeping enough modes for the coefficient

We adapt the [finite-mode lower bound for a continuous laser beam](https://github.com/GoGoKo699/Laser-von-Neumann-Entropy/blob/4f7c3672f3c996c2138657f32dfe2b52ac3d08c7/science/entropy-lower-bound.md). Here independent fair bits replace the photon counting measure. The discrete bridge fixes their exact normalization.

The inverse of V is the Dirichlet second-difference matrix with diagonal 2 and off-diagonal −1, divided by κ. Multiplication verifies the inverse using zero endpoint values. Its sine basis and the eigenvalues of V are

```math
 U_{ji}=\sqrt{2/L}\sin(\pi ji/L),\qquad
 \lambda_j=\frac{\kappa}{4\sin^2(\pi j/(2L))}
```

for $1\le i,j\le L-1$. With independent fair bits $X_i$, form a product of real coherent states with amplitudes

```math
 A_j=\sqrt{\lambda_j}\sum_{i=1}^{L-1}
 U_{ji}(X_i-1/2).
```

By the overlap (B24), the Gram matrix of these vectors weighted by their square-root probabilities is the bridge density matrix. A matrix of columns and its adjoint give the same nonzero spectrum in the two product orders. Thus the mixture on the modes has entropy $S_{\rm br}(L)$. Its marginal on the first r modes has **at most** this entropy. Indeed the conditional entropy of the discarded modes is nonnegative by concavity on this mixture of product states. At finite L all local spans are finite. The oscillators only represent a spectrum.

Fix $a>0$ and r, and take $L=\lceil a/\sqrt\kappa\rceil$. Then $\lambda_j\to v_j=(a/(\pi j))^2$ for fixed j. For a fixed real test vector t put $z_i=\sum_{j=1}^r t_j\sqrt{\lambda_j}U_{ji}/2$. The characteristic function of the retained amplitudes is $\prod_i\cos z_i$. Orthogonality gives $\sum_i z_i^2=\sum_j t_j^2\lambda_j/4$ and $\max_i |z_i|=O(L^{-1/2})$. The fourth-order remainder in the log cosine expansion tends to zero since $\sum_i z_i^4\le\max_i z_i^2\sum_i z_i^2$. The limit is $\exp(-\sum_j t_j^2 v_j/8)$, giving independent centered real Gaussians of variance $v_j/4$.

The mixtures converge in trace norm. Couple the finite-dimensional vectors to converge almost surely by the Skorokhod representation theorem. For coherent projectors at amplitudes x and y the trace norm of their difference is $2\sqrt{1-\exp(-\lVert x-y\rVert^2)}$. Bounded convergence now applies. Ordered eigenvalues converge one at a time, so Fatou's lemma for their nonnegative entropy terms gives lower semicontinuity. No dimension-independent entropy continuity bound is needed.

Each limiting mode is Gaussian with quadrature variances $(1+v_j)/2$ and $1/2$ in the [convention of (B30)](brownian-capacity.md#32-covariance-and-the-gaussian-entropy-upper-bound). Its entropy is $F(v_j)$. Taking limits in the bridge inequality yields

```math
 \liminf_{\kappa\downarrow0}\frac{s_{\rm B}}{\sqrt\kappa}
 \ge \frac1a\sum_{j=1}^{r} F((a/(\pi j))^2).
```

First let r increase without bound at fixed a. Then let a grow. The right side becomes a right-endpoint sum with spacing π/a for $F(u^{-2})$, divided by π. The integrand is decreasing and integrable by (B40), so these sums tend to the upper-bound integral. This proves the sharp entropy coefficient.

## From entropy to residual energy

Let e be the expected number of excitations divided by n after any unitary. Entropy is unchanged. Subadditivity, dephasing each output spin in its energy basis and concavity give $S(\rho_n)\le n h_2(e)$. Invert $h_2$ on the branch $[0,1/2]$ to obtain a lower bound that also holds for $e>1/2$.

For unrestricted circuits the bound is exact in the length limit. For a fixed block size ℓ, independently twirl the total phase of each block of the averaged train. The rotations commute with the noise, so [(M15)](model-and-blocking.md#5-exact-factorization-over-coding-blocks) gives exactly $\rho_\ell^{\otimes k}$ on k blocks. For any $x\lt1/2$ with $h_2(x)>S(\rho_\ell)/\ell$, the typical eigenvectors of this product fit below relative excitation x. Their number is at most $2^{k(S(\rho_\ell)+\epsilon)}$ with total mass tending to one, while the available dimension grows as $2^{k\ell(h_2(x)+o(1))}$. Choose ε inside the strict gap. Extend the assignment to a unitary and charge the atypical mass the full energy. This is the [many-copy passive sorting argument](https://arxiv.org/abs/1211.1209).

The twirl was a finite average. Some fixed list of rotations before that same sorting unitary performs at least as well as the average, so the circuit needs no randomness or phase record. A shorter tail has vanishing cost per spin. Let ℓ grow and x approach the inverse entropy. At $s=1$ the identity suffices. We obtain

```math
 e(\infty)=h_2^{-1}(s).
```

Since $h_2(C\sqrt\kappa/\ln(1/\kappa))\sim C\sqrt\kappa/(2\ln 2)$, the Brownian coefficient follows. The same inversion gives the order p for resets. Typical sorting has no useful depth guarantee here.

At the specified line depth the [reset construction](https://github.com/GoGoKo699/Phase-Blind-Work-Extraction/blob/2b18010d0cb118e134ba4a7948cd555ff0709108/science/hidden-cuts.md) instead tests full symmetry coherently and recompresses smaller intervals on rejection. Subtracting a fully symmetric projection preserves symmetry on every uncut interval. Internal groups of nine spins supply the controls and all retained flags count towards energy. A block of length proportional to b therefore costs bounded energy without cuts and at most order $\sqrt b$ with one cut. Charging the full block for two or more cuts still leaves bounded mean energy per block. Antipodal paths give the matching line-depth lower bound.

[Overview](README.md) · [Finite checks](../verification/README.md) · [Learning route](../learning/README.md)
