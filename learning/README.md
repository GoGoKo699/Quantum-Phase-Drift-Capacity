# Learning route

A few carriers can give identical data under two phase laws even when those laws impose different coding costs. What can a short experiment tell us about a long message? The answer depends on which qubits the sender may prepare and which measurements the receiver can make.

## A shared readout guide and the earlier coding route

- John Preskill’s [*Quantum Shannon Theory*](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf), Chapter 10 of *Quantum Information*, updated June 2025, connects entropy and coherent information to the capacity of a channel.
- John Watrous’s [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, covers readout in §§2.3, 3.1 and 3.2. For [discharge](../science/pure-train.md) use §5.2.2 on entropy and §7.1 on symmetric vectors.

The [bridge](anchor-and-bridge.md) works through a two-carrier encoding and a four-carrier test. The [30 milestones](milestones.md) connect these examples to the proofs. Each includes a question, an understanding target, dependencies, a conceptual connection and sources.

| Phase | Milestones | Progression |
|---|---|---|
| Background and preliminaries | M01–M12 | Follow a phase rotation into a correlated channel. Define the resources and success criteria for transmission and discrimination. |
| Narrative and innovation | M13–M30 | Derive both capacity laws. Compare short diagnostics, the effect of receiver memory, a finite-block capacity certificate, timestamped distillation and residual energy. |

## Where to begin

For **coding**, start with [exact blocking](../science/model-and-blocking.md), then follow the [Brownian](../science/brownian-capacity.md) and [reset](../science/reset-capacity.md) arguments. Every transmitted carrier counts. The long-train limit at fixed noise comes first.

For **hypothesis testing**, begin with [agreement through three slots](../science/indistinguishability.md). With [chosen inputs](../science/discrimination-and-depth.md), entanglement depth limits preparation. With [supplied weak qubits](../science/weak-train.md), preparation is fixed. Compare a joint measurement with a receiver that measures each carrier on arrival and keeps only classical data. For the short-window comparison, take $N=\lfloor T/\kappa\rfloor$, let $\kappa$ tend to zero at fixed $T$, then let $T$ tend to zero.

For **what a finite experiment certifies**, see the [growing window](../science/growing-diagnostics.md) and [timestamped links](../science/timestamped-entanglement.md). The [related work](../references/related-work.md) traces the ingredients. The [verification guide](../verification/README.md) describes reproducible finite checks.

[Repository overview](../README.md) · [Scientific account](../science/README.md) · [Anchor and bridge](anchor-and-bridge.md) · [30 milestones](milestones.md)
