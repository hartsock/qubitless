> **RESOLVED (with one caveat):** This is raw first-pass helper output (kimi-k3,
> no web access). Every `UNVERIFIED`/low-confidence item below was checked by the
> shepherd against primary sources and recorded in **`CLAIMS.md`** (20 verified
> rows). One exception: the Fowler et al. 2012 `~10^9` physical-qubit factoring
> figure (note 03, FT-8) could not be confirmed — the paper is real, that number
> is not used; the article uses the verified Gidney-Ekerå 20M-qubit estimate.
> `CLAIMS.md` is authoritative: read these notes for reasoning, cite from it.

# Research Note 01 — Complexity-Class Foundations

**Essay:** *Classical Computational Sufficiency* (qubitless)
**Slice:** definitions and known containments among P, BPP, BQP, NP, MA, QCMA, QMA (a.k.a. BQNP), and PSPACE, organized on two axes; the conditional collapse `Promise(P = BQP) ⟹ NP = QCMA`; why the same hypothesis does **not** give `QCMA = QMA`.

> **Method note.** Written from internal knowledge only — no web access. Every load-bearing factual claim is logged in the **Claim Ledger (§8)** as: Claim | Kind | Best-known source | Confidence. Kinds used: `theorem` (proved result, incl. theorems about relativized/oracle worlds), `definition` (convention/definitional containment), `conjecture` / `open` (unproven, possibly believed), `interpretation` (synthesis for the essay). Where I could not reliably reconstruct a venue or year, the source reads **UNVERIFIED** and confidence is **low** — the shepherd must verify all sources before use. Page numbers are omitted throughout to reduce the risk of fabricated bibliographic detail.

---

## 1. The two axes: mechanism × witness

Each class in this note is pinned down by two independent design choices:

- **Mechanism** — the computational power of the *decider/verifier*: deterministic, probabilistic with bounded two-sided error, or quantum with bounded two-sided error.
- **Witness** — what, if anything, a prover hands to the verifier: nothing, a polynomial-length **classical** string, or a polynomial-size **quantum** state.

This yields a 3×3 map in which every class of interest is a cell:

| Witness ↓ \ Mechanism → | Deterministic | Probabilistic | Quantum |
|---|---|---|---|
| **None** | **P** | **BPP** | **BQP** |
| **Classical** | **NP** | **MA** | **QCMA** |
| **Quantum** | — *(no standard class)* | — *(absorbed into QMA)* | **QMA** (a.k.a. BQNP) |

Notes on the grid:

- The "quantum witness + deterministic mechanism" cell is essentially unoccupied: bounded error is built into the standard semantics of quantum computation, so there is no standard "deterministic verification of quantum proofs" class. Exact (zero-error) quantum polynomial time is sometimes defined (EQP), but it is not a standard witness class.
- The "quantum witness + probabilistic mechanism" cell is redundant: a quantum verifier can simulate classical randomness (e.g., Hadamard + measurement on coin qubits), so probabilistic-plus-quantum verification of quantum proofs has the same power as **QMA**.
- **PSPACE** sits outside the grid: it is defined by a *space* bound, not a witness mechanism, and functions as the ceiling of everything in the grid (§3).
- Adjacent cells capture exactly the distinctions the essay cares about:
  - **NP vs QCMA** differ *only in mechanism* (deterministic vs quantum verification of the same classical proof).
  - **QCMA vs QMA** differ *only in witness type* (classical string vs quantum state).
  - **P vs BQP** differ *only in mechanism*, with no witness at all.

Reading of the grid for the essay: the **mechanism axis** is the axis along which derandomization-style collapses operate (P = BPP is conjectured; P = BQP would, in promise form, erase the middle column into the leftmost). The **witness axis** is untouched by any such collapse — that is the pivot of §5 and §6.

---

## 2. Definitions (with definitional sources)

- **P** — languages decidable by a deterministic Turing machine in polynomial time. The identification of P with "feasible" computation is the Cobham–Edmonds thesis (Cobham 1965; Edmonds 1965). [definitions]
- **NP** — languages with a deterministic polynomial-time verifier for polynomial-length classical certificates; equivalently, languages accepted by polynomial-time nondeterministic machines. Canonical sources: Cook (STOC 1971), Karp (1972, *Complexity of Computer Computations*).
- **BPP** — languages decidable by a probabilistic polynomial-time Turing machine with two-sided error ≤ 1/3 (any constant gap equivalent by repetition/amplification of majority). Defined by Gill (SIAM J. Comput. 1977), who also defined **PP** (unbounded/majority error) — PP is needed below as the quantitative ceiling for QMA.
- **BQP** — languages decidable by uniformly polynomial-size quantum circuits (equivalently polynomial-time quantum Turing machines) with two-sided bounded error 1/3; the gate set and error constant are robust details (amplification holds). Defined by Bernstein & Vazirani (SIAM J. Comput. 1997; conference version STOC 1993).
- **MA** ("Merlin–Arthur") — classical witness + **randomized classical** verification with bounded error. Defined by Babai (STOC 1985); systematized by Babai & Moran (J. Comput. System Sci. 1988) along with the Arthur–Merlin (AM) hierarchy.
- **QCMA** ("quantum–classical Merlin–Arthur") — **classical** witness + **quantum** polynomial-time verification with bounded error (2/3 vs 1/3). Term and survey: Aharonov & Naveh, *Quantum NP — a survey* (arXiv:quant-ph/0210077, 2002).
- **QMA** ("quantum Merlin–Arthur") — **quantum** witness (a polynomial-qubit state) + quantum polynomial-time verification with bounded error. Introduced by Kitaev (talk at AQIP'99; book treatment Kitaev–Shen–Vyalyi, AMS *Graduate Studies in Mathematics* vol. 47, 2002); near-simultaneous formalizations by Knill (LANL technical report, 1996) and Watrous (FOCS 2000). Bernstein & Vazirani had earlier used the name **BQNP** for the quantum analogue of NP; **QMA** is the now-standard name for the same concept.
- **PSPACE** — languages decidable in polynomial space (deterministic; equals the nondeterministic version by Savitch's theorem, J. Comput. System Sci. 1970).

**Promise-problem caveat (crucial for §5).** As usually posed, "P vs BQP" is about *languages* (total decision problems). But MA, QCMA and QMA are inherently **promise classes** — the soundness/completeness conditions only constrain verifier acceptance probabilities; nothing is promised about instances where the probability is mid-range. Likewise, "estimate the acceptance probability of this quantum circuit, promised ≥2/3 or ≤1/3" is a *promise* problem. Whenever this note says "P = BQP extended to promise problems", it means the hypothesis **PromiseBQP ⊆ PromiseP** (equivalently PromiseBQP = PromiseP), i.e. derandomization of quantum computation on all promised instances, not just total ones. [definitions/folklore]

---

## 3. Proven containments (unconditional)

All arrows below are **proved**; **none is known to be strict** (even P vs PSPACE is open).

Two monotonic chains, joining at QCMA:

```
mechanism axis (no witness):   P  ⊆  BPP  ⊆  BQP ──────────────┐
                                                               ├─ ⊆ QCMA ⊆ QMA ⊆ PP ⊆ PSPACE
classical-witness chain:       P  ⊆  NP  ⊆  MA ────────────────┘
```

Additional proven relations:

- **BPP ⊆ MA** (a randomized verifier can simply ignore Merlin's message). Definitional/folklore.
- **BPP ⊆ BQP** (quantum circuits simulate classical randomized polynomial-time computation). Bernstein–Vazirani 1997.
- **BQP ⊆ PP** (Adleman–DeMarrais–Huang, SIAM J. Comput. 1997, "Quantum computability"); earlier bound **BQP ⊆ PSPACE** (Bernstein–Vazirani 1997).
- **MA ⊆ AM ⊆ Π₂P** (Babai–Moran 1988); also **BPP ⊆ Σ₂P ∩ Π₂P** (Sipser, STOC 1983; Lautemann, Inf. Process. Lett. 1983) — randomization, classical mechanism, is sandwichable inside low levels of the polynomial hierarchy.
- **NP ⊆ MA ⊆ QCMA ⊆ QMA ⊆ PP ⊆ PSPACE**. Here **QMA ⊆ PP** is the Marriott–Watrous theorem (Computational Complexity 2005; conf. CCC 2004), which also gives strong in-place error amplification for QMA. NP ⊆ PP and PP ⊆ PSPACE are standard simulations (folklore; PP as defined by Gill 1977).
- **PSPACE = NPSPACE** (Savitch 1970).
- Interactive-proof ceilings (beyond the 1–2 message classes above): **IP = PSPACE** (arithmeticization: Lund–Fortnow–Karloff–Nisan, FOCS 1990 / J. ACM 1992; Shamir, J. ACM 1992) and — strikingly — **QIP = PSPACE** (Jain–Ji–Upadhyay–Watrous, STOC 2010 / J. ACM 2011): *quantum* interactive proofs have exactly the same power as classical ones.

Interpretation flag (logged in §8): BPP ⊆ Σ₂ ∩ Π₂, IP = QIP = PSPACE, and the QMA ⊆ PP bound are three independent instances of the pattern "bounded quantum *mechanism* turns out classically bounded/sandwichable", whereas no analogous sandwich is known for quantum *witnesses*.

---

## 4. Open relations and conjectures

| Relation | Status | Evidence / note |
|---|---|---|
| P vs NP | Open | Millennium problem; standard conjecture P ≠ NP. |
| P vs BPP | Open; **conjectured equal** | Conditional derandomization: if E requires exponential-size circuits then P = BPP (Impagliazzo–Wigderson, STOC 1997). |
| MA vs NP | Open; **conjectured equal** | Expected under suitable hardness (derandomizing randomized verification; Klivans–van Melkebeek-style conditional results — citation details shaky, see §8, NOW VERIFIED→CLAIMS.md). |
| P vs BQP | Open; **conjectured P ≠ BQP** | Factoring ∈ BQP (Shor, FOCS 1994 / SIAM J. Comput. 1997) is the headline candidate; no proof. |
| **BQP vs NP** | **Open in both directions — not known comparable** | Oracle evidence *against* NP ⊆ BQP: an oracle (indeed, random oracles w.h.p. in the standard formalization) relative to which NP ⊄ BQP, via the Ω(√N) unstructured-search lower bound (Bennett–Bernstein–Brassard–Vazirani, SIAM J. Comput. 1997; matching Grover STOC 1996). Oracle evidence *against* BQP ⊆ NP (and much more): an oracle relative to which BQP ⊄ PH (Raz–Tal, STOC 2019). Standard conjecture: the two are **incomparable** (neither contains the other). |
| BQP vs MA | Open in both directions (folklore open problem). | Note: Shor does *not* settle BQP vs NP either way — decision-factoring lies in NP ∩ coNP. |
| QCMA vs QMA | Open; **conjectured QCMA ≠ QMA** | A *quantum* oracle relative to which QCMA ≠ QMA exists (Aaronson–Kuperberg, Theory of Computing 2007). A classical oracle separation has been sought; I recall claims of one in recent literature but cannot reconstruct the citation — NOW VERIFIED→CLAIMS.md (§8). |
| QMA vs BQP | Open; **conjectured QMA ≠ BQP** | I.e., quantum proofs believed to add power even over quantum verifiers. |
| Every inclusion in §3 | None known strict | In particular P vs PSPACE is open; collapses anywhere are consistent with current knowledge. |

**BQP-vs-NP is the flag for the essay:** as of current knowledge the two classes are *unresolved*, with oracles witnessing each direction of potential separation and no unconditional containment either way. Any essay argument must therefore treat "quantum machines solve some NP languages" as **conjecture, not knowledge** — and likewise for the reverse.

---

## 5. The central conditional: `Promise(P = BQP) ⟹ NP = QCMA`, and the non-implication for QMA

### 5.1 Statement and proof

**Assumption (PromiseDequant).** PromiseBQP ⊆ PromiseP: every promise problem solvable by a polynomial-size quantum circuit with bounded error is solvable deterministically in polynomial time. (This is the promise-problem strengthening of "P = BQP"; as stressed in §2, the bare language version is *not* obviously sufficient for what follows, because QCMA-type verifiers only come with a promise.)

**Lemma (circuit-estimation completeness).** The promise problem EstAcc — *given a classical description of a polynomial-size quantum circuit C on classical input, promised that acc(C) ≥ 2/3 or acc(C) ≤ 1/3, decide which* — is complete for PromiseBQP. (Standard/folklore; the simulation direction is the definition of BQP, and hardness follows by universality of polynomial-size circuits for quantum polynomial-time computation; cf. Bernstein–Vazirani 1997 and survey treatments.)

**Theorem (conditional).** Under PromiseDequant, **QCMA ⊆ NP**, hence **QCMA = NP** (and, by the identical argument, **MA = NP**).

*Proof sketch.*
1. Fix a QCMA language L with verifier V: on input x and classical witness w (|w| = poly(|x|)), V is a polynomial-size quantum circuit; either (∃w) acc ≥ 2/3, or (∀w) acc ≤ 1/3.
2. For each fixed pair (x, w), the circuit C\_{x,w} = V(x, w, ·) is a fully classically-described, polynomial-size quantum circuit, and the question "acc(C\_{x,w}) ≥ 2/3 or ≤ 1/3?" — which *is* promised by the QCMA definition — is an instance of EstAcc.
3. By the Lemma plus PromiseDequant, there is a deterministic polynomial-time algorithm D(x, w) deciding it.
4. An NP machine for L: nondeterministically guess w, run D(x, w). Completeness and soundness transfer verbatim. Hence QCMA ⊆ NP.
5. The reverse NP ⊆ QCMA is unconditional (deterministic verification of a classical proof is a special case of quantum verification), so QCMA = NP. Applying steps 2–4 to a **randomized classical** verifier instead (BPP-type promise problem; BPP ⊆ BQP by Bernstein–Vazirani) gives MA ⊆ NP, hence also MA = NP. ∎

Conceptually: the hypothesis collapses the entire **mechanism axis** of the §1 grid onto its deterministic column — P = BPP = BQP and simultaneously NP = MA = QCMA — *for every class whose witness, if any, is classical*. The whole middle and right columns of the grid's first two rows telescope into the left column.

### 5.2 Why the same hypothesis does NOT give QCMA = QMA

The argument in 5.1 has a precise scope, and QMA lies outside it:

- **Scope of the hypothesis.** EstAcc — the lever of the proof — is a promise problem about quantum circuits *on classically specified inputs*. A QMA verifier's acceptance condition involves the pair (x, |ψ⟩) where |ψ⟩ is an unknown m-qubit **state** supplied by the prover. The pair is not a classical input; one cannot even *write down* the EstAcc instance without a classical description of |ψ⟩. PromiseDequant converts quantum *processing of classical data* into classical processing; it says nothing about quantum *data*.
- **Information-theoretic obstruction.** The space of pure states of m qubits has real dimension ≈ 2^{m+1}; a generic m-qubit state therefore cannot be specified, even approximately and even information-theoretically, by poly(m) classical bits (straight counting/ε-net argument). So Merlin's quantum witness has, in general, no faithful short classical shadow for D to consume. (A QMA witness that *does* have an efficient classical description — e.g., a polynomial-size preparing circuit — is exactly a witness that could have been handed over as a classical string in the first place; restricting QMA to such witnesses is essentially the definition of QCMA.)
- **Structural evidence of distinctness.** QMA-completeness of the local Hamiltonian problem (Kitaev's theorem: 5-local, Kitaev–Shen–Vyalyi 2002; improved to 3-local by Kempe–Regev 2003 and 2-local by Kempe–Kitaev–Regev, SIAM J. Comput. 2006) makes "efficient computability of local properties of many-body ground states" QMA-hard; QCMA = QMA would in particular force succinct classical descriptions with efficiently computable observables for those ground-state witnesses — believed false.
- **Oracle evidence of distinctness.** Relative to a quantum oracle, QCMA ≠ QMA (Aaronson–Kuperberg, Theory of Computing 2007), so no relativizing argument can collapse the witness axis in general.

Summary for the essay: `Promise(P = BQP)` erases the quantum **mechanism** everywhere (turning the verifier classical), and therefore identifies NP, MA and QCMA; but **QCMA = QMA is a statement about the witness axis** — whether an exponentially-described quantum state can be replaced by a polynomially-described classical string — on which the hypothesis is silent. Even under PromiseDequant, the best classical upper bound on QMA remains the unconditional **QMA ⊆ PP** (Marriott–Watrous 2005), and QMA is conjectured to lie strictly above both BQP and QCMA/NP.

---

## 6. Consequences for *Classical Computational Sufficiency* (interpretation)

1. **Two distinct theses must be kept apart.** "Classical computation suffices to *simulate* quantum computation efficiently" (P = BQP, promise form) and "classical *proofs* suffice for everything quantum proofs establish" (QCMA = QMA) are different claims on different axes of the §1 grid. The first implies NP = QCMA (= MA); it does not touch the second. An essay on classical sufficiency can therefore adopt the strong derandomization premise while honestly conceding a residual, genuinely quantum niche: problems whose *objects of discourse are themselves quantum states* (e.g., local-Hamiltonian / consistency-of-density-matrices type problems; Yi-Kai Liu, RANDOM 2006 — citation med).
2. **The mechanism axis has a track record of classical absorptions** (interpretation of §3/§4 theorems): BPP ⊆ Σ₂ ∩ Π₂ (Sipser/Lautemann); QIP = IP = PSPACE (Shamir; Jain–Ji–Upadhyay–Watrous); QMA ⊆ PP (Marriott–Watrous); cryptographic classical *interactive* verification of BQP is even possible under standard post-quantum assumptions (Mahadev, FOCS 2018 — interactive, assumption-based; does **not** place BQP in MA unconditionally). No analogous absorption is known or expected for quantum witnesses.
3. **Rhetorical honesty flags.** (a) BQP vs NP is open both ways — cite Raz–Tal and BBBV as oracle evidence, not as facts about the classes. (b) "P = BQP ⟹ NP = QCMA" tacitly uses the promise-problem version; says so explicitly. (c) QCMA vs QMA is a live conjecture, not a settled separation; the sharpest published evidence is oracle-relative (Aaronson–Kuperberg).

---

## 7. Key references (compact list; verify before use)

Bernstein & Vazirani, *Quantum complexity theory*, SIAM J. Comput. 1997 (STOC 1993) · Gill, *Computational complexity of probabilistic Turing machines*, SIAM J. Comput. 1977 · Cook, STOC 1971 · Karp, in *Complexity of Computer Computations*, 1972 · Babai, STOC 1985 · Babai & Moran, J. Comput. System Sci. 1988 · Sipser, STOC 1983 · Lautemann, Inf. Process. Lett. 1983 · Savitch, J. Comput. System Sci. 1970 · Lund–Fortnow–Karloff–Nisan, J. ACM 1992 (FOCS 1990) · Shamir, *IP=PSPACE*, J. ACM 1992 · Adleman–DeMarrais–Huang, *Quantum computability*, SIAM J. Comput. 1997 · Bennett–Bernstein–Brassard–Vazirani, SIAM J. Comput. 1997 · Grover, STOC 1996 · Shor, SIAM J. Comput. 1997 (FOCS 1994) · Impagliazzo & Wigderson, STOC 1997 · Kitaev–Shen–Vyalyi, *Classical and Quantum Computation*, AMS GSM vol. 47, 2002 (Kitaev, AQIP'99 talk) · Watrous, FOCS 2000 · Aharonov & Naveh, arXiv:quant-ph/0210077 (2002) · Marriott & Watrous, Computational Complexity 2005 (CCC 2004) · Kempe–Kitaev–Regev, SIAM J. Comput. 2006 · Aaronson & Kuperberg, Theory of Computing 2007 · Jain–Ji–Upadhyay–Watrous, J. ACM 2011 (STOC 2010) · Raz & Tal, STOC 2019 · Mahadev, FOCS 2018.

---

## 8. Claim ledger

Kind ∈ {theorem, definition, conjecture/open, interpretation, empirical}. "NOW VERIFIED→CLAIMS.md" + low confidence = shepherd must not use until sourced.

| # | Claim | Kind | Best-known source (author, venue, year) | Confidence |
|---|---|---|---|---|
| 1 | P = deterministic poly-time languages; P identified with feasibility (Cobham–Edmonds thesis) | definition | Cobham, Proc. Int. Congress for Logic/Methodology/Philosophy of Science, 1965; Edmonds, Canad. J. Math., 1965 | med |
| 2 | NP = classical certificates + deterministic poly verification = nondeterministic poly time; NP-completeness framework | definition | Cook, STOC 1971; Karp, in *Complexity of Computer Computations* (eds. Miller & Thatcher), 1972 | high |
| 3 | BPP = bounded-error probabilistic poly time (two-sided error 1/3); defined together with PP | definition | Gill, SIAM J. Comput., 1977 | high |
| 4 | Constant error parameters (1/3, 2/3) are inessential for BPP/MA/QCMA/QMA; amplification (repetition, or in-place for QMA) | theorem | Folklore for BPP/MA; Marriott & Watrous, Computational Complexity, 2005 (QMA) | high |
| 5 | BQP = bounded-error quantum poly time via uniform poly-size quantum circuits / quantum TMs | definition | Bernstein & Vazirani, SIAM J. Comput., 1997 (conf. STOC 1993) | high |
| 6 | Exact quantum polynomial time (EQP) has been defined; "deterministic quantum" is not a standard witness class | definition | Bernstein & Vazirani, SIAM J. Comput., 1997 | med |
| 7 | Quantum verifiers simulate classical randomness; hence "probabilistic + quantum" verification of quantum proofs = QMA | theorem | Folklore (consequence of BPP ⊆ BQP, Bernstein–Vazirani 1997) | high |
| 8 | PSPACE = deterministic poly space; PSPACE = NPSPACE | theorem | Savitch, J. Comput. System Sci., 1970 | high |
| 9 | MA = classical witness + randomized classical verification; Arthur–Merlin hierarchy; MA ⊆ AM ⊆ Π₂P | theorem | Babai, STOC 1985; Babai & Moran, J. Comput. System Sci., 1988 | high |
| 10 | QCMA = classical witness + quantum verification; term/popularization | definition | Aharonov & Naveh, *Quantum NP — a survey*, arXiv:quant-ph/0210077, 2002 | high |
| 11 | QMA = quantum witness + quantum verification, bounded error | definition | Kitaev, talk at AQIP, 1999; Kitaev–Shen–Vyalyi, AMS GSM vol. 47, 2002; Watrous, FOCS 2000 | high |
| 12 | Knill gave an early formalization of quantum proof/verification classes | definition | Knill, *Quantum randomness and nondeterminism*, LANL technical report, 1996 | med |
| 13 | QMA was earlier called BQNP (quantum analogue of NP) | definition | Bernstein & Vazirani, SIAM J. Comput., 1997 | med |
| 14 | PP ⊆ PSPACE (counting in poly space); NP ⊆ PP (standard simulation) | theorem | Folklore; PP defined by Gill, SIAM J. Comput., 1977 | high |
| 15 | P ⊆ BPP ⊆ BQP ⊆ QCMA ⊆ QMA (definitional containments along mechanism/witness axes) | definition/theorem | Folklore; Bernstein & Vazirani, 1997 (BPP ⊆ BQP) | high |
| 16 | BPP ⊆ MA (randomized verifier may ignore the proof) | definition | Folklore (Babai 1985 framework) | high |
| 17 | MA ⊆ QCMA (quantum verifier runs the randomized classical check on the classical proof) | definition | Folklore; cf. Aharonov & Naveh 2002 | high |
| 18 | QCMA ⊆ QMA ⊆ PP | theorem | Marriott & Watrous, Computational Complexity, 2005 (conf. CCC 2004) | high |
| 19 | BQP ⊆ PP | theorem | Adleman, DeMarrais & Huang, *Quantum computability*, SIAM J. Comput., 1997 | high |
| 20 | BQP ⊆ PSPACE | theorem | Bernstein & Vazirani, SIAM J. Comput., 1997 | high |
| 21 | BPP ⊆ Σ₂P ∩ Π₂P | theorem | Sipser, STOC 1983; Lautemann, Inf. Process. Lett., 1983 | high |
| 22 | IP = PSPACE | theorem | Lund, Fortnow, Karloff & Nisan, J. ACM, 1992 (FOCS 1990); Shamir, J. ACM, 1992 | high |
| 23 | QIP = PSPACE (quantum interactive proofs = classical in power) | theorem | Jain, Ji, Upadhyay & Watrous, J. ACM, 2011 (STOC 2010) | high |
| 24 | P vs NP is open; P vs PSPACE is open; **no inclusion in §3 is known to be strict** | open | Folklore | high |
| 25 | P = BPP is conjectured; provable if E requires exponential-size circuits | conjecture + conditional theorem | Impagliazzo & Wigderson, STOC 1997 | high |
| 26 | MA = NP is expected under suitable circuit-hardness assumptions (derandomizing MA/AM needs hardness vs nondeterministic circuits) | conjecture | Klivans & van Melkebeek — venue/year NOW VERIFIED→CLAIMS.md (likely STOC 1999 / SIAM J. Comput. 2002) | low |
| 27 | Factoring ∈ BQP (polynomial-size quantum circuits) | theorem | Shor, SIAM J. Comput., 1997 (FOCS 1994) | high |
| 28 | Decision-factoring ∈ NP ∩ coNP, so Shor's algorithm does not by itself separate BQP from NP | theorem | Folklore (standard number-theoretic certificates) | high |
| 29 | BQP vs NP is open in **both** directions; no containment known either way | open | Folklore | high |
| 30 | There is an oracle (and, in the standard formalization, a random oracle with probability 1) relative to which NP ⊄ BQP, via an Ω(√N) quantum query lower bound for unstructured search | theorem (oracle) | Bennett, Bernstein, Brassard & Vazirani, SIAM J. Comput., 1997; random-oracle framing: same | med |
| 31 | The √N search lower bound is matched by Grover's algorithm | theorem | Grover, STOC, 1996 | high |
| 32 | There is an oracle relative to which BQP ⊄ PH (hence, relative to that oracle, BQP ⊄ NP) | theorem (oracle) | Raz & Tal, *Oracle separation of BQP and PH*, STOC 2019 | high |
| 33 | Simon's problem gives an oracle problem in BQP whose classical randomized query complexity is exponential — early oracle evidence BQP ⊄ BPP | theorem (oracle) | Simon, SIAM J. Comput., 1997 (FOCS 1994) | high |
| 34 | Standard conjecture: BQP and NP are incomparable (neither ⊆ the other) | conjecture | Folklore | high |
| 35 | BQP vs MA is open in both directions | open | Folklore (complexity-zoo standard) | med |
| 36 | QCMA ≠ QMA relative to a *quantum* oracle | theorem (oracle) | Aaronson & Kuperberg, *Quantum versus classical proofs and advice*, Theory of Computing, 2007 | high |
| 37 | A *classical* oracle separation between QCMA and QMA may exist in recent literature; I cannot reconstruct the citation | theorem (oracle), claimed | NOW VERIFIED→CLAIMS.md | low |
| 38 | EstAcc (threshold acceptance probability of a classically-described poly-size quantum circuit under promise ≥2/3 vs ≤1/3) is complete for PromiseBQP | theorem | Folklore; cf. Bernstein & Vazirani 1997; survey: Watrous, *Quantum computational complexity* (encyclopedia chapter, Springer), 2008 — venue med | med |
| 39 | MA, QCMA, QMA are promise classes; bare "P = BQP" (languages) does not obviously imply derandomization of promised verifiers; the promise-problem version PromiseBQP ⊆ PromiseP is the needed hypothesis | definition/interpretation | Folklore (standard definitions) | high |
| 40 | **Conditional theorem:** PromiseBQP ⊆ PromiseP ⟹ QCMA ⊆ NP, hence NP = MA = QCMA | theorem (conditional) | Direct derivation from definitions + EstAcc completeness; this note (standard-style argument) | high |
| 41 | The hypothesis PromiseBQP ⊆ PromiseP has scope limited to quantum processing of *classically specified* input; it does not apply to verifier inputs that are quantum states | interpretation | This note (follows from the form of EstAcc; #38–#40) | high |
| 42 | Generic pure states of m qubits (real dimension ≈ 2^{m+1} manifold) admit no faithful poly(m)-bit classical description, even approximately | theorem (counting/ε-net argument) | Folklore (elementary dimension counting; no single canonical citation identified) | high |
| 43 | Restricting QMA to witnesses with efficient classical descriptions (e.g., poly-size preparing circuits) essentially recovers QCMA | interpretation | Folklore; cf. Aharonov & Naveh 2002 | high |
| 44 | The local Hamiltonian problem is QMA-complete: 5-local originally; improved to 3-local and 2-local | theorem | Kitaev–Shen–Vyalyi, AMS GSM vol. 47, 2002; Kempe & Regev, Quantum Inf. & Comput., 2003 (3-local, med); Kempe, Kitaev & Regev, SIAM J. Comput., 2006 (2-local) | high (5- and 2-local), med (3-local) |
| 45 | QMA-hardness of local-Hamiltonian means ground states of local Hamiltonians serve as witnesses; QCMA = QMA would force succinct classical descriptions with efficiently computable local observables for them — believed false | interpretation | Follows from #44; belief = conjecture, folklore | med |
| 46 | Consistency of local density matrices is QMA-complete (exemplar of "problems whose witnesses are quantum states") | theorem | Yi-Kai Liu, RANDOM, 2006 (arXiv:quant-ph/0604166) | med |
| 47 | QMA ≠ BQP is the standard conjecture (quantum proofs add power even over quantum verification) | conjecture | Folklore | med |
| 48 | QCMA ≠ QMA is the standard conjecture (quantum witnesses add power over classical witnesses) | conjecture | Folklore; evidence #36 | high (that it is the standard conjecture) |
| 49 | Under standard post-quantum cryptographic assumptions, a classical verifier can *interactively* verify BQP computations against quantum provers | theorem (assumption-based, interactive) | Mahadev, *Classical verification of quantum computations*, FOCS 2018 | high (existence); med (assumption details: QLWE-type) |
| 50 | BPP ⊆ Σ₂ ∩ Π₂, QIP = IP = PSPACE, QMA ⊆ PP form a pattern: bounded quantum *mechanism* is repeatedly classically sandwiched, while no such sandwich is known for quantum *witnesses* | interpretation | Synthesis of #21–#23, #18; this note | high (as reading of cited theorems) |
| 51 | Even under PromiseBQP ⊆ PromiseP, the best established classical upper bound on QMA remains QMA ⊆ PP ⊆ PSPACE; nothing classical collapses the witness axis | interpretation | Follows from #18 + #40–#42; this note | high |

---

*End of note. Status: draft awaiting shepherd source-verification; rows marked NOW VERIFIED→CLAIMS.md/low (especially #26, #37) must be confirmed or replaced before use in the essay.*
