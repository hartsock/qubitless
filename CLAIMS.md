# Claims ledger

Every substantive claim in the article gets a row here before publication.

**Kinds:** `theorem` (established), `conjecture` (open), `empirical` (published
result/measurement), `synthetic` (illustrative model or figure), `engineering`
(hypothesis), `interpretation` (author's reading).

**Status:** `verified` (primary source confirmed by the shepherd), `pending`
(from a helper note, citation not yet checked), `UNVERIFIED` (helper flagged the
citation as uncertain — must not enter the article until sourced).

The research notes in `research/` are the raw helper output (kimi-k3, no web
access); this ledger is the verified distillation. The shepherd checks every
`theorem`/`empirical` citation against a primary source before a claim is used.

## Verified

| ID | Claim | Kind | Source | Status |
|----|-------|------|--------|--------|
| C1 | A classical computer can simulate any quantum computation (unbounded overhead); the two models decide the same problems. | theorem | Bernstein & Vazirani, *Quantum Complexity Theory*, SIAM J. Comput. 26(5), 1997 | verified |
| C2 | P = BQP (suitably extended to promise problems) is open; BQP ⊆ PSPACE is known. | conjecture/theorem | Bernstein & Vazirani 1997 (BQP ⊆ PSPACE) | verified |
| C4 | Grover's algorithm solves unstructured search in Θ(2^{n/2}) queries — a quadratic, not exponential-to-polynomial, speedup; it does not put NP-hard search in P. | theorem | Grover, STOC 1996; Bennett–Bernstein–Brassard–Vazirani, SIAM J. Comput. 1997 (optimality) | verified |
| C5 | There is an oracle relative to which BQP ⊄ PH (black-box promise problem solved by one quantum query, not by any PH machine). | theorem (relativized) | Raz & Tal, *Oracle Separation of BQP and PH*, ECCC TR18-107 (2018), STOC 2019 | verified |
| C6 | Tang gave a classical algorithm for recommendation systems with only polynomial slowdown vs the quantum algorithm, removing a leading candidate exponential QML speedup; generalized by the sample-and-query dequantization framework. | empirical | Tang, arXiv:1807.04271, STOC 2019; Chia–Gilyén–Li–Lin–Tang–Wang, JACM 2022 | verified |
| C6a | The dequantization holds in the sample-and-query access model; it matches the quantum algorithm's QRAM state-prep assumption, and the exponential gap is an artifact of that assumption. | interpretation/theorem | Tang 2018/2019; Tang, PRL 127:060503, 2021 (quantum PCA state-prep) | verified |
| C7 | No classical polynomial-time factoring algorithm is known; Shor factors in quantum polynomial time. Factoring is not expected NP-complete. | empirical/theorem | Shor, FOCS 1994 / SIAM J. Comput. 1997 | verified |
| C8 | A fault-tolerant estimate: ~20 million noisy physical qubits to factor 2048-bit RSA in ~8 hours (surface code, 0.1% gate error); revised downward to <1M qubits (2025). This is the Level-III resource gap, not a Level-II statement. | empirical | Gidney & Ekerå, arXiv:1905.09749, Quantum 5:433 (2021); Gidney, arXiv:2505.15917 (2025) | verified |
| C9 | Stabilizer/Clifford circuits are classically simulable in polynomial time (Gottesman–Knill); hardness enters with non-Clifford (T) gates. | theorem | Gottesman 1998; Aaronson & Gottesman, Phys. Rev. A 70:052328, 2004 | verified |

## Pending / flagged (do not use in article until resolved)

| ID | Claim | Kind | Helper source (unchecked) | Status |
|----|-------|------|---------------------------|--------|
| P1 | A *quantum* oracle separates QCMA from QMA. | theorem (relativized) | Aaronson & Kuperberg, Theory of Computing 3, 2007 | pending |
| P2 | A *classical* oracle separation of QCMA and QMA now exists in recent literature. | theorem (relativized) | helper note 01 §8 #37 — citation unreconstructed | UNVERIFIED |
| P3 | MA = NP is expected under suitable circuit-hardness (derandomization). | conjecture | Klivans & van Melkebeek — venue/year uncertain | UNVERIFIED |
| P4 | PRIMES is in P. | theorem | Agrawal–Kayal–Saxena, Annals of Math. 2004 | pending |
| P5 | A classical algorithm matched a noisy experimental Gaussian BosonSampling instance. | empirical | Oh–Liu–Alexeev–Fefferman, Nat. Phys. ~2024 | pending |
| P6 | Hardness of sampling (BosonSampling / random circuits) rests on conditional (anti-concentration + PH-collapse) arguments. | theorem (conditional) | Aaronson–Arkhipov 2011; Bouland et al. 2019 | pending |
| P7 | Local Hamiltonian is QMA-complete. | theorem | Kitaev; Kempe–Kitaev–Regev 2006 | pending |

See `research/0{1,2,3}-*.md` for the full helper ledgers and the UNVERIFIED rows
awaiting a second pass.
