## 3. P, BQP, NP, QCMA, and QMA

<!-- Figure 1 placeholder: the complexity landscape — the two-axis grid below
     plus the known inclusions. -->

The five names in this section's title look like alphabet soup, but they factor
cleanly along two independent axes, and once separated they stop being mystical.
The first axis is the **mechanism** doing the deciding: deterministic,
probabilistic with a bounded error budget, or quantum with a bounded error
budget. The second is the **witness**: what help the decider receives from a
hypothetical all-knowing prover — nothing at all, a classical string it can read,
or a quantum state it can only measure. Every class I need is a cell in that
grid:

| witness ↓ \ mechanism → | deterministic | probabilistic | quantum |
|---|---|---|---|
| none | `P` | `BPP` | `BQP` |
| classical | `NP` | `MA` | `QCMA` |
| quantum | — | — | `QMA` |

`P` and `BPP` are the classical rows: deterministic polynomial time and its
randomized, bounded-error cousin. `BQP` is the class Bernstein and Vazirani
carved out for quantum machines in their foundational work on quantum complexity
[C1, C2]: problems a quantum computer settles in polynomial time with error at
most, say, a third. `NP` keeps the mechanism deterministic and adds a classical
proof to check. `QCMA` keeps the proof classical but upgrades the *checker* to a
quantum machine. `QMA` upgrades the proof itself: the prover hands over a
quantum state. (The middle column's `MA` — randomized checking of a classical
proof — tags along for the ride.) The two empty cells are not oversights:
bounded error is baked into what "quantum" means, so there is no standard
deterministic-mechanism class on the quantum-witness row, and a probabilistic
machine with a quantum witness adds nothing `QMA` does not already have.

What is actually known about this grid is less than one might hope and more
than one might fear. The inclusions

> `P ⊆ BPP ⊆ BQP ⊆ QCMA ⊆ QMA`  and  `P ⊆ NP ⊆ QCMA ⊆ QMA`

are all provable — most of them close to definitional, since each class
generalizes its neighbor by loosening one axis. Everything here remains tame at
the top: Bernstein and Vazirani showed `BQP ⊆ PSPACE` [C2], and a classical
machine can simulate any quantum computation outright, witness included, at
exponential cost [C1] — nothing in the grid moves the Level-I boundary from
§2. But here is the humbling part, and it is essential to the honesty of what
follows: **not one of these inclusions is known to be strict.** We cannot even
prove `P ≠ NP`; a fortiori we cannot prove that any of the quantum-looking
classes buys anything at all. Every strictness statement in this section is a
conjecture wearing a containment diagram as a costume.

In particular, `BQP` and `NP` are **not known to be comparable**. Nobody has
proved `BQP ⊆ NP`, and nobody has proved `NP ⊆ BQP`; no consequence of either
direction is a theorem. The sharpest evidence about the comparison is
oracle-relative and tilts against easy reconciliation: Raz and Tal constructed
an oracle and a black-box promise problem solvable with a single quantum query
yet beyond *any* machine in the polynomial hierarchy — so relative to that
oracle, `BQP` escapes not just `NP` but everything above it [C5]. The working
assumption in the field, I think it is fair to say, is that the two classes are
incomparable — each containing things the other misses. I flag this now because
later sections will need it: "quantum computers solve `NP`-problems" is a guess,
not a result; "quantum computers can't help with `NP`-problems" is a guess, not
a result.

Now the first of the two equalities in my shorthand, and why it comes nearly
free if the quantum mechanism can be collapsed. Suppose `P = BQP` in the form
that actually matters — extended to promise problems [C2], i.e. `PromiseBQP ⊆
PromiseP`: every promised question of the form "this classically-described
quantum circuit accepts with probability at least two-thirds, or at most
one-third; which?" is decidable in deterministic polynomial time. Take any
`QCMA` problem and fix a candidate classical witness `w`. Once `w` is written
on the tape, the quantum verifier is just a quantum circuit on classical data,
and whether it accepts often enough is exactly one of those promised estimation
questions. Under the hypothesis, some deterministic polynomial-time algorithm
answers it. An `NP` machine guesses `w` and runs that algorithm — so `QCMA ⊆
NP`, and since `NP ⊆ QCMA` for free, `NP = QCMA`. (The same trick derandomizes
a randomized checker, giving `MA = NP`.) The bare language version of `P =
BQP` is not obviously enough for this; the promise extension is doing real
work, and the equality should always be read with it attached.

The same argument fails — instructively — for `QMA`. The step that does all the
work is "once the witness is written on the tape, it is classical data," and a
quantum witness cannot be written on the tape: an `m`-qubit state needs on the
order of `2^m` amplitudes to describe, and no hypothesis about the *cost of
computing on classical inputs* provides a short classical name for generic
quantum data. If the witness had an efficient classical description, the
problem would already have been in `QCMA`. So `P = BQP`, even in promise form,
collapses the **mechanism axis** — every way of *checking* reduces to
deterministic checking — while leaving the **witness axis** untouched. And the
witness axis appears genuinely steeper. The local Hamiltonian problem — is the
ground-state energy of this many-body Hamiltonian below threshold, or above? —
is `QMA`-complete, down to two-local interactions, by a line of results running
from Kitaev through Kempe, Kitaev, and Regev [C10]; its witnesses are
ground states of physical systems, and no one expects those to come with
succinct classical descriptions in general. Oracle evidence points the same
way: Aaronson and Kuperberg proved there is a quantum oracle relative to which
`QMA ≠ QCMA`, and Natarajan and Nirkhe later obtained a distributional
classical-oracle separation [C12]. A full classical-oracle separation now
appears in work by Bostanci, Haferkamp, Nirkhe, and Zhandry — but I want to be
precise here: as of writing that result is a **2025 preprint**, not an
established theorem, and I will spend it as suggestive evidence only [C12].

So the theoretical piece of my shorthand decomposes honestly: `P = BQP`
(promise form) would flatten the quantum *mechanism* into the classical one,
and would drag `QCMA` down to `NP` as a corollary; `QMA` — quantum *objects*
as proofs — is where the hypothesis falls silent, and the silence is backed by
oracle separations and by the `QMA`-completeness of physically natural
problems. Whether the premise holds at all is open [C2]; I am not assuming it.
But the decomposition itself is useful regardless, because it locates exactly
where "quantum-ness" could survive a world in which quantum *machines* add no
polynomial-time power: not in the mechanics of computation, but in statements
about quantum states themselves. That is a Level-II observation. What it means
for cost — the Level-III question of §4 — is a separate matter, and the rest of
the essay is about keeping it separate.
