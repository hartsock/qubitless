# Claims ledger

Every substantive claim in the article gets a row here before publication.

**Kinds:** `theorem` (established), `conjecture` (open), `empirical` (published
result/measurement), `synthetic` (illustrative model or figure), `engineering`
(hypothesis), `interpretation` (author's reading).

**Status:** every row below is `verified` — its citation was confirmed by the
shepherd against a primary source. (The first-pass helper flags of "uncertain"
have all been resolved.) Rows marked `verified, unused` are confirmed but not
cited by the article; they are kept so the verification is not redone, and
must not be read as essay support.

The research notes in `research/` are the raw helper output (kimi-k3, no web
access); this ledger is the verified distillation. The shepherd checks every
`theorem`/`empirical` citation against a primary source before a claim is used.

**Bibkey:** the `REFERENCES.bib` entry (or entries) backing the row, so the
ledger and bibliography can be cross-checked mechanically
(`tests/test_claims.py`). `—` marks a row whose source is a vendor announcement
with no bib entry (C20).

**Two different checks, not to be confused.** *Source verification* is a
human act: a person read the primary source and confirmed the row says what
the source says; it is recorded by the `verified` status and is never
performed by a test. *Structural citation validation* is mechanical
(`tests/test_claims.py`, `tests/test_citations.py`): every `[Cn]` in the
article names a row, no retired ID is cited, `used`/`unused` matches actual
citations, every bibkey resolves, no duplicate IDs or keys. Passing the tests
says the ledger is internally consistent; it says nothing about whether a row
is true. When article prose is corrected, the corresponding row must be
re-read by hand — the tests cannot catch a ledger row that is stronger than
the prose it supports.

**Numbering:** IDs are stable once assigned. C3 ("P = BQP implies NP = QCMA",
tagged *needs careful statement*) was removed during the first verification
pass rather than published under-qualified. The carefully stated version —
with the hypothesis in *promise* form, which is what the proof actually needs —
now lives at C28, and §3 derives it there. The ID C3 is deliberately absent and
is not reused.

## Verified

| ID | Claim | Kind | Source | Status | Bibkey |
|----|-------|------|--------|--------|--------|
| C1 | A classical computer can simulate any quantum computation (unbounded overhead); the two models decide the same problems. | theorem | Bernstein & Vazirani, *Quantum Complexity Theory*, SIAM J. Comput. 26(5), 1997 | verified | bernstein1997quantum |
| C2 | P = BQP (suitably extended to promise problems) is open; BQP ⊆ PSPACE is known. | conjecture/theorem | Bernstein & Vazirani 1997 (BQP ⊆ PSPACE) | verified | bernstein1997quantum |
| C4 | Grover's algorithm solves unstructured search in Θ(2^{n/2}) queries — a quadratic, not exponential-to-polynomial, speedup; it does not put NP-hard search in P. | theorem | Grover, STOC 1996; Bennett–Bernstein–Brassard–Vazirani, SIAM J. Comput. 1997 (optimality) | verified | grover1996; bbbv1997 |
| C5 | There is an oracle relative to which BQP ⊄ PH (black-box promise problem solved by one quantum query, not by any PH machine). | theorem (relativized) | Raz & Tal, *Oracle Separation of BQP and PH*, ECCC TR18-107 (2018), STOC 2019 | verified | raztal2019 |
| C6 | Tang gave a classical algorithm for recommendation systems with only polynomial slowdown vs the quantum algorithm, removing a leading candidate exponential QML speedup; generalized by the sample-and-query dequantization framework. | empirical | Tang, arXiv:1807.04271, STOC 2019; Chia–Gilyén–Li–Lin–Tang–Wang, JACM 2022 | verified | tang2019; tang2021pca; chia2022jacm |
| C6a | The dequantization holds in the sample-and-query access model; it matches the quantum algorithm's QRAM state-prep assumption, and the exponential gap is an artifact of that assumption. | interpretation/theorem | Tang 2018/2019; Tang, PRL 127:060503, 2021 (quantum PCA state-prep) | verified | tang2019 |
| C7 | No classical polynomial-time factoring algorithm is known; Shor factors in quantum polynomial time. Factoring is not expected NP-complete. | empirical/theorem | Shor, FOCS 1994 / SIAM J. Comput. 1997 | verified | shor1997 |
| C8 | A fault-tolerant estimate: ~20 million noisy physical qubits to factor 2048-bit RSA in ~8 hours (surface code, 0.1% gate error); revised downward to <1M qubits (2025). This is the Level-III resource gap, not a Level-II statement. | empirical | Gidney & Ekerå, arXiv:1905.09749, Quantum 5:433 (2021); Gidney, arXiv:2505.15917 (2025) | verified | gidney2021; gidney2025 |
| C9 | Stabilizer/Clifford circuits are classically simulable in polynomial time (Gottesman–Knill; Aaronson–Gottesman tableau method). Non-Clifford (T) gates are *necessary* for hardness but **not sufficient**: a circuit with few non-Clifford gates remains simulable at a cost growing with their number (stabilizer-rank / T-count methods), so "contains non-Clifford gates" does not by itself imply classical hardness. | theorem | Gottesman 1998; Aaronson & Gottesman, Phys. Rev. A 70:052328, 2004 (sufficiency caveat: Bravyi & Gosset, Phys. Rev. Lett. 116:250501, 2016 — not separately cited in prose) | verified | aaronsongottesman2004 |
| C10 | The 2-local Hamiltonian problem is QMA-complete (Kitaev: 5-local; Kempe–Regev: 3-local; 2-local settled 2006). | theorem | Kempe, Kitaev & Regev, SIAM J. Comput. 35(5), 2006 (arXiv:quant-ph/0406180) | verified | kempe2006 |
| C11 | If a classical algorithm could exactly sample the BosonSampling distribution in poly time, the polynomial hierarchy collapses to its third level. | theorem (conditional) | Aaronson & Arkhipov, STOC 2011 / Theory of Computing 9, 2013 (arXiv:1011.3245) | verified | aaronson2013linearoptics |
| C12 | There is a *quantum* oracle U with QMA^U ≠ QCMA^U; a *classical*-oracle separation was left open (Conjecture 1.4). A distributional classical-oracle separation followed; a full unconditional classical-oracle separation is now published (STOC 2026), with an independent, simpler proof via good codes that also separates BQP/qpoly from BQP/poly relative to a classical oracle (2026 **preprint**). | theorem (relativized) | Aaronson & Kuperberg, Theory of Computing 3, 2007, 129–157 (arXiv:quant-ph/0604056); Natarajan & Nirkhe, CCC 2023 (arXiv:2210.15380, distributional); Bostanci, Haferkamp, Nirkhe & Zhandry, STOC 2026, doi:10.1145/3798129.3800776 (arXiv:2511.09551); Bostanci, Huang & Vaikuntanathan, arXiv:2602.09385v2 (2026 **preprint**, "Separating Quantum and Classical Advice with Good Codes") | verified | aaronson2007qmaqcma; natarajan2023qcma; bostanci2026qcma; huang2026advice |
| C13 | PRIMES is in P — a deterministic, unconditional poly-time primality test. A "believed-hard" number-theoretic problem that fell; a cautionary case. | theorem | Agrawal, Kayal & Saxena, *Annals of Mathematics* 160(2):781–793, 2004 | verified | aks2004 |
| C14 | A classical tensor-network algorithm simulates existing (high-loss) experimental Gaussian BosonSampling devices, undercutting their quantum-advantage claims. | empirical | Oh, Liu, Alexeev, Fefferman & Jiang, *Nature Physics* 2024 (DOI 10.1038/s41567-024-02535-8; arXiv:2306.03709) | verified | oh2024gbs |
| C15 | Under suitable circuit-hardness assumptions, randomized verification derandomizes: BPP = P (Impagliazzo–Wigderson) and the AM/MA hierarchy collapses toward NP. *Background, not load-bearing.* | theorem (conditional) | Impagliazzo & Wigderson, STOC 1997; Klivans & van Melkebeek, SIAM J. Comput. 31(5), 2002 | verified, unused | impagliazzo1997; klivans2002 |

| C16 | Projected entangled-pair states (PEPS) classically represent 2D+ many-body quantum states, extending matrix product states; a founding tensor-network method. | theorem/method | Verstraete & Cirac, arXiv:cond-mat/0407066, 2004 (**preprint**, widely cited) | verified | verstraete2004peps |
| C17 | The ground state of a 1D gapped local Hamiltonian can be found in classical polynomial time (as a poly-bond-dimension MPS); the 1D area law puts it in NP and gives a subexponential algorithm. | theorem | Landau, Vazirani & Vidick, *Nature Physics* 11, 2015 (arXiv:1307.5143); Arad, Kitaev, Landau & Vazirani (area law) | verified | lvv2015 |
| C18 | Noninteracting-fermion / matchgate circuits are classically simulable in polynomial time **under the standard assumptions**: nearest-neighbour matchgates on a line (1-D geometry), product-state (computational-basis) inputs, and single-qubit (or few-qubit, in Terhal–DiVincenzo's extension) measurements. Relaxing the geometry (e.g. next-nearest-neighbour or SWAP gates) or the measurement model can restore universality / hardness (Jozsa & Miyake 2008). | theorem | Valiant, SIAM J. Comput. 31(4), 2002; Terhal & DiVincenzo, Phys. Rev. A 65:032325, 2002; Knill, arXiv:quant-ph/0108033, 2001; assumption-relaxation caveat Jozsa & Miyake, Proc. R. Soc. A 464:3089, 2008 (not separately cited in prose) | verified | valiant2002; terhal2002 |
| C19 | Classical learners trained on data can match quantum ML models on some classically-hard problems; a prediction-error framework bounds where a quantum learning advantage can exist. | empirical | Huang, Broughton, Mohseni et al., *Nature Communications* 12:2631, 2021 (arXiv:2011.01938) | verified | huang2021data |
| C20 | **Hardware baseline, as of the Dec 2023 IBM announcement (the date the article's figure is pinned to):** the largest announced gate-based processor holds ~10^3 noisy physical qubits (IBM Condor, 1121 superconducting qubits), with no fault-tolerant logical algorithm demonstrated at scale. This is orders of magnitude below the ~10^6 physical qubits of the FT factoring estimates (C8). The number is a snapshot, not a trend claim; later devices (2024–26) do not change the order of magnitude but the row should be re-dated if the prose is. | empirical | IBM Quantum Summit, 4 Dec 2023 (Condor 1121-qubit processor announcement) | verified | — |
| C21 | The decision version of factoring is in NP ∩ coNP, so if it were NP-complete then NP = coNP; hence factoring is not expected to be NP-complete (a candidate NP-intermediate problem). | theorem | Brassard, IEEE Trans. Inf. Theory 25(2), 1979 (NP-completeness of factoring-type problems would collapse NP = coNP); coNP side via Pratt's succinct primality certificates, SIAM J. Comput. 4(3), 1975. Ladner's theorem for NP-intermediate candidacy. | verified | brassard1979; pratt1975 |
| C22 | Quantum singular value transformation (QSVT) unifies much of quantum linear algebra. **Scope of dequantization:** in the low-rank, classical-input regime (sample-and-query access to the input, bounded rank/stable rank) the QSVT-based speedups are largely dequantized to polynomial-slowdown classical algorithms (Chia et al. 2020 framework, cf. C6/C6a); the sparse-operator / Hamiltonian-dynamics regime (high-rank sparse matrices, quantum-generated inputs) is **not** covered by those results and remains a candidate for exponential advantage. "Largely" is deliberate: the dequantized classical algorithms carry large polynomial overheads, so the statement is about complexity class, not practical cost. | theorem | Gilyén, Su, Low & Wiebe, STOC 2019, 193–204 (arXiv:1806.01838); dequantization scope Chia, Gilyén, Li, Lin, Tang & Wang, STOC 2020 (via C6) | verified | gilyen2019qsvt |
| C23 | A classical tensor-network algorithm sampled the 53-qubit Sycamore supremacy circuit at comparable fidelity on GPU clusters. | empirical | Pan, Chen & Zhang, Phys. Rev. Lett. 129:090502, 2022 (arXiv:2111.03011) | verified | pan2022sycamore |
| C24 | A provable, noise-robust quantum advantage exists for *learning from experiments* (predicting properties of quantum systems from few experiments), demonstrated to 40 qubits. | empirical | Huang, Broughton, Cotler, Chen, Li, Mohseni, Neven, Babbush, Kueng, Preskill, McClean, *Science* 376:1182–1186, 2022 (arXiv:2112.00778) | verified | huang2022experiments |
| C25 | An improved quantum-inspired classical linear-regression algorithm shows the quantum speedup in the QRAM-input setting is at most ~a factor of 12. | theorem | Gilyén, Song & Tang, *Quantum* 6:754, 2022 (arXiv:2009.07268) | verified | gilyen2022regression |
| C26 | Cheap, asymptotically scalable *passive* QRAM is unlikely with existing proposals; input-access assumptions behind many "quantum speedups" carry real fault-tolerant overhead. | interpretation | Jaques & Rattew, *QRAM: A Survey and Critique*, arXiv:2305.10310, 2023 | verified | jaques2023qram |
| C27 | The simplex method has exponential worst-case running time for standard pivot rules — a classic case of a method efficient in practice yet exponential in the worst case. | theorem | Klee & Minty, *How good is the simplex algorithm?*, Inequalities III, 1972 | verified, unused | kleeminty1972 |
| C28 | **Promise form (as proved):** PromiseP = PromiseBQP ⟹ PromiseNP = QCMA (and PromiseMA = PromiseNP). QCMA is itself a promise class (acceptance probability promised ≥ 2/3 or ≤ 1/3). **Restriction to total languages:** confining both sides to problems whose promise covers every input gives NP = QCMA∩{total languages}, the form written in §3. **Proof sketch.** Fix a QCMA problem with polynomial-time quantum verifier V. For any candidate classical witness w, "V(x, w) accepts with probability ≥ 2/3, or ≤ 1/3" is a PromiseBQP instance on the *classical* input (x, w); under the hypothesis a deterministic polynomial-time algorithm D decides it. An NP machine guesses w and runs D, so QCMA ⊆ PromiseNP; the reverse containment is trivial. Same argument with a classical randomized verifier gives MA ⊆ NP. **Scope.** The hypothesis yields deterministic simulation of a quantum verifier on classical input and classical witness only; it does not yield simulation of a verifier receiving an arbitrary unknown quantum state. The *promise* form is essential: language-level P = BQP gives no handle on the acceptance-probability promise for arbitrary (x, w). Does **not** extend to QMA in general: an arbitrary m-qubit witness has no polynomial-size classical description a verifier can use (some specific states — stabilizer, low-bond-dimension MPS, short-circuit outputs — do, and QMA problems whose witnesses always lie in such a family are in QCMA); see C9–C12. | theorem (elementary, folklore) | Standard; the promise-vs-language distinction follows Bernstein & Vazirani 1997 | verified | bernstein1997quantum |
| C29 | Exact contraction of a general PEPS (and classical simulation of PEPS, and general tensor-network contraction) is #P-complete; efficient PEPS algorithms are approximate and rely on physical structure. Representation ≠ contraction. | theorem | Schuch, Wolf, Verstraete & Cirac, Phys. Rev. Lett. 98, 140506, 2007 (arXiv:quant-ph/0611050) | verified | schuch2007peps |

All first-pass helper flags have been resolved against primary sources.
Two caveats are recorded honestly: (a) the *full* classical-oracle separation of
QMA and QCMA (C12) is published at STOC 2026, but the independent code-based
reproof alongside it is a 2026 **preprint**, presented as such; and (b) the
Fowler et al. 2012 surface-code paper is verified, but its oft-quoted ~10^9
physical-qubit factoring figure (research note 03, FT-8) was **not** confirmed by
source check — the article uses the verified Gidney-Ekerå 20M-qubit estimate (C8)
instead, and the ~10^9 number is not used.

See `research/0{1,2,3}-*.md` for the full helper ledgers this was distilled from.
