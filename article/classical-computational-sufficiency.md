# What if we don't need to wait for quantum computers?

*Classical Computational Sufficiency and the distinction between quantum
advantage and practical advantage.*

<!-- This is the single working draft. The published post on
     hartsock.github.io is generated from this file at publish time (Jekyll
     front matter and the header image are added there, not here).

     Each section has a PENDING note saying what it must establish. Claims get
     an ID like [C3] pointing at ../CLAIMS.md; the IDs come out before publish. -->

<!-- Header equation (rendered as the post banner):
     { P = BQP ; NP = QCMA }  =>  Classical ≡_poly Quantum
     Provocative shorthand for a theoretical conjecture paired with an
     independent engineering hypothesis. -->

## 1. A provocative computational intuition

<!-- PENDING: open with  P=BQP + NP=QCMA => GPU ≈ QC  and say at once that it
     is shorthand for a theoretical conjecture paired with an independent
     engineering hypothesis. State the three propositions and that the third
     can be true even if the second is false. -->

## 2. What does it mean for a computer to be more powerful?

<!-- PENDING: computability vs tractability vs practical cost. -->

## 3. P, BQP, NP, QCMA, and QMA

<!-- PENDING: define the classes on two axes (mechanism: deterministic /
     probabilistic / quantum; witness: none / classical / quantum). Known
     containments. The three conjectures and why P=BQP (extended to promise
     problems) implies NP=QCMA, but neither gives the engineering claim.
     Figure 1: the complexity landscape. -->

## 4. Three levels of computational equivalence

<!-- PENDING: Level I computability (established), Level II tractability
     (P=?BQP, conjectural), Level III practical GPU sufficiency (testable).
     Figure 2. Define the cost ratio R_C and the crossover n*. -->

## 5. Why asymptotic advantage is not practical advantage

<!-- PENDING: same complexity class, wildly different cost (Fig 3); different
     classes but a large finite classical-advantage region (Fig 4); Grover
     is quadratic, not exponential-to-polynomial (Fig 5); the sufficiency
     phase diagram (Fig 6). -->

## 6. Dequantization: discovering the missing mathematics

<!-- PENDING: survey tensor networks, randomized linear algebra, low-rank,
     quantum-inspired sampling, stabilizer sim, etc. For each: what structure,
     can it be exploited classically, input-access caveats. Cite concrete
     cases where a claimed advantage was reduced (e.g. Tang recommendation
     systems) AND cases where no classical match is known (factoring). -->

## 7. The strongest arguments against classical sufficiency

<!-- PENDING: steelman. Oracle separations, Raz-Tal, Shor, sampling, QMA /
     Local Hamiltonian, polynomial-but-prohibitive overhead, GPU limits,
     fault-tolerant resource estimates. For each objection name which
     proposition it attacks. Guard against the listed confusions. -->

## 8. Turning the conjecture into an experimental research program

<!-- PENDING: the 10-step per-workload methodology from the brief; Figure 7,
     the alternative pipeline vs the hardware-first pipeline. -->

## 9. What we can investigate today

<!-- PENDING: close on the guiding principle — we need not prove quantum
     computers unnecessary to investigate whether waiting for them is. Model
     the mechanisms first; let the outcomes emerge. -->
