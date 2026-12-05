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
> 2. **Practical sufficiency hypothesis** (engineering, independent of 1): for many workloads quantum computing is expected to help with, existing massively parallel classical hardware can deliver the required output within the user’s accuracy, deadline and budget [C32].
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
proved either containment. Raz and Tal constructed an oracle relative to which
`BQP` contains a problem outside the entire polynomial hierarchy [C5].
The working assumption in the field, I think it is fair to say, is that the
two classes are
incomparable — each containing things the other misses. I flag this now because
later sections will need it: "quantum computers solve `NP`-problems" is a guess,
not a result; "quantum computers can't help with `NP`-problems" is a guess, not
a result.

Now the first of the two equalities in my shorthand, and why it comes nearly
free if the quantum mechanism can be collapsed. Suppose `P = BQP` in the form
that actually matters — extended to promise problems [C2], i.e. `PromiseBQP ⊆
PromiseP`: every promised question of the form "this classically-described
quantum circuit accepts with probability at least two-thirds, or at most
one-third; which?" is decidable in deterministic polynomial time. Call that
decider `D`. An NP verifier guesses a classical witness `w`, builds the
quantum verifier circuit for `(x, w)`, and runs `D` on its description.

On a yes-instance at least one witness makes the circuit accept with
probability at least two-thirds, so at least one guess succeeds. Other
witnesses on that same instance may give probability one-half, where `D`
can answer either way. On a no-instance every witness gives probability at
most one-third, so every guess fails. That is enough for the existential
verifier. Since deterministic verification is a special case of quantum
verification, the promise classes coincide: `PromiseNP = QCMA` [C28].
The same reasoning gives `PromiseMA = PromiseNP`. Restriction to total
languages gives the `NP = QCMA` shorthand in the banner. The proof uses
the promise-class hypothesis to obtain `D`.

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

The thesis lives at Level III. To test it, I first need to say what a user
would accept. Fix the instances, the requested output, a maximum error
`ε`, a deadline, a budget, and the hardware available. An implementation
suffices for that workload if it delivers the output within every required
limit. With a one-hour deadline and all other requirements met, a ten-minute
GPU run suffices even if a quantum computer could finish in one minute.
If the GPU takes two hours and the quantum computer three, both miss the deadline.

There is a second question I can ask once I have comparable costs. Write
`C_GPU(n, ε)` and `C_QC(n, ε)` for the cost of producing that same output at
size `n`. Time, energy, dollars and peak memory are different quantities.
For each comparable cost measure separately, define

> `R_C(n, ε) = C_GPU(n, ε) / C_QC(n, ε)`

where `R_C < 1` is a classical advantage, `R_C = 1` is parity, and `R_C > 1` is
a quantum advantage. If a crossover exists at all, it sits at

> `n* = inf { m : R_C(n, ε) > 1 for all n ≥ m }`

— the smallest problem size past which the quantum machine *stays* the better
buy. The distinction from the first `n` at which `R_C > 1` matters: curves can
touch at parity and separate again, or trade places more than once, and only
the sustained onset deserves the name. When adjacent samples of continuous cost curves change order, they bracket
a crossing that can be estimated by interpolation. A finite sample can show
sustained advantage only at the observed sizes. Extending it beyond those
sizes requires a justified model.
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
plane according to which model has the lower cost. Whether either one fits
a real deadline or budget requires an absolute cost in the corresponding units. A workload is a trajectory through this plane, and the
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

*Figure 6. Relative cost in the illustrative model `R_C(n, h) = n³ / h`. The contour marks equal cost. Testing sufficiency also requires an absolute workload budget.*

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
always friendly. For QRAM-based linear regression, Gilyén, Song, and Tang
reduce the exponent of the condition number in a classical sampling-time
bound from 28 to 12 [C25]. Even with the other parameters fixed, a twelfth
power can be expensive. The result gives us an algorithm to benchmark.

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
relevant sizes (Gidney and Ekerå, then Gidney [C8]) are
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
dynamics regime remains outside those dequantization results [C22]. What dequantization changes is the burden of proof.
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
serious disputes it. Some objections concern decision problems, others concern sampling or the
power of quantum witnesses. The ones that bear directly on an engineering
decision need evidence about a workload and its requirements.

### Oracle worlds where quantum beats everything

*Attacks P2 — tractability.*

In Raz and Tal's construction, one quantum query distinguishes two input
distributions with advantage `Ω(1/log N)`, where the input has length `2N`.
The advantage can shrink with input size. Their reductions yield a
bounded-error promise-problem separation and an oracle relative to which
`BQP ⊄ PH` [C5]. Any account of quantum polynomial time must explain how
a classical simulation would get around this black-box example.

There is a different question on the witness axis. Aaronson and Kuperberg
separated `QMA` from `QCMA` relative to a quantum oracle. Natarajan and
Nirkhe obtained a distributional separation, and Bostanci and colleagues
proved a classical-oracle separation [C12]. Even if quantum witnesses gave
strictly more power in our world, classical-witness verification could still
satisfy `NP = QCMA`. The two statements can hold together. The oracle
results leave their unrelativized counterparts open.

### The factoring gap

*Challenges P2. Practical cost is a separate question.*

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
probability. At Level III a comparison needs two costs for the same
factoring task. The quantum resource estimates below supply one side [C8].

### Sampling tasks and the collapse theorems

*Challenges efficient classical sampling. Experiments test particular devices and observables.*

Aaronson and Arkhipov showed that an exact polynomial-time classical sampler
for ideal BosonSampling would collapse the polynomial hierarchy to its third
level [C11]. Extending the hardness argument to approximate sampling requires
additional conjectures. The theorem concerns output distributions. P2 asks
about decision problems.

What counts as matching a device? Oh and colleagues used a tensor-network
sampler to challenge the high-loss Gaussian BosonSampling experiments they
studied [C14]. In a separate experiment on random circuits, Pan, Chen, and
Zhang generated a million uncorrelated samples of the 53-qubit Sycamore
circuit in about 15 hours on 512 GPUs, at a reported fidelity of 0.0037 [C23].
That is a measured classical cost for a specified output.

The December 2026 picture includes Jiuzhang 4.0. Liu and colleagues report a
Gaussian BosonSampling experiment with 1,024 squeezed states in 8,176 modes
[C30]. In a preprint, Goodman and colleagues compare an approximate classical
sampler with experiment using observables including grouped photon-count
distributions. On their tests, they report closer agreement with ideal
predictions than the experimental samples achieve [C31]. A user who needs
grouped counts can test those counts directly. A user who needs draws from
the full joint distribution needs a guarantee on that distribution. Agreement
on selected statistics alone leaves that question open.

### Nature's own problems

*Challenges practical sufficiency for physical workloads.*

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
waiting for quantum hardware. Second, useful subclasses have additional
structure. For one-dimensional local Hamiltonians with a unique ground state and a constant spectral gap,
Landau, Vazirani, and Vidick give a randomized polynomial-time algorithm
that approximates the ground state [C17].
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

How long can an engineer count on the hardware gap? For RSA-2048, Gidney
and Ekerå estimated about eight hours using 20 million noisy physical
qubits. Under the same physical error and timing assumptions, Gidney's
2025 design trades space for time, using fewer than one million qubits
with an estimated runtime under a week [C8]. The qubit count fell by more than a factor of twenty.
The runtime grew. Which trade is attractive depends on the deadline.

For historical scale, IBM announced its 1,121-qubit Condor processor in
December 2023 [C20]. Comparing that device with a proposed fault-tolerant
machine illustrates an engineering gap. Both factoring estimates concern
the quantum side at one key size. Locating a crossover would require
comparable classical and quantum costs across sizes for a chosen metric.
Establishing that an available GPU suffices for RSA-2048 would require
a classical run or defensible bound within a specified deadline and budget.
The cited estimates establish neither result. What they do give us is
a reason to revisit projected costs when algorithms or hardware change.

## 8. Turning the conjecture into an experimental research program

Here is where I stop arguing and start proposing. Practical sufficiency is a
per-workload empirical claim, so it deserves a per-workload empirical
procedure — something an engineer can execute this quarter, on real hardware,
with results that mean the same thing to a skeptic. Before running it, I would
choose a finite list of workload families, say how they were selected, and
set the fraction that would count as “many” [C32].
Each family needs a fixed instance set or sampling rule and a rule for how
many instances must pass. Failed and inconclusive trials stay in the report.

1. **Write down the acceptance test.** Specify the input and output, useful
   instance sizes, error metric and tolerance, required success probability,
   deadline, and hard spending or hardware limits. For repeated trials, specify
   the repetitions and how uncertainty will affect the verdict.
2. **Choose the baselines.** Name the classical and quantum algorithms, the
   structure they exploit, and what each receives as input. Charge both for
   preparing their input and returning the requested output [C6]. For repeated
   queries, record how often preparation costs can be shared.
3. **Run the classical implementation.** Include a reference answer or an
   independent correctness check. Measure end-to-end wall time and peak memory.
   Record hardware, energy and price where relevant, and identify any estimates.
   Report which limits the implementation meets. A missed limit rules out that
   implementation under the tested conditions. If all measured limits are met
   and a required quantity is missing, the verdict stays open.
4. **Compare a quantum implementation where evidence permits.** Apply the same
   acceptance test. A published resource estimate can supply a projection [C8].
   Record its hardware assumptions, error budget, repetitions and readout costs.
   If a necessary cost is missing, leave that comparison open. A classical
   pass can already answer whether the work can be done today.
5. **Report sufficiency and relative advantage separately.** Give the pass
   count over the declared workload set. For each comparable metric, report
   `R_C` with the inputs marked measured or estimated. Report a crossover only
   for sizes and implementations the evidence supports. A ratio with a projected
   denominator is itself a projection.

Figure 7 sketches the algorithm comparison. The engineering decision also
needs the acceptance test in step 1. That gives me something I can learn from
even when the quantum side has only a resource estimate.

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
Level II may well resolve against me. An engineer can still use a GPU that
delivers the requested answer on time and within budget. Where that GPU
falls short, a matched quantum estimate can help decide what to try next.

If the tested classical implementations meet the declared requirements for
at least the target fraction of workloads, those users can act now. If the pass count
falls short even allowing for unresolved cases, the tested implementations
miss the stated target. The failed cases tell us where better algorithms or
different hardware would be worth investigating. A quantum implementation
that meets a requirement the classical baseline misses would give us a
specific reason to pursue it. That is the boundary I would like to measure.
