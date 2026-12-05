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
| C10 | The 2-local Hamiltonian problem is QMA-complete (Kitaev: 5-local; Kempe–Regev: 3-local; 2-local settled 2006). | theorem | Kempe, Kitaev & Regev, SIAM J. Comput. 35(5), 2006 (arXiv:quant-ph/0406180) | verified |
| C11 | If a classical algorithm could exactly sample the BosonSampling distribution in poly time, the polynomial hierarchy collapses to its third level. | theorem (conditional) | Aaronson & Arkhipov, STOC 2011 / Theory of Computing 9, 2013 (arXiv:1011.3245) | verified |
| C12 | There is a *quantum* oracle U with QMA^U ≠ QCMA^U; a *classical*-oracle separation was left open (Conjecture 1.4). A distributional classical-oracle separation is now known; a full classical-oracle separation is a 2025 preprint. | theorem (relativized) | Aaronson & Kuperberg, Theory of Computing 3, 2007, 129–157 (arXiv:quant-ph/0604056); Natarajan & Nirkhe, CCC 2023 (arXiv:2210.15380, distributional); Bostanci–Haferkamp–Nirkhe–Zhandry, arXiv:2511.09551 (2025 **preprint**) | verified |
| C13 | PRIMES is in P — a deterministic, unconditional poly-time primality test. A "believed-hard" number-theoretic problem that fell; a cautionary case. | theorem | Agrawal, Kayal & Saxena, *Annals of Mathematics* 160(2):781–793, 2004 | verified |
| C14 | A classical tensor-network algorithm simulates existing (high-loss) experimental Gaussian BosonSampling devices, undercutting their quantum-advantage claims. | empirical | Oh, Liu, Alexeev, Fefferman & Jiang, *Nature Physics* 2024 (DOI 10.1038/s41567-024-02535-8; arXiv:2306.03709) | verified |
| C15 | Under suitable circuit-hardness assumptions, randomized verification derandomizes: BPP = P (Impagliazzo–Wigderson) and the AM/MA hierarchy collapses toward NP. *Background, not load-bearing.* | theorem (conditional) | Impagliazzo & Wigderson, STOC 1997; Klivans & van Melkebeek, SIAM J. Comput. 31(5), 2002 | verified |

All helper-flagged `UNVERIFIED` rows have been resolved against primary sources.
The one item that is genuinely not yet settled in the literature — a *full*
classical-oracle separation of QMA and QCMA — is cited as a 2025 **preprint**
(C12) and must be presented as such, not as an established theorem.

See `research/0{1,2,3}-*.md` for the full helper ledgers this was distilled from.
