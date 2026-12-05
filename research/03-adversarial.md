> **RESOLVED (with one caveat):** This is raw first-pass helper output (kimi-k3,
> no web access). Every `UNVERIFIED`/low-confidence item below was checked by the
> shepherd against primary sources and recorded in **`CLAIMS.md`** (20 verified
> rows). One exception: the Fowler et al. 2012 `~10^9` physical-qubit factoring
> figure (note 03, FT-8) could not be confirmed — the paper is real, that number
> is not used; the article uses the verified Gidney-Ekerå 20M-qubit estimate.
> `CLAIMS.md` is authoritative: read these notes for reasoning, cite from it.

# 03 — Adversarial brief: the case AGAINST classical computational sufficiency

Companion to `article/classical-computational-sufficiency.md`, §7 ("The strongest
arguments against classical sufficiency"). This is a **steelman**: each objection is
stated as strongly as the literature honestly allows, together with its precise
target. It is *not* the essay's position; it is the case the essay must survive.

**Propositions under attack** (terminology from the article draft):
- **P1 — computability-equivalence.** Anything a quantum computer computes, a
  classical computer computes (unbounded cost allowed). Claim C1 in CLAIMS.md.
- **P2 — polynomial-time tractability.** P = BQP (extended to promise problems),
  with the related conjecture NP = QCMA. Claims C2/C3.
- **P3 — practical GPU sufficiency.** For the workloads that matter, classical
  engineering (GPUs, tensor networks, randomized algorithms) stays within a usable
  cost ratio R_C at the relevant sizes n < n*.

**Provenance.** Written from the author's memory of the literature; no web access.
Every factual assertion below carries an ID (OR-x, SH-x, SA-x, QA-x, FT-x, SY-x)
and a row in the [claims table](#claims-table). Any venue/year the author could not
recall with certainty is marked **NOW VERIFIED→CLAIMS.md** with **low** confidence. The shepherd
verifies every source before use. Nothing in this file is vetted yet.

---

## 0. Scorecard (read this first)

| Objection | Challenges | In-principle force | Principal weakness |
|---|---|---|---|
| A. Oracle separations (Raz–Tal et al.) | P2 | The theorem is real; its *relevance* to unrelativized BQP is unestablished | Oracle results are proven to be non-portable (§1.3) |
| B. Shor / factoring | P2, indirectly P3 | 30 years of failed classical attacks on factoring; problem ∈ BQP | "Not known to be easy" ≠ "hard"; no lower bound exists |
| C. Quantum sampling advantage | P2 (conditional theorems), P3 (empirical) | Simulability ⟹ PH collapse (exact case); persistent no-known-classical-match zones | Every headlined experiment has since been matched or approached classically |
| D. QMA / Local Hamiltonian | P2 (via the NP/QCMA axis), P3 (physics workloads) | Worst-case ground-energy problems are QMA-complete; local-Hamiltonian *dynamics* capture all of BQP | Worst-case hardness cuts against quantum computers too; it is not evidence of classical insufficiency for typical instances |
| E. Fault-tolerance overhead | P3 (as currently defended) | The only present defense of P3 is an engineering moat, and overhead estimates keep falling | Overhead is polylogarithmic in problem size; it cannot change P2; 20M-qubit machines do not exist |
| — (nothing) | P1 | No objection in the literature challenges computability-equivalence | — |

---

## 1. Objection A — Oracle separations involving BQP

**Challenges: P2.** (Nothing here touches P1 or P3 directly.)

### 1.1 The strongest statement available

There *exist computational universes* — oracles — in which quantum computers
provably outperform *every* level of the polynomial hierarchy:

- Bernstein and Vazirani constructed oracle problems (recursive Fourier sampling)
  solvable in quantum polynomial time but requiring superpolynomial classical
  randomized time, establishing BQP ⊄ BPP relative to an oracle (OR-1).
- Simon gave an exponential query separation for a structured promise problem,
  the template Shor later de-oraclized (OR-2).
- Relative to a **random** oracle, NP is not contained in BQP (and quantum search
  needs Ω(√N) queries), so one cannot even expect quantum machines to brute-force
  NP problems in such worlds (OR-3).
- Aaronson (2010) reduced the BQP-vs-PH oracle question to a concrete
  average-case statement about the *forrelation* problem (OR-4); Aaronson and
  Ambainis proved the *black-box* core of that statement, an optimal separation
  (1 quantum query vs. ~√N/log N classical queries) (OR-5).
- **Raz and Tal (STOC 2019) closed the question:** there is an oracle relative to
  which BQP ⊄ PH (OR-6). This is the headline result. If the polynomial hierarchy
  is the natural classical roof, then relative to this oracle, BQP sits outside
  the entire classical edifice — not merely outside P.

The steelman formulation: *the obstacle to proving BQP ⊄ PH in the real
(unrelativized) world is not any known quantum weakness; it is that our classical
lower-bound techniques fail. Where lower bounds can be proved at all (oracle
models), quantum wins decisively.*

### 1.2 Mandatory warning — oracle results are not evidence in the usual sense

This is the confusion the shepherd flagged; it must appear verbatim in §7 of the
essay.

- Baker–Gill–Solovay showed there are oracles A with P^A = NP^A and oracles B with
  P^B ≠ NP^B (OR-7). An oracle separation therefore cannot, by itself, force any
  unrelativized conclusion: techniques that relativize can never settle P vs NP,
  and by the same token oracle evidence about BQP vs PH is *only* evidence about
  what proof techniques must look like.
- IP = PSPACE (Shamir; Lund–Fortnow–Karloff–Nisan) is the standard exhibit of a
  true unrelativized equality that *fails* relative to some oracles — the
  arrow can point in either direction across the oracle boundary (OR-8).
- Raz–Tal themselves frame their result as demonstrating that proving BQP ⊄ PH
  unrelativized **requires non-relativizing techniques**. Their theorem is a
  statement about the difficulty of the P2 question, not an answer to it (OR-6,
  interpretation).
- Symmetrically, oracle *lower* bounds cut against over-claiming quantum power:
  relative to a random oracle, no quantum speedup beyond Grover's quadratic one
  exists for unstructured search (OR-3), which the essay already uses for C4.

**Honest force rating for P2:** the best *rigorous* hint that P ≠ BQP, and nothing
more. It does not raise the probability of P = BQP being false by any quantifiable
amount, because the oracle model discards the algebraic structure (factoring's
number theory, lattice problems' geometry) on which a real separation would most
plausibly rest.

### 1.3 Secondary point

P2 is about *promise* problems as much as decision problems (C3 note in
CLAIMS.md). Most quantum separations, including Simon's and Raz–Tal's, are
inherently promise/relation separations. An essay attack on P2 that only considers
decision problems misses where the steelman is strongest.

---

## 2. Objection B — Shor's algorithm and the factoring gap

**Challenges: P2 directly; P3 indirectly (and currently against the steelman).**

### 2.1 The asymmetry, stated plainly

- Factoring and discrete logarithm are in BQP: Shor's algorithm runs in time
  polynomial in the bit-length of the input on a quantum computer (SH-1).
- After roughly three decades of intense effort, **no classical polynomial-time
  factoring algorithm is known** (SH-2, C7). The best known classical method, the
  General Number Field Sieve, runs in *heuristic* sub-exponential time
  L_N[1/3, (64/9)^(1/3)] (SH-3) — super-polynomial, sub-exponential, and not
  rigorously analyzed even at that.
- Empirically, classical factoring records stand at roughly 250 decimal digits
  (RSA-250, 829 bits, factored 2020 at a cost of thousands of core-years) (SH-4).
- The world's deployed public-key cryptography was, for a generation, a bet that
  the P2 question resolves against classical sufficiency (interpretation; SH-2).

This asymmetry — provably easy for quantum, stubbornly hard for classical, with
economic weight behind the hardness assumption — is the single most-cited reason
to believe BQP ⊄ P.

### 2.2 What the steelman must concede

- **No lower bound.** Factoring is not known to be outside P; P = BQP remains open
  (C2). "No classical algorithm is known in 30 years" is sociological evidence,
  not mathematics (interpretation, SH-2).
- **Not NP-hard evidence.** The decision version of factoring lies in NP ∩ coNP,
  so factoring being NP-complete would collapse NP = coNP; nobody expects that.
  Factoring is an *NP-intermediate-flavored* candidate, which means the
  hardness intuition rests on algorithmic failure, not on complexity-class
  structure (SH-5, SH-6).
- **History has false positives.** Primality was long thought hard and fell to
  a deterministic polynomial algorithm (AKS, 2004; low-confidence recall, marked
  NOW VERIFIED→CLAIMS.md in the table). Linear programming was exponential (simplex) in
  practice before interior-point theory matured. A single classical insight —
  not impossible even in principle — retires this objection entirely
  (interpretation).
- **P3 currently runs the other way.** The classical factoring record (829 bits,
  accomplished on commodity hardware) vastly exceeds anything a quantum device
  has computed; experimental Shor demonstrations remain at toy sizes. As of
  writing, the crossover n* for factoring has emphatically not been reached
  (SH-4; connects to FT section below). The steelman's honest claim is about
  *trend and asymptote*, not current standings (interpretation).

**Net force for P2:** the strongest single empirical exhibit, but entirely
circumstantial. For the essay: cite it as the reason P2 deserves to be called a
conjecture rather than an expectation.

---

## 3. Objection C — Quantum sampling advantage (BosonSampling, random circuit sampling)

**Challenges: P2 via conditional complexity theorems; P3 via experiments.**

### 3.1 The conditional theorems (P2)

The supremacy literature's real content is a collection of *collapse theorems*:

- **BosonSampling** (Aaronson–Arkhipov): a passive linear-optical device samples
  from a distribution tied to matrix permanents. Permanents are #P-complete
  (Valiant) (SA-1); exact classical sampling in polynomial time would put P^#P
  inside the polynomial hierarchy (via Stockmeyer approximate counting in PH and
  Toda's theorem) — i.e., the hierarchy collapses (SA-2, SA-3, SA-4). The
  *approximate*-sampling version additionally needs unproved average-case
  conjectures (e.g., hardness of Gaussian permanents), which remain open
  (SA-5).
- **IQP / commuting circuits** (Bremner–Jozsa–Shepherd): exact classical
  simulation of even commuting quantum gates, under post-selection, collapses PH;
  later work extended this to average-case-robust statements under extra
  conjectures (SA-6, SA-7).
- **Random circuit sampling** (RCS): complexity-theoretic foundations and
  average-case hardness evidence for the distributions quantum chips actually
  sample (Bouland–Fefferman–Nirkhe–Vazirani; Aaronson–Chen) (SA-8, SA-9).

Steelman phrasing: *either PH collapses — a conclusion essentially no complexity
theorist believes — or there exist physically realizable quantum devices whose
output distributions no classical polynomial algorithm can sample from.* That is
a direct hit on P2's sampling-class analogue and, if PH is non-collapsed, an
existence proof of classical insufficiency for sampling tasks.

### 3.2 The experiments (P3)

- Google (2019) reported sampling tasks on the 53-qubit Sycamore processor with a
  claimed 200-s quantum vs. ~10,000-year classical gap (SA-10).
- USTC's Jiuzhang photonic experiments (2020 onward) reported Gaussian
  boson sampling beyond classical reach (SA-11).
- **But the gap keeps closing — this is the essay's best friend and the
  steelman's open wound.** IBM immediately estimated the Sycamore task at
  ~2.5 days on Summit-class classical hardware (SA-12); tensor-network and
  batch-contraction methods later brought Sycamore-scale simulation to hours on
  supercomputers (SA-13, SA-14); classical algorithms matched noisy experimental
  Gaussian boson sampling (SA-15). Dequantization in algorithms (Tang's classical
  recommendation-systems algorithm, C6) shows the pattern is not limited to
  hardware catch-up (SA-16).

**Honest force rating:**
- *Against P2:* strong but conditional on either PH non-collapse (exact case) or
  unproved average-case conjectures (approximate case). The steelman should say
  plainly: the approximate case — the one experiments realize — rests on
  conjecture (SA-5).
- *Against P3:* contested and moving. Each claimed advantage so far has been
  whittled by classical counterattack within 1–3 years (SA-12…SA-15). The
  steelman's position must be that this is a *finite-size* phenomenon: classical
  catch-up exploits noise and tensor structure whose cost still grows
  exponentially in depth/entanglement, so a sufficiently large, sufficiently clean
  device recrosses n* (interpretation — contested).

---

## 4. Objection D — QMA-completeness and the Local Hamiltonian problem

**Challenges: P2 (the NP = QCMA axis), P3 (the physics-simulation workloads that
motivated quantum computing).**

### 4.1 The theorems

- Kitaev's quantum Cook–Levin theorem: estimating the ground energy of a
  k-local Hamiltonian is QMA-complete for k ≥ 5 (QA-1).
- Improved to 2-local Hamiltonians (Kempe–Kitaev–Regev) (QA-2); to physically
  familiar settings including 2D lattices (Oliveira–Terhal) and 1D chains with
  qudit states (Aharonov–Gottesman–Irani–Kempe, medium-confidence recall) (QA-3,
  QA-4).
- Upper bound: QMA ⊆ PP ⊆ PSPACE (Marriott–Watrous; Adleman–DeMarrais–Huang) —
  quantum proofs are verifiable classically in exponential space/time but not,
  so far as anyone knows, in polynomial time (QA-5, QA-6).
- **Dynamics side:** simulating local-Hamiltonian time evolution is the
  original motivation (Feynman; Lloyd) and is *BQP-complete*: adiabatic/circuit
  equivalence shows any BQP computation encodes into local Hamiltonian dynamics
  (Aharonov–van Dam–Kempe–Landau–Lloyd–Regev) (QA-7, QA-8, QA-9). So a classical
  polynomial simulator for local quantum dynamics *is* a proof of P = BQP.

### 4.2 The steelman argument — and its built-in limits

Argument: quantum mechanics itself hands us a family of problems (local
Hamiltonians) whose *worst cases* defeat even quantum proof-verification
(QMA-complete) and whose *dynamics* encapsulate the whole of BQP. If P3 claims
"GPUs suffice," it must explain away the fact that the most natural scientific
workload — quantum chemistry and condensed-matter ground states and dynamics —
is provably at least as hard as everything BQP can do, and is believed harder
(NP-hard already in its ⊂ P part… no: QMA-hard in general).

Limits the steelman must state:
1. **QMA-completeness does not separate quantum from classical; it bounds
   both.** Local Hamiltonians being QMA-complete means *no* efficient algorithm,
   classical or quantum, is expected (QA-2). This objection actually constrains
   quantum advantage claims from the essay's other flank.
2. **Worst-case ≠ typical case.** Classical heuristics (DFT, tensor networks,
   quantum Monte Carlo within sign-problem-free regimes) succeed broadly on
   physically occurring instances; the QMA-hard instances are adversarial
   constructions (interpretation). This is the essay's strongest reply and the
   steelman's weakest wall.
3. The QMA-vs-MA separation (does a quantum proof help a classical verifier?) is
   itself **open** (QA-10) — so even this line cannot yet be turned into a
   theorem against P2.

### 4.3 A stranger exhibit

The spectral gap of 2D translationally invariant Hamiltonians is undecidable
(Cubitt–Pérez-García–Wolf) (QA-11). Force against P1: none — undecidability
applies equally to classical and quantum algorithms. Include in the essay only as
a caution that "physically natural" questions include some no machine answers;
do not cite it as quantum-over-classical evidence (interpretation).

---

## 5. Objection E — Realistic fault-tolerant resource estimates (surface-code overhead)

**Challenges: P3 — but the steelman wields it differently than expected.**

### 5.1 The numbers

- The threshold theorem: arbitrarily long quantum computation is possible at
  polylog overhead once physical error is below a constant threshold
  (Aharonov–Ben–Or; Kitaev; Knill–Laflamme–Zurek, independently, ~1997) (FT-1).
- Surface/toric codes (Kitaev; Dennis–Kitaev–Landahl–Preskill) give practical
  thresholds around ~0.1–1% for circuit-level noise (FT-2, FT-3, FT-4).
- Costs: order 10^3–10^4 noisy physical qubits per good logical qubit at
  realistic error rates; magic-state distillation dominates footprint
  (Bravyi–Kitaev) (FT-5, FT-6).
- Landmark estimate: ~20 million physical qubits to factor RSA-2048 in 8 hours
  (Gidney–Ekerå 2019) (FT-7) — down from ~10^9-qubit-scale estimates in the
  early surface-code literature (Fowler et al. 2012; figure needs verification,
  marked so in the table) (FT-8). Logical-qubit demonstration today: below
  threshold scaling shown for a single surface-code logical qubit (Google,
  Nature 2023); flagship devices are O(10^3) noisy qubits with no fault-tolerant
  logical algorithm at scale (FT-9, FT-10).

### 5.2 How the steelman uses this

The overhead story supports the *essay* at P3 today — nobody disputes that. The
steelman twists it two ways:

1. **Overhead is constant-ish, not asymptotic.** The threshold theorem makes the
   overhead polylogarithmic in algorithm size (FT-1). It therefore cannot rescue
   P2; it merely multiplies the coefficient. If P2 is false, surface-code
   overhead delays n* but never abolishes it (interpretation).
2. **The moat is eroding on schedule.** A ~50× reduction in the engineering
   estimate (~10^9 → 2×10^7 physical qubits for RSA-2048) within ~7 years came
   from *software* (lattice surgery, better factories, better compilation), while
   hardware was simultaneously improving (FT-7, FT-8). Extrapolating "GPUs
   suffice" from today's absent machines is betting against a two-sided trend
   (interpretation; contested).

**Honest limits:** 20M-qubit fault-tolerant machines remain far beyond the state
of the art; wiring, fabrication yield, cryogenics, and factory throughput are all
unsolved at scale; timelines in the field have historically slipped
(interpretation, low-confidence as a quantitative claim). P3's defense is
engineering reality *now*; the steelman asks the essay not to mistake "now" for
"in principle."

---

## 6. Cross-cutting confusions the essay §7 must police

1. **Oracle ≠ reality.** Raz–Tal (OR-6) is a theorem about worlds, not ours.
   Symmetrically, BBBV (OR-3) bounds quantum optimism in oracle worlds. Cite both
   or neither.
2. **Conditional theorems are conditional.** "Simulable ⟹ PH collapse" (SA-2…SA-7)
   is a theorem; "PH does not collapse" is a conjecture. The approximate-sampling
   hardness layer adds further unproved conjectures (SA-5).
3. **"No classical algorithm known" is not "no classical algorithm exists."**
   Applies to factoring (SH-2), sampling catch-up history (SA-12…SA-16), and to
   the whole dequantization program (article §6).
4. **Worst-case hardness ≠ typical-case hardness.** QMA-completeness (QA-2) is
   worst-case; the essay's P3 is about workloads, not adversarial instances.
5. **Quantum hardness theorems cut both ways.** BBBV, Grover-optimality (OR-3),
   and QMA-completeness (QA-1/QA-2) cap quantum power as firmly as classical
   power. A steelman that cites only the separations is cherry-picking.
6. **Decision vs. promise vs. relation vs. sampling.** P2-as-stated concerns
   decision/promise problems; sampling advantages (§3) concern sampling classes;
   Raz–Tal is a relation/promise separation. Map each objection to the right
   class before assigning it to a proposition.
7. **Asymptote vs. finite n.** P2 is about the limit; P3 is about n*. Shor wins
   asymptotically (SH-1) and loses at every currently reachable n (FT-7, SH-4).
   Both statements are true; §7 must not let an objection smuggle one for the
   other.

---

## 7. Claims table

IDs referenced in the text. Kind ∈ {theorem, conjecture, empirical,
interpretation}. Confidence reflects the author's memory of the *source*, not the
claim; the shepherd verifies all sources.

| ID | Claim | Kind | Best-known source (author, venue, year) | Confidence |
|----|-------|------|------------------------------------------|------------|
| <a name="claims-table"></a>OR-1 | ∃ oracle A: BQP^A ⊄ BPP^A with superpolynomial separation (recursive Fourier sampling); ∃ oracle: BQP ⊄ MA | theorem | Bernstein & Vazirani, "Quantum complexity theory", SIAM J. Comput. 26(5), 1997 (FOCS 1993) | high |
| OR-2 | Simon's problem: exponential quantum/classical separation relative to an oracle (promise problem; period-finding template) | theorem | Simon, "On the power of quantum computation", SIAM J. Comput. 26(5), 1997 (FOCS 1994) | high |
| OR-3 | Relative to a random oracle, NP ⊄ BQP; quantum black-box search needs Ω(√N) queries (Grover lower bound) | theorem | Bennett, Bernstein, Brassard, Vazirani, "Strengths and weaknesses of quantum computing", SIAM J. Comput. 26(5), 1997 | high |
| OR-4 | Separation of BQP from PH reduces to average-case hardness of forrelation (framework + distribution construction) | theorem | Aaronson, "BQP and the Polynomial Hierarchy", STOC 2010 | high |
| OR-5 | Forrelation: 1 quantum query vs. Ω(√N / log N) classical randomized queries (optimal black-box separation) | theorem | Aaronson & Ambainis, "Forrelation: A problem that optimally separates quantum from classical computing", STOC 2015 | high |
| OR-6 | ∃ oracle (indeed, a distributional/oracle-pair construction) relative to which BQP ⊄ PH | theorem | Raz & Tal, "Oracle Separation of BQP and PH", STOC 2019; journal version J. ACM (2022) | high |
| OR-7 | ∃ oracles A, B with P^A = NP^A and P^B ≠ NP^B; hence no relativizing proof settles such questions | theorem | Baker, Gill, Solovay, "Relativizations of the P=?NP Question", SIAM J. Comput. 4(4), 1975 | high |
| OR-8 | IP = PSPACE (algebraization; fails relative to some oracles — canonical non-relativizing result) | theorem | Shamir, J. ACM 39(4), 1992; building on Lund, Fortnow, Karloff, Nisan, STOC 1990 | high |
| OR-9 | Grover's algorithm: unstructured search in O(√N) quantum queries | theorem | Grover, STOC 1996; SIAM J. Comput. 1997 | high |
| OR-10 | No unrelativized proof separating BPP (let alone P) from BQP is known | conjecture/open | — (status of knowledge; standard references above) | high |
| SH-1 | Factoring and discrete log are in BQP: quantum poly(log N) time | theorem | Shor, "Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer", SIAM J. Comput. 26(5), 1997 (FOCS 1994) | high |
| SH-2 | No classical polynomial-time factoring algorithm is known (C7) | empirical | — (status of knowledge) | high |
| SH-3 | Best known classical factoring: GNFS, heuristic L_N[1/3, (64/9)^(1/3)] sub-exponential | empirical | Lenstra & Lenstra (eds.), "The Development of the Number Field Sieve", LNCS/LNM 1554, Springer, 1993 | high |
| SH-4 | RSA-250 (829 bits) factored classically, ~thousands of core-years | empirical | Boudot, Gaudry, Guillevic, Heninger, Thomé, Zimmermann, CRYPTO 2020 | medium |
| SH-5 | Decision factoring ∈ NP ∩ coNP (pratt certificates underpin the NP membership) | theorem | Pratt, "Every prime has a succinct certificate", SIAM J. Comput. 4(3), 1975 | high |
| SH-6 | If factoring's decision version were NP-complete, NP = coNP; hence factoring not expected NP-complete | theorem/folklore | Standard consequence of SH-5; textbook-level (attribution NOW VERIFIED→CLAIMS.md) | medium |
| SH-7 | Primality testing is in P (warning case: believed-hard number-theoretic problem later fell) | theorem | Agrawal, Kayal, Saxena, "PRIMES is in P", Annals of Mathematics (2004?) (NOW VERIFIED→CLAIMS.md details) | low |
| SA-1 | The permanent of 0/1 matrices is #P-complete | theorem | Valiant, "The complexity of computing the permanent", Theor. Comput. Sci. 8, 1979 | high |
| SA-2 | Approximate counting of NP witnesses is possible in polynomial time with an NP oracle (within PH) | theorem | Stockmeyer, "The complexity of approximate counting", STOC 1983 | high |
| SA-3 | P^#P contains the polynomial hierarchy (Toda's theorem) | theorem | Toda, "PP is as hard as the polynomial-time hierarchy", SIAM J. Comput. 20(5), 1991 | high |
| SA-4 | Exact classical poly-time simulation of BosonSampling ⟹ PH collapses | theorem | Aaronson & Arkhipov, "The computational complexity of linear optics", STOC 2011; Theory of Computing 9, 2013 | high |
| SA-5 | Approximate BosonSampling hardness additionally requires unproved average-case conjectures (e.g., Gaussian-permanent hardness) | conjecture | Aaronson & Arkhipov, ibid. (conjectures stated therein) | high |
| SA-6 | Exact classical simulation of commuting (IQP) quantum computations, under post-selection, ⟹ PH collapse | theorem | Bremner, Jozsa, Shepherd, Proc. R. Soc. A 467, 2011 | high |
| SA-7 | Average-case/approximate hardness extensions for IQP sampling (under extra conjectures) | theorem (conditional) | Bremner, Montanaro, Shepherd, Phys. Rev. Lett. 117, 080501, 2016 | medium |
| SA-8 | Complexity-theoretic foundations connecting random circuit sampling to average-case #P-hardness (QUATH-type conjecture) | theorem (conditional) | Bouland, Fefferman, Nirkhe, Vazirani, "On the complexity and verification of quantum random circuit sampling", Nature Physics 15, 2019 | medium |
| SA-9 | Oracle separation of sampling classes (SampBQP vs SampBPP) and foundations of supremacy experiments | theorem | Aaronson & Chen, "Complexity-theoretic foundations of quantum supremacy experiments", CCC 2017 | medium |
| SA-10 | Google Sycamore (53 qubits): RCS task, ~200 s quantum vs. ~10^4 yr claimed classical | empirical | Arute et al., "Quantum supremacy using a programmable superconducting processor", Nature 574, 2019 | high |
| SA-11 | Jiuzhang photonic Gaussian boson sampling claimed beyond classical reach (~76 detected photons) | empirical | Zhong et al., "Quantum computational advantage using photons", Science 370, 2020 | medium |
| SA-12 | IBM rebuttal: Sycamore task estimable at ~2.5 days on supercomputer with secondary storage | empirical | Pednault et al., arXiv:1910.09534, 2019 | medium |
| SA-13 | Tensor-network big-batch simulation of Sycamore circuits in hours | empirical | Pan & Zhang, Phys. Rev. Lett. 128, 030501 (2022); arXiv 2021 | medium |
| SA-14 | Full Sycamore-scale RCS simulation on Sunway supercomputer (Gordon Bell finalist) | empirical | Liu et al., "Closing the 'quantum supremacy' gap", SC '21, 2021 | medium |
| SA-15 | Classical algorithm matching noisy experimental Gaussian boson sampling | empirical | Oh, Liu, Alexeev, Fefferman, Nature Physics (2024?) (NOW VERIFIED→CLAIMS.md details) | medium |
| SA-16 | Quantum-inspired classical algorithm removed the claimed exponential speedup for recommendation systems (C6) | empirical | Tang, "A quantum-inspired classical algorithm for recommendation systems", STOC 2019 | high |
| QA-1 | k-Local Hamiltonian problem is QMA-complete for k ≥ 5 (quantum Cook–Levin) | theorem | Kitaev, Shen, Vyalyi, "Classical and Quantum Computation", AMS Grad. Studies in Math. 47, 2002 (preprint 1999) | high |
| QA-2 | 2-Local Hamiltonian problem is QMA-complete | theorem | Kempe, Kitaev, Regev, SIAM J. Comput. 35(5), 2006 (FOCS 2004) | high |
| QA-3 | 2-local Hamiltonians on a 2D square lattice are QMA-complete | theorem | Oliveira & Terhal, Quantum Inf. Comput. 8(10), 2008 | medium |
| QA-4 | Hamiltonians on a 1D chain (sufficiently large local dimension) are QMA-complete | theorem | Aharonov, Gottesman, Irani, Kempe, "The power of quantum systems on a line", FOCS 2007 | medium |
| QA-5 | QMA ⊆ PP | theorem | Marriott & Watrous, "Quantum Arthur–Merlin games", Computational Complexity 14(2), 2005 | high |
| QA-6 | BQP ⊆ PP ⊆ PSPACE | theorem | Adleman, DeMarrais, Huang, "Quantum computability", SIAM J. Comput. 26(5), 1997 | high |
| QA-7 | Efficient quantum simulation of quantum systems — founding motivation | interpretation/theorem | Feynman, "Simulating physics with computers", Int. J. Theor. Phys. 21, 1982 | high |
| QA-8 | Universal quantum simulation: local Hamiltonian dynamics simulable in BQP time | theorem | Lloyd, "Universal quantum simulators", Science 273, 1996 | high |
| QA-9 | Adiabatic quantum computation with local Hamiltonians is polynomially equivalent to the circuit model (dynamics are BQP-complete) | theorem | Aharonov, van Dam, Kempe, Landau, Lloyd, Regev, SIAM J. Comput. 37(1), 2007 (FOCS 2004) | medium |
| QA-10 | Whether QMA = MA is open (do quantum proofs add power over classical proofs for classical verifiers?) | conjecture/open | — (status of knowledge) | high |
| QA-11 | The spectral gap of 2D translationally invariant Hamiltonians is undecidable | theorem | Cubitt, Pérez-García, Wolf, "Undecidability of the spectral gap", Nature 528, 2015 | high |
| FT-1 | Quantum fault-tolerance threshold theorem: polylog-overhead reliable computation below a constant error threshold | theorem | Aharonov & Ben-Or, STOC 1997 (SIAM J. Comput. 2008); independently Kitaev (1997 preprint) and Knill, Laflamme & Zurek (1998) | high |
| FT-2 | Toric/surface codes: topological fault tolerance on a 2D lattice with local checks | theorem | Kitaev, Ann. Phys. 303, 2003 (preprint 1997) | high |
| FT-3 | Rigorous accuracy threshold for topological quantum memory under local stochastic noise | theorem | Dennis, Kitaev, Landahl, Preskill, "Topological quantum memory", J. Math. Phys. 43, 2002 | high |
| FT-4 | Surface-code fault-tolerance thresholds ~0.1–1% (circuit-level noise); architecture analysis | empirical/analysis | Fowler, Mariantoni, Martinis, Cleland, "Surface codes: Towards practical large-scale quantum computation", Phys. Rev. A 86, 032324, 2012 | medium |
| FT-5 | Magic-state distillation enables universal fault-tolerant gates (dominant factory overhead) | theorem | Bravyi & Kitaev, "Universal quantum computation with ideal Clifford gates and noisy ancillas", Phys. Rev. A 71, 022316, 2005 | high |
| FT-6 | Rule of thumb: ~10^3–10^4 physical qubits per logical qubit for large algorithms at ~10^-3 physical error | empirical/analysis | Fowler et al., Phys. Rev. A 86, 2012 (ibid.) | medium |
| FT-7 | ~20 million physical qubits to factor RSA-2048 in ~8 hours (surface-code + lattice-surgery estimate) | empirical/analysis | Gidney & Ekerå, "How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits", Quantum 3, 433, 2019 | high |
| FT-8 | Early surface-code literature estimated ~10^9 physical qubits for large factoring instances (order-of-magnitude figure — verify before use) | empirical/analysis | Fowler et al., Phys. Rev. A 86:032324, 2012 (paper VERIFIED; the ~10^9 figure NOT confirmed and unused — article uses C8, Gidney-Ekerå 20M) | low |
| FT-9 | Below-threshold scaling of a single surface-code logical qubit demonstrated | empirical | Google Quantum AI, "Suppressing quantum errors by scaling a surface code logical qubit", Nature 614, 2023 | medium |
| FT-10 | Largest superconducting processors are O(10^3) noisy qubits; no fault-tolerant logical algorithm demonstrated at scale | empirical | e.g., IBM Condor (1121 qubits), IBM roadmap/press, 2023 (NOW VERIFIED→CLAIMS.md details) | low |
| FT-11 | Fault-tolerant overhead is polylogarithmic in computation size (consequence of FT-1); it cannot change class membership | theorem | Aharonov & Ben-Or, 1997 (ibid.) | high |
| SY-1 | No published objection in this file challenges P1; quantum and classical models agree on computability (QTM ≡ TM, quantum circuits ≡ uniform family) | theorem/interpretation | Deutsch, Proc. R. Soc. A 400, 1985; Yao, "Quantum circuit complexity", FOCS 1993 | high |
| SY-2 | P vs BQP (and BPP vs BQP) remains open; all separations above are either relativized, conditional, or empirical | interpretation | — (synthesis of OR-*, SH-*, SA-*) | high |
| SY-3 | The steelman's P3 case rests on trend (shrinking resource estimates, growing devices) not on demonstrated advantage for any useful problem | interpretation | — (synthesis of SA-10…SA-15, FT-7…FT-10) | medium |

---

## 8. Falsifiers — what would kill each objection

- **A:** a non-relativizing collapse BQP ⊆ PH, or BQP ⊆ P/poly.
- **B:** a classical sub-exponential-to-polynomial breakthrough on factoring
  (or a BQP algorithm for an NP-complete problem, which would invert the
  intuition entirely).
- **C:** proof of the relevant average-case conjectures false, or classical
  simulators continuing to match *each new* generation of devices at constant
  cost factor (P3 confirmed by induction).
- **D:** efficient classical representation of generic ground states (e.g., a
  broad area-law regime covering the workloads of interest) at the sizes that
  matter.
- **E:** a fundamental physical obstruction to scaling (error floors,
  correlated-noise walls), or classical co-design keeping R_C below threshold
  indefinitely.

*End of slice. Awaiting shepherd verification of all sources before any row is
cited in the essay.*
