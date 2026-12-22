# AI referee report: the IE-24 / IE-25 preprint

**Planar theorem, Theorem 1.2(1) (it alone answers IE-24): correct.** Covers the revised source `487b0a74…`
(PDF `b33d7d45…`), re-checked 22 December, and the first revision `61797a9b…`. Every load-bearing step was
re-derived by hand, and no error or gap was found. The changed boundary argument (log entry C17) is right. The
one wording item (finding 3) is fixed in the revision.

**Spatial counterexample, Theorem 1.2(2): correct.** Covers both revisions, `487b0a74…` and `61797a9b…`. Every
step was re-derived by hand, and no error or gap was found. The one wording item (finding 4) is fixed in the
revision.

**The theorem against both questions: correct.** Covers both revisions. It answers IE-24 and IE-25 as the
catalog poses them: the quantifiers on c, K and h₀, the Neumann zero eigenvalue left out, and the cut-cell
conventions. The suggested sentence on coordinate priority (finding 5) is now in the paper.

**Citations: correct in the revision `487b0a74…`;** correct after fixes in the first revision `61797a9b…`. Park
et al. are now credited with the planar RILU conjecture (finding 1). Every Lee–Min locator was confirmed in the
authors' own copy (finding 2).

The AI-use statement (finding 6) is now written, and the wording items of the third addendum (findings 10–17)
are applied (fourth addendum). The body below is the 21 December review of the first revision. The first
addendum at the end covers the revision of 22 December.
The second addendum covers its split into an IE-24 paper and an IE-25 paper, with its own verdicts.
The third addendum covers the revision of both papers before publication, with its own verdicts.
The fourth addendum checks the edits made after it (log entries C102–C104).

## What was read

| File | SHA-256 | Note |
| --- | --- | --- |
| `paper/preprint.tex` | `61797a9b11e167575ea7e2fb7d7d907f45bf1ebdef15df120ea1db9fb0a24c14` | 1200 lines, read in full |
| `paper/preprint.pdf` | `acb948d7487664ad699037605859dc617882942ebc8efcd9bd74e4518a821ffe` | 19 pages; see below |
| `paper/refs.bib` | `2c4313f2b11e69987c4d2342ddd19fd3e3de581a746949fd64f8dbf218651e96` | |
| `paper/figures/idea.tex` | `cc47e22bb2da18ac470d46bd42e53e0376ac7d6b856f112e68c4bc25f8694ea8` | page-one drawing |
| `reviews/revisions/changes.md` | `b94fced59bd044468a8c91b9b0368de009ee478f86d8d37ffb9047f0bdc69382` | author's log C01–C30 |
| `reviews/revisions/IE-24.tex` | `2d5682297739d312a38412b117efb36fbcb2322c83399c6dafc0985cb1d2476d` | earlier planar proof |
| `reviews/revisions/IE-25.tex` | `c790aa80279c00fb75c901fd0b72e7e8e805290eccc79dfd4f84b38ec6f405c8` | earlier spatial proof |

Byte-for-byte copies of all seven are kept in `reviews/revisions/`. The two catalog questions and the three
sources are other people's files, listed under "Cited files kept elsewhere" below. The paper was not a commit of
this repository when read, so it is identified by these hashes.

The PDF was checked against the source by its page count and by three late-changed passages (the date line,
the "7h ball" sentence of C30, the closing sentence on m). It was not proofread page by page.

## Who

Claude Opus 5.5 (Anthropic), an AI model, did this review on 21 December 2026. It took no part in writing the
preprint or its change log; the log names a different model as their writer. The files read do not say who
wrote the earlier proofs `IE-24.tex` and `IE-25.tex`. No other review of this text was read.

## What was checked, and how

**1. The statement (by hand).** Theorem 1.2, Question 1.1 and Section 2.3 were set against the catalog text of
IE-24 and IE-25 at commit `2276c87c`:
- Grid and matrix: centers in hℤᵈ whose closed cells meet the open domain; face-measure fractions; A and its
  strictly lower part.
- RILU: the bracket in (2.3), w_pq + (1−r)(s_q − w_pq), equals the catalog's w_pq + (1−r)Σ_{s>q, s≠p} w_qs.
- PMILU: (2.4) keeps the catalog's unperturbed first pivot e₁ = a₁.
- M and κ₊: M is the same matrix, and κ₊ is taken on M^{-1/2}AM^{-1/2}. Connectivity makes the constants the
  whole kernel, so exactly the Neumann zero eigenvalue is left out.
- Quantifiers: in the plane the theorem gives K = C² for every c > 0, with h₀ reduced so that ch₀² < 1. That is
  stronger than the "there exist" the catalog asks for. In space, fixing c_Ω first and letting m grow turns
  C_c m¹² ≤ K m¹¹ into a bound on m, so the conjecture fails for every c_Ω.
- Catalog revision: the paper cites commit `a80a92e7`. It is an ancestor of `2276c87c`, and the IE-24 and IE-25
  folders do not change between the two.

**2. The proofs, line by line (by hand), before the change log was opened.** The algebra and constants below
were re-derived.
- *Planar algebra.* The slack recurrence (3.1) for both schemes, from (2.3) and (2.4). The sink argument: an
  ancestor set with no branch has no edge to its complement. The bounds (3.2), including c₀ = c/4 (RILU: two
  predecessors, each term ≥ ch²/8) and c₀ = 4c (PMILU; a deep cell cannot be the first vertex). The energy
  identity: the factor gives Σ(e_p x_p − s_p x̄_p)²/e_p, and (ex − s x̄)²/e − s(x − x̄)² = kx² − λ s x̄².
  Reindexing then leaves Σλ_p V_p.
- *Mass and lower bound.* Lemma 4.1: the side-face interval, a_p ≤ (2 + 4 max(1,K))w, the distance
  s/√(1+K²) from a K-Lipschitz graph, the choice of J and the congestion count. Lemma 4.2: the path
  Cauchy–Schwarz and ∫|∂₁u|² = (a² + ab + b²)/3 ≤ (a² + b²)/2. The map Φ_h: it is increasing in the normal
  coordinate, maps the domain onto the offset, and has DΦ_h = I + O(h). The bilinear mass matrix has least
  eigenvalue 1/36. The margins 3√2h/2 < 3h and 6h − √2h > 3h. The M-orthogonality step.
- *Localization.* The commutator bound uses s_p ≤ e_p. Inflow: incoming face measure ≤ outgoing, by projecting
  along (1,1), and 2S − 𝒜 = Σ(2s_p − a_p)X_p². Outflow barrier: 𝔼Z ≥ η/8; the Taylor remainder β²e^β/2; the
  choice of β, and of γ with Cγ + 4γ² ≤ c₀; the equivalence λ_p ≥ b_p ⇔ k_p ≥ 2b_p/(1 − b_p) when s_p = 2;
  the backward chain losing α/2 per step.
- *Tangency.* For a thin cell (s < 1/2): the left face is empty, the bottom is ≤ 4s/3, a_p ≤ 7s_p/3, and the
  right neighbour's right fraction is ≥ 3/4, so that neighbour is not changed. Both bounds of Lemma 7.1. The
  threshold index j_t, whose defining quantity rises by 7/4 to 9/4 per step, so j_{t+1} ∈ {j_t, j_t + 1}. The
  probability pattern (8.2), including the full top after an advance. The transfer equation (8.3) and its row
  and column sums. Lemma 8.1 in both boundary cases. Every coefficient in the summation by parts. The Young
  step, the telescoping over O(h⁻¹) levels, and the final absorption.
- *Space.* The killed-mass identity, the coupling with the Q walk, (10.3), M𝟏 = δ, M₁₁ = e₁ and λ_min,+ ≤ 1.
  The domain is convex, coercive, C^∞ and connected; the coordinate change has determinant 6. The wall margin
  4. The face symmetries w₁ = w₃ and w₁ ≥ w₂ (the transposition raises U by 3(1/2 − ξ₁)), w₁ > 0, and the
  drift formula. Lemma 12.1: the chord bound, cosh 2s ≤ e^{2s²}, and s = a/(32L). Reach: the start bounds, the
  2W drop, W²/L = m⁸. The strip trials, with B²/L = m². The enlarged box (6W drop). Lemma 13.1: εHLW = cm⁸ and
  HB/L = m⁷. The oscillation: conditional fair signs, (cos θ)^{N_j}, (cos θ)^{3L} → e^{−3π²/8}. The start
  count: the lattice congruences U ≡ T (mod 3) and V's parity; D of every 2D indices per period once D ≥ 6.
  The translation D(1,0,−1) keeps T and U and adds 2D to V. Each edge lies on at most 2D paths. 𝒜 ≥ c m²⁰,
  so κ₊ ≥ C_c m¹² = C_c h^{−12/11}.

**3. The change log (by hand, after step 2).** Each entry C01–C30 was checked as mathematics against the
passage it names. C17 (Lemma 8.1, (8.5)) was checked closely:
- Case l = j: column j lacks mass a, so D_t ≥ a z_j² ≥ z_j²/2.
- Case l = j − 1: the index has just advanced, so the current top face is full and a = 1/2. Then
  D_t = z_j²/4 + ¼Σ_{i≥j}(z_i − z_{i+1})² exactly.

Both cases give z_j² ≤ 4D_t on the current level, so the earlier look-ahead to level t + 1 (and the two-level
telescoping it forced, C18) is no longer needed. The fact a = 1/2 carries the weight: if the advancing case
allowed a ≠ 1/2, the ratio z_j²/D_t would be unbounded as a → 1. A random test of the transfer matrix shows
this: over 200,000 draws the worst ratios were 1.57 (bound 2), 3.06 (bound 4), and 174 for a ≠ 1/2. Both
earlier proofs were read in full and compared section by section with the preprint. Every change of argument
found is in the log: the removed a > 3/4 look-ahead (C16–C18), the dropped "m even" (C25, correctly
unnecessary), the removed "dimension two is left open" (C26). Rewording and new examples were not traced one
by one.

**4. The citations (by hand)** were set against the saved copies listed below.
- Hwang et al. (arXiv v1): §2.1 assumes an SPD M-matrix with at least one positive self-loop weight b_K;
  Proposition 2.5 is the localized bound; §5 names Neumann conditions as future work. The paper's sentence
  matches.
- Park et al.: see finding 1.
- Lee–Min: see finding 2.

**5. A machine check (numerically).** The scripts and their full output are in `2026-12-21-ai-referee/`:
`check.py` with `check-output.txt`, `check_shifts.py` with `check-shifts-output.txt`, `check_fine.py` with
`check-fine-output.txt`, and `space_probe.py` with `space-probe-output.txt`. Python 3 with numpy 2.5.1 and
scipy 1.18.1. All runs together took about 12 minutes.

The scripts build A, the RILU and PMILU pivots and M exactly as the catalog defines them, numbering in
lexicographic order with the first coordinate most significant. In the plane, face lengths are exact, since a
disk and an ellipse are convex quadratic domains. The two domains: the unit disk centred at (0.0137, 0.0291),
and an ellipse with semi-axes 1 and 0.55, rotated by 0.4 rad and centred at (0.021, −0.017). λ_max comes from
Lanczos on the symmetric form G⁻¹AG⁻ᵀ with M = GGᵀ; λ_min,+ comes from shift-invert, which also confirms a
single zero eigenvalue. Results:

- Pivots were positive in every run, for every c, h and alignment. The graph was connected in every run of
  `check.py`.
- κ₊·h for h = 1/8, 1/16, 1/32, 1/64, 1/128, 1/256 (λ_max·h at 1/512 in the last column):

| Domain, scheme | c = 0.1 | c = 1 | c = 10 | λ_max·h at 1/512, c = 0.1 / 1 / 10 |
| --- | --- | --- | --- | --- |
| disk, RILU | 8.11 8.20 8.45 8.98 9.72 9.81 | 1.58 1.64 1.75 1.78 1.88 1.89 | 1.24 1.37 1.48 1.56 1.66 1.73 | 9.77 / 1.48 / 0.44 |
| disk, PMILU | 2.62 2.69 2.79 2.90 3.13 3.17 | 1.20 1.30 1.37 1.40 1.47 1.51 | 2.27 2.36 2.42 2.53 2.69 2.83 | 2.89 / 0.70 / 0.22 |
| ellipse, RILU | 8.77 9.01 10.06 10.88 11.42 11.46 | 1.58 1.53 1.74 1.93 1.88 1.93 | 1.12 1.17 1.34 1.52 1.51 1.62 | 11.78 / 1.59 / 0.43 |
| ellipse, PMILU | 2.63 2.70 3.02 3.34 3.42 3.47 | 1.09 1.11 1.26 1.39 1.35 1.43 | 2.08 2.05 2.28 2.46 2.43 2.65 | 3.30 / 0.69 / 0.21 |

- λ_min,+ is steady in h, as the uniform lower bound requires. PMILU at c = 10 stays at 0.078 (disk) and
  0.081 (ellipse) at every h. RILU at c = 10, the case that moves most, levels off: 0.301 → 0.257 (disk) and
  0.318 → 0.269 (ellipse) from h = 1/8 to 1/256.
- Alignment: the domains were translated by random shifts inside one cell, six per mesh down to h = 1/256,
  four at 1/512 and two at 1/1024 (`check_shifts.py`, up to 3.3 million cells). The spread of λ_max·h across
  alignments was at most 8.4% (at 1/64) and shrank with h. The largest λ_max·h over alignments, at h = 1/64,
  1/128, 1/256, 1/512, 1/1024:

| Domain, scheme, c | largest λ_max·h over alignments | κ₊·h at 1/512 (unshifted) |
| --- | --- | --- |
| disk, RILU, 0.1 | 9.15 9.46 9.66 9.82 10.03 | 10.05 |
| disk, RILU, 1 | 1.43 1.46 1.48 1.51 1.52 | 1.90 |
| disk, PMILU, 0.1 | 2.70 2.81 2.85 2.90 2.94 | 3.21 |
| disk, PMILU, 1 | 0.67 0.68 0.70 0.70 0.70 | 1.51 |
| ellipse, RILU, 0.1 | 10.90 11.35 11.55 12.11 12.23 | 12.08 |
| ellipse, RILU, 1 | 1.54 1.56 1.57 1.65 1.65 | 2.00 |
| ellipse, PMILU, 0.1 | 3.09 3.19 3.23 3.40 3.42 | 3.64 |
| ellipse, PMILU, 1 | 0.67 0.69 0.69 0.70 0.70 | 1.43 |

- The other lexicographic convention (second coordinate most significant) changes only the unperturbed PMILU
  first vertex. On both domains at h = 1/64 and 1/256 it changed λ_max·h and λ_min,+ by at most 10⁻⁴.
- Identities used in the proofs held to rounding. PMILU: M𝟏 = δ (error ≤ 4·10⁻¹⁵) and Σk_p²/e_p = Σδ_p
  (relative error ≤ 3·10⁻¹³), in every spatial run and at h = 1/16 in the plane. Both schemes:
  𝒜(x) + ch²𝒩(x) − ℳ(x) ≥ 0 for a random x at h = 1/16, c = 1 (Lemma 3.2's inequality).

- The slowest case, RILU at c = 0.1, was taken one step further (`check_fine.py`, up to 13 million cells). On
  the unshifted domains λ_max·h at h = 1/256, 1/512, 1/1024, 1/2048 is 9.54, 9.77, 10.00, 10.18 (disk) and
  11.18, 11.78, 12.23, 12.37 (ellipse). The steps per halving are 0.23, 0.23, 0.18 and 0.60, 0.45, 0.14.
- In that case the top eigenvector sits on the outflow side: on the disk at polar angles 0–15° (h = 1/256)
  and 75–105° (h = 1/1024), and on the ellipse at 0–30°, near the end of its major axis. It does not sit at
  the two points where the boundary is tangent to the diagonal (135° and 315° on the disk). The outflow side
  is where Lemma 6.1 bounds the slack. Its constant shrinks with c (γ is chosen with Cγ + 4γ² ≤ c₀, and
  c₀ ∝ c), which fits λ_max·h being largest at c = 0.1.

So κ₊·h stays bounded from h = 1/8 to 1/512, and λ_max·h to 1/2048, consistent with Theorem 1.2(1). The values
for RILU at c = 0.1 are still rising slowly at the finest meshes. That fits a bounded limit approached from
below, but numbers cannot tell a bound from very slow growth: the proof, not these runs, carries the claim.

In space, the scripts used the paper's domain t² − u + ψ(u) + ψ(v) < 0 with PMILU, c ∈ {0.1, 1, 10} and h = 1/4,
1/6, 1/8, 1/12, 1/16 (up to 88,000 cells). Face areas were approximated by midpoint sampling of each face, not
computed exactly.
- Pivots were positive in every run, as the PMILU induction of Lemma 3.1 and Section 10 guarantees. M𝟏 = δ
  and the killed-mass identity held, and λ_min,+ ≤ 1 as Lemma 10.1 asserts (observed 0.0055 to 0.55).
- λ_max on these grids is not meaningful. The largest eigenvector sits on single cells with no forward face and
  one tiny backward face. Their weight is set by the sampling (one sample in 64 at 8×8 sampling), and λ_max·h
  moves by a factor of up to 4.4 when the sampling is refined (`space-probe-output.txt`).

The theorem's growth rate is far beyond numerical reach: the scales need h = m^{−11} with m large, and m = 2
already means h = 1/2048, about 1.7·10¹¹ cells in this domain. The spatial rate was therefore **not tested**.
Nothing in the spatial runs contradicts the paper.

## What was not checked

- **The Lee–Min paper itself.** Its full text is not among the saved sources; only an abstract excerpt from the
  publisher's institutional page is. Three things rest on the catalog's restatement and that abstract: the
  locators (§5, §§3–4, Definitions 4 and 5), the claim that (2.3) and (2.4) are those definitions, and the
  attribution "Lee and Min proposed".
- **The journal version of Hwang et al.** Only arXiv v1 was read.
- **Novelty.** No literature search was made beyond the three cited works.
- **The PDF, page by page.** Only the identity checks above were made. The figure's source was read: it is
  schematic and consistent with the text.
- **The spatial growth rate, numerically** (see step 5).
- **Formal verification.** No Lean or other formal check was made. Finding no mistake here does not establish
  formal verification or human peer review.

## Findings

**1. Gap (citation).** Section 2.2 ("What was available"), the sentence on Park et al.; also the abstract
("conjectured by Lee and Min") and Section 1 ("Lee and Min proposed the following bounds").
- *What the saved copy shows.* Park et al.'s MILU–ILU(r), Definition 2.3 and equation (2.10) on p. 120, is the
  RILU recurrence (2.3) term by term. Its H is the face weight to a predecessor, its l is that predecessor's
  other forward weight, and its first pivot is unperturbed. On p. 122 they state a boxed Conjecture: for the
  Purvis–Burkhalter matrix and r = Ch² with "some moderate constant C > 0", κ(M⁻¹A) = O(h⁻¹) on any smooth
  planar domain, and "in practice, we may set C = 1". Their §4, p. 123, repeats it "for any domain and any
  constant C = r/h² > 0".
- *Why it matters.* The RILU half of Theorem 1.2(1) therefore proves Park et al.'s 2018 conjecture, which IE-24
  records in Lee–Min's later RILU notation. The paper's sentence ("introduce a MILU–ILU mixture and report the
  desired order numerically …; here the planar estimate is proved for (2.3) and (2.4)") reads as if the
  mixture were a different scheme.
- *Proposed fix.* Say that MILU–ILU(r) of Park et al. (Definition 2.3) is the recurrence (2.3) and that their
  Conjecture (p. 122) is the planar RILU statement. Credit it in the abstract and Section 1, for example
  "conjectured by Park et al. for RILU (their MILU–ILU(r)) and by Lee and Min for RILU and PMILU". Park et al.
  also number cells lexicographically with left and bottom neighbours as predecessors, the same forward
  directions as here.

**2. Unclear (citation, not verifiable from the saved sources).** Sections 2.1–2.2: "Definitions 4 and 5
of Lee–Min", "§5", "§§3–4".
- *Reason.* The saved abstract supports the content: a proof for RILU on rectangles, empirical optimality of
  RILU in two dimensions and PMILU in two and three, and a discussion of smooth domains and PMILU. It does not
  support the section numbers, which match the catalog's record.
- *Proposed fix.* Save the author text with the other sources and confirm the locators, or say in the paper
  that the locators follow the catalog entries.

**3. Wording.** Lemma 4.1 (`lem:paths`), distance to the graph.
- *Reason.* "The minimum occurs at r = Ks/(1+K²) and equals s²/(1+K²)" describes the minimum of the squared
  distance r² + (s − Kr)², not of the distance. The truncated range r ≥ s/K, where the vertical part is 0, is
  not mentioned; there the distance is at least s/K, which is still enough.
- *Proposed fix.* "The minimum of r² + (s − Kr)₊² over r ≥ 0 is s²/(1+K²)."

**4. Wording.** Lemma 12.1 (`lem:tail`).
- *Reason.* "Over at most 8L steps, an adverse displacement of size a" can be read as the maximum over the time
  window. The proof bounds the displacement at one time n ≤ 8L, and every use takes a union over times or trial
  endpoints, so the lemma is right as used.
- *Proposed fix.* "At any fixed time n ≤ 8L, …"

**5. Wording (optional).** Section 2.3, matching the questions.
- *Reason.* The catalog does not say which coordinate is most significant in "lexicographically". The proofs
  use only two facts: each positive coordinate step goes forward, and the first vertex has no predecessor. So
  they hold for every lexicographic convention, in the plane and in space (where λ_min,+ ≤ 1 uses only
  M₁₁ = e₁ = a₁).
- *Proposed fix.* One sentence saying so would make the match with the questions explicit.

**6. Wording.** End of the source.
- *Reason.* The last line of `paper/preprint.tex` is a placeholder comment for an AI-use statement. The
  rendered PDF has no such statement.
- *Proposed fix.* Add the statement before publication.

## Cited files kept elsewhere

| SHA-256 | File | Where |
| --- | --- | --- |
| `399fa7aa3d510b2ca9a090302a749eb836e54db40ebc9ed6fa652cdcfb4f07b6` | IE-24 `README.md` | [OpenProblemsInNLA at `2276c87c`](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/2276c87c04c85b6ecf18a35b2acc8a8a99266e57/linear-systems-and-elimination/IE-24/README.md) |
| `f75eb637b2e1519233a7745086622db7bffca8dd77c2c369898b57d827b61e8f` | IE-25 `README.md` | [OpenProblemsInNLA at `2276c87c`](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/2276c87c04c85b6ecf18a35b2acc8a8a99266e57/linear-systems-and-elimination/IE-25/README.md) |
| `a1959868a97e717d68882128349d1b387bafe2e8dc778b4fd88bf1a0d4bdcf18` | Park et al. 2018, typeset PDF (text extraction `81f2e947…`) | [doi:10.1016/j.jcp.2017.11.028](https://doi.org/10.1016/j.jcp.2017.11.028); the publisher's typeset copy, not republished here for copyright |
| `668bd8fc8f1261670ffc40aa819aa36247ad351c18128919a40e552e486fbe44` | Hwang et al., arXiv:2501.00245v1 (text extraction `0cb23155…`) | [arXiv:2501.00245v1](https://arxiv.org/abs/2501.00245v1) |
| — | Lee–Min 2021, abstract only | [institutional page](https://pure.ewha.ac.kr/en/publications/optimal-preconditioners-on-solving-the-poisson-equation-with-neum/); the full text was not available |

## Addendum, 22 December 2026: re-check of the revised preprint

The author answered findings 1–5 in log entries C31–C36; this addendum checks those entries and the rest.

### What was read

| File | SHA-256 | Note |
| --- | --- | --- |
| `paper/preprint.tex` | `487b0a74ff5432156c36453ffeeeb7aef60e0127376636d41ae9fb2c57672781` | compared with `61797a9b…`; changes read in full |
| `paper/preprint.pdf` | `b33d7d45c8455df42fe4a65e1c5bbf24b7a0eeec15ecf9e1ec2c9385e9c35b1a` | 19 pages; text compared with the first PDF |
| `paper/refs.bib` | `2c4313f2b11e69987c4d2342ddd19fd3e3de581a746949fd64f8dbf218651e96` | unchanged |
| `paper/figures/idea.tex` | `cc47e22bb2da18ac470d46bd42e53e0376ac7d6b856f112e68c4bc25f8694ea8` | unchanged |
| `paper/style.sty` | `cdea35ff739a687fdfbcbbffb9661db802d74fa2476059273d7509edd94dfe2f` | shared style, read now; unchanged per the author |
| `reviews/revisions/fixes-1/changes.md` | `2afb045bc503f08d3d9206086c25aa034587dff4ad96a143a96661804b34fc56` | log; C01–C30 unchanged, C31–C36 new |

All six hashes match the ones the author gave. Byte-for-byte copies are in `reviews/revisions/fixes-1/`, with
the author's manifest `sha256.json`. The Lee–Min source is listed under "Cited files kept elsewhere" below.

The same reviewer, Claude Opus 5.5 (Anthropic), did this re-check on 22 December 2026. It took no part in the
fixes, and the new log entries name a different model as their writer. No other review was read.

### The rest of the paper is unchanged

- **Source.** `diff` finds eight changed places, all named in C31–C36. They are the abstract, the opening and
  Question 1.1, one sentence of §2.1, the §2.2 paragraph, one sentence of §2.3, three sentences of Lemma 4.1,
  the first words of Lemma 12.1 and a group around the bibliography. Every other line is byte-identical,
  including the statement of Theorem 1.2 and every other proof line.
- **PDF.** The two PDFs' texts were compared character by character, with spacing and running heads removed.
  The only differences are the edits above, plus page breaks and the order in which sub- and superscripts are
  extracted. So the PDF is built from this source, and every theorem, lemma and equation keeps its number.
  Page one was rendered and looked at. It still holds the abstract, Question 1.1, Theorem 1.2, the figure and
  the hand calculation. The date line still reads "21 December 2026", so the two revisions differ only by hash.
- **Log.** C01–C30 are byte-identical. The new entries are one appended section.
- **Machine check.** The matrices, the recurrences and the statement are unchanged, so the numbers of step 5
  apply to this revision as they stand. They were not rerun.

### The new entries, one by one

- **C31, citation: correct.** Checked against the saved Park et al. copy and the Lee–Min authors' copy.
  - Park et al.'s MILU–ILU(r), Definition 2.3 on p. 120, is (2.3) (see finding 1). Their boxed Conjecture is
    on p. 122. On p. 123 it is repeated, widened to "any constant C = r/h² > 0".
  - Lee–Min confirm both credits. On p. 5 (§3) they write that Park et al. "posed the following conjecture, so
    called the RILU conjecture", for smooth Ω ⊂ R². On p. 6 (§4) they pose the PMILU conjecture for Ω ⊂ R^d,
    d = 2, 3. On p. 2 they say the earlier "MILU-ILU mixture" is identical to RILU.
  - The title pages read "Euntaek Lee" (Park et al.) and "Byungjoon Lee" (Lee–Min), as `refs.bib` and §2.2
    have them.
  - The catalog names only Lee–Min as the source of IE-24. The new opening sentence, "Lee and Min restated
    it", explains why Question 1.1 is headed "IE-24: Park et al.".
- **C32, citation: correct.** Every Lee–Min locator in the paper was found in the authors' copy:

  | Paper says | Authors' copy |
  | --- | --- |
  | RILU, Definition 4 in §3 | §3, p. 4: E₀,₀ = a₀,₀ and the recurrence in r |
  | RILU conjecture restated in §3 after Definition 4 | §3, p. 5 |
  | PMILU, Definition 5 in §4 | §4, p. 5: E₀,₀ = a₀,₀ and (1 + ε)a_{i,j} with the r = 0 terms |
  | PMILU conjecture in dimensions two and three, §4 after Definition 5 | §4, p. 6 |
  | Rectangular RILU bound, §5, Theorem 2 | §5, p. 11: κ = O(h⁻¹) for r = Ch² on [a_x, b_x] × [a_y, b_y] |

  - Definition 4 is (2.3) term by term. The face to the predecessor is w_pq, and that predecessor's other
    forward face is s_q − w_pq. Definition 5 is (2.4) in the same way.
  - Definition 5 is written for the plane only. The three-dimensional form is the catalog's neighbour-sum form,
    as the paper's sentence says.
  - The paper itself uses only section, definition and theorem numbers. The page numbers above are those of
    the authors' copy.
- **C33, mathematics: correct.** Re-derived. For K > 0, the function f(r) = r² + (s − Kr)² is convex on
  [0, s/K]. It is least at r = Ks/(1 + K²), which is at most s/K, and the least value is s²/(1 + K²). For r ≥ s/K,
  f = r² ≥ s²/K² ≥ s²/(1 + K²). For K = 0 it is r² + s² ≥ s². The argument is unchanged.
- **C34, mathematics: correct.** The statement now matches the proof, which bounds the displacement at one fixed
  time. Its uses are unchanged: they take unions over endpoint times and trial starts, as before.
- **C35, mathematics: correct.** In every coordinate priority, the predecessors of p are the cells p − e_k. So
  L₀ and the sums in (2.3)–(2.4) are the same for every priority, and so is RILU's M. Only the vertex where
  PMILU keeps its first pivot unperturbed moves. The proofs use the first vertex in three places:
  - e₁ = a₁ = s₁ and k₁ = δ₁ = 0 (§3);
  - its barrier value is zero because it cannot be deep (§6);
  - λ_min,+ ≤ 1 through M₁₁ = e₁ = a₁ (§10).

  Each of these needs only that the first vertex has no predecessor. The exchange of axes in §5 keeps the
  original total order.
- **C36, layout: correct.** Question 1.1 keeps every condition. The ragged-right bibliography changes nothing
  else. One wording item is new (finding 7).

### Status of each finding

| Finding | Status in the revision `487b0a74…` |
| --- | --- |
| 1. Gap: Park et al. not credited | Fixed (C31) |
| 2. Unclear: Lee–Min locators | Fixed (C32); every locator confirmed in the authors' copy |
| 3. Wording: Lemma 4.1 minimum | Fixed (C33), as proposed |
| 4. Wording: Lemma 12.1 fixed time | Fixed (C34), as proposed |
| 5. Wording (optional): coordinate priority | Fixed (C35) |
| 6. Wording: AI-use statement | Open. The last line of the source is still a placeholder comment, and the PDF has no statement. Add it before publication. |
| 7. Wording (optional), new: abstract | Open; see below. |

**7. Wording (optional).** Abstract, first sentence.
- *Reason.* C36 shortened "the O(h⁻¹) condition-number bounds" to "the O(h⁻¹) bounds". The first sentence no
  longer says what is bounded; the word "condition number" first appears in the second sentence.
- *Proposed fix.* Restore "condition-number bounds".

### Not checked in this re-check

- **The journal version of Lee–Min.** The locators were checked in the authors' copy of 10 February 2021, not
  in the published article that the bibliography cites.
- **Lee–Min's own proofs.** Only their statements and locators were checked.
- **The numerical runs.** They were not rerun, because nothing they compute has changed.
- **The new PDF, page by page.** Only the text comparison and page one above were done.

### Cited files kept elsewhere, added

| SHA-256 | File | Where |
| --- | --- | --- |
| `0d95aa92e488ec649bb2d3256150f397b17c84e0b4c8e3d9570fe75caf8e6b1e` | Lee–Min 2021, authors' copy dated 10 February 2021, 20 pages | [doi:10.1016/j.jcp.2021.110189](https://doi.org/10.1016/j.jcp.2021.110189); the copy linked from the catalog's IE-24 entry, not republished here |

How the copy was identified:
- The server that holds it presented a self-signed, expired certificate, so the download itself could not be
  authenticated. The copy is identified by its content instead.
- Its abstract matches, letter for letter, the institutional record that was saved earlier (842 letters,
  ignoring spacing, punctuation and math typesetting).
- The catalog entry at `2276c87c` cites the same text with the same locators (§3, Definition 4 and the
  conjecture, pp. 4–5; §5).

## Second addendum, 22 December 2026: the split into two papers

Both new papers are correct, and so are both pivot lemmas and their Lean statements; two wording items are new.

### Verdicts

**IE-24 paper**, `paper/preprint.tex` `8dce84fa…` (PDF `51885f28…`, 13 pages):
- **Planar theorem, Theorem 1.2: correct.** Its proof is the reviewed proof, moved unchanged except for the
  split of the old pivot lemma, which was re-checked.
- **The theorem against IE-24: correct.** Question 1.1 states the catalog's constants c_Ω, K_Ω, h_Ω and
  r < 1. §2.3 derives them from the theorem.
- **Pivot recurrence, Lemma 3.1: correct.** Together with Lemma 3.2 it gives everything the old lemma gave.
- **Its Lean statement, `lean/Challenge.lean` at commit `8964bbb`: states Lemma 3.1, no weaker.**

**IE-25 paper**, `paper/preprint.tex` `c9cc2cb0…` (PDF `4252abcb…`, 10 pages):
- **Spatial counterexample, Theorem 1.2(2): correct.** Its proof is the reviewed proof, moved unchanged.
- **The theorem against IE-25: correct.** The cited IE-24 Theorem 1.2 says what the citation claims.
- **Pivot recurrence, Lemma 3.1 (PMILU only): correct.**
- **Its Lean statement, `lean/Challenge.lean` at commit `71e06a1`: states Lemma 3.1, no weaker.**

**Citations in both papers: correct, with two wording items** (findings 8 and 9). The AI-use statement is still a
placeholder in both papers (finding 6).

### What was read

| File | SHA-256 | Note |
| --- | --- | --- |
| IE-24 `paper/preprint.tex` | `8dce84fa236f7ff66d304eeb87c0092f767fe45b78a57a8708c6798ae4b8df9b` | new text read in full |
| IE-24 `paper/preprint.pdf` | `51885f2853f3beaeeaec9f97574e0838987054ff29b8d3b3bc2d41f76d3dadff` | 13 pages; no unresolved reference |
| IE-24 `paper/refs.bib` | `2c4313f2b11e69987c4d2342ddd19fd3e3de581a746949fd64f8dbf218651e96` | unchanged |
| IE-24 `paper/figures/idea.tex` | `4e0e1c8d7c60f5acc38ea1a65e4b48e1d35007d3a07894b2fc3b4762269565f8` | planar panel |
| IE-25 `paper/preprint.tex` | `c9cc2cb0df09a26591efbca24b9ac8c5d9951afeb28f4d133575b1e751e5029f` | new text read in full |
| IE-25 `paper/preprint.pdf` | `4252abcb8c12d8cc8b9ad6845b6b9e0e2c4ee77ae961ae34e2dd1f314aa21770` | 10 pages; no unresolved reference |
| IE-25 `paper/refs.bib` | `7f9ef94269a82e7398f86243b5dc44cf4ff31d5202c9dde0e609fe9d76c1592f` | adds the IE-24 paper |
| IE-25 `paper/figures/idea.tex` | `54bccb5074418f047b5b122f46e4bac1385f5ea366791e21e87b27b6585236da` | spatial panel |
| `paper/style.sty`, both | `cdea35ff739a687fdfbcbbffb9661db802d74fa2476059273d7509edd94dfe2f` | unchanged |
| `reviews/revisions/split-1/changes.md` | `af106cc8f5b5eee273c50a178ff90c31469efe5e75a602181289b0b982dd1bc0` | log, C37–C54 new |
| IE-24 `lean/Challenge.lean` at `8964bbb` | — | read in full; `comparator.json` lists both theorems |
| IE-25 `lean/Challenge.lean` at `71e06a1` | — | read in full; `comparator.json` lists its theorem |

Copies are in `reviews/revisions/split-1/` (`ie24/paper/`, `ie25/paper/`, `changes.md`). The author's frozen
sources `56248ca0…` (IE-24) and `726f751e…` (IE-25) are kept in `frozen/` there. They differ from the papers above
only in the repository URLs of C53 and C54: one line each, plus one URL in the IE-25 `refs.bib`.

The Lean files were read at those commits without building them or checking anything out.

The same reviewer, Claude Opus 5.5 (Anthropic), did this check on 22 December 2026. It took no part in the
split, the log entries or the Lean files. No other review was read, and the author's own split check was not
used.

### Moved text, compared independently

`split_compare.py` (output `split-compare-output.txt`, both in `2026-12-21-ai-referee/`) compares each paper
with the combined revision `487b0a74…`. It normalizes runs of whitespace and nothing else.

- **Proofs.** 15 of the combined paper's 17 proofs appear in a split paper character for character: 9 in IE-24
  and 6 in IE-25. The other two are:
  - the old pivot lemma's proof, now divided between Lemmas 3.1 and 3.2 (see below);
  - the lower spectral bound's proof, whose header loses "(1)" while its body is unchanged.
- **Paragraphs.** 35 of 54 paragraphs in IE-24 and 19 of 33 in IE-25 are verbatim paragraphs of the combined
  paper. The script prints the other 33 with a word-level difference against the closest old paragraph, and each
  was read. Every one is a change named in C37–C52.
- **The other direction.** 18 of the 70 combined paragraphs are not verbatim in either paper. Each is one of the
  rewritten passages above. Nothing a proof uses was dropped.
- **References.** Every `\ref` and `\cite` resolves in its own paper. Downstream, the old lemma's content is still
  cited by the same labels: (3.1) for transport, the pivot bounds and the connectivity reference.

### The pivot recurrence lemmas

**The statement and proof (both papers): correct.** Re-derived step by step.
- The weights are symmetric and nonnegative, with zero diagonal, so a_p − s_p is the incoming weight. With
  RILU's bracket rewritten as s_q − r(s_q − w_pq), subtracting s_p gives
  k_p = δ_p + Σ_{q→p} w_qp λ_q. Here δ_p is the old δ_p with r or ε in place of ch².
- δ_p ≥ 0 because s_q ≥ w_pq for q < p. So, by induction, k_p ≥ 0, and e_p = s_p + k_p > 0 wherever s_p > 0.
- At a PMILU sink p > 1, k_p ≥ εa_p > 0. Vertex 1 is never a sink, since s₁ = a₁ > 0.
- At a RILU sink, take the path from the hypothesis. The extra neighbour v makes s_{q₀} − w_{q₀q₁} ≥ w_{q₀v} > 0.
  So the q₀ term of δ_{q₁} is positive, and each edge after it carries strict positivity on to p.
- Finally 0 ≤ k_p ≤ e_p, so 0 ≤ λ_p ≤ 1. The recurrence is explicit, so the solution exists and is unique.

**The hypotheses are what the algebra needs.**
- The branching condition is necessary. On the unit-weight three-cell chain, RILU gives pivots (1, 1, 0) for
  every r, so the last division fails. The chain's sink has no ancestor with a second forward edge.
- PMILU needs no branching. a_p > 0 is what makes εa_p > 0 at its sinks.
- Two hypotheses are not used by the algebra: r < 1, and N ≥ 2 (which follows from a_p > 0 and the zero
  diagonal). Both hold in the application, so they cost nothing.

**Together with the grid lemma, all of the old lemma survives.** The old "Pivots and slack" lemma gave four
things: positive pivots, 0 ≤ λ_p ≤ 1, the transport identity (3.1), and the bounds (3.2) with c₀. Lemma 3.1 now
gives the first three. Lemma 3.2 gives the rest:
- connectivity and a_p > 0;
- in IE-24, a branching ancestor for every sink (the old argument, unchanged, with "RILU sink" now "sink");
- in IE-24, the bounds (3.2) word for word;
- in IE-25, the planar corner and spatial edge/vertex arguments together.

The cut-cell weights are symmetric, nonnegative and zero on the diagonal by construction, and r = ch² < 1 for
small h. So the downstream proofs stand unchanged. In IE-25, (4.1) restates (3.1) with λ_q = k_q/e_q, which is
exact.

### The Lean statements

Both files state the paper's lemma, no weaker. Cells are numbered from 0 there and from 1 in the paper.
- `rowSum`, `forwardSum` and `predecessors` are a_p, s_p and the positive-weight q < p.
- `IsRILUPivots` and `IsPMILUPivots` are the two recurrences, with the first pivot unperturbed.
- `riluDelta` and `pmiluDelta` are δ_p.
- `PivotProperties` asserts, for every p: e_p > 0, the transport identity, and 0 ≤ λ_p ≤ 1.
- `HasBranchingPath` is the paper's path condition exactly: m > 0, a strictly increasing positive-weight path
  ending at p, and v > q₀ with w_{q₀v} > 0 and v ≠ q₁.
- The hypotheses are the paper's: N ≥ 2, symmetry, nonnegativity, zero diagonal, a_p > 0, ε > 0 or 0 < r < 1,
  and branching at every p with s_p = 0.
- Each conclusion is "a solution exists, and every solution has the properties". Lean's total division makes
  "every solution" cover more functions than the paper's reading, so that half is if anything stronger. With
  the first half, the conjunction is the paper's claim.

IE-25's file is the PMILU half alone, with the same definitions.

The papers' sentence says only that `lean/Challenge.lean` states Lemma 3.1 and that the rest is checked on
paper. That claims no more than the file, whether or not a build has run.

### The seams, entry by entry

- **C37, C38 (page one): correct.**
  - IE-24's three-vertex example (w₁₂ = w₁₃ = 1, w₂₃ = 0, r = 1/2) gives e = (2, 1/4, 1/4), as stated.
  - IE-25's hand calculation and panel are moved.
  - Both abstracts now say "condition-number" (finding 7 is fixed).
- **C39, C40 (the Lean sentence): correct**, as above.
- **C41, C43 (setting and related work): correct.**
  - The chain values e₂ = 1 + 2ε and e₃ = ε(3 + 2ε)/(1 + 2ε) re-check, and so does the spatial interior
    a = 6, s = 3.
  - The catalog's partial results are reported as its IE-24 and IE-25 sections state them.
- **C42, C44 (scope): correct.**
  - κ₊ ≤ C·h⁻¹ / C⁻¹ = C²h⁻¹ gives c_Ω = c and K_Ω = C².
  - In space, h = m⁻¹¹ turns the two bounds into C_c m¹² ≤ K_Ω m¹¹, which fails for large m.
- **C45 (companion citation): correct as mathematics.** IE-24's Theorem 1.2 is numbered so in its PDF. Its PMILU
  conclusion is IE-25's Theorem 1.2(1) word for word, for the same weights, order and first pivot. See finding 9.
- **C46–C49 (the lemmas): correct**, as above.
- **C50 (moved blocks): confirmed** by the comparison above, without the author's script.
- **C51, C52 (open questions): correct.** The text is redistributed; nothing is strengthened.
- **C53, C54 (repository names): correct.** Only the URLs differ from the frozen copies. Both PDFs carry the new
  link targets.

### Findings

| Finding | Status in the split papers |
| --- | --- |
| 1–5 | Fixed, and still fixed in both papers |
| 6. Wording: AI-use statement | Open in both: each source still ends with the placeholder comment |
| 7. Wording: "condition-number" in the abstract | Fixed in both (C37, C38) |
| 8. Wording, new: IE-25 §2.2 | Open; see below |
| 9. Wording, new: IE-25 companion citation | Open; see below |

**8. Wording (citation).** IE-25, §2.2: "They prove a rectangular RILU bound in §5, Theorem 2; Park, Kim, Jung,
Euntaek Lee and Chohong Min had posed that planar RILU conjecture … for their MILU–ILU mixture".
- *Reason.* "That planar RILU conjecture" has no antecedent in this paper. Also, "their MILU–ILU mixture" no longer
  says that it is RILU, which was the point of finding 1. Rectangles are not smooth, so the rectangular bound is
  not a case of that conjecture either.
- *Proposed fix.* "They prove an O(h⁻¹) RILU bound on rectangles in §5, Theorem 2. Park, Kim, Jung, Euntaek Lee
  and Chohong Min had posed the planar RILU conjecture for smooth domains (p. 122, repeated on p. 123), for their
  MILU–ILU(r), which is RILU (Definition 2.3, p. 120)."

**9. Wording (citation).** IE-25 `refs.bib`, entry `planar`.
- *Reason.* The cited IE-24 paper is identified by repository URL and date only. Its Theorem 1.2 could change
  without the citation showing it. The text checked here is the IE-24 `preprint.tex` `8dce84fa…`.
- *Proposed fix.* Name the IE-24 commit or file hash in the entry before publication, as C45 already plans.

## Third addendum, 22 December 2026: the revision before publication

Both revised papers stay correct: every changed line is wording, an example, or a statement the proofs already give.

This addendum covers IE-24 `paper/preprint.tex` `074ef085…` (PDF `fa2a659d…`, 14 pages) and IE-25
`paper/preprint.tex` `fb428488…` (PDF `879e6c75…`, 11 pages). Eight wording items are listed below as findings
10–17; none touches a theorem or a proof.

### Verdicts

| Item | Verdict |
| --- | --- |
| 1. Statements | **Correct.** Every changed line is wording or a statement the proof already gives; each statement whose scope changed was re-derived. |
| 2. Numbers | **Correct.** Every new or changed number recomputes exactly (`revision_numbers.py`, 44 checks, all pass). |
| 3. Credits | **Correct.** Every page, definition and quotation matches Park and coauthors pp. 120–123 and Lee and Min pp. 4–6, 11. |
| 4. Lemma 3.1 against `lean/Challenge.lean` | **Same statement, no weaker and no stronger, in both papers.** The Lean files are unchanged since `8964bbb` and `71e06a1`. |
| 5. Rulings and names | **Followed, with two naming slips** (findings 10, 11). "PMILU" appears once per paper, quoted and attributed in §2.2. |
| 6. The four declined rows | **I agree with all four.** |
| 7. Reading | **Easier overall.** Three added examples interrupt or lean on terms not yet defined (findings 12, 16, 17). |
| 8. Breakage | **None.** No dangling reference, missing citation or undefined symbol; numbering unchanged; both first pages fit. |
| 9. The disclosure | **True as written**, with this addendum in place. |
| Planned change to C101's link | **No reason against**, on three conditions given below. |

### What was read, and what was not

| File | SHA-256 | Read |
| --- | --- | --- |
| IE-24 `paper/preprint.tex` | `074ef085ca8af44ec7783fe46413e036904a5a6ec4c3778be95baeaeca2d3be6` | every changed line, by my own diff against `8dce84fa…` |
| IE-24 `paper/preprint.pdf` | `fa2a659d0885e0aa294cc050820ccad767f64f7af7c45e1752f6dc38f6bcd242` | pages 1–4 in full; page 1 rendered |
| IE-24 `paper/figures/idea.tex` | `93022ff533144adc60e980e0b71065008fe99c8fbe60a12164ffe4607bff1743` | diff, in full |
| IE-25 `paper/preprint.tex` | `fb4284883cc2641c2407a61d2e248de8948787b84b2ca320d74fc71d048b3c62` | every changed line, by my own diff against `c9cc2cb0…` |
| IE-25 `paper/preprint.pdf` | `879e6c75b795c9b78180168919ffaf0fe223f19c0c9c25f0f7e28f53e3606e4f` | pages 1–4 in full; page 1 rendered |
| IE-25 `paper/figures/idea.tex` | `f080a30703e6002a5716c71fb0f1242cc3a097a66922b96f3ffd3391303ded3d` | diff, in full |
| IE-25 `paper/refs.bib` | `fbb3ade0a3b946d426cb8f03850b586a6da389da92ea61f01e2c531dcc81d810` | diff, in full |
| `reviews/revisions/revision-1/changes.md` | `8611fb47c08ed0a29974f5028a6fd8debc636b7efa667b3782007512aefffffb` | C55–C101, in full |
| `reviews/revisions/revision-1/progress-4.md` | `e7382defd7acf865bd0e2f4a817bd7c8de568c4edd5e9f461d3fbe56fdc34183` | in full |

`refs.bib` of IE-24 and both `style.sty` files are unchanged. Byte-for-byte copies of both paper folders, the log
and the writer's summary are in `reviews/revisions/revision-1/`.

Other material read:
- The author's eight rulings, in full.
- The naming and style review: its sections on principles 3, 7 and 12, its four declined rows, and its list of
  other stumbles. These files are outside this repository.
- `lean/Challenge.lean` and `lean/Solution.lean` in both repositories at their current heads, `0d18e17` (IE-24)
  and `dd21fb3` (IE-25). Read-only `git diff 8964bbb HEAD -- lean/` and `git diff 71e06a1 HEAD -- lean/` are
  empty.
- Park and coauthors pp. 120–123, and Lee and Min pp. 4–6 and 11 (the authors' copy, SHA-256 `0d95aa92…`).

Not read:
- PDF pages 5–14 (IE-24) and 5–11 (IE-25), page by page. Their text was checked by machine instead: every theorem,
  lemma and equation number is unchanged, no reference prints as "??", and the late edits appear in the PDFs.
- The rest of the naming and style review: its other 84 rows, which this check meets only through the papers.
- Files outside `paper/` (READMEs, records, blueprint).
- The Lean proof file `lean/Proof/PivotRecurrence.lean`. Lean was not built.

No changed line of either paper went unread.

### My list of changes against the log

My diff found 62 changed places (diff hunks) in IE-24's source and 53 in IE-25's, plus the two figures and IE-25's
`refs.bib`. C57–C101 name all but five, all wording:
- IE-24:226 deletes "Use $k,\lambda,\delta$ from Lemma~\ref{lem:pivot-recurrence}." C83 names only the example
  added there. This deletion matters for reading (finding 12).
- The IE-24 abstract drops "At inflow and outflow the estimates are local". C60 does not mention this.
- The IE-25 abstract drops its closing sentence on the wall and the oscillation (C61). The idea paragraph keeps
  the content.
- IE-24:52 shortens "catalog problem IE-25" to "IE-25".
- The IE-25 catalog paragraph moves after the Hwang paragraph in §2.2. C70 names the rewrite, not the move.

### Checks, item by item

**1. Statements.** These are the statements whose scope changed, each re-derived from the proof as it stands:
- The IE-24 abstract is now Theorem 1.2 word for word in scope: positive pivots for small h, and positive
  generalized eigenvalues in [C⁻¹, Ch⁻¹].
- The IE-25 abstract:
  - plane: positive pivots and κ₊ ≤ C²h⁻¹, by the companion Theorem 1.2;
  - space: one fixed domain, h = m⁻¹¹, all large m. The bounds m²⁰ and C_c m⁸ give m¹² = h⁻¹²ᐟ¹¹.
- IE-25 Theorem 1.2 now sets ε = ch² for both parts. Section 4 already fixes ε = ch² for the whole spatial proof,
  and the domain is chosen before c.
- IE-25 Lemma 6.1 now states |increment| ≤ 2 and nonnegative conditional mean, both used by its chord bound. With
  n ≤ 8L and s = a/(32L), the exponent 2ns² − sa is at most −a²/(64L).
- IE-25 Lemma 6.3 now holds "for each fixed level j", and its proof fixes j first. Its uses need nothing more.
- The IE-24 lower spectral bound now reads: "λ_min,+ is the minimum of 𝒜(x)/ℳ(x) over nonzero x with
  xᵀM1 = 0". This is the min–max principle on the complement of the zero mode, because constants span the
  kernel (§2.3).
- The tangency transition (C75), "strip lies in" (C79) and planar growth "undetermined by this proof" (C80) each
  now claim less than before.
- Lemma 3.1's "for any solution" matches its proof, which shows every solution has the properties.

**2. Numbers.** `revision_numbers.py` (output `revision-numbers-output.txt`, both in `2026-12-21-ai-referee/`)
recomputes each new number in exact arithmetic:
- the page-one branch e = (2, 1/4, 1/4), with s, k = δ, λ and the expressions at r = 0;
- the chain e = (1, 2, 1), k, λ, δ, 𝒜(1) = 0, ℳ(1) = 3/2, row sums of M = δ, killed masses (0, 1/2, 1) with sum 3/2,
  and the general e₂, e₃ at three values of ε;
- the cell contributions 0 and 16; the offset radius 7/10; the centre value 1; the coefficients 1/3, 1/3, 1/3;
- the cutoff value 2; S-contribution 6; (Y, Z, F) = (2, 3, 0); j₀, j₁, j₂ = 1, 1, 2; R_t z = (1, 0, …) and D_t = 3;
- the determinant 6; (H, L, W, B, D) at m = 2; b(L) = W; drift 1 at w₂ = 0; (n₁, n₂, n₃) = (1, −1, 0) and
  (0, 3, 0) off the lattice;
- the sine average; the tail exponent.

All pass.

**3. Credits.**
- Park and coauthors' "MILU–ILU(r)" is their Definition 2.3 on p. 120.
- "some moderate constant" is in the boxed conjecture on p. 122, and "any constant C = r/h² > 0" is on p. 123.
  The papers keep the two apart, as ruling 4 asks.
- Lee and Min: Definition 4 is on p. 4 and Definition 5 on p. 5; both are written for the plane. The restated
  RILU conjecture follows Definition 4 on p. 5. The PMILU conjecture for d = 2, 3 is on p. 6, and Theorem 2
  (rectangles) on p. 11.
- Both Lees are named in full at first mention.
- The catalog's partial results are reported as its IE-24 and IE-25 sections state them. IE-25's section contains
  the slack transport identity the paper says it uses.

**4. Lemma 3.1 against Lean.** In both papers, Lemma 3.1's mathematics is unchanged; only its wording changed.
- `IsRILUPivots`, `IsPMILUPivots`, `riluDelta`, `pmiluDelta`, `HasBranchingPath` and `PivotProperties` are, term
  by term, the lemma's recurrences, δ_p, path condition and conclusions. The hypotheses are N ≥ 2, symmetry,
  nonnegativity, zero diagonal, a_p > 0, ε > 0 or 0 < r < 1, and branching at every p with s_p = 0.
- The two statements are equivalent. Lean divides by zero as zero, but under these hypotheses every function
  solving the Lean equations has e₀ = a₀ > 0. By induction its divisions are then genuine, so it solves the
  paper's recurrence. The converse is immediate.
- This corrects the second addendum, which called the Lean "every solution" half "if anything stronger": the two
  sets of solutions coincide.

**5. Rulings and names.**
- **Ruling 1, titles.** The titles and PDF metadata are the catalog titles exactly. The running heads are as
  ruled, and no title carries a gloss.
- **Ruling 2, spelling out.** Each abstract spells out "relaxed incomplete LU (RILU)". Under the author's C99 it
  also spells out "the perturbed modified incomplete LU preconditioner (perturbed MILU)". No "SPD" and no bare
  own-text "MILU" remain. "PMILU" and "MILU–ILU(r)" each occur once per paper, quoted and attributed in §2.2.
- **Ruling 3, one name per thing.** The two papers use the same names for shared objects, but two objects carry
  a second name (findings 10, 11).
- **Ruling 4, credit.** Followed.
- **Rulings 5–6, review rows.** Applied, and the scope changes were checked above.
- **Ruling 7, protected parts.** The protected parts are unchanged by the writer. Statement and equation numbers
  match `split-1`.
- **Ruling 8, page one.** Both first pages fit, as rendered.

**6. The four declined rows.** I agree with each:
- P3.R4 (a spelled-out disclosure heading): "AI disclosure" is the heading shared with the sibling papers, and
  the author kept it in C100.
- P12.R4 (disclosure wording): the author applied its substance in C100.
- P7.R8: its example is correct. With K = 1, α = 1/6 and J = 11 > 2 + 6√2 ≈ 10.49. But the general inequalities
  are explicit, one-line substitutions.
- P7.R22: at T = 0 the strip is absent by its level range 2L ≤ T ≤ 3L, which the reader sees at once.

**7. Reading pages 1–4 as a newcomer.**

What got easier:
- Both Questions are now self-contained: Ω, h, A, M and κ₊ are defined where they are used.
- The abstracts state the exact scope.
- IE-24's hand calculation is in words.
- §2 says no Lean is needed.
- §2.2 credits each source with pages, and keeps Park's two quantifiers apart.
- IE-24 §3 defines child, branch and sink before Lemma 3.1.
- Lemma 3.1 names the pivot slack, the slack fraction and the source term.
- IE-25's figure uses words ("level", "height", "strip") instead of symbols not yet defined.

Where an addition interrupts:
- In IE-24 §3, two examples now sit between the setup paragraph and Lemma 3.2. The instruction they replaced is
  gone (finding 12).
- In §2.1 of both papers, the ℳ(1) example breaks the definition of κ₊ and uses e_p − s_p before it is named
  (finding 17).
- In IE-25 §3, the row-sum line cites a lemma one section ahead (finding 16).

**8. Breakage.**
- Every `\ref` and `\cite` resolves.
- U_r, V_r are now defined before their first use. In the split version they were used one lemma early.
- λ_min,+, w_R, w_T, 1_F, ℙ^Q and 𝔼^Q are each defined at or before first use.
- Numbering is unchanged, and both first pages fit.

**9. The disclosure.** The sentence about this reviewer reads: "Claude Opus 5.5 checks the proof line by line in
a combined preprint, then its split into this paper and its companion, and their revision." With this addendum,
that is what was done:
- the combined preprint was checked line by line (21 December);
- the split was checked (second addendum): every new passage was read, and the moved text was compared by script;
- every changed line of this revision was read (this addendum).

The sentence claims line-by-line reading only for the combined preprint, so it needs no change.

**The planned C101 link.** Pointing the `planar` entry at the IE-24 commit's `paper/preprint.pdf` is sound, with
three conditions:
1. Commit IE-24 only after its last edit. Findings 10, 12–15 and 17 touch IE-24, and any edit there changes the
   PDF's hash, which IE-25 then has to re-pin before it is rebuilt.
2. After committing, check that `git show <commit>:paper/preprint.pdf | shasum -a 256` gives `fa2a659d…`, or
   the new hash.
3. The entry prints only the first 16 hex digits. The full 64 would let a reader check the file exactly. This one
   is optional.

The link works for readers only once the IE-24 repository is public.

### Status of earlier findings

| Finding | Status in this revision |
| --- | --- |
| 6. AI-use statement | Fixed in both papers (C55, then C100) |
| 8. IE-25 §2.2 antecedent and "mixture" | Fixed (C55, then C68): RILU is named as Park and coauthors' "MILU–ILU(r)" |
| 9. Unpinned IE-24 citation | Fixed (C56, then C101): pinned by the IE-24 PDF's SHA-256 (prefix `fa2a659d0885e0aa`) |

### Findings

**10. Wording (ruling 3).** The grid width h also appears as "mesh width" and as bare "widths":
- IE-24:24–25: "the lexicographically ordered cut-cell Neumann grid has positive pivots for all sufficiently small
  widths $h$". A grid has no pivots.
- IE-24:547: "a fixed number of mesh widths of depth".
- IE-25:635: "a bound for every small mesh width".
- *Proposed text.* IE-24:24–25: "RILU on the lexicographically ordered cut-cell Neumann matrix has positive
  pivots for all sufficiently small grid widths $h$ when its mixing ratio is $r=ch^2$". IE-24:547: "a fixed
  number of grid widths of depth". IE-25:635: "a bound for every small grid width".

**11. Wording (ruling 3).** IE-25:251: "We need to locate the killed source mass and bound the factor energy."
- *Reason.* The quantity k_p²/e_p is called "killed mass" at lines 276 and 481, and δ is the "source term".
- *Proposed text.* "We need to locate the killed mass and bound the factor energy."

**12. Wording.** IE-24:227–231: "For the page-one RILU example at $r=1/2$, … in Lemma~\ref{lem:pivot-recurrence}.
For a three-cell unit-weight chain at $\varepsilon=1/2$, these are $k=(0,1,1)$, …".
- *Reason.* The sentence this replaced told the reader that §§3–9 use Lemma 3.1's k, λ, δ with r = ε = ch². Now
  "these are" has no clear antecedent, and the chain's method is left implicit.
- *Proposed text.* "Use $k,\lambda,\delta$ from Lemma~\ref{lem:pivot-recurrence}. For the page-one RILU example at
  $r=1/2$, $s=(2,0,0)$ and $e=(2,1/4,1/4)$, so $k=\delta=(0,1/4,1/4)$ and $\lambda=(0,1,1)$. For the unit-weight
  chain under perturbed MILU at $\varepsilon=1/2$, the same arrays are $k=(0,1,1)$, $\lambda=(0,1/2,1)$ and
  $\delta=(0,1,1/2)$."

**13. Wording.** IE-24:72 and IE-25:75: "Its proof is in \texttt{lean/Solution.lean}."
- *Reason.* `lean/Solution.lean` restates the theorems and proves each by citing `lean/Proof/PivotRecurrence.lean`,
  the file the lemma's own Lean tag names.
- *Proposed text.* "\texttt{lean/Solution.lean} proves it from \texttt{lean/Proof/PivotRecurrence.lean}."

**14. Wording (optional).** IE-24:449 and 451 begin consecutive sentences with "Thus". The second could begin
"Hence".

**15. Wording.** IE-24:107–108: "Lee and Min give these recurrences in Definitions~4 and~5 (\S\S3--4,
pages~4--5); Definition~5 displays the planar case."
- *Reason.* Both definitions are written for the plane, and this paper is planar. Singling out Definition 5
  suggests that Definition 4 is general.
- *Proposed text.* "Lee and Min give these recurrences, in the plane, in Definitions~4 and~5 (\S\S3--4,
  pages~4--5)."

**16. Reading (optional).** IE-25:208: "By Lemma~\ref{lem:kill}, the row sums of $M$ are $(0,2/2,1/2)=(0,1,1/2)$."
- *Reason.* This cites a lemma one section ahead, and "2/2" is εa₂ unexplained.
- *Proposed text.* "Lemma~\ref{lem:kill} will show $M\one=\delta$; here the row sums of $M$ are
  $\delta=(0,1,1/2)$."

**17. Reading (optional).** IE-24:115–117 and IE-25:115–117: "For the unit-weight chain at $\varepsilon=1/2$,
formula~\eqref{eq:factor} gives $\calA(\one)=0$ and $\calM(\one)=0+1^2/2+1^2=3/2$."
- *Reason.* The three terms are (e_p − s_p)²/e_p. The reader has to find (E + L₀ᵀ)1 = (e_p − s_p) = (0, 1, 1)
  alone, and the example sits inside the definition of κ₊.
- *Proposed text.* "… gives $\calA(\one)=0$, while $(E+L_0^T)\one$ has entries $e_p-s_p=(0,1,1)$, so
  $\calM(\one)=0+1^2/2+1^2=3/2$: the factor does not vanish on constants."

## Fourth addendum, 22 December 2026: edits C102–C104

**Verdict: nothing is wrong. Every changed line is true and reads better, and the hashes and the pin match C104.**

This addendum covers C102–C104 and their files: IE-24 `paper/preprint.tex` `f47990ab…` (PDF `d3de966a…`, 14
pages), and IE-25 `paper/preprint.tex` `a4fe366b…` (`refs.bib` `831d6c53…`, PDF `56b8e288…`, 11 pages). These
files and the log are copied byte for byte into `reviews/revisions/revision-2/`.

| Check | Result |
| --- | --- |
| 1. Each changed line | All 15 changed places are true, and each reads better than the text it replaced. |
| 2. The two new computations | Correct, in exact arithmetic (`c102_numbers.py`). |
| 3. C103 | Describes the five unlogged edits correctly. |
| 4. Hashes and pin | All six hashes match C104. IE-24's PDF hash begins `d3de966ac2f9a02f`, the 16 digits in IE-25's `refs.bib` and in its printed reference list. |
| 5. Build | Both build with no LaTeX warning and no overfull or underfull box. BibTeX gives one harmless warning in IE-25, present since the split. Both first pages fit. |
| 6. The disclosure | True, with this addendum in place. |

**What changed since `revision-1`.** Only what the author listed:
- 9 changed places in IE-24's `preprint.tex` and 6 in IE-25's;
- IE-25's `refs.bib`, where only the `planar` note changed;
- the log, where only C102–C104 were appended;
- both PDFs.

The figures, IE-24's `refs.bib` and both `style.sty` files are unchanged.

| File in `revision-2/` | SHA-256 |
| --- | --- |
| IE-24 `paper/preprint.tex` | `f47990abf80fbb7bb18f04b0bc0e5a7d422a846e175b1fe55da0a4e4785d7eb8` |
| IE-24 `paper/preprint.pdf` | `d3de966ac2f9a02f248e7136d63444eac14e7b4cfb055edd12c97eb7fa2ae293` |
| IE-25 `paper/preprint.tex` | `a4fe366b7d4273e335ea1d1645efe9e6a859cda2e9ab12c27959fbfca4965628` |
| IE-25 `paper/refs.bib` | `831d6c53ca803bafc0f3fa0392fea512bc26ca7ccb13711d6186427e52a4dc2d` |
| IE-25 `paper/preprint.pdf` | `56b8e288601e0c3ebf2d6bd4314db97a8681c066a51fa5dfbc8dda4e0e5de42b` |
| `changes.md` | `17d2d4e020d20dd0386adb47c3eea150cd5ad7d2c0ac590dc8e8c771a8a22553` |

**1. Each changed line.**

| Place | Change | True because |
| --- | --- | --- |
| IE-24:24–25 | the abstract gives the pivots to the matrix, and h is a "grid width" | it is Theorem 1.2's RILU part |
| IE-24:72, IE-25:75 | "`lean/Solution.lean` proves it from `lean/Proof/PivotRecurrence.lean`" | at the unchanged heads `0d18e17` and `dd21fb3`, `Solution.lean` proves each theorem by `exact Proof.…_pivot_recurrence …`, and that file defines them |
| IE-24:107–108 | both of Lee and Min's definitions are "in the plane" | Definitions 4 and 5 use planar indices (pp. 4–5) |
| IE-24:116–118, IE-25:116–118 | the source of the three terms in ℳ(𝟙) | item 2. "Formula (2.2)" now attaches to ℳ(𝟙) alone, which is right: 𝒜(𝟙) = 0 comes from the energy sum |
| IE-24:162, IE-25:161 | "the theorem's threshold for h" | the theorem's "sufficiently small h" |
| IE-24:228–231 | the instruction is restored, the arrays named, the chain's method named | the numbers were re-checked in the third addendum. Keeping the array names is better than my proposed text |
| IE-24:239 | "On these grids" | Lemma 3.2 concerns the grids for small h |
| IE-24:452 | "Hence" | the conclusion follows from the two lines above it |
| IE-24:548, IE-25:636–637 | "grid widths", "a subsequence of grid widths" | h = m⁻¹¹ is such a subsequence |
| IE-25:209–210 | the row sums are computed, and Lemma 4.1 is cited for the general case | item 2. Lemma 4.1 states M𝟙 = δ (line 267) |
| IE-25:253 | "the killed mass" | the name of k_p²/e_p at lines 278 and 483 |

No "mesh" remains in either paper's source or PDF text.

One phrase could be tighter, but is not worth an IE-24 rebuild: "the factor does not vanish on constants"
(IE-24:118, IE-25:118). This is my wording. The papers call ℳ the "factor energy", and "the factor" alone can be read
as M or as E + L₀ᵀ. The claim is true under either reading.

**2. The two new computations.** On the unit chain at ε = 1/2, e = (1, 2, 1) and s = (1, 1, 0).
- Finding 17: (E + L₀ᵀ)𝟙 = e − s = (0, 1, 1). In general, row p of L₀ᵀ𝟙 is −Σ_{q>p} w_qp = −s_p, by symmetry.
- Finding 16: E⁻¹(E + L₀ᵀ)𝟙 = k/e = λ = (0, 1/2, 1). The rows of (E + L₀)λ are:
  - e₁λ₁ = 0;
  - e₂λ₂ − w₂₁λ₁ = 2·½;
  - e₃λ₃ − w₃₂λ₂ = 1 − ½.

  The result is (0, 1, 1/2) = δ, term for term as printed.
- The full matrix M has row sums (0, 1, 1/2), and ℳ(𝟙) = 0²/1 + 1²/2 + 1²/1 = 3/2.

`c102_numbers.py` checks all of this in exact arithmetic. It and its output `c102-numbers-output.txt` are in
`2026-12-21-ai-referee/`.

**3. C103.** It is right on all five edits: their places, their quoted text, and that the idea paragraphs keep both
dropped abstract sentences. IE-24's idea paragraph says "Inflow and outflow admit local estimates"; IE-25's keeps the
wall and the oscillation.

**4. Hashes.** See the table above. The IE-25 PDF prints the same 16 digits in its reference list.

**5. Build.** I built both papers with `latexmk -pdf` in a scratch copy outside the repository folders.
- Both builds exit cleanly, with no LaTeX warning and no overfull or underfull box, at 14 and 11 pages.
- The fresh PDFs' text matches the text of the PDFs to be committed, line for line, so those PDFs come from these
  sources. The hashes differ only through the build time stamp, as the author says.
- Both first pages fit, rendered and viewed.
- BibTeX warns once, for IE-25: "to sort, need author or key in planar". The `planar` entry has had no author since
  the split, consistent with the papers carrying no author line. The entry sorts first, as [1], which the text
  expects. C104's "no warnings" is true of the LaTeX run. No change is needed.

**6. The disclosure.** The sentence reads: "Claude Opus 5.5 checks the proof line by line in a combined preprint, then
its split into this paper and its companion, and their revision." With this addendum, every changed line of the
revision has been read, C57–C104 included, so the sentence is true.

It is no longer the whole of my part. Through C102, some of my proposed wording is now in both papers. C102 was
applied by a Claude session; GPT 6.1 Sol "writes this paper". Whether the disclosure should say so is the author's
call. My recommendation is to leave it now: "The author directs … exposition" covers adopted wording, and the change
would cost an IE-24 rebuild and an IE-25 re-pin. If IE-24 changes for another reason, add "…and their revision, and
proposes some of its wording."

**Before committing.** Copy these exact files into each repository's `paper/`; do not rebuild them. After the IE-24
commit, `git show <commit>:paper/preprint.pdf | shasum -a 256` should begin `d3de966ac2f9a02f`.

**Not read.**
- Unchanged lines. They were read in the earlier addenda; this time I read only the changed lines and their
  paragraphs.
- PDF pages after page one, page by page. They were compared by text with a fresh build instead.
- Log entries before C102. They are byte-identical to the copy read for the third addendum.
- The Lean. It was not built; I checked only that the two files the new sentence names exist and hold the cited
  theorems.
- Files outside `paper/`.
