# Claims ledger

Every substantive claim in the article gets a row here before publication.

**Kinds:** `theorem` (established), `conjecture` (open), `empirical` (published
result/measurement), `synthetic` (illustrative model or figure), `engineering`
(hypothesis), `interpretation` (author's reading).

Rows marked `verified` have been checked against their cited sources.
`verified, unused` records background sources. `proposed` marks the engineering
hypothesis that the workload study will test.

The research notes in `research/` are the raw helper output (kimi-k3, no web
access); this ledger is the verified distillation. The shepherd checks every
`theorem`/`empirical` citation against a primary source before a claim is used.

**Bibkey:** the `REFERENCES.bib` entry (or entries) backing the row, so the
ledger and bibliography can be cross-checked mechanically
(`tests/test_claims.py`). A dash marks an author proposal or a source linked directly in the row.

*Source verification* checks the substance of a claim against the primary
source. *Structural citation validation* is mechanical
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
| C5 | Raz and Tal give a one-query distinguisher with advantage Ω(1/log N) over distributions on 2N-bit inputs. Reductions yield a black-box promise-problem separation and an oracle O with BQP^O ⊄ PH^O. | theorem (relativized) | Raz & Tal, *Oracle Separation of BQP and PH*, ECCC TR18-107 (2018), STOC 2019 | verified | raztal2019 |
| C6 | Tang gave a classical algorithm for recommendation systems with only polynomial slowdown vs the quantum algorithm, removing a leading candidate exponential QML speedup; generalized by the sample-and-query dequantization framework. | empirical | Tang, arXiv:1807.04271, STOC 2019; Chia–Gilyén–Li–Lin–Tang–Wang, JACM 2022 | verified | tang2019; tang2021pca; chia2022jacm |
| C6a | The dequantization holds in the sample-and-query access model; it matches the quantum algorithm's QRAM state-prep assumption, and the exponential gap is an artifact of that assumption. | interpretation/theorem | Tang 2018/2019; Tang, PRL 127:060503, 2021 (quantum PCA state-prep) | verified | tang2019 |
| C7 | No classical polynomial-time factoring algorithm is known; Shor factors in quantum polynomial time. Factoring is not expected NP-complete. | empirical/theorem | Shor, FOCS 1994 / SIAM J. Comput. 1997 | verified | shor1997 |
| C8 | Two projected RSA-2048 implementations at the same physical error and timing assumptions trade qubit count against runtime. The earlier design uses about 20 million noisy qubits for eight hours. The 2025 design uses fewer than one million for under a week. These fixed-size quantum estimates alone leave the classical–quantum crossover undetermined. | engineering (resource estimates) | Gidney & Ekerå, arXiv:1905.09749, Quantum 5:433 (2021); Gidney, arXiv:2505.15917 (2025) | verified | gidney2021; gidney2025 |
| C9 | Stabilizer/Clifford circuits are classically simulable in polynomial time (Gottesman–Knill; Aaronson–Gottesman tableau method). Non-Clifford (T) gates are *necessary* for hardness but **not sufficient**: a circuit with few non-Clifford gates remains simulable at a cost growing with their number (stabilizer-rank / T-count methods), so "contains non-Clifford gates" does not by itself imply classical hardness. | theorem | Gottesman 1998; Aaronson & Gottesman, Phys. Rev. A 70:052328, 2004 (sufficiency caveat: Bravyi & Gosset, Phys. Rev. Lett. 116:250501, 2016 — not separately cited in prose) | verified | aaronsongottesman2004 |
| C10 | The 2-local Hamiltonian problem is QMA-complete (Kitaev: 5-local; Kempe–Regev: 3-local; 2-local settled 2006). | theorem | Kempe, Kitaev & Regev, SIAM J. Comput. 35(5), 2006 (arXiv:quant-ph/0406180) | verified | kempe2006 |
| C11 | If a classical algorithm could exactly sample the BosonSampling distribution in poly time, the polynomial hierarchy collapses to its third level. | theorem (conditional) | Aaronson & Arkhipov, STOC 2011 / Theory of Computing 9, 2013 (arXiv:1011.3245) | verified | aaronson2013linearoptics |
| C12 | There is a *quantum* oracle U with QMA^U ≠ QCMA^U; a *classical*-oracle separation was left open (Conjecture 1.4). A distributional classical-oracle separation followed; a full unconditional classical-oracle separation is now published (STOC 2026), with an independent, simpler proof via good codes that also separates BQP/qpoly from BQP/poly relative to a classical oracle (2026 **preprint**). | theorem (relativized) | Aaronson & Kuperberg, Theory of Computing 3, 2007, 129–157 (arXiv:quant-ph/0604056); Natarajan & Nirkhe, CCC 2023 (arXiv:2210.15380, distributional); Bostanci, Haferkamp, Nirkhe & Zhandry, STOC 2026, doi:10.1145/3798129.3800776 (arXiv:2511.09551); Bostanci, Huang & Vaikuntanathan, arXiv:2602.09385v2 (2026 **preprint**, "Separating Quantum and Classical Advice with Good Codes") | verified | aaronson2007qmaqcma; natarajan2023qcma; bostanci2026qcma; huang2026advice |
| C13 | PRIMES is in P — a deterministic, unconditional poly-time primality test. A "believed-hard" number-theoretic problem that fell; a cautionary case. | theorem | Agrawal, Kayal & Saxena, *Annals of Mathematics* 160(2):781–793, 2004 | verified | aks2004 |
| C14 | Oh et al. report a tensor-network sampler for the high-loss Gaussian BosonSampling experiments evaluated in their 2024 study. Its performance on their benchmarks challenges the classical baseline for those devices. | empirical | Oh, Liu, Alexeev, Fefferman & Jiang, *Nature Physics* 2024 (DOI 10.1038/s41567-024-02535-8; arXiv:2306.03709) | verified | oh2024gbs |
| C15 | Under suitable circuit-hardness assumptions, randomized verification derandomizes: BPP = P (Impagliazzo–Wigderson) and the AM/MA hierarchy collapses toward NP. *Background, not load-bearing.* | theorem (conditional) | Impagliazzo & Wigderson, STOC 1997; Klivans & van Melkebeek, SIAM J. Comput. 31(5), 2002 | verified, unused | impagliazzo1997; klivans2002 |
| C16 | Projected entangled-pair states (PEPS) classically represent 2D+ many-body quantum states, extending matrix product states; a founding tensor-network method. | theorem/method | Verstraete & Cirac, arXiv:cond-mat/0407066, 2004 (**preprint**, widely cited) | verified | verstraete2004peps |
| C17 | For 1D local Hamiltonians with bounded local dimension, a unique ground state and a constant spectral gap, a randomized classical polynomial-time algorithm outputs an inverse-polynomial approximation as a matrix product state. | theorem | Landau, Vazirani & Vidick, *Nature Physics* 11, 2015 (arXiv:1307.5143), Theorem 1 | verified | lvv2015 |
| C18 | Noninteracting-fermion / matchgate circuits are classically simulable in polynomial time **under the standard assumptions**: nearest-neighbour matchgates on a line (1-D geometry), product-state (computational-basis) inputs, and single-qubit (or few-qubit, in Terhal–DiVincenzo's extension) measurements. Relaxing the geometry (e.g. next-nearest-neighbour or SWAP gates) or the measurement model can restore universality / hardness (Jozsa & Miyake 2008). | theorem | Valiant, SIAM J. Comput. 31(4), 2002; Terhal & DiVincenzo, Phys. Rev. A 65:032325, 2002; Knill, arXiv:quant-ph/0108033, 2001; assumption-relaxation caveat Jozsa & Miyake, Proc. R. Soc. A 464:3089, 2008 (not separately cited in prose) | verified | valiant2002; terhal2002 |
| C19 | Classical learners trained on data can match quantum ML models on some classically-hard problems; a prediction-error framework bounds where a quantum learning advantage can exist. | empirical | Huang, Broughton, Mohseni et al., *Nature Communications* 12:2631, 2021 (arXiv:2011.01938) | verified | huang2021data |
| C20 | In December 2023 IBM announced Condor, a 1,121-qubit superconducting processor. This is a dated hardware example. | empirical | [IBM Research, 2023 annual letter](https://research.ibm.com/blog/research-annual-letter-2023), recapping the December announcement | verified | — |
| C21 | The decision version of factoring is in NP ∩ coNP, so if it were NP-complete then NP = coNP; hence factoring is not expected to be NP-complete (a candidate NP-intermediate problem). | theorem | Brassard, IEEE Trans. Inf. Theory 25(2), 1979 (NP-completeness of factoring-type problems would collapse NP = coNP); coNP side via Pratt's succinct primality certificates, SIAM J. Comput. 4(3), 1975. Ladner's theorem for NP-intermediate candidacy. | verified | brassard1979; pratt1975 |
| C22 | Quantum singular value transformation (QSVT) unifies much of quantum linear algebra. **Scope of dequantization:** in the low-rank, classical-input regime (sample-and-query access to the input, bounded rank/stable rank) the QSVT-based speedups are largely dequantized to polynomial-slowdown classical algorithms (Chia et al. 2020 framework, cf. C6/C6a); the sparse-operator / Hamiltonian-dynamics regime (high-rank sparse matrices, quantum-generated inputs) is **not** covered by those results and remains a candidate for exponential advantage. "Largely" is deliberate: the dequantized classical algorithms carry large polynomial overheads, so the statement is about complexity class, not practical cost. | theorem | Gilyén, Su, Low & Wiebe, STOC 2019, 193–204 (arXiv:1806.01838); dequantization scope Chia, Gilyén, Li, Lin, Tang & Wang, STOC 2020 (via C6) | verified | gilyen2019qsvt |
| C23 | Pan et al. report one million uncorrelated samples of the 53-qubit, 20-cycle Sycamore circuit at approximate state fidelity 0.0037 in about 15 hours on 512 GPUs. | empirical | Pan, Chen & Zhang, Phys. Rev. Lett. 129:090502, 2022 (arXiv:2111.03011) | verified | pan2022sycamore |
| C24 | A provable, noise-robust quantum advantage exists for *learning from experiments* (predicting properties of quantum systems from few experiments), demonstrated to 40 qubits. | empirical | Huang, Broughton, Cotler, Chen, Li, Mohseni, Neven, Babbush, Kueng, Preskill, McClean, *Science* 376:1182–1186, 2022 (arXiv:2112.00778) | verified | huang2022experiments |
| C25 | For QRAM-compatible low-rank linear regression, the classical sampling-time bound improves the exponent on the condition number from 28 to 12, with additional dependence on matrix norms and accuracy. The result leaves the wall-clock speed ratio open. | theorem | Gilyén, Song & Tang, *Quantum* 6:754, 2022 (arXiv:2009.07268) | verified | gilyen2022regression |
| C26 | Cheap, asymptotically scalable *passive* QRAM is unlikely with existing proposals; input-access assumptions behind many "quantum speedups" carry real fault-tolerant overhead. | interpretation | Jaques & Rattew, *QRAM: A Survey and Critique*, arXiv:2305.10310, 2023 | verified | jaques2023qram |
| C27 | The simplex method has exponential worst-case running time for standard pivot rules — a classic case of a method efficient in practice yet exponential in the worst case. | theorem | Klee & Minty, *How good is the simplex algorithm?*, Inequalities III, 1972 | verified, unused | kleeminty1972 |
| C28 | PromiseP = PromiseBQP implies PromiseNP = QCMA and PromiseNP = PromiseMA. A deterministic simulator decides whether a verifier circuit on classical input (x,w) accepts with probability at least 2/3 or at most 1/3, with arbitrary answers in the gap. On yes-instances some guessed w meets the upper threshold. On no-instances every w meets the lower threshold. The existential verifier therefore works, and the reverse containment follows by simulating a deterministic verifier. Restriction to total languages yields NP = QCMA on total languages. The argument uses classical witnesses. | theorem (elementary, folklore) | Derivation in §3 using the QCMA verifier conditions of Wocjan, Janzing & Beth, Definition 1 | verified | wocjan2003qcma |
| C29 | Exact contraction of a general PEPS (and classical simulation of PEPS, and general tensor-network contraction) is #P-complete; efficient PEPS algorithms are approximate and rely on physical structure. Representation ≠ contraction. | theorem | Schuch, Wolf, Verstraete & Cirac, Phys. Rev. Lett. 98, 140506, 2007 (arXiv:quant-ph/0611050) | verified | schuch2007peps |
| C30 | Jiuzhang 4.0 implements Gaussian BosonSampling with 1,024 squeezed states and 8,176 optical modes. | empirical | Liu et al., *Nature* 653, 687–692 (2026) | verified | liu2026jiuzhang |
| C31 | Goodman et al. report an approximate classical sampler whose tested statistics, including grouped counts, agree more closely with ideal predictions than experimental data on their benchmarks. These tests leave the error in the full joint distribution open. | empirical (preprint) | Goodman et al., arXiv:2604.12330v2 (2026) | verified | goodman2026benchmark |

## Proposed

| ID | Claim | Kind | Source | Status | Bibkey |
|----|-------|------|--------|--------|--------|
| C32 | Available classical implementations meet the declared accuracy and resource limits for a target fraction of a prespecified workload set. Section 8 gives the procedure for testing this hypothesis and reporting unresolved trials. | engineering | Author's proposal, §8 | proposed | — |

All first-pass helper flags have been resolved against primary sources.
Two caveats are recorded honestly: (a) the *full* classical-oracle separation of
QMA and QCMA (C12) is published at STOC 2026, but the independent code-based
reproof alongside it is a 2026 **preprint**, presented as such; and (b) the
Fowler et al. 2012 surface-code paper is verified, but its oft-quoted ~10^9
physical-qubit factoring figure (research note 03, FT-8) was **not** confirmed by
source check — the article uses the verified Gidney-Ekerå 20M-qubit estimate (C8)
instead, and the ~10^9 number is not used.

See `research/0{1,2,3}-*.md` for the full helper ledgers this was distilled from.
