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

Here is a piece of shorthand I have been turning over:

> `P = BQP` and `NP = QCMA`  ⟹  Classical `≡` Quantum (up to polynomial overhead)  ⟹  GPU `≈` QC

I want to be honest about what that line is before I defend any part of it. It
is not a theorem. It is not even a single claim. It is a theoretical
conjecture about complexity classes, stapled to an *independent* engineering
hypothesis about hardware, with an arrow between them that does more work than
any arrow should. I wrote it down because it captures an intuition I could not
shake, and the rest of this essay is me trying to take it apart carefully
enough to see which pieces survive.

The intuition is this: quantum computation may be an *alternative* way of
realizing certain computational capabilities, rather than a fundamentally
superior *class* of computation. And if that is so, then the massively
parallel hardware we already own — GPUs, and the numerical mathematics that
runs on them — may already be enough to capture many of the practical benefits
we are told to expect from quantum machines. Perhaps the missing ingredient in
quantum computing is not quantum hardware, but classical mathematics.

To keep myself honest, I will separate three propositions throughout, because
they are easy to blur and the blurring is where bad arguments live:

1. **Computability.** Classical and quantum computers can compute the same
   functions — they have the same set of solvable problems, ignoring cost.
2. **Tractability.** Classical and quantum computers have the same
   *polynomial-time* decision power. This is the open question `P = BQP` (with
   a classical-witness cousin, `NP = QCMA`).
3. **Practical sufficiency.** For many problem families where quantum advantage
   is anticipated, existing accelerated classical hardware is *good enough* —
   fast enough, cheap enough, soon enough — that waiting for quantum hardware
   is not the rational move.

The first is settled and modest. The second is one of the genuinely open
problems of complexity theory, and I am not going to pretend to resolve it. The
third is the one I actually care about, and the key move of this essay is that
**the third can be true even if the second is false.** Practical sufficiency
does not require proving `P = BQP`. A world can exist in which quantum computers
are, in principle, more powerful, and in which we still almost never need to
wait for one.

The goal here is not to argue that quantum computers are useless. It is to
investigate a narrower and more useful question: *is waiting for them
necessary?*

## 2. What does it mean for a computer to be more powerful?

"More powerful" is slippery, and most arguments about quantum supremacy go
wrong by sliding between its meanings mid-sentence. I find it clarifying to
hold three of them apart.

**Can it be solved at all?** This is computability. A problem is computable if
*some* machine decides it with finite resources. Here classical and quantum
machines are equals: a classical computer can simulate any quantum computation,
so anything a quantum computer can solve, a classical computer can too — given
enough time and memory. "Enough" can be astronomically large, but the set of
solvable problems is the same. Nothing in the quantum story is about
computability.

**Can it be solved efficiently?** This is tractability, and it is where the
interesting disagreements live. The question is not whether a classical machine
*can* simulate a quantum one, but whether it can do so without paying an
exponential price. `BQP` is the class of problems a quantum computer solves in
polynomial time with bounded error; `P` and `BPP` are the deterministic and
randomized classical analogues. Whether `BQP` reaches strictly beyond the
classical polynomial-time world is open. This is the level at which "quantum is
more powerful" is a precise, unproven mathematical claim — not a slogan.

**Is it worth solving this way?** This is practical cost, and it is an
engineering question, not a complexity-theoretic one. Two algorithms can sit in
the same complexity class and differ by factors that decide whether a
computation finishes this afternoon or outlives the sun. "Polynomial time" hides
constants, exponents, memory traffic, energy, and dollars. A decision that is
*tractable* on paper can be *impractical* in a data center, and an advantage
that is real asymptotically can be irrelevant at every problem size anyone will
ever run.

Most of the heat in the quantum debate comes from arguments that are true at
one of these levels being quoted as if they settled another. An oracle
separation is a statement about level two under an idealization; a fault-tolerant
resource estimate is a statement about level three; a simulation result is about
level one. They are not interchangeable, and I will try never to spend one as if
it were another.

## 3. P, BQP, NP, QCMA, and QMA

<!-- PENDING: define the classes on two axes (mechanism: deterministic /
     probabilistic / quantum; witness: none / classical / quantum). Known
     containments. The three conjectures and why P=BQP (extended to promise
     problems) implies NP=QCMA, but neither gives the engineering claim.
     Figure 1: the complexity landscape. -->

## 4. Three levels of computational equivalence

The three meanings of "more powerful" give three levels at which classical and
quantum computation might be called equivalent. They are not the same claim,
and they do not stand or fall together.

**Level I — Computability (established).** Classical machines can simulate
quantum ones, so the two models decide the same problems. The overhead can be
exponential; the equivalence is real but says nothing about whether quantum
computing is practically useful. We get this one for free, and it buys little.

**Level II — Tractability (conjectural).** Do classical and quantum computers
have the same polynomial-time decision power? This is `P = BQP`, extended
appropriately to promise problems, together with its classical-witness cousin
`NP = QCMA`. Nobody knows. I am not going to assume it. The honest status is
*open*, and a good argument for practical sufficiency must not secretly depend
on it.

**Level III — Practical sufficiency (testable).** For a given family of
problems, is existing accelerated classical hardware good enough that waiting
for a quantum computer is not worth it? Unlike Level II, this is not a theorem
waiting to be proved. It is an empirical, per-problem question with measurable
answers, and it is the one an engineer actually faces.

The thesis of this essay lives at Level III, and its whole point is that **Level
III does not require Level II.** To make that precise, fix a problem family and a
target error `ε`, and write `C_GPU(n, ε)` and `C_QC(n, ε)` for the cost of
solving size-`n` instances on classical accelerated hardware and on a quantum
computer. "Cost" is deliberately not a single number — it is at least execution
time `T`, energy `E`, dollars `D`, and memory/hardware `M`, and collapsing them
into one scalar hides the weighting assumptions that do the real work. For any
chosen cost measure define the practical advantage ratio

> `R_C(n, ε) = C_GPU(n, ε) / C_QC(n, ε)`

where `R_C < 1` is a classical advantage, `R_C = 1` is parity, and `R_C > 1` is
a quantum advantage. If a crossover exists at all, it sits at

> `n* = inf { n : R_C(n, ε) > 1 }`

— the smallest problem size past which the quantum machine is the better buy.
The questions that matter are then concrete: does `n*` exist, and if it does, is
it a problem size that is *physically and economically reachable*? An asymptotic
quantum advantage that only arrives at instance sizes no one will ever run is a
true statement about Level II and an irrelevant one about Level III. Keeping the
cost measures separate, and keeping `n*` in view, is how we stop a slogan from
impersonating an argument.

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
