> **RESOLVED (with one caveat):** This is raw first-pass helper output (kimi-k3,
> no web access). Every `UNVERIFIED`/low-confidence item below was checked by the
> shepherd against primary sources and recorded in **`CLAIMS.md`** (20 verified
> rows). One exception: the Fowler et al. 2012 `~10^9` physical-qubit factoring
> figure (note 03, FT-8) could not be confirmed — the paper is real, that number
> is not used; the article uses the verified Gidney-Ekerå 20M-qubit estimate.
> `CLAIMS.md` is authoritative: read these notes for reasoning, cite from it.

# Slice 02 — Dequantization and Quantum-Inspired Classical Algorithms

Research slice for *Classical Computational Sufficiency* ("What if we don't
need to wait for quantum computers?"). This file surveys the strongest
evidence for the classical side: classical algorithms that absorbed, matched,
or eroded claimed quantum speedups. It also marks the border where no
comparable classical algorithm is known.

**Verification policy.** Every factual claim in the prose has a row in the
[claims ledger](#claims-ledger) at the bottom (columns: Claim | Kind |
Best-known source | Confidence). Sources that I could not pin to a venue/year
from memory are marked `NOW VERIFIED→CLAIMS.md` with low confidence — the shepherd must
confirm or replace these before any claim is promoted to `CLAIMS.md`.

**Status vocabulary used throughout:**

- **Eliminated** — a classical algorithm exists with comparable asymptotic
  guarantees under matched input-access assumptions (up to polynomial
  factors). The super-polynomial speedup claim is dead.
- **Reduced** — the claimed exponential gap collapses to a polynomial gap, or
  the classical cost is exponential only in a *resource parameter* (T-count,
  entanglement width, treewidth) rather than in problem size, or the practical
  margin eroded while the asymptotic separation survives conditionally.
- **Intact** — no comparable classical algorithm is known; a super-polynomial
  separation still stands (sometimes conditionally on a complexity
  assumption).

---

## 1. The frame: input access (sample-and-query vs QRAM)

Dequantization arguments live or die on one bookkeeping question: *what does
each side get for free?* Quantum machine-learning (QML) algorithms typically
assume the input is available as a quantum state (amplitude encoding) or via
QRAM — coherent addressable access to classical data in superposition
(Giovannetti–Lloyd–Maccone). The quantum algorithm then runs in time
polylogarithmic in the data dimension.

Tang's classical model, **sample-and-query (SQ) access**, grants a classical
algorithm: (i) entry queries in O(1); (ii) the ability to sample row index i
with probability proportional to ‖A_{i,·}‖² and, within a row, column j with
probability |A_{ij}|²/‖A_{i,·}‖²; and (iii) knowledge of row/column norms.
This is the classical shadow of Born-rule sampling: measuring an amplitude
encoding of a row samples exactly the squared-norm distribution, so SQ access
is no stronger than the quantum access it mirrors — if anything it is the
quantum algorithm's access model translated into classical vocabulary.
Conversely, efficient quantum state preparation from QRAM-stored data yields
SQ-comparable sampling power; the models are designed to be compared
(Tang, STOC 2019; Tang, PRX Quantum 2022).

Two fine-print points do the damage:

1. **Loading is not free on either side.** Building amplitude encodings of
   arbitrary classical vectors costs a number of gates linear-to-exponential
   in the data size; raw SQ data structures likewise cost a linear pass to
   build (norm precomputation). Exponential speedups in QML are almost always
   stated *after* access is granted, hiding a linear-time (or worse)
   preparation stage on one or both sides (Aaronson's "read the fine print"
   critique; Plesch–Brukner state-preparation bounds).
2. **QRAM is a hypothesis, not an existing device.** Architectures have been
   proposed, but fault-tolerant QRAM at the scales QML papers assume remains
   unbuilt and its overhead is contested (more recent critique: Jaques–Rattew
   survey — see NOW VERIFIED→CLAIMS.md row C56).

**Essay takeaway.** The dequantization program's core move is *matching the
input model*. Once the classical algorithm gets exactly the sampling access
the quantum algorithm implicitly relies on, several headline exponential
speedups collapse to polynomial ones. This is directly load-bearing for the
essay's "engineering hypothesis": where the residual gap is polynomial,
parallel classical hardware can plausibly close it before fault-tolerant
quantum hardware exists.

---

## 2. Case study: recommendation systems and the dequantization program

### 2.1 The quantum algorithm (Kerenidis–Prakash)

Kerenidis and Prakash gave a quantum algorithm for recommendation systems:
given an m×n user–product preference matrix that is well-approximated by
rank k and stored in an efficient quantum data structure (QRAM-style), it
samples a good recommendation for a user in time polylog(mn)·poly(k) — an
*exponential* speedup in dimension over any classical algorithm that reads
the matrix (Kerenidis & Prakash, ITCS 2017).

The speedup relied on a stack of structure:

- **Low effective rank.** The preference matrix is assumed close to a
  rank-k matrix, so the relevant state lives in a k-dimensional subspace.
- **ℓ² (squared-norm) concentration of mass.** Sampling by squared entry
  weight is exactly what measurements of amplitude encodings do for free.
- **QRAM state preparation.** The matrix is assumed already coherent in
  memory; preparation cost excluded.

Crucially, the first two structures are *not intrinsically quantum* — they are
the same structures randomized numerical linear algebra had been exploiting
classically for two decades (§3). Only the third looked quantum-native, and
that is an input-access assumption, not an algorithmic one.

### 2.2 Tang's dequantization

Ewin Tang, then an undergraduate, gave a classical algorithm under SQ access
that samples recommendations in poly(k, 1/ε)·polylog(mn) time, using
length-squared row/column subsampling in the style of
Frieze–Kannan–Vempala. The claimed exponential speedup for recommendation
systems was thereby **eliminated**: with matched input access, quantum and
classical differ by at most polynomial factors (Tang, STOC 2019). The word
"dequantize" entered the field's vocabulary around this result (Aaronson,
informal, 2018).

Same pattern, repeated across QML:

- **PCA / clustering.** Tang gave SQ classical algorithms dequantizing the
  quantum principal component analysis of Lloyd–Mohseni–Rebentrost and the
  quantum supervised clustering of Lloyd–Mohseni–Rebentrost (Tang, arXiv
  preprint 2018).
- **Least-squares / stochastic regression.** Gilyén–Lloyd–Tang gave
  quantum-inspired classical regression with logarithmic dimension
  dependence (arXiv preprint 2018); later improvements (Gilyén–Song–Tang,
  NOW VERIFIED→CLAIMS.md) tightened the bounds. This family covers much of what quantum
  support-vector machines (Rebentrost–Mohseni–Lloyd, PRL 2014) and related
  quantum ML primitives claimed.
- **Low-rank matrix approximation.** Chia, Gilyén, Li, Lin, Tang, and Wang
  developed SQ-based classical low-rank approximation recovering essentially
  the full speedup that quantum low-rank linear algebra achieves in this
  model (STOC 2020).
- **Semidefinite programming.** Quantum SDP solvers (Brandão–Svore, FOCS
  2017) were partially dequantized for Low-rank-input regimes by
  Chia–Li–Lin–Tang (NOW VERIFIED→CLAIMS.md).
- **Synthesis.** Tang's PRX Quantum paper (2022 — venue to be verified)
  argues systematically that the super-polynomial speedups of QPCA-type
  algorithms depend on strong state-preparation assumptions; under matched
  access models, low-rank linear-algebraic ML admits at most polynomial
  quantum speedups.

Tang's results do **not** say *all* exponential QML speedups die. The live
possibility is problems whose input is natively a quantum *object* — a state
or process to be learned — where no classical input-access analogue exists by
definition (cf. quantum advantages in learning from experiments,
Huang–Broughton et al. — NOW VERIFIED→CLAIMS.md). The dequantized zone is precisely
"classical data in, classical answer out."

### 2.3 What survived, and practical caveats

Even where dequantization succeeds, two residual quantum edges are claimed:

1. A **polynomial** speedup (e.g., in rank, condition number, or precision
   exponents) may remain. For the essay's purposes this is the relevant
   regime: polynomial gaps are hardware-closable.
2. The SQ classical algorithms carry heavy polynomial overhead in k, the
   condition number κ, and 1/ε. Arrazola, Delgado, Bardhan, and Lloyd
   (Quantum, 2020) analyzed quantum-inspired algorithms in practice and found
   they do not beat well-tuned conventional classical heuristics on realistic
   data. "Dequantized" is a worst-case asymptotic statement, not a practical
   one — worth stating honestly in the essay, since it also cuts against
   overclaiming the classical side.

**Verdict: eliminated** (exponential advantage) for low-rank, classical-data
ML primitives; **reduced** to at-most-polynomial advantage there; practical
superiority of either side unproven (empirical, Arrazola et al. 2020).

---

## 3. The classical substrate: randomized numerical linear algebra

The intellectual substrate of dequantization predates quantum machine
learning by more than a decade:

- **Johnson–Lindenstrauss (1984):** random projections preserve Euclidean
  geometry of point sets — foundation of sketching.
- **Frieze–Kannan–Vempala (FOCS 1998; J. ACM 2004):** fast Monte Carlo
  low-rank approximation by length-squared row sampling — the exact sampling
  primitive Tang's SQ model later re-uses. Additive-error guarantee in
  sublinear time.
- **Drineas–Kannan–Mahoney (SIAM J. Comput. 2006):** randomized matrix
  multiplication and leverage-score sampling; the CUR family.
- **Sarlós (FOCS 2006):** improved approximation of large matrices via random
  projections.
- **Halko–Martinsson–Tropp (SIAM Review 2011):** the standard randomized-SVD
  framework; near-optimal rank-k approximation with input reading typically
  linear in the nonzero entries.
- **Clarkson–Woodruff (STOC 2013):** low-rank approximation and regression in
  input-sparsity time, essentially optimal sketching.
- **Woodruff (Foundations & Trends 2014):** unifying monograph on sketching
  for numerical linear algebra.

Two interpretive points follow. First, ℓ²/squared-norm importance sampling —
the thing measurement gives a quantum algorithm "for free" — was already the
classical RandNLA workhorse; quantum ML implicitly imported a classical
access model and then compared against classical algorithms denied that
model. Second, RandNLA's standard guarantees are *relative to the best
rank-k answer* with sampling error, not exact linear algebra; the SQ/quantum
comparison inherits that error model, which matters when the essay's
engineering hypothesis invokes "good enough" classical answers.

**Access caveat:** RandNLA's sublinear routines rely on sampling access akin
to SQ; its linear-time randomized routines read the input once. Neither is
analogous to QRAM; there is no input-model asymmetry *within* the classical
literature — the asymmetry existed only between QML papers and the classical
algorithms they benchmarked against.

**Verdict:** not a quantum-vs-classical case at all; it is the arsenal the
classical side already held. Its existence explains *why* dequantization was
possible within months of a capable person looking (interpretation).

---

## 4. Stabilizer/Clifford simulation: Gottesman–Knill and the T-count frontier

**Theorem (Gottesman–Knill).** Quantum circuits built from Clifford-group
gates (H, S, CNOT), acting on stabilizer input states, with Pauli measurements
— including adaptive measurements and classical feedforward — are simulable
in polynomial time on a classical computer, by tracking stabilizer generators
(Gottesman, "The Heisenberg representation of quantum computers," 1998;
Aaronson–Gottesman improved tableau simulation, PRA 2004).

- **Structure the speedup would have relied on:** entangling power. Stabilizer
  states include maximally entangled cluster and GHZ-type states — so this
  class is highly entangled yet classically trivial. Direct demonstration
  that *entanglement alone is not sufficient* for quantum computational
  advantage.
- **Classical exploitation:** the stabilizer formalism exploits the algebraic
  structure (Clifford group normalizes the Pauli group), not any sampling
  assumption.
- **Input-access caveat:** none in the SQ/QRAM sense; the input is the circuit
  description, identical for both simulators.
- **Verdict: eliminated** for Clifford-only circuits — including error
  correction circuits, which is why surface-code classical decoders and
  stabilizer EC simulation are tractable engineering tools.

**The frontier moves to magic.** Clifford+T is universal for quantum
computation (standard; see Nielsen–Chuang / Boykin et al. — confidence flags)
and magic-state distillation (Bravyi–Kitaev, PRA 2005) makes the cost of
universality scale with the T-count. Classical simulation of universal
circuits is then exponential *in the number of T gates*, not in circuit size:
Bravyi–Gosset (PRL 2016) gave simulation with cost ~2^{c·t} with c
substantially below 1 and near-quadratic (in n) Clifford-dominated overhead;
Bravyi–Smith–Smolin (PRX 2016) and the stabilizer-rank program (Bravyi et
al., Quantum 2019) reduced the exponent further via low-rank stabilizer
decompositions. The resource-theoretic framing (non-stabilizer-ness =
"magic" as the fuel of advantage) was systematized by Veitch et al. (NJP
2014).

**Verdict for universal circuits: reduced, not eliminated** — classical cost
is parameterized-exponential in quantumness (T-count/mana), and the exponent
constant keeps being ground down, but no polynomial classical simulation of
general Clifford+T circuits is known or expected (that would collapse BQP into
classical poly time — interpretation linking to C2/C3 in CLAIMS.md).

---

## 5. Tensor-network simulation

**Core result (Vidal, PRL 2003).** A quantum computation on n qubits whose
entanglement across every contiguous cut stays bounded (Schmidt rank χ, or
entanglement entropy ≤ log χ) is classically simulable with cost polynomial in
n and exponential only in log χ — i.e., matrix-product-state (MPS) simulation.
"Efficient classical simulation of slightly entangled quantum computations."

- **Structure relied on by a claimed speedup:** rapid, extensive entanglement
  growth. Where entanglement grows only slowly or stays area-law-bounded, the
  quantum state's effective description stays small.
- **Classical exploitation:** direct — MPS/DMRG/PEPS are the classical
  data structures for exactly that low-entanglement structure. The lineage is
  the density-matrix renormalization group (White, PRL 1992), its MPS
  formulation (Östlund–Rommer 1995), and standard reviews (Schollwöck RMP
  2005; Schollwöck Annals of Physics 2011), extended to 2D by projected
  entangled-pair states (Verstraete–Cirac, 2004 — NOW VERIFIED→CLAIMS.md bibliographic
  details).
- **Area laws make the structure principled.** Gapped 1D local Hamiltonian
  ground states obey an entanglement area law (Hastings, JSTAT 2007; review
  Eisert–Cramer–Plenio RMP 2010), and there is a rigorous polynomial-time
  classical algorithm for ground states of gapped 1D local Hamiltonians
  (Landau–Vazirani–Vidick, Nature Physics 2015; related area-law/AGSP
  machinery, Arad–Kitaev–Landau–Vazirani, NOW VERIFIED→CLAIMS.md details).
- **The ceiling is treewidth.** For general circuits, Markov–Shi (SIAM J.
  Comput. 2008) showed tensor-network contraction simulates any circuit with
  cost exponential in the treewidth of the circuit's underlying graph —
  converting "how quantum is it?" into a classical graph-theoretic quantity.
- **Access caveat:** none of the SQ/QRAM kind. Input is a local Hamiltonian
  or circuit description for both sides.

**Status in 2D and beyond.** No general polynomial classical method is known
for higher-dimensional or highly entangled instances, and none is expected in
general: the local Hamiltonian problem is QMA-complete for k-local
Hamiltonians (Kitaev–Shen–Vyalyi 2002; 2-local: Kempe–Kitaev–Regev 2006) —
so a generic classical solver would collapse QMA into NP.

**The empirical erosion campaign: random circuit sampling (RCS).** Google's
2019 experiment (Arute et al., Nature 2019) claimed a sampling task in ~200 s
that classical supercomputers would need ~10,000 years for. Classical
tensor-network work then eroded that estimate by many orders of magnitude:

- IBM's team argued the estimate ignored secondary storage, projecting
  days-class runs (Pednault et al., arXiv preprint 2019).
- Pan & Zhang simulated the Sycamore circuits with tensor-network methods on
  GPU clusters, collapsing the sampled-bitstring cost to hours-seconds scales
  (PRL 2022; exact bibliographic details NOW VERIFIED→CLAIMS.md-low).
- Liu et al. reported near-"real-time" classical simulation of the 53-qubit
  supremacy circuit on a Sunway supercomputer (SC 2021, Gordon Bell Prize),
  i.e., within a small factor of the quantum device's wall-clock for the same
  task.

Note what did and did not fall: the specific engineering headline
("10,000 years") fell; the *asymptotic* separation for ideal RCS survives
conditionally (§7.3), and the quantum device still wins wall-clock on the
largest instances — **reduced, not eliminated**, and the direction of travel
is classical catch-up exactly where the essay's "GPU ≈ QC" hypothesis points.

---

## 6. Restricted entanglement and matchgates

**Jozsa–Linden (Proc. R. Soc. Lond. A 2003).** For pure-state quantum
computation, if entanglement stays confined to blocks of size independent of
n (no extensive bipartite entanglement across most cuts), the computation is
simulable in classical polynomial time. Contrapositive: an exponential
pure-state quantum speedup *requires* entanglement that grows with n in a
specific extensive sense. This pairs with Vidal (§5): bounded entanglement ⇒
classical; with Gottesman–Knill (§4): maximal entanglement ⇏ quantum
advantage. So entanglement is (in this model) necessary-ish, never
sufficient.

Caveats, honestly flagged: the necessity statement is model-dependent. The
one-clean-qubit model (Knill–Laflamme, PRL 1998) achieves trace estimation
with (apparently) exponential speedup and no/vanishing entanglement in the
relevant registers (Datta–Flammia–Caves, PRA 2005), and no classical
simulation is known — entanglement cannot be the whole story of quantum
advantage.

**Matchgates / free fermions.** Valiant (2002) defined matchgate circuits,
simulable classically in polynomial time; terhal–DiVincenzo (PRA 2002) gave
the equivalent result for noninteracting-fermion circuits; Knill related
fermionic linear optics to matchgates (arXiv preprint 2001 — NOW VERIFIED→CLAIMS.md
details). Adding certain single non-matchgate resources restores
universality. Structure: the circuits correspond to Gaussian/free-fermion
dynamics, whose classical simulability follows from determinant/Pfaffian
structure — another case where the would-be quantum speedup rests on a
structure classical linear algebra already owns.

---

## 7. Where NO comparable classical algorithm is known

The essay needs this section verbatim: dequantization is not universal, and
the strongest counterexamples to blanket classical sufficiency are here.

### 7.1 Factoring (the flagship)

Shor's algorithm factors integers and computes discrete logarithms in
polynomial time on a quantum computer (FOCS 1994; SIAM J. Comput. 1997). No
classical polynomial algorithm is known for either problem; the best
classical factoring method, the general number field sieve, runs in
heuristic subexponential (L[1/3]) time (Buhler–Lenstra–Pomerance, in
Lenstra & Lenstra eds., 1993). Crucially, nothing in the dequantization
program touches it. The speedup's structure — coherent Fourier sampling over
an exponentially large superposition to extract a period — has no known
classical sampling or sketching analogue; SQ-style access does not apply,
because there is no large classical *input matrix* whose low-rank structure
is being exploited. **Status: intact.** This is the standing counterexample
to "Classical ≡_poly Quantum" (i.e., to P = BQP restricted to
number-theoretic promise problems — C2/C3 in the repo ledger).

### 7.2 BQP-complete tasks: linear systems and dynamics

- **HHL.** The quantum linear-systems algorithm (Harrow–Hassidim–Lloyd, PRL
  2009) produces a quantum *state* encoding the solution of a sparse,
  well-conditioned linear system in time polylog in the dimension. Two
  caveats matter for the essay: the readout is a quantum state (estimating
  an entry costs extra), and state preparation of the right-hand side is
  assumed. But HHL also proved the problem is **BQP-complete**: a classical
  poly-time simulator of HHL would put all of BQP in classical poly time
  (assuming standard separations). Dequantization results (§2) cover the
  *low-rank* special case with classical inputs — the generic sparse,
  high-rank case remains quantum-hard territory. **Status: intact**
  (conditional on BQP ≠ BPP, conjectured).
- **Generic quantum dynamics.** Simulating general local-Hamiltonian time
  evolution is BQP-complete essentially by Feynman's original motivation
  (1982; Deutsch 1985; Bernstein–Vazirani defined BQP in 1997). No classical
  polynomial simulation is known for the general case; all known dequantized
  or classically tractable dynamics pass through low entanglement, free
  fermions, or Clifford structure (§§4–6).

### 7.3 Sampling separations (conditional)

- **Boson sampling.** Aaronson–Arkhipov (STOC 2011 / Theory of Computing
  2013): exact classical simulation of linear-optical sampling would collapse
  the polynomial hierarchy, since output probabilities are #P-hard to
  compute; the approximate case additionally relies on two conjectures about
  Gaussian permanent estimation.
- **RCS worst case.** Bouland–Fefferman–Nirkhe–Vazirani (Nature Physics
  2019): computing ideal RCS output probabilities is #P-hard, so exact
  classical simulation of the supremacy circuits collapses PH; the noisy,
  approximate regime relevant to §5's classical catch-up is where hardness
  assumptions get delicate.
- **Oracle separations.** Simon's problem has an exponential classical query
  lower bound and a polynomial quantum algorithm (FOCS 1994; SIAM J. Comput.
  1997) — genuine, but it is oracle-relative, hence does not by itself
  separate P from BQP in the real world. Likewise Raz–Tal (cited in the repo
  ledger, C5) gives an oracle separation of BQP from PH.

**Reading for the essay.** The intact cases share a profile the dequantized
cases lack: the quantum speedup exploits *global coherent interference over
exponentially many amplitudes* (period finding, generic dynamics, output
amplitudes), not *low-rank / ℓ²-concentration structure of a classical input*.
That structural distinction is the cleanest current predictor of which side
of the line a task falls on (interpretation).

---

## 8. Synthesis matrix — the four questions, per topic

| Topic | Structure the quantum speedup relied on | Do classical methods exploit it? | Input-access caveat (SQ vs QRAM) | Verdict |
|---|---|---|---|---|
| Recommendation systems (Kerenidis–Prakash→Tang) | Low rank + ℓ²-concentration; QRAM state prep | Yes — SQ length-squared sampling (FKV lineage) | Decisive: quantum model grants QRAM; matched SQ kills the exp gap | Eliminated (exp); ≤poly residual |
| QPCA, clustering, regression, low-rank lin-alg | Low rank + amplitude access | Yes — Tang 2018; Gilyén–Lloyd–Tang; Chia et al. | Same SQ-vs-QRAM matching | Eliminated (exp) for classical-input tasks |
| Quantum SDP (low-rank inputs) | Low rank + sparsity access | Partially — Chia–Li–Lin–Tang | Same model comparison | Reduced (partially dequantized; NOW VERIFIED→CLAIMS.md details) |
| HHL linear systems (general sparse) | Coherent superposition + phase estimation; QRAM/state prep | Only in low-rank regime; general case BQP-complete | Output is a quantum state; no classical readout analogue | Intact (conditional on BQP≠BPP) |
| Stabilizer/Clifford circuits | Entangling gates (but Clifford algebra is classically trackable) | Yes — stabilizer formalism (Gottesman–Knill) | None | Eliminated |
| Universal Clifford+T circuits | Magic/T resources | Partially — exponential in T-count, exponent shrinking | None | Reduced (resource-parameterized) |
| Matchgate / free-fermion circuits | Nearest-neighbor matchgates ≡ free fermions | Yes — Pfaffian/determinant structure | None | Eliminated |
| Bounded-entanglement pure-state QC | (Lack of) extensive entanglement | Yes — MPS (Vidal), block methods (Jozsa–Linden) | None | Eliminated in that regime |
| Gapped 1D ground states | Area-law entanglement | Yes — MPS/DMRG; rigorous poly algorithm | None | Eliminated (1D gapped); QMA-complete in general |
| Random circuit sampling | High-volume entanglement; #P-hard amplitudes | Partially — treewidth-exponential contraction; practical estimates collapsed | None | Reduced in practice; intact asymptotically (conditional) |
| Factoring / discrete log | QFT period-finding over superposition | No comparable classical exploitation known | SQ model inapplicable — no large classical matrix | Intact |
| Simon's problem / oracle separations | Global property of oracle function | No (provable classical lower bounds) | Oracle model, not SQ/QRAM | Intact but oracle-relative |
| Learning from quantum data | Input is a quantum state/process | No classical input-access analogue exists | Inverts the comparison: no classical access possible | Intact (early; NOW VERIFIED→CLAIMS.md cites) |

---

## Claims ledger

Confidence: high = venue/year recalled reliably; med = result recalled
reliably, bibliographic details should be checked; low = citation
deliberately marked NOW VERIFIED→CLAIMS.md. Every `theorem`/`empirical` row needs
shepherd verification before promotion to `CLAIMS.md`.

| Claim | Kind | Best-known source | Confidence |
|---|---|---|---|
| CL-01: QRAM provides coherent superposition access to classical data; architectures proposed but overhead contested | engineering/interpretation | Giovannetti, Lloyd, Maccone, Phys. Rev. Lett., 2008 | high |
| CL-02: Preparing arbitrary n-qubit amplitude encodings of classical vectors costs gates exponential in n in the worst case (~linear in the 2^n-sized vector) | theorem | Plesch & Brukner, Phys. Rev. A, 2011 | med |
| CL-03: SQ (sample-and-query) access = entry queries + squared-norm row/column sampling + norm knowledge; supports polylog-dimension classical algorithms | theorem (model definition) | Tang, STOC, 2019 | high |
| CL-04: SQ access is the classical analogue of Born-rule sampling of amplitude-encoded data; QML access models translate to SQ-like classical access | interpretation | Tang, PRX Quantum, 2022 (venue to verify) | med |
| CL-05: Quantum ML exponential speedups are typically conditional on an input-access model whose loading cost is excluded from the stated runtime | interpretation | Aaronson, Nature Physics ("Read the fine print"), 2015 | high |
| CL-06: Kerenidis–Prakash quantum recommendation system: polylog(mn)·poly(k) per sample for approximately rank-k preference matrices, given QRAM-type access, claiming exponential speedup | empirical | Kerenidis & Prakash, ITCS, 2017 | high |
| CL-07: Tang's classical recommendation algorithm under SQ access runs in poly(k, 1/ε)·polylog(mn), eliminating the exponential speedup | theorem | Tang, STOC, 2019 | high |
| CL-08: After dequantization, quantum recommendation systems retain at most a polynomial speedup over classical under matched access | theorem/interpretation | Tang, STOC 2019; Tang, PRX Quantum 2022 | high |
| CL-09: The term "dequantize" was popularized for Tang-style results by Aaronson | interpretation (informal) | Aaronson, Shtetl-Optimized blog, 2018 | med |
| CL-10: Lloyd–Mohseni–Rebentrost quantum PCA achieves its speedup via density-matrix exponentiation on prepared states | empirical | Lloyd, Mohseni, Rebentrost, Nature Physics, 2014 | high |
| CL-11: Tang gave SQ classical algorithms for PCA and supervised clustering dequantizing the corresponding quantum algorithms | theorem | Tang, arXiv preprint, 2018 | high |
| CL-12: Quantum support vector machine claims exponential speedup for big-data classification under QRAM access | empirical | Rebentrost, Mohseni, Lloyd, Phys. Rev. Lett., 2014 | high |
| CL-13: Gilyén–Lloyd–Tang gave quantum-inspired classical stochastic regression with logarithmic dimension dependence | theorem | Gilyén, Lloyd, Tang, arXiv preprint, 2018 | med |
| CL-14: Chia–Gilyén–Li–Lin–Tang–Wang developed quantum-inspired classical low-rank approximation essentially recovering the quantum speedup in the SQ model | theorem | Chia et al., STOC, 2020 | med |
| CL-15: An improved quantum-inspired classical linear regression algorithm exists (Gilyén–Song–Tang) | theorem | NOW VERIFIED→CLAIMS.md (Gilyén, Song, Tang; venue/year not pinned) | low |
| CL-16: Brandão–Svore quantum SDP solver gave quantum speedups for semidefinite programs | theorem | Brandão & Svore, FOCS, 2017 | med |
| CL-17: Classical SQ-based algorithms partially dequantize low-rank quantum SDP speedups | theorem | NOW VERIFIED→CLAIMS.md (Chia, Li, Lin, Tang; ~2020) | low |
| CL-18: Quantum-inspired classical algorithms carry large polynomial overhead in rank, condition number, and 1/ε, and do not beat tuned classical baselines in practice | empirical | Arrazola, Delgado, Bardhan, Lloyd, Quantum, 2020 | high |
| CL-19: Super-polynomial speedups of QPCA-type algorithms hinge on state-preparation assumptions; with matched input access they reduce to at most polynomial | theorem/interpretation | Tang, PRX Quantum, 2022 (venue to verify) | med |
| CL-20: Residual exponential QML advantages are confined to tasks whose inputs are natively quantum states or processes | interpretation | inference from CL-04/CL-19; cf. HHL BQP-completeness | med |
| CL-21: Quantum advantage in learning properties of quantum systems from experiments has been claimed experimentally | empirical | NOW VERIFIED→CLAIMS.md (Huang, Broughton, et al., Science, ~2022) | low |
| CL-22: Johnson–Lindenstrauss: random projections preserve point-set geometry with logarithmic target dimension | theorem | Johnson & Lindenstrauss, Contemporary Mathematics, 1984 | high |
| CL-23: Frieze–Kannan–Vempala: fast Monte Carlo low-rank approximation via length-squared row sampling, sublinear time | theorem | Frieze, Kannan, Vempala, FOCS 1998; J. ACM 2004 | high |
| CL-24: Drineas–Kannan–Mahoney: randomized approximate matrix multiplication and leverage-score/subspace sampling | theorem | Drineas, Kannan, Mahoney, SIAM J. Comput., 2006 | med |
| CL-25: Sarlós improved large-matrix approximation via random projection/sketching | theorem | Sarlós, FOCS, 2006 | med |
| CL-26: Halko–Martinsson–Tropp randomized-SVD framework gives near-optimal rank-k approximations | theorem | Halko, Martinsson, Tropp, SIAM Review, 2011 | high |
| CL-27: Clarkson–Woodruff achieved low-rank approximation and regression in input-sparsity time | theorem | Clarkson & Woodruff, STOC, 2013 | med |
| CL-28: Woodruff's monograph systematized sketching for numerical linear algebra | theorem (survey) | Woodruff, Foundations & Trends in TCS, 2014 | high |
| CL-29: ℓ²/squared-norm importance sampling — the "free" resource measurement gives quantum algorithms — was already the classical RandNLA workhorse, so QML speedup comparisons initially used lopsided input models | interpretation | synthesis of CL-23…CL-28 and CL-06/CL-07 | med |
| CL-30: Gottesman–Knill theorem: Clifford circuits on stabilizer inputs with Pauli measurements (incl. adaptivity) are classically simulable in polynomial time | theorem | Gottesman, arXiv quant-ph/9807006, 1998 | high |
| CL-31: Aaronson–Gottesman improved stabilizer simulation to practical tableau methods (CHP), ~O(n^2) per gate | theorem | Aaronson & Gottesman, Phys. Rev. A, 2004 | high |
| CL-32: Stabilizer states include maximally entangled states; efficient classical simulability of Clifford circuits shows entanglement is not sufficient for quantum advantage | interpretation | Gottesman 1998; Jozsa & Linden 2003 | high |
| CL-33: Clifford+T is a universal gate set for quantum computation | theorem | Nielsen & Chuang (textbook, 2000/2010); Boykin et al., FOCS, 1999 | med |
| CL-34: Bravyi–Kitaev showed universal quantum computation from Clifford gates plus noisy magic ancillas via distillation | theorem | Bravyi & Kitaev, Phys. Rev. A, 2005 | high |
| CL-35: Classical simulation of universal circuits is exponential in the T-count with exponent constants < 1 (near-quadratic Clifford overhead) | theorem | Bravyi & Gosset, Phys. Rev. Lett., 2016 | high |
| CL-36: Stabilizer-rank/Decomposition methods reduce the T-count exponent further (constants below 1/2 reported) | theorem | Bravyi, Smith, Smolin, PRX 2016; Bravyi et al., Quantum, 2019 | med |
| CL-37: Resource theory of stabilizer computation formalizes non-Clifford-ness ("magic") as the fuel of quantum advantage | interpretation | Veitch et al., New J. Phys., 2014 | med |
| CL-38: No polynomial classical simulation of general Clifford+T circuits is known; one would imply BQP ⊆ classical poly time | theorem (conditional implication) | folklore consequence of universality + BQP definition (Bernstein–Vazirani 1997) | med |
| CL-39: Valiant's matchgate circuits are classically simulable in polynomial time | theorem | Valiant, SIAM J. Comput., 2002 (STOC 2001 conf. version) | med |
| CL-40: Noninteracting-fermion (Gaussian) quantum circuits are classically simulable in polynomial time | theorem | Terhal & DiVincenzo, Phys. Rev. A, 2002 | high |
| CL-41: Knill showed equivalence-style results linking fermionic linear optics to matchgates | theorem | NOW VERIFIED→CLAIMS.md (Knill, arXiv preprint, 2001) | low |
| CL-42: Vidal: quantum computations with bounded Schmidt rank across every cut are classically simulable with cost poly(n)·exp(entanglement) | theorem | Vidal, Phys. Rev. Lett., 2003 | high |
| CL-43: DMRG (White) and its MPS formulation (Östlund–Rommer) provide the practical classical machinery for low-entanglement quantum many-body physics | empirical | White, PRL 1992; Östlund & Rommer, PRL 1995 | high |
| CL-44: Standard references for the MPS/area-law view: Schollwöck reviews (RMP 2005; Annals of Physics 2011) | theorem (survey) | Schollwöck, Rev. Mod. Phys. 2005 / Ann. Phys. 2011 | high |
| CL-45: PEPS extend tensor-network representation to 2D, but contraction is not generally efficient | theorem | NOW VERIFIED→CLAIMS.md (Verstraete & Cirac, arXiv cond-mat, 2004) | low |
| CL-46: Hastings proved an entanglement area law for gapped 1D local Hamiltonians | theorem | Hastings, J. Stat. Mech., 2007 | high |
| CL-47: Area laws reviewed and generalized: Eisert–Cramer–Plenio | theorem (survey) | Eisert, Cramer, Plenio, Rev. Mod. Phys., 2010 | high |
| CL-48: A rigorous polynomial-time classical algorithm exists for ground states of gapped 1D local Hamiltonians | theorem | Landau, Vazirani, Vidick, Nature Physics, 2015 | med |
| CL-49: Markov–Shi: tensor-network contraction simulates quantum circuits with cost exponential in treewidth | theorem | Markov & Shi, SIAM J. Comput., 2008 | high |
| CL-50: The k-local Hamiltonian problem is QMA-complete (k≥5, improved to 2-local), so generic classical ground-state solvers would collapse QMA into NP | theorem | Kitaev, Shen, Vyalyi, 2002; Kempe, Kitaev, Regev, 2006 | med |
| CL-51: Google's 2019 experiment sampled Sycamore RCS outputs in ~200 s, claiming ~10,000 years classical cost | empirical | Arute et al., Nature, 2019 | high |
| CL-52: IBM's team argued the 2019 estimate ignored disk-based methods, projecting days-scale classical runs | empirical | Pednault et al., arXiv preprint, 2019 | med |
| CL-53: Pan & Zhang's tensor-network method simulated Sycamore circuits on GPU clusters at hours-to-seconds scales | empirical | NOW VERIFIED→CLAIMS.md (Pan & Zhang, PRL, ~2022) | low |
| CL-54: Liu et al. reported near-real-time classical simulation of the supremacy circuit on a Sunway supercomputer (Gordon Bell Prize) | empirical | Liu et al., SC conference, 2021 | med |
| CL-55: Classical RCS simulation progress eroded the practical supremacy margin by many orders of magnitude while leaving conditional asymptotic hardness intact | interpretation | synthesis of CL-49…CL-54 and CL-62/CL-63 | med |
| CL-56: QRAM's practical overhead under fault tolerance has been critically surveyed, questioning assumed efficiencies | interpretation | NOW VERIFIED→CLAIMS.md (Jaques & Rattew, arXiv, ~2023) | low |
| CL-57: Jozsa–Linden: pure-state quantum computation with entanglement confined to n-independent-size blocks is classically poly-time simulable; hence extensive growing entanglement is necessary for exponential speedup in the pure-state model | theorem | Jozsa & Linden, Proc. R. Soc. Lond. A, 2003 | high |
| CL-58: The necessity of entanglement for speedup is model-dependent: the one-clean-qubit model (DQC1) offers apparently exponential advantages with vanishing entanglement | theorem/empirical | Knill & Laflamme, PRL 1998; Datta, Flammia, Caves, PRA 2005 | med |
| CL-59: No classical simulation of DQC1 trace estimation in polynomial time is known | empirical | Knill & Laflamme, PRL, 1998 | med |
| CL-60: Shor's algorithm factors integers and computes discrete logs in polynomial quantum time | theorem | Shor, FOCS 1994; SIAM J. Comput., 1997 | high |
| CL-61: The best classical factoring algorithm (general number field sieve) runs in heuristic subexponential L[1/3] time; no polynomial classical factoring algorithm is known | empirical | Buhler, Lenstra, Pomerance, in Lenstra & Lenstra (eds.), LNM 1554, Springer, 1993 | med |
| CL-62: No quantum-inspired classical analogue of Shor's algorithm is known; SQ-style dequantization does not apply because period-finding exploits coherent superposition, not low-rank classical-input structure | interpretation | synthesis (Shor 1997 vs CL-07) | med |
| CL-63: HHL solves sparse well-conditioned linear systems (producing a quantum state of the solution) in polylog-dimension quantum time | theorem | Harrow, Hassidim, Lloyd, Phys. Rev. Lett., 2009 | high |
| CL-64: HHL's linear-systems problem is BQP-complete; classical poly-time solution would imply BQP ⊆ classical poly | theorem | Harrow, Hassidim, Lloyd, Phys. Rev. Lett., 2009 | high |
| CL-65: HHL caveats: output is a quantum state (entries cost extra to read out); right-hand-side state preparation assumed | interpretation | HHL 2009; Aaronson 2015 | high |
| CL-66: BQP formally defined by Bernstein–Vazirani; whether BQP ⊆ classical poly (P = BPP ∩ …) is open | conjecture (openness) | Bernstein & Vazirani, SIAM J. Comput., 1997 | high |
| CL-67: Aaronson–Arkhipov: exact classical simulation of boson sampling collapses PH; approximate hardness rests on additional conjectures | theorem (conditional) | Aaronson & Arkhipov, STOC 2011; Theory of Computing, 2013 | high |
| CL-68: Bouland–Fefferman–Nirkhe–Vazirani: computing ideal RCS output probabilities is #P-hard (exact classical simulation collapses PH) | theorem | Bouland et al., Nature Physics, 2019 | med |
| CL-69: Simon's problem: exponential classical query lower bound vs polynomial quantum algorithm | theorem | Simon, FOCS 1994; SIAM J. Comput., 1997 | high |
| CL-70: Grover: unstructured search sped up quadratically, provably optimal in the black-box model | theorem | Grover, STOC 1996; Bennett, Bernstein, Brassard, Vazirani, SIAM J. Comput., 1997 | high |
| CL-71: Quantum speedups exploiting global coherent interference over exponentially many amplitudes resist dequantization; speedups exploiting low-rank/ℓ² structure of classical inputs have largely been matched classically — this is the best current predictor of which side of the line a task falls on | interpretation | synthesis of CL-07, CL-30, CL-42, CL-57…CL-64 | med |
| CL-72: QSVT unifies quantum linear algebra; its low-rank-with-classical-input regime is largely dequantized while its sparse-operator/dynamics regime is not | theorem/interpretation | NOW VERIFIED→CLAIMS.md (Gilyén, Su, Low, Wiebe, STOC, ~2019) | low |
| CL-73: Dequantized (quantum-inspired) algorithms are asymptotic worst-case instruments; their practical competitiveness against ordinary classical baselines is doubtful | empirical/interpretation | Arrazola et al., Quantum, 2020 | high |
| CL-74: Feynman proposed quantum computers to simulate quantum systems; simulating generic local-Hamiltonian dynamics remains un-dequantized in general | interpretation | Feynman, Int. J. Theor. Phys., 1982; Deutsch, Proc. R. Soc. Lond. A, 1985 | med |

---

## 9. Notes for the shepherd (verification priorities)

1. **Highest verification priority** (claims the essay will lean on): CL-07
   (Tang, STOC 2019), CL-30 (Gottesman–Knill), CL-57 (Jozsa–Linden), CL-42
   (Vidal), CL-60/CL-61 (Shor vs GNFS), CL-64 (HHL BQP-completeness), CL-49
   (Markov–Shi), CL-51…CL-54 (RCS erosion timeline).
2. **NOW VERIFIED→CLAIMS.md rows** (CL-15, CL-17, CL-21, CL-41, CL-45, CL-53, CL-56,
   CL-72): replace with confirmed bibliographic details or rephrase the prose
   to drop the specific citation. CL-53 (Pan & Zhang) and CL-56 (QRAM
   critique) are the two most worth rescuing if the essay cites practical
   RCS erosion or QRAM overhead.
3. **Deliberate hedges:** CL-20/CL-71 are interpretive syntheses; keep
   "interpretation" kind when promoted. CL-62 states a *known-unknown* — no
   classical analogue of Shor — and should be phrased in the essay as absence
   of results, not impossibility.
4. **Balance reminder:** this slice is the classical-sufficiency side. The
   adversarial-review file should own the strongest "intact" framing
   (CL-60–CL-68); cross-reference rather than duplicate.
