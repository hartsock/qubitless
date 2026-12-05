# What if we don't need to wait for quantum computers?

*Classical Computational Sufficiency and the distinction between quantum
advantage and practical advantage.*

<!-- This is the single working draft. The published post on
     hartsock.github.io is generated from this file at publish time (Jekyll
     front matter and the header image are added there, not here).

     Each section has a PENDING note saying what it must establish. Claims get
     an ID like [C3] pointing at ../CLAIMS.md; the IDs come out before publish. -->

<!-- The block below IS the post banner: it is copied verbatim into the
     published page. Do not reduce it to the bare formula — the "author's
     shorthand" label and the two-line unpacking must render. -->

> **Author's shorthand — not a derivation:**
> `P = BQP` and `NP = QCMA`  ⟹  Classical `≡` Quantum (up to polynomial overhead)  ⟹  GPU `≈` QC
>
> What it actually bundles, stated separately:
>
> 1. **Conditional complexity result** (conjecture, promise form): *if* `PromiseP = PromiseBQP`, then classical and quantum verification coincide for classical witnesses — `NP = QCMA` — and bounded-error decision computation on classical inputs is classically simulable with polynomial overhead [C28]. This does not imply efficient classical simulation of arbitrary quantum sampling or quantum-state preparation.
> 2. **Practical sufficiency hypothesis** (engineering, independent of 1): for many workloads quantum computing is expected to help with, existing massively parallel classical hardware is already practically sufficient.
>
> Neither arrow is an implication. 2 can hold if 1 is false, and 1 does not imply 2.

## 1. A provocative computational intuition

Here is a piece of shorthand I have been turning over — the line in the banner
above. I want to be honest about what that line is before I defend any part of it. It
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

Call these Level I (computability), Level II (tractability), and Level III
(practical cost); the rest of the essay will lean on the names. Most of the
heat in the quantum debate comes from arguments that are true at one level
being quoted as if they settled another. An oracle separation is a Level-II
statement under an idealization; a fault-tolerant resource estimate is a
Level-III statement; a simulation result is Level I. They are not
interchangeable, and I will try never to spend one as if it were another.

## 3. P, BQP, NP, QCMA, and QMA

![Containment diagram of P, BPP, BQP, NP, MA, QCMA, QMA and PSPACE; arrows are proven containment, the BQP-vs-NP relation is open.](../figures/svg/fig1_complexity_landscape.svg)

*Figure 1. The complexity landscape. Arrows are proven containment (upward is larger); the dashed BQP–NP relation is open. Colour marks the witness type.*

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
§2. But here is the humbling part, and everything that follows depends on
taking it seriously: **not one of these inclusions is known to be strict.** We
cannot even prove `P ≠ NP`; a fortiori we cannot prove that any of the
quantum-looking classes buys anything at all. Every strictness statement in
this section is a conjecture wearing a containment diagram as a costume.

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
NP`, and since `NP ⊆ QCMA` for free, `NP = QCMA` [C28]. (The same trick derandomizes
a randomized checker, giving `MA = NP`.) Stated at the level it is actually
proved, the result is about promise classes: `PromiseP = PromiseBQP` implies
`PromiseNP = QCMA`, where `QCMA` is itself a promise class — its verifier's
acceptance probability is only promised to be bounded away from one-half on
yes- and no-instances. Restricting both sides to total languages, those whose
promise covers every input, gives the familiar `NP = QCMA` written above. The
bare language version of `P = BQP` is not enough for either form; the promise
extension is doing real work, and the equality should always be read with it
attached.

The same argument fails — instructively — for `QMA`. What the hypothesis
delivers is deterministic simulation of a quantum verifier running on a
*classical input and a classical witness*; it says nothing about simulating a
verifier that is handed an arbitrary, unknown quantum state. The step that does
all the work is "once the witness is written on the tape, it is classical
data," and a generic quantum witness cannot be written on the tape: an
`m`-qubit state needs on the order of `2^m` amplitudes to describe, and no
hypothesis about the *cost of computing on classical inputs* provides a short
classical name for generic quantum data. Some quantum states *do* have
compact, usable classical descriptions — stabilizer states, low-bond-dimension
matrix-product states, the output of a short known circuit — and a `QMA`
problem whose witnesses always fall in such a family drops into `QCMA`. The
obstacle is the arbitrary witness, not every witness. (The bar for `QCMA` is
specific: not merely that the witness *has* a short classical description, but
that a polynomial-time quantum verifier can be handed that description and
*check* with it. A succinct name for a state is not the same as a usable
certificate.) So `P = BQP`, even in promise form, collapses the **mechanism
axis for classical witnesses** — every way of *checking classical data*
reduces to deterministic checking — while leaving the **witness axis**
untouched: the quantum-witness row of the table is not reached. And the
witness axis appears genuinely steeper. The local Hamiltonian problem — is the
ground-state energy of this many-body Hamiltonian below threshold, or above? —
is `QMA`-complete, down to two-local interactions, by a line of results running
from Kitaev through Kempe, Kitaev, and Regev [C10]; its witnesses are
ground states of physical systems, and no one expects those to come with
succinct classical descriptions in general. Oracle evidence points the same
way: Aaronson and Kuperberg proved there is a quantum oracle relative to which
`QMA ≠ QCMA`, and Natarajan and Nirkhe later obtained a distributional
classical-oracle separation [C12]. A full classical-oracle separation is now
established: Bostanci, Haferkamp, Nirkhe, and Zhandry's result appeared at
STOC 2026, and a second group has since given an independent, simpler proof
via error-correcting codes — still a preprint as of writing, so I lean on the
published result and treat the second as corroboration [C12].

So the theoretical piece of my shorthand decomposes honestly: `P = BQP`
(promise form) would flatten the quantum *mechanism* into the classical one
wherever the witness is classical, and would drag `QCMA` down to `NP` as a
corollary; `QMA` — quantum *objects*
as proofs — is where the hypothesis falls silent, and the silence is backed by
oracle separations and by the `QMA`-completeness of physically natural
problems. Whether the premise holds at all is open [C2]; I am not assuming it.
But the decomposition itself is useful regardless, because it locates exactly
where "quantum-ness" could survive a world in which quantum *machines* add no
polynomial-time power: not in the mechanics of computation, but in statements
about quantum states themselves. That is a Level-II observation. What it costs
— the Level-III question — is where the essay goes next, and the whole point
is to keep the two apart.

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

> `n* = inf { m : R_C(n, ε) > 1 for all n ≥ m }`

— the smallest problem size past which the quantum machine *stays* the better
buy. The distinction from the first `n` at which `R_C > 1` matters: curves can
touch at parity and separate again, or trade places more than once, and only
the sustained onset deserves the name. For a sampled model `n*` is only ever
*bracketed* between two adjacent sizes and estimated by interpolation; and a
finite sample can at most show the advantage sustained *within the sampled
range* — what happens beyond it is a statement about the functional form of
the two cost curves, not about the samples.
The questions that matter are then concrete: does `n*` exist, and if it does, is
it a problem size that is *physically and economically reachable*? An asymptotic
quantum advantage that only arrives at instance sizes no one will ever run is a
true statement about Level II and an irrelevant one about Level III. Keeping the
cost measures separate, and keeping `n*` in view, is how we stop a slogan from
impersonating an argument.


![Three stacked bands: Level I computability (established), Level II tractability (open), Level III practical sufficiency (testable).](../figures/svg/fig2_three_levels.svg)

*Figure 2. Three levels of equivalence. Level III — practical sufficiency — does not wait on Level II (P = BQP).*

## 5. Why asymptotic advantage is not practical advantage

Suppose I grant the quantum side its asymptotic win — for some problem family,
`C_QC` really does grow slower than `C_GPU` as `n` increases. The Level III
question is still not answered, because asymptopia arrives at a particular
point, `n*`, and everything depends on where that point is. I find it useful to
split this into the two cases that the term "quantum advantage" quietly merges.

**Same class, different constants.** Take two polynomial algorithms for the same
problem: a classical one costing `a · n^α` and a quantum one costing
`b · n^β` with `β < α`. Complexity theory calls these equivalent; the cost
ratio `R_C(n) = (a/b) · n^(α−β)` does not. Classical stays cheaper until
`n* = (b/a)^(1/(α−β))`, and `b` is where quantum reality lives — error-correction
overhead per logical operation, magic-state factories, the cost of getting
classical data in and out. As a purely synthetic sketch (Figure 3, illustrative
constants): a classical cost of `n^5` operations against a quantum cost of
`n^2` — the *same polynomial class*, differing by a factor of `n^3`. Drawn with
`a = b = 1`, the two curves diverge from `n = 1` onward and the quantum line is
the cheaper one everywhere. That is the asymptotic picture, and it is the one
usually quoted. But `b = 1` is the fiction: fold in a realistic per-operation
overhead and the quantum curve lifts by orders of magnitude, `n*` slides out to
the right, and everything to its left is a region where the classical machine
is the better buy. Figure 3 shows the shape before the constants are honest;
Figure 4 shows what a finite `n*` looks like once they are. Whether an `n^3`
gap ever matters is a question about which side of `n*` a real workload lives
on, not about any asymptotic promise.

**Different growth rates, large finite region.** Even a genuine asymptotic gap
— polynomial against exponential — has the same shape. Two cautions before the
sketch. First, "the classical algorithm is exponential" almost always means *the
best classical algorithm we know* is exponential; it is not a lower bound, and
for essentially no natural problem do we have one. Second, an algorithmic gap
is not a class separation: `P ≠ BQP` is unproven, and nothing below depends on
it. With that said, as a purely synthetic sketch (Figure 4, illustrative): a
classical cost that grows exponentially and a quantum cost that grows
polynomially place the crossover at a finite `n*`, with the entire smaller-`n`
region a zone of classical advantage. The separation is real at Level II the
whole time — the exponential truly outruns the polynomial — but the crossover
is not yet reachable money: below `n*` classical wins for a real, finite
reason, and above it the win arrives only if `n*` sits at a problem size
someone will actually run. An asymptotic quantum advantage and a large finite
region of classical advantage are not in tension. They are the same curve, read
at two scales.

**Grover is the honest calibration case.** Grover's algorithm searches an
unstructured space of `N` items in `Θ(2^{n/2})` queries, quadratically fewer
than the classical `N` — and Bennett, Bernstein, Brassard, and Vazirani showed
this is optimal in the black-box model [C4]. Quadratic is a real advantage, and
it is also the whole advantage: Grover does not turn an exponential into a
polynomial, and it does not put `NP`-hard search into `P`. Fold in per-step
costs and the Level III picture sharpens (Figure 5): if one error-corrected
quantum query costs, hypothetically, `10^5` classical steps, then classical
brute force wins until `N ≈ 10^10` — the size of a large database. I do not know
the true overhead factor; I know that until someone measures it, "Grover gives a
speedup" is a Level II sentence that says nothing about whether anyone should
wait for the hardware.

Putting these together suggests a picture I want to hold onto — call it a
*sufficiency phase diagram* (Figure 6, synthetic). The implemented version is
deliberately crude: one axis is problem size `n`, the other is the relative
quantum implementation overhead `h` — the constant factor that error
correction, slow gates, and state preparation put in front of the quantum
algorithm. With a toy cost model of `n⁵` classical against `h·n²` quantum, the
cost ratio is `R_C(n, h) = n³ / h`, and the curve `R_C = 1` partitions the
plane into a region where today's classical hardware suffices and a region
where quantum wins. A workload is a trajectory through this plane, and the
engineering question is whether it crosses the frontier at a reachable,
affordable point. What the figure does *not* plot — and what a serious version
would need — is the structural "quantumness" of an instance family: how much
entanglement it builds, how many non-Clifford resources it consumes, how
low-rank its data is. That axis is the real one; overhead is just the part of
it we can currently put a number on. The diagram is not a result. But it names
what would need to be measured, and its missing axis is exactly what the next
section is about.


![Log-log plot of n^2 versus n^5.](../figures/svg/fig3_equal_class_unequal_cost.svg)

*Figure 3. Same complexity class, very different practical cost (illustrative constants).*

![Semilog plot: a classical exponential cost curve crossing a quantum polynomial curve, with the crossover n*≈41 bracketed between adjacent samples and estimated by interpolation.](../figures/svg/fig4_crossover.svg)

*Figure 4. A polynomial quantum advantage can still leave a large classical-advantage region below the crossover n* (illustrative). The marked n* is an interpolated estimate inside the bracketing sample interval; the quantum-advantage shading covers only the sampled range, and the claim that it continues beyond the plot rests on the exponential-versus-polynomial form of the model, not on the samples.*

![Semilog plot of 2^n versus 2^(n/2).](../figures/svg/fig5_grover.svg)

*Figure 5. Grover's quadratic speedup halves the exponent but stays exponential — it does not make unstructured search polynomial.*

![Heatmap of log10 of the cost ratio over problem size and quantum overhead, with an R_C = 1 contour.](../figures/svg/fig6_phase_diagram.svg)

*Figure 6. A sufficiency phase diagram: where classical hardware already wins, as problem size `n` and relative quantum overhead `h` vary. Toy model `R_C(n, h) = n³ / h`; the `R_C = 1` contour is the frontier (illustrative model).*

## 6. Dequantization: discovering the missing mathematics

The strongest evidence I know for classical sufficiency did not come from
complexity theory. It came from classical mathematics catching up — repeatedly,
and in a pattern I find hard to read as anything but structural.

**The recommendation-systems story.** A quantum algorithm for recommendation
systems sampled good recommendations from a low-rank preference matrix in time
polylogarithmic in the matrix dimensions — an apparent exponential advantage,
and a flagship for quantum machine learning. Then Tang found a classical
algorithm with only polynomial slowdown, removing that leading candidate
speedup, and Chia, Gilyén, Li, Lin, Tang, and Wang generalized the approach
into what is now called the sample-and-query dequantization framework [C6].
What matters for my argument is not the incident but the mechanism [C6a]: the
quantum speedup rested on an *input-access assumption* — the classical data was
assumed already available as a prepared quantum state, the kind QRAM would
provide. Tang's classical algorithm gets the matching classical access: cheap
entry queries, and samples of rows and columns with probability proportional to
their squared norms — which is precisely the sampling that quantum measurement
appears to provide for free. Match the input models and the exponential gap
vanishes. Tang's analysis of quantum principal component analysis later drew
the general lesson: the apparent exponential advantage was an artifact of the
state-preparation assumption, not of the linear algebra. And that assumption is
not free on the quantum side either: Jaques and Rattew's survey argues that
cheap, scalable passive QRAM is unlikely with any existing proposal, so the
data-loading step carries real fault-tolerant cost [C26]. None of this proves
the quantum algorithms useless — it relocates where their advantage would have
to come from, and the polynomial factors in the classical replacements are not
always friendly. Sometimes they are: for linear regression in the QRAM-input
setting, Gilyén, Song, and Tang bound the residual quantum speedup at roughly
a factor of twelve [C25]. But "the exponential speedup was in the data-loading
assumption" is a sentence the field now has to reckon with.

**The pattern is structural, and it repeats.** Each dequantization episode has
the same anatomy: name the structure the quantum algorithm actually exploits;
find the classical method that already exploits it. Stabilizer circuits — the
heart of quantum error correction — generate massive entanglement, yet
Gottesman and Knill showed they are classically simulable in polynomial time
(Aaronson and Gottesman gave the practical tableau method); non-Clifford
gates are *necessary* for hardness, though not sufficient — a sprinkling of
them is still simulable at a cost that grows with their number [C9]. Matchgate — free-fermion — circuits are
another such island, shown classically simulable by Valiant and by Terhal and
DiVincenzo [C18], under their own fine print: nearest-neighbour gates on a
line, product-state inputs, and single-qubit measurements; relax the
geometry or the measurement model and the simulability can disappear. So entanglement by itself is not the resource. Tensor
networks exploit the complementary observation: when a computation's
entanglement stays limited, the state has a small classical description —
matrix product states in one dimension, and Verstraete and Cirac's projected
entangled-pair states beyond it [C16]. Representation and contraction are
separate questions, though: an MPS can be contracted efficiently, but exact
contraction of a general PEPS is `#P`-hard [C29], and the practical algorithms are
approximate ones that work because physical states are far from the worst
case. This
is not only an asymptotic curiosity — Oh, Liu, Alexeev, Fefferman, and Jiang
used a classical tensor-network algorithm to simulate the actual high-loss
Gaussian
BosonSampling experiments, directly undercutting their quantum-advantage claims
[C14]. And the sampling machinery behind quantum-inspired classical algorithms
— importance sampling by squared norm, sketching, low-rank approximation —
lived in the classical numerical-linear-algebra literature long before quantum
machine learning arrived. The same lesson holds on the learning side: Huang,
Broughton, Mohseni, and colleagues showed that classical learners trained on
data can match quantum machine-learning models on some classically-hard
problems [C19]. The quantum field, often unknowingly, had built on
structures classical mathematics already owned.

There is a precedent for this shape of surprise that I think about a lot:
primality. Efficient *randomized* primality tests had existed since the
1970s, so primality was never believed hard in the practical sense; what was
not expected was a *deterministic* polynomial-time test, until Agrawal, Kayal,
and Saxena produced one — a believed-to-need-randomness number-theoretic
problem fell to classical mathematics without any new hardware
[C13]. The absence of a classical algorithm is evidence about our current
mathematics, not about nature.

**The honest other side.** Factoring stands untouched by everything above.
Shor's algorithm factors in quantum polynomial time, and no classical
polynomial-time algorithm is known — and since factoring is not expected to be
`NP`-complete, none of the usual `NP`-hardness intuitions protect either side of
the question [C7]. No sample-and-query move applies: Shor's speedup comes from
extracting a period by coherent interference across an exponentially large
superposition, not from low-rank structure in a classical input matrix that is
being loaded. If `P ≠ BQP`, factoring is a leading witness for the separation,
and I should be honest that my Level III thesis gets no help from
dequantization here — only from the cost-ratio analysis of §5, where the
fault-tolerant resource estimates for running Shor at cryptographically
relevant sizes (Gidney and Ekerå's, since revised downward by Gidney [C8]) are
Level III numbers, not Level II verdicts.

Where this leaves the dequantization record, read generously to the quantum
side: some claimed advantages were artifacts of input assumptions and are gone;
some regimes (stabilizer circuits, low-entanglement structure) were never hard
for classical machines; and at least one crown jewel — factoring — has no
classical match in sight, though "in sight" is the operative phrase: no
super-polynomial classical lower bound for factoring exists, and none is
close. Even quantum singular value transformation, which
unifies much of quantum linear algebra, splits along the same seam: its
low-rank, classical-input regime is largely dequantizable, its sparse-operator
dynamics regime is not [C22]. What dequantization changes is the burden of proof.
Every announced quantum speedup now carries a latent structural hypothesis, and
the last decade suggests that asking "what structure is this speedup actually
using, and can classical mathematics use it too?" is not skepticism but method.
Perhaps, in more cases than we yet know, the missing ingredient in the quantum
advantage is not quantum hardware but classical mathematics we have not
bothered to find.

## 7. The strongest arguments against classical sufficiency

I have spent most of this essay building a case. Now I owe the reader the case
*against* it, stated as strongly as I can honestly state it. Nothing that
follows touches Level I — computability equivalence is settled, and nobody
serious disputes it. The serious objections divide between Level II
(`P = BQP` and its cousin `NP = QCMA`) and Level III (the practical
sufficiency of classical hardware), and I want to keep each objection welded to
the one proposition it actually attacks, because that is where the confusion
in this debate lives.

### Oracle worlds where quantum beats everything

*Attacks P2 — tractability.*

Raz and Tal proved there is an oracle — a hypothetical black-box universe —
relative to which `BQP ⊄ PH` [C5]. Read that slowly: not just beyond `P`, not
just beyond `NP`, but beyond the *entire polynomial hierarchy*, the standard
classical roof. One quantum query solves the problem; no classical machine at
any level of the hierarchy can. It is the most rigorous hint in existence that
quantum polynomial time may genuinely exceed classical polynomial time. What it
does not do is locate the obstacle: it is consistent with the separation being
real and our lower-bound techniques being weak, and it is equally consistent
with the separation failing in the unrelativized world.

The witness classes tell a parallel story for `NP = QCMA`. Aaronson and
Kuperberg separated `QMA` from `QCMA` relative to a quantum oracle; Natarajan
and Nirkhe got a distributional separation relative to a classical oracle; and
Bostanci, Haferkamp, Nirkhe, and Zhandry closed the question with a full
classical-oracle separation, published at STOC 2026 and since independently
reproved by a simpler route [C12]. If these separations transfer, quantum proofs genuinely add
power that classical witnesses lack.

But here is the caveat I will not let go unstated, because violating it
invalidates half the popular writing on this subject: **an oracle result is
not evidence about the unrelativized world.** Oracle worlds exist on both
sides of these questions, and any proof technique that survives being handed an
oracle can never settle `P` vs `NP` — or `P` vs `BQP`. Raz and Tal's theorem is
a map of where the real proof must dig, not the proof itself. I take it as the
strongest honest signal that Level II may resolve against classical
sufficiency, and as nothing more.

### The factoring gap

*Attacks P2; currently cuts against itself at P3.*

Shor's algorithm factors integers in quantum polynomial time, and after three
decades of very motivated effort, no classical polynomial-time factoring
algorithm is known [C7]. Factoring is not even expected to be NP-complete [C21], so
the hardness intuition rests on pure algorithmic failure — the world's
cryptographers bet billions that this gap is real. When someone says "quantum
computers are faster," this is usually the entire exhibit.

I have to state the two honest hedges, though. First, "no classical algorithm
is known" is not a lower bound; it is a sociological fact about the last
thirty years. Second, this exact bet has lost before — though the analogy
has limits: primality already had fast randomized tests, so AKS removed the
*randomness*, not the hardness [C13]. The lesson is narrower than "hard
problems fall": it is that a long-standing gap between what was known and
what was believed possible closed by pure mathematics. Factoring is one
brilliant paper away from joining it, and nobody can assign that event a
probability. Meanwhile, at Level III the objection inverts completely: the
classical factoring record stands light-years beyond anything any quantum
device has computed. Shor wins the asymptote and loses every reachable `n`.
Both facts are true, and the second is the one an engineer can act on today.

### Sampling tasks and the collapse theorems

*Attacks P2 conditionally; attacked right back at P3 empirically.*

Aaronson and Arkhipov proved that if a classical algorithm could sample exactly
from the output distribution of a passive linear-optical device — BosonSampling —
in polynomial time, the polynomial hierarchy would collapse to its third level
[C11]. Since essentially nobody believes the hierarchy collapses, this reads
like an existence proof of classically infeasible tasks that modest quantum
hardware already performs. The honest qualifiers: the theorem is conditional,
and its experimentally relevant approximate versions need still more unproved
conjectures. And it is a statement about *sampling*, not *deciding*: hardness
of reproducing an output distribution says nothing about `P` vs `BQP`, which
are decision classes, and a sampling task has no obvious use beyond
demonstrating itself. It is a strong Level II objection, but its load rests
on beliefs, not theorems.

At Level III, though, this objection has been losing the actual encounters.
The celebrated photonic Gaussian BosonSampling experiments were claimed to sit
beyond classical reach — and then Oh, Liu, Alexeev, Fefferman, and Jiang
produced a classical tensor-network algorithm that simulates exactly those
noisy, high-loss devices, undercutting the advantage claim on its own terms
[C14]. Pan, Chen, and Zhang did the same to Google's 53-qubit Sycamore
circuit, sampling it at comparable fidelity on GPU clusters [C23]. This is the
same pattern Tang's classical recommendation-system
algorithm established in algorithms proper (§6): the quantum proposal forces
the classical mathematics to catch up [C6]. The steelman reply — that
classical catch-up exploits noise and finite size, and a large clean device
recovers the advantage — may well be true. But it is a claim about devices
that do not yet exist, argued against classical algorithms that demonstrably
do.

### Nature's own problems

*Attacks the P2 cousin (`NP = QCMA` territory) and P3's motivation.*

The workloads that motivated quantum computing in the first place — ground
states and dynamics of quantum matter — are not innocent here. The Local
Hamiltonian problem is QMA-complete: Kitaev proved it for 5-local terms,
Kempe and Regev pushed it to 3-local, and Kempe, Kitaev, and Regev settled it
for 2-local Hamiltonians [C10]. So the generic physics problem is provably at
least as hard as everything `QMA` — believed strictly harder than anything a
classical verifier can check. If "GPUs suffice" means *suffice for chemistry
and materials*, this objection demands to know how.

Two limits keep it honest. First, QMA-completeness constrains quantum
computers exactly as hard as it constrains classical ones — nobody expects an
efficient algorithm on either side, so this cannot be an argument *for*
waiting for quantum hardware. Second, completeness is worst-case, and the
worst case is already classical in one dimension: for 1D gapped Hamiltonians,
Landau, Vazirani, and Vidick find the ground state in polynomial time [C17].
The instances chemists actually meet are not adversarial constructions, and
the dequantization catalog of §6 exists precisely because real structure keeps
turning out to be classically exploitable.

The sharpest version of this objection is not about ground states at all.
Huang and colleagues prove a noise-robust quantum advantage for *learning from
quantum experiments*, demonstrated to 40 qubits [C24]. But its input is the
quantum system itself, not classical data — exactly the boundary §6 draws.
This objection marks the terrain where the sufficiency hypothesis should
expect its hardest fights — not where it has lost.

### The engineering moat, wielded backward

*Attacks P3 — by pointing out that the moat is all it has.*

Here is the objection from the other flank, aimed at my thesis instead of
supporting it. The best fault-tolerant estimate for factoring a 2048-bit RSA
key is roughly twenty million noisy physical qubits running for hours, given a
surface code at 0.1% gate error — an estimate Gidney and Ekerå produced with
care, and Gidney then revised below one million qubits in 2025 [C8]. Today's
largest processors hold on the order of a thousand noisy physical qubits —
IBM's 1121-qubit Condor — with no fault-tolerant logical algorithm
demonstrated at scale [C20]. The steelman observes: error-correction overhead
is *polynomial* overhead. More precisely, it is polylogarithmic in the target
error and in the circuit size, so it grows — slowly — with the problem, and
is not literally a constant; but it cannot change any complexity class, and the estimate
dropped twenty-fold in six years purely from better software and architecture.
Even `P ≠ BQP`, if proven, would not by itself place `n*` anywhere — a class
separation says nothing about constants — but for the specific algorithms
where a quantum cost model exists, as it does for Shor, a finite `n*` does
exist, and engineering moats only delay it. Betting on
GPU sufficiency from today's standings is betting against a two-sided trend.

I accept the warning and keep the conclusion. The estimate is, precisely as
Gidney and Ekerå present it, a Level III resource gap, not a Level II
statement [C8]. It tells us crossover for factoring sits past every machine
anyone can currently build — which is exactly what practical sufficiency
claims. But the objection is right about the thing that matters: Level III
answers are time-dependent. `R_C` is a moving target, both denominators and
numerators improve every year, and an essay like this one must be falsifiable
each time the hardware generation changes. Which is why the right response to
the strongest objections is not rhetoric — it is a program.

## 8. Turning the conjecture into an experimental research program

Here is where I stop arguing and start proposing. Practical sufficiency is a
per-workload empirical claim, so it deserves a per-workload empirical
procedure — something an engineer can execute this quarter, on real hardware,
with results that mean the same thing to a skeptic. For each problem family
where quantum advantage is anticipated, the loop is:

1. **Name the strongest known quantum algorithm** for the workload, with its
   input assumptions written down, not implied.
2. **Name the strongest known classical algorithm**, the same way.
3. **Equalize the input/output models.** This is the Tang lesson [C6]: an
   exponential gap can be an artifact of granting the quantum side a state
   preparation the classical side was denied. Same data, same access, same
   output — or the comparison is rigged.
4. **Find the structure.** Low rank, locality, sparsity, bounded entanglement,
   stabilizer content — whatever the workload actually has, not what its
   worst case permits.
5. **Attempt a classical reformulation** exploiting that structure: tensor
   networks, randomized linear algebra, quantum-inspired sampling — the §6
   toolbox.
6. **Build the GPU prototype.** Real arrays, real memory traffic, no
   asymptotic hand-waving.
7. **Measure the cost vector** — time `T`, energy `E`, dollars `D`, memory and
   hardware `M` — keeping the components separate, exactly as §4 insists,
   because the scalar hiding place is where bad conclusions breed.
8. **Compare against honest quantum resource estimates** for the same target
   error `ε` — fault-tolerant, error-corrected, in the style of the Gidney
   factoring estimates [C8], not NISQ marketing.
9. **Compute `R_C(n, ε)` and locate the crossover `n*`** — or show none exists
   at reachable sizes. Keep the four claims apart when reporting: an
   asymptotic gap between the two *algorithms* is not a class separation; a
   classical cost curve is an upper bound, not a lower bound; and `n*` is a
   statement about these two implementations at these constants, which is
   all a Level III result ever is. A curve crossing at an instance size
   nobody will ever run is an asymptotic fact, and no amount of Level III
   language will cash it.
10. **State what would falsify sufficiency for this workload**, in advance: a
    measured `R_C > 1` at a reachable `n` with no classical structural rescue
    in sight. If the loop cannot name its own falsifier, it is not research;
    it is advocacy.

Figure 7 draws this as a pipeline next to the familiar hardware-first one.
The hardware-first pipeline waits for a machine, then discovers which problems
fit it. The alternative pipeline models the mechanisms in both directions at
once — quantum algorithm and classical counterattack — and lets the crossover
sizes fall out as measurements. I find the second pipeline clarifying even
where it embarrasses my own hypothesis, because it converts a philosophical
argument into a set of numbers that can be wrong in public.


![Two flow diagrams: a hardware-first pipeline and a structure-first pipeline.](../figures/svg/fig7_pipeline.svg)

*Figure 7. Two research pipelines — wait for the hardware, or look for the missing mathematics.*

## 9. What we can investigate today

I want to end where I began, with the line I could not shake — that quantum
computation may be an alternative *realization* of certain capabilities rather
than a superior *class* of computation, and that the missing ingredient might
turn out to be classical mathematics rather than quantum hardware. A section
of steelman has not shaken it either, though it has taught me exactly which of
my convictions are theorems, which are conjectures, and which are engineering
hunches with a date stamp.

So the guiding principle is modest: **we do not need to prove quantum
computers unnecessary in order to investigate whether waiting for them is.**
Level II may well resolve against me. `P ≠ BQP` would not rescue the argument
for waiting if the crossover sizes stay beyond the reachable world — and the
way to find that out is to measure, not to posture. Model the mechanisms
first; let the outcomes emerge.

If the program of §8 keeps finding classical matches — if the dequantization
pattern of §6 keeps repeating — then the waiting was the unnecessary part, and
we will know it with evidence. If instead it keeps finding honest crossovers
at reachable sizes, then the hypothesis dies where hypotheses should die, in
measurement, and we will at least know *where* the quantum investment is
genuinely needed. Either outcome is a success, and for the same reason: the
question stops being a slogan. I would rather map the boundary of classical
sufficiency than argue about where it might be.
