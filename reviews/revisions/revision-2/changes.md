# Reasoning changes for the IE-24 / IE-25 preprint

This is an audit map, not an independent-review verdict. Codex (GPT-6, as identified by the session)
wrote the exposition and checked the mathematics of each entry below by written re-derivation.
No Lean, numerical certificate, novelty claim or human review is asserted.
Locations use source labels, which remain stable when pagination changes. The fresh-reader packets freeze
this file together with the exact manuscript and bibliography they read.

## Baselines read

- Reviewed planar proof: `second-pass/proofs/IE-24.tex`, SHA-256
  `2d5682297739d312a38412b117efb36fbcb2322c83399c6dafc0985cb1d2476d`.
- Reviewed spatial proof: `second-pass/proofs/IE-25.tex`, SHA-256
  `c790aa80279c00fb75c901fd0b72e7e8e805290eccc79dfd4f84b38ec6f405c8`.
  Both paths are relative to the source directory named in the user's brief.
- Earlier wrapper: `NLA-IE-25-milu-neumann-conditioning/paper/paper.tex`, SHA-256
  `d1de4e91d6a397e1ee8c06dacc99b95524fecbfcfbd16f278ada6972f6b6f1c3`, read only.
- The two author-commissioned reviews and the independent 12 December audit specified in the brief were read.
- Catalog IE-24 and IE-25 were read with `git show upstream/main:<path>` in the requested clone, without
  checkout or fetch. The frozen literature report's copies are also available locally.
- The template guide, skeleton, shared style, specified pacing reference and two finished examples were read.
  The pacing reference and internal work are not named in the paper.

The reviewed proofs supply the derivation; their earlier reviews are not credited to this rewritten text.
All differences that add mathematical explanation or change an argument are indexed below. Rewording,
splitting paragraphs into lemmas, numbering and typography are not separate mathematical claims.

## Front matter and scope (new; earlier wrapper also unreviewed)

**C01 — Abstract, Question `q:both`, Theorem `thm:main`, and `sec:scope`.**
Both questions are now explicit, including RILU, rather than leaving RILU inside a reproduced proof.
The planar interval gives the condition-number constant C squared. For the spatial negation fix the
putative c first, then let m tend to infinity: C_c m^12 <= K m^11 would bound m. Checked the order of
all quantifiers, the first-pivot exception, nullspace convention and the RILU restriction ch^2 < 1.

**C02 — Page-one calculation and `sec:setting`.**
Recomputed the three-cell example: e=(1,2,1) at epsilon=1/2; in general the last pivot is
epsilon(3+2epsilon)/(1+2epsilon), and M1=(0,2epsilon,epsilon). Added examples of face fractions,
graph energy, forward sums, slack, weighted variance, mass, and exclusion of the zero eigenvalue.
All are direct substitutions. The picture is schematic and asserts no measured boundary fraction.

**C03 — `sec:setting`, “What was available”.**
Credits the unnamed catalog partial results explicitly for pivot positivity, the weighted Poincare
argument and the lower spectral bound. Added the three requested related-work comparisons, using the
local report and the preserved Park/Hwang author texts (not a new literature search).
These are source-scope reports, not independent verification of those papers' theorems.
The next reader packet also includes the two catalog pages, the full Park/Hwang author texts,
and the preserved institutional Lee--Min abstract. The original Lee--Min full text is unavailable
in this task's local source set; its section locators are those recorded by the catalog.
The earlier wrapper's general-weight positivity lemma is not reused: the graph-specific induction is
given in `lem:pivots` and `sec:walk`. Its Lean paragraphs and port-history remarks are not carried over.

## Planar proof

**C04 — `lem:pivots`, `eq:transport2`, `eq:pivotbounds`.**
Expanded subtraction of s_p in each recurrence and the connected-graph/sink induction.
Explained why an ancestor set without a branch would be closed to undirected edges and hence the
whole graph. Spelled out the two deep predecessor contributions, each at least ch^2/8 for RILU,
and delta=4ch^2 for a deep PMILU cell. No change to the reviewed inequalities.

**C05 — `lem:energy`.**
Expanded the factor square minus the forward-error square, reindexed the incoming slack terms,
and identified the remaining weighted variance. Checked sinks separately through s=0, k=e.

**C06 — `lem:paths`.**
Added the explicit bound a_p <= (2+4 max(1,K)) w_bottom, the side-face interval argument,
and minimization of r^2+(s-Kr)_+^2 for the distance-to-graph bound. Explained chart margins,
the explicit sufficient bound J>(K+1)/2+6 sqrt(1+K^2)+1, and uniform edge/endpoint congestion. These justify
the “bounded inward path” used in the reviewed proof and the catalog.

**C07 — `lem:mass`, `eq:transfer`.**
Wrote path Cauchy--Schwarz with its weight factor and endpoint multiplicity before using deep delta
to bound uncentered mass. This is the mass estimate needed by localization, not Poincare alone.

**C08 — `lem:mass`, interpolation and Poincare paragraphs.**
This is the audit's first compressed step. Added the 3 sqrt(2) h/2 < 3h control-cell margin;
computed the bilinear gradient integral (a^2+ab+b^2)/3; gave the inward tubular map, its full
derivative I+3h(chi' grad d tensor grad d+chi Hess d), and its endpoint/surjectivity argument;
applied fixed-domain Poincare after change of variables; used the tensor
bilinear mass matrix with smallest eigenvalue 1/36 to recover each deep nodal value.
The distinct deep squares fit inside the offset since 6h-sqrt(2)h>3h. Transferring deviations
along the same paths gives the weighted graph estimate. This expands, and credits, the catalog argument.

**C09 — End of `sec:mass`.**
Expanded M-orthogonality to constants: M(x-b1)=M(x)+b^2 M(1). Applying the energy inequality
to the shifted vector yields the uniform positive lower Rayleigh bound. This reproduces the
catalog partial result and introduces no additional continuum estimate.

**C10 — Opening of `sec:localize`.**
This is the audit's cover-margin step. Specified nested neighborhoods, a finite smooth partition,
a positive margin rho, and a mesh threshold keeping every later finite stencil and short path
inside the relevant chart. Explained why at zero normal sum an axis exchange gives a subgraph
with slope near one without reflecting forward directions.

**C11 — `lem:local` and `lem:inflow`.**
Expanded the commutator using the actual triangular factor; weighted Cauchy--Schwarz uses s<=e.
Expanded the diagonal-line projection at inflow, the identity 2S-A=sum(2s-a)X^2, and the final
forward-error Cauchy--Schwarz bound. These are the same estimates as in the reviewed proof.

**C12 — `lem:outflow`, deep portion.**
Expanded the backward signed-distance drift, exponential Taylor remainder and choices of beta
and gamma. Wrote the exact subsolution inequality k>=2b/(1-b) and its conversion to lambda>=b.
Cutoff errors cost C gamma h^2; truncation only increases the predecessor average. Checked that
b>0 implies depth>6h, hence both predecessor weights are one and s=2.

**C13 — `lem:outflow`, shallow portion.**
This is the audit's shallow-path endpoint step. Chose one uniformly positive outward normal
component, followed its negative coordinate direction to depth>7h, and kept the endpoint where
the cutoff is one. At each receiving cell its own inward face dominates its own a_p. Thus
lambda_receiving >= (alpha/2) lambda_predecessor. A bounded number of reverse propagations
connects the deep bound to every shallow target, including centers outside the open domain.

**C14 — Opening of `sec:tangent`.**
This is the audit's affine-extension step. Specified endpoint tangent-line continuations with
slope in [3/4,5/4], enough regularity for every subsequent use, and the finite neighborhoods
of the support that determine each energy. Extension does not compute or alter any pivot;
only original energies near the support are compared to M.

**C15 — `lem:thin`.**
Expanded the geometry for s<1/2: no left/top face, bottom<=4s/3, a<=7s/3, and the right
neighbor's right fraction>=3/4, hence that neighbor is unchanged. Wrote the bounds for A(X-Y)
and the new unweighted residual, with all weight reindexing visible.

**C16 — `sec:transverse` before `lem:loss`.**
Expanded strict threshold indexing, index increments, the full top after an advance,
the probability pattern and adjacent-equation subtraction. Added the exact child-variance
formula. Removed the original a>3/4 look-ahead observation (including its 5/12 height bound):
it is no longer used once C17 controls the boundary square on the current level.

**C17 — `lem:loss`, especially `eq:cross` (argument changed).**
Took the audit's shortcut. If l=j, the missing first-column mass gives D>=a z_j^2>=z_j^2/2.
If l=j-1, the index just advanced, so a=1/2 and the extra row gives D>=z_j^2/4.
Thus z_j^2<=4D on the current level. For a<=3/4 the first difference term controls
z_(j+1)^2<=24D; for a>3/4 its own coefficient gives z_(j+1)^2<=8D.
Expanded all boundary/transition coefficients in summation by parts to obtain
|<Rz,grad F>|<=C ||F|| sqrt(D), without a next-level residual or loss.

**C18 — End of `sec:transverse`, `sec:assembly`.**
With C17, Young's inequality gives ||z_t||^2<=||z_(t+1)||^2-D_t/2+C||F_t||^2.
This replaces the reviewed two-level telescoping. Finite support and O(h^-1) levels give
the same variance estimate. Expanded the partition sum, inflow Young inequality,
mass substitution and final absorption, with all constants fixed before h.

## Spatial proof

**C19 — `sec:walk`, `lem:kill`.**
Expanded PMILU positivity in dimension three, the finite transport series, the arriving/killed
mass distinction and coupling, including certain killing at sinks. Wrote factor identities
proving M1=delta, M_11=a_1, first-coordinate M-orthogonality and lambda_min,+<=1.
Explained why the large-quotient test vector needs no orthogonality constraint.

**C20 — `sec:wall`.**
Expanded smoothness, coercivity and regularity of the fixed domain; gave an interior point
with defining value -1/2. Listed the determinant and scale ratios and derived the retained-cell
wall margin from within-cell displacements. The domain and all exponents are unchanged.

**C21 — `sec:probability` through `lem:tail`.**
Expanded face transpositions, positivity of face 1 and the nonnegative U drift.
Derived the conditional chord bound and optimized the exponential parameter explicitly;
explained stopped increments and padding. The same bound as the reviewed proof is used.

**C22 — `lem:reach` and `lem:strip`.**
Wrote deterministic path margins, the entrance argument for starts before -5L, the required
2W drop and its union bound. For the strip, expanded deterministic-start stopped trials so
there is no conditioning on a selected last exit. Trials start only outside the layer,
where all cells are full; the actual last-exit trial covers every failure endpoint.
The estimates W^2/L=m^8 and B^2/L=m^2 and the probability threshold 1/2 are unchanged.

**C23 — `sec:forcing`, `lem:smallM`.**
Expanded the enlarged-source-box version of reach with the 6W margin, then split the source
mass and the factor-energy sum between boxes and complements. Spelled out why arbitrary
inverse-power tails absorb the total O(epsilon H^3) mass. Checked the exponents
epsilon HLW=cm^8 and HB/L=m^7.

**C24 — `lem:oscillation`.**
Conditioned only on the U trajectory through level 3L, expanded conditional fair signs into a
complex-exponential product, and explained why the
V cutoff is automatic and the multiplier depends only on T,U. Computed the positive limit
(cos(pi/(2D)))^(3L) -> exp(-3 pi^2/8). This retains the reviewed walk and forcing unchanged.

**C25 — `sec:largeA`.**
Expanded inverse lattice coordinates, both congruences, full-period counting in each parity
class (at least D of 2D indices per period when D>=6), endpoint sign reversal, intermediate wall margin
and path congestion.
Confirmed that all scales and the translation are integral for every integer m, and that the
parity-class count needs no evenness of m. Dropped the unused “m even” restriction.
Recomputed A>=c HLW/D^2=c m^20 and its quotient with C_c m^8.

**C26 — `sec:open` and removal of stale conclusion.**
Removed the spatial proof's obsolete “dimension two is left open” sentence: the planar
theorem supplies it for precisely the displayed PMILU recurrence. Added explicit limitations
(subsequence, nonoptimal exponent, no spatial RILU conclusion) and questions, without asserting
any additional theorem. The earlier wrapper's Lean claim is absent, as the brief requires.

## Further exposition after the first frozen reader packet

**C27 — Reader reconstruction marks R01--R40, throughout the paper.**
Forty intermediate steps requested at the first readability check are now written out at the
locations below; GPT-6/Codex checked the additions as mathematics.
Several (full tubular derivative, explicit inward length and parity counts) were already being
added while the frozen first packet was read. The first review covers only that packet's hashes,
not any of these later additions. Subsequent packets include the revised text and this map.

| Mark | Location in preprint | Addition / resolution |
| --- | --- | --- |
| R01 | `sec:scope` | Zero edge energy and connectivity give precisely the constant kernel. |
| R02 | `lem:pivots`, `sec:walk` | Open-ball cell-interior choice; avoid codimension-two grid sets. |
| R03 | `lem:pivots` | A deep negative-coordinate neighbor excludes the first vertex. |
| R04 | `lem:energy` | Full factor-square subtraction. |
| R05 | `lem:paths` | Assign the center through a nearest boundary point and nested charts. |
| R06 | `lem:paths` | Explicit height excess, distance minimizer and sufficient integer J. |
| R07 | `lem:mass` | Quadratic endpoint-transfer inequality before summation. |
| R08 | `lem:mass` | Matching edge traces give H1; split the control-cell distance margin. |
| R09 | `lem:mass` | Normal-coordinate endpoints, surjectivity and full derivative of the map. |
| R10 | `lem:mass` | Disjoint square interiors and both eigenvalues of the mass matrix. |
| R11 | End of `sec:mass` | Transform y=M^(1/2)x to identify the spectral complement. |
| R12 | `sec:localize` | Rename geometric axes while retaining the actual total order and first vertex. |
| R13 | `lem:inflow` | Unique entry/exit and disjoint projections of incoming square faces. |
| R14 | `lem:inflow` | Intermediate directed-edge sum for 2S-A. |
| R15 | `lem:outflow` | Untruncated barrier expectation before taking its positive part. |
| R16 | `lem:outflow` | First barrier value is zero; exact equivalence of lambda and k barriers. |
| R17 | `lem:outflow` | Apply the same face bound anew at each receiving cell. |
| R18 | `sec:tangent` | Support of Y lies in S union (S-e_1), with finite stencil dependence. |
| R19 | `lem:thin` | Pointwise unweighted residual estimate before reindexing. |
| R20 | `sec:transverse` | Coordinates of the top right endpoint explain strict indexing. |
| R21 | `eq:R` | Child indices and half-line domains; the undefined input has zero coefficient. |
| R22 | `lem:loss` | Exact advancing-case identity D=z_j^2/4+sum(diff z)^2/4. |
| R23 | `lem:loss` | Label which exceptional coefficient occurs in which row transition. |
| R24 | End of `sec:transverse` | Explicit multiplicity when summing over the nonzero levels. |
| R25 | `sec:assembly` | Constants C_1,C_2 and the explicit absorption threshold. |
| R26 | `lem:kill` | Arriving mass is measured before killing; P includes the survival probability. |
| R27 | `lem:kill` | First triangular row gives M_11=e_1. |
| R28 | `sec:wall` | Quadratic lower bound on psi proves coercivity. |
| R29 | `sec:wall`, `sec:probability` | Cell-interior wall inequality and factors in box counts. |
| R30 | `sec:probability` | Strict projection gives a relative open face neighborhood, hence area. |
| R31 | `lem:tail` | Predictable stopping indicator and zero padding preserve conditional bounds. |
| R32 | `lem:reach` | Feasible bounds cover every continuation without conditioning on success. |
| R33 | `lem:strip` | Absolute-level notation U_r; the initial coordinate is U_(T_0). |
| R34 | `lem:strip` | Past-measurable trial events, conditional bounds, then unconditional union. |
| R35 | `sec:forcing` | Absolute forcing <=2 times the hitting probability. |
| R36 | `lem:smallM` | Killed-mass split with both tail terms and epsilon H^3=cm^11. |
| R37 | `lem:oscillation` | Finite-horizon conditioning and factorization of path probabilities. |
| R38 | `sec:largeA` | At least D of 2D indices in either parity class per full period. |
| R39 | `sec:largeA` | Even/odd step displacement formulas recover starts from an edge. |
| R40 | End of `sec:largeA` | Display the powers 30-5-5=20 and 20-8=12. |

For R12, no assertion about invariance under arbitrary compatible total orders is made or needed.
The special unperturbed PMILU first vertex is kept fixed under this local geometric renaming.
Cosmetic fixes: short running head, enlarged page-one drawing, explicit a versus a_p convention,
and Z in place of U for the temporary thin-cell error. The first-page theorem now explicitly
states positivity and mesh-independence of C_c. The final source line is the requested AI placeholder.

**C28 — Wording after the second frozen packet, `lem:kill`, `sec:wall`, `lem:oscillation`.**
Clarified that surviving mass uses Q conditionally, whereas P is the proportion of arriving mass
sent to a given child: (s_p/e_p)Q_pq=P_pq. This removes possible double-counting of survival in prose;
the finite transport series and killed-mass formulas are unchanged. In the wall-margin calculation,
the chosen point is explicitly in C_p intersect Omega. The conditioning subscript in the sine
formula explicitly ends at level 3L, matching its preceding finite-horizon argument.
All three clarifications were checked by Codex as mathematics; they are covered only by a later packet.

**C29 — Second reader's M01--M02, `sec:tangent`, `sec:transverse`, `lem:reach`, `sec:forcing`.**
M01: added the interior-point projection proving a positive right fraction and the endpoint
comparison g(i-1/2)>=g(j+1/2)>t-j+1/2>t-i+1/2 for i>=j+1. Thus all tops strictly beyond j
are full, which proves the entire probability pattern explicitly.
M02: wrote both signed U bounds for every continuation from a feasible retained start,
using initial U>=-4 and at most 8L increments of absolute size <=2. The reach window gives
-4-16L<=U_r<=9W+B+32L and |V_r|<=H/4+16L. The enlarged-source argument instead has
upper bound 12W+32L and |V_r|<=H/2+16L, with the same lower bound. These ensure unconditional
patch containment, hence the drift hypothesis, on every continuation. Codex checked these additions
by the displayed endpoint comparisons and increment inequalities. The second reader's verdict covers
only its own frozen packet; these additions will be part of the third packet.

**C30 — Third reader's example precision, opening of `sec:mass`.**
Changed the sufficient example from a “6h ball” to a “7h ball”. An open ball of radius 7h
contained in Omega gives center-to-boundary distance at least 7h, hence strictly greater than 6h,
as the definition of deep requires. The old radius-6h open-ball wording allowed equality.
No proof, estimate, definition, or theorem changes. The final supplement retains the third
reader's original packet and separately freezes this corrected source, PDF and change log.

## Fixes following the separate referee report

The following entries address findings 1--5 of the 21 December referee report, following the
22 December fixes brief. Codex checked the wording and source locators below; no new fresh reader
was commissioned. These changes await the referee's re-check. Earlier verdicts remain tied to
their frozen revisions and do not certify this new revision. The theorem and proof arguments are unchanged.

**C31 — Attribution, abstract, `sec:first`, Question `q:both`, and `sec:setting` subsection 2.2.**
Credited Park, Kim, Jung, Euntaek Lee and Chohong Min (2018) with the planar RILU conjecture,
under their name MILU--ILU(r), rather than presenting their mixture as a different scheme.
Their Definition 2.3 and (2.10), journal p. 120, give the same recurrence as `eq:rilu`;
the boxed conjecture is on p. 122 and is repeated on p. 123.
Credited Byungjoon Lee and Chohong Min (2021) with restating RILU and posing the PMILU
conjecture in dimensions two and three. Kept the two different Lees explicit in subsection 2.2.
The main theorem answers those conjectures as already stated; no result is added or weakened.
Checked the Park text at PDF pp. 6, 8, 9 and the Lee--Min introduction and Sections 3--4.

**C32 — Directly checked Lee--Min locators, `sec:setting` subsections 2.1--2.2.**
The author copy is now available at `../ie2425-sources/lee-min-2021/lee-min-2021-author-copy.pdf`,
SHA-256 `0d95aa92e488ec649bb2d3256150f397b17c84e0b4c8e3d9570fe75caf8e6b1e`.
Read the source-set README describing retrieval/provenance; no new download was performed.
The following are printed page numbers of that 20-page author copy, not invented journal page numbers:

| Claim / locator used in the preprint | Direct location checked |
| --- | --- |
| Identity of the earlier MILU--ILU mixture with RILU | Introduction, p. 2. |
| RILU recurrence, including the unperturbed first pivot | Section 3, Definition 4, p. 4. |
| RILU conjecture attributed to Park et al. | Section 3, after Definition 4, p. 5. |
| PMILU recurrence, including the unperturbed first pivot | Section 4, Definition 5, p. 5. |
| PMILU conjecture in both dimensions | Section 4, after Definition 5, p. 6. |
| Rectangular RILU condition-number theorem | Section 5, Theorem 2, p. 11; Section 5 starts on p. 6. |

Subsection 2.1 now pairs each definition with its section; subsection 2.2 names Theorem 2.
The bibliography continues to cite the journal article, DOI 10.1016/j.jcp.2021.110189.
The author PDF is neither copied into paper/ nor offered for publication. This is a locator and
statement-scope check, not a new audit of the source paper's proofs. It resolves the direct-access
limitation recorded in C03 and the earlier reader reports; those reports and their packets stay untouched.

**C33 — Squared distance and truncated range, `lem:paths` (Lemma 4.1).**
Named the minimized expression explicitly as the squared-distance lower bound
r^2+(s-Kr)_+^2 over r>=0. For K>0 its minimum on 0<=r<=s/K is s^2/(1+K^2),
at r=Ks/(1+K^2); on r>=s/K the expression is r^2>=s^2/K^2>=s^2/(1+K^2).
For K=0 it is r^2+s^2, minimized at zero. Taking the square root gives exactly the
distance lower bound already used. This clarifies the existing minimization, without changing the proof.

**C34 — Fixed endpoint time, `lem:tail` (Lemma 12.1).**
Replaced “Over at most 8L steps” by “At any fixed time n<=8L”. The exponential-moment
proof, stopping/padding explanation and every application are unchanged. The reach estimates
still union over endpoint times; the strip estimate still conditions on deterministic trial starts.

**C35 — Coordinate priority, `sec:scope` (subsection 2.3).**
Stated that both proofs hold for every choice of coordinate priority in lexicographic ordering:
each positive coordinate step goes forward and the first vertex has no predecessor.
This is the coordinate-significance ambiguity identified by the referee. It does not assert that
PMILU's matrix stays identical when its first vertex changes: each convention uses its own
specified unperturbed first pivot, and the proofs already apply with that vertex.
The statement does not introduce a claim about reversing coordinate directions or arbitrary reorderings.

**C36 — Layout only, page one and bibliography.**
Shortened repeated phrases in the opening and Question, retaining every condition and attribution,
so the enlarged Question heading still leaves the theorem, picture and hand calculation on page one
at the original spacing.
Used locally ragged-right bibliography
paragraphs to eliminate the existing underfull catalog-reference line. Citation data, shared style,
mathematics and proof text are unaffected by these layout settings.

## Split revision, 22 December 2026 (C37 onward)

Baseline: `paper/preprint.tex`, SHA-256
`487b0a74ff5432156c36453ffeeeb7aef60e0127376636d41ae9fb2c57672781`.
That combined paper and its PDF are unchanged. The new papers are in `ie24/paper/` and `ie25/paper/`.
These seams were checked by Codex as written mathematics; they await the requested referee check.
No new independent reader or Lean check is claimed. All old review verdicts retain their original hashes.

**C37 — IE-24, page one: abstract, Question 1.1, Theorem 1.2, idea, picture and example.**
Reframed for planar RILU, credited to Park et al. and restated by Lee--Min, Section 3 after Definition 4.
The first abstract sentence contains `condition-number`. The theorem retains both planar schemes,
every fixed c>0, positive pivots, the same positive-eigenvalue interval and dependence of C.
One sentence identifies its PMILU conclusion with the planar half of IE-25.
The Question spells out the catalog's existential constants and the small-mesh restriction r<1.
The planar panel is MOVED from the combined figure, without changing its drawing commands.
The new three-vertex example has weights w12=w13=1, w23=0 and row sums (2,1,1).
For r=1/2, both sinks subtract (2-r)/2 from 1 and have pivot r/2=1/4; these are exact calculations.
The zero-r sentence concerns these expressions and does not assert positivity at zero perturbation.
Title, PDF metadata, keywords and date now describe this paper, dated 22 December 2026.

**C38 — IE-25, page one: abstract, Question 1.1, Theorem 1.2, idea and picture.**
Reframed for PMILU alone, credited to Lee--Min, Section 4 after Definition 5.
The first abstract sentence contains `condition-number`; the spatial parameter is ch^2 with fixed c>0.
The theorem retains the exact planar PMILU conclusion and the spatial assertion, including one fixed
smooth convex domain independent of c, every fixed c>0, and the subsequence h=m^-11 with exponent 12/11.
The Question states the existential quantifiers in both dimensions. The idea names the companion
planar theorem and the original spatial mechanism. The spatial panel is MOVED from the combined figure;
only its position and scale change. The three-cell PMILU hand calculation is MOVED verbatim.
Title, PDF metadata, keywords and date now describe this paper, dated 22 December 2026.

**C39 — IE-24, Section 2 opening and final source line: formalization scope.**
Named the accompanying IE-24 repository and said its lean/Challenge.lean states only Lemma 3.1,
the sole lemma designated for Lean. The main theorem and grid estimates remain checked on paper.
The last source line remains `% AI disclosure: Claude adds it`. No Lean file was written.

**C40 — IE-25, Section 2 opening and final source line: formalization scope.**
The corresponding statement names the IE-25 repository, its lean/Challenge.lean, and only Lemma 3.1.
The main theorem and grid estimates remain checked on paper; the final AI placeholder is retained.
This designates the target of future formalization, not a completed Lean verification.

**C41 — IE-24, Sections 2.1--2.2: planar setting and literature.**
Restricted the setting to d=2; the same cut-cell weight formula, matrix, order, factorization,
both pivot recurrences and positive-spectrum convention are MOVED without mathematical change.
The energy example now matches the page-one branch, (x1-x2)^2+(x1-x3)^2.
The separate PMILU chain calculation is retained and identified as a separate example.
Related work retains the checked Park and Lee--Min attributions, definition/theorem locators,
Hwang's positive-self-loop limitation, and credit to the catalog for its unnamed partial results.
Removed discussion of this paper proving a spatial counterexample. No source claim is expanded.

**C42 — IE-24, Section 2.3: matching IE-24.**
Retained the planar grid, ascending lexicographic coordinate-priority argument, connected-kernel
explanation, and existential-constant check from the combined scope. This checks RILU only:
any fixed c gives kappa_+<=C^2/h, hence c_Omega=c and K_Omega=C^2, with h_Omega reduced for r<1.
The graph reference now points to the separate grid lemma. Removed the spatial contradiction.

**C43 — IE-25, Sections 2.1--2.2: PMILU setting and literature.**
MOVED the setting in both dimensions, the factorization, PMILU recurrence with its unperturbed
first pivot, spectrum convention and chain examples. Omitted the RILU recurrence from this paper.
Added the full interior spatial values a=6 and s=3 (six unit faces, three forward faces).
Related work keeps the previously checked attributions and locators and distinguishes the companion
planar theorem from this paper's spatial counterexample. The catalog's lower-bound claim is reported;
no planar lower-bound proof is repeated.

**C44 — IE-25, Section 2.3: matching IE-25.**
MOVED the original PMILU quantifier checks, now covering just IE-25: the planar theorem yields
c_Omega=c, K_Omega=C^2 and a mesh threshold. In space the fixed domain is independent of c;
a hypothetical bound, with c=c_Omega and h=m^-11, gives C_c*m^12<=K_Omega*m^11 for arbitrarily
large m, a contradiction. Positive pivots and omission of precisely the constant zero mode are retained.
The grid reference now points to the separate grid lemma. Coordinate-priority reasoning is unchanged.

**C45 — IE-25, Sections 1, 2.2 and 3, and refs.bib: companion citation.**
The planar result cites Theorem 1.2 of `Planar RILU conditioning for Neumann cut-cell matrices`,
preprint of 22 December 2026, at github.com/savarin/NLA-IE-24-rilu-neumann-conditioning.
The number was checked against the compiled IE-24 auxiliary file and PDF. The theorem covers exactly
the weights, ordering, first-pivot exception and parameter used here. No planar proof is repeated.
No author or repository commit was invented; Claude adds the commit when building the repositories.

**C46 — IE-24, Lemma 3.1 (Pivot recurrence) and its proof: algebra extracted for Lean.**
Stated the finite fixed-order result for arbitrary symmetric nonnegative weights with zero diagonal,
N>=2 and positive row sums. Symmetry and zero diagonal make a_p-s_p the incoming-weight sum,
as required for the exact identity; no grid assumption is hidden here. The two recurrences are explicit,
including e1=a1, positive-neighbor sums, eps>0, and 0<r<1 in RILU.
For each RILU sink, the explicit hypothesis is an increasing positive-weight path from an ancestor
with a second forward neighbor distinct from the path's first child. This is exactly what the original
connected-grid argument supplies, with no connectedness claim in this lemma.
Extracted the existing induction: subtract s, obtain eq:transport2, and propagate nonnegative slack.
Nonsinks have e=s+k>0. PMILU sinks have delta=eps*a>0; the RILU path starts with a strictly positive
delta contribution and propagates strict slack to the sink. This also constructs the recurrence
successively and applies to every solution; 0<=k<=e gives 0<=lambda<=1. The identity includes p=1.
Ended the statement with the designated file `\lean{Proof/PivotRecurrence.lean}`.
Read the old draft's Lemma 1.4 and lean/Challenge.lean as models; neither was copied or edited.
This restates the existing pivot argument on its algebraic hypotheses; no main-proof estimate changes.

**C47 — IE-24, Lemma 3.2 (Grid pivots and depth): geometric hypotheses kept on paper.**
MOVED the original positive-weight connectivity argument and interior-stencil fact. MOVED the
ancestor-set argument; its opening now says "For a sink" rather than "For a RILU sink".
Its conclusion is now the exact path/extra-neighbor hypothesis of Lemma 3.1, which supplies positivity.
The positive-definiteness sentence invokes positive diagonal E as before.
MOVED the entire depth/upper-bound paragraph and eq:pivotbounds without change, including depth >6h,
e<=8 and c0=c/4 (RILU) or 4c (PMILU). All cut-cell and depth facts remain outside the Lean lemma.

**C48 — IE-25, Lemma 3.1 (Pivot recurrence) and its proof: PMILU algebra only.**
Used the same finite symmetric nonnegative zero-diagonal weights and positive row sums as C46,
but stated only the explicit PMILU recurrence, eps>0, positive pivots, eq:transport2 and lambda bounds.
No branching or connectedness is assumed: at every sink p>1 the perturbation gives k>=eps*a>0.
The induction is the PMILU part of the original pivot proof, with existence/every-solution wording
made explicit for the future Lean statement. The lemma ends with `\lean{Proof/PivotRecurrence.lean}`.
It has no grid estimates and no RILU assertion; the old draft and Challenge remain read only.

**C49 — IE-25, Lemma 3.2 and Section 4 opening: grid and walk seam.**
Kept cell-interior openness, connected paths, and avoidance of grid sets of codimension at least two
in a separate paper lemma for d=2,3. The original planar-corner and spatial-edge/vertex arguments are
combined there; the interior ball ensures a nontrivial graph and positive row sums. Invoke Lemma 3.1
and the original factorization argument for M positive definite. No planar spectral estimate is inferred.
Section 4 sets eps=ch^2, uses the algebraic k, lambda, delta, and restates its identity as eq:transport3.
The displayed formula itself is MOVED verbatim, preserving every subsequent walk-proof reference.

**C50 — Both papers: MOVED proof blocks and section numbering (not changed reasoning).**
All 16 proof bodies after the old combined pivot lemma are MOVED byte for byte.
`split-check.py` checks their exact bytes against the unchanged baseline and records hashes/places.
The larger moved regions, including examples, statements and assembly paragraphs, are also checked:

| Baseline combined paper | Split paper | Treatment |
| --- | --- | --- |
| Section 3, forward-error definitions and Energy identity | IE-24, Section 3 after Lemma 3.2 | MOVED verbatim. |
| Sections 4--9, Mass through planar assembly | IE-24, Sections 4--9 | MOVED; two theorem-item references lose `(1)`. |
| Section 10, from "Define two forward transition matrices" to its end | IE-25, Section 4 | MOVED verbatim. |
| Sections 11--14, fixed wall through large Dirichlet energy | IE-25, Sections 5--8 | MOVED; final theorem-closing sentence names the spatial assertion. |

The only moved-proof environment header adjustment is the lower spectral bound's theorem-item reference.
No proof-body sentence in these regions is changed. The concluding spatial sentence no longer says
"completes both answers"; all inequalities, exponents, counting, walk bounds and parity observations stay.
The shared style is copied byte for byte; IE-24's bibliography data is copied byte for byte.
IE-25 retains those data and adds only the companion reference. The old combined figure remains untouched.

**C51 — IE-24, Section 10: planar open questions.**
Kept the qualification that the upper bound does not establish sharp growth on any particular domain.
Assigned sharp planar growth and its domain/ordering dependence here; retained the single transverse
sequence limitation and no assertion about spatial RILU. No theorem or proof conclusion is strengthened.

**C52 — IE-25, Section 9: spatial open questions.**
Kept the mesh-subsequence limitation and no optimality assertion for exponent 12/11.
Assigned different fixed perturbation scalings and spatial ordering dependence here.
The final sentence recalls the two transverse roles already used by the construction.
Planar sharpness is left to the companion paper, rather than repeated here.

**C53 — IE-25 paper, the "accompanying repository" link (Claude, 22 December).** Wording only. The repository was
renamed from `NLA-IE-25-pmilu-neumann-conditioning` to `NLA-IE-25-perturbed-milu-neumann-conditioning`, words
from the problem's title; the link's URL changes accordingly, and nothing else. IE-25 `preprint.tex` is now
`c9cc2cb0df09a26591efbca24b9ac8c5d9951afeb28f4d133575b1e751e5029f` (was `726f751e…`), its PDF `787acdf5c2bd6d117d38654bde5080b91388d1bd7deeef2febdcc578f8da17c9`, still 10 pages.

**C54 — both papers, the IE-24 repository's name (Claude, 22 December).** Wording only. The IE-24 repository was
renamed from `NLA-IE-24-rilu-neumann-conditioning` to `NLA-IE-24-rilu-smooth-domain-conditioning`: "smooth" is
the word that separates the question from the rectangle case already proved. Changed: the IE-24 paper's
"accompanying repository" link, and the URL of the IE-24 entry in the IE-25 paper's `refs.bib`; nothing else.
IE-24 `preprint.tex` is now `8dce84fa236f7ff66d304eeb87c0092f767fe45b78a57a8708c6798ae4b8df9b` (was `56248ca0…`), its PDF `51885f2853f3beaeeaec9f97574e0838987054ff29b8d3b3bc2d41f76d3dadff`,
13 pages. IE-25 `preprint.tex` is unchanged (`c9cc2cb0…`); its `refs.bib` is now `7f9ef94269a82e7398f86243b5dc44cf4ff31d5202c9dde0e609fe9d76c1592f`
and its PDF `4252abcb8c12d8cc8b9ad6845b6b9e0e2c4ee77ae961ae34e2dd1f314aa21770`, 10 pages.

**C55 — both papers: referee findings 6 and 8 (Claude, 22 December).** The AI disclosure replaces the placeholder in
both papers, in the form of the sibling papers (finding 6). IE-25 §2.2 takes the referee's proposed wording for the
Park et al. and Lee–Min credits (finding 8): "an $O(h^{-1})$ RILU bound on rectangles", and "the planar RILU
conjecture for smooth domains … for their MILU–ILU($r$), which is RILU (Definition 2.3, p. 120)". Wording only.
IE-24 `preprint.tex` `6363abb73d8d1481180bf8089f829c678105d8256e8ceb51a654517fe1793a35`, PDF `14d3f07ed469917f88703fbc05d235360853dae44326fa29d9a09287b1836f0d`, 13 pages.
IE-25 `preprint.tex` `4ac2e41df091fdaf93b9c1484fbe8483c72c66e37a6e13a409587eb54afb916c`, PDF `3ba20f8cb42b46f517f200675dbe090486ddbea45f9d7a8960eb9ac34aad96fa`, 10 pages.

**C56 — IE-25 paper, the IE-24 reference (Claude, 22 December).** Referee finding 9. The `planar` entry of
`refs.bib` now names the IE-24 paper at commit `2c04472` of its repository, linking that commit's
`paper/preprint.pdf` (SHA-256 `14d3f07e…`), so the cited Theorem 1.2 cannot change unseen. Wording only.
IE-25 `refs.bib` `a315e212745a3f521222626a827ac23f7a4a362b945e60f53d7b2a7e1f7dd8a9`; `preprint.tex` unchanged (`4ac2e41d…`);
PDF `9d385eb2f92e482f2c8636004952453fb14b7492b704584325822d4c31b86f3f`, 10 pages.

## Naming and style revision, 22 December 2026 (C57 onward)

Report-row identifiers below mean principle P, correction row R, counted within that principle.
For example P6.R9 is the ninth correction row in report Section 6 (the tail-lemma hypotheses).
Source-label inventory rows are inventories, not corrections. The report has 88 correction rows.
Applied 84: all 17 must-fix rows, 56 of 57 should-fix rows, and 11 of 14 judgment rows.
Declined 4, with individual reasons in C97. Two additional in-paper points in Other stumbles are fixed.
The report is input; replacements follow the author's rulings and each paper's existing voice.
Baseline sources are the report's 6363abb7... (IE-24) and 4ac2e41d... (IE-25).
Own arithmetic/scope checks are Codex checks, not a new independent referee verdict or Lean rerun.

**C57 — Both papers, titles and PDF metadata.**
Report: P1.R1, P1.R3.
Used the catalog titles and the author's exact running heads, without a title gloss.
The abbreviation expansions belong in the abstracts. This follows ruling 1 rather than the report's gloss proposal.

**C58 — Both papers, Section 1 headings.**
Report: P1.R2, P1.R4.
The headings now name RILU on smooth planar domains and perturbed MILU for Neumann problems.

**C59 — Both papers, method vocabulary and abbreviation expansion.**
Report: P3.R1, P3.R2, P3.R3.
Replaced every own-text PMILU with perturbed MILU, including formula labels and headings.
Each abstract expands relaxed incomplete LU (RILU) and modified incomplete LU (MILU) at first use.
Expanded SPD to symmetric positive definite. Each Section 2.2 keeps exactly one attributed quotation of
Park and coauthors' "MILU--ILU(r)" and Lee--Min's "PMILU", with Definition 2.3/page 120 and Definition 5/page 5.
The mathematical symbol labels and the protected bibliography are unchanged. LU follows the author's wording.

**C60 — IE-24, abstract: mesh threshold and positive spectrum.**
Report: P6.R1.
Stated a fixed bounded connected smooth planar domain, every fixed c>0, sufficiently small h, positive pivots,
and the interval [C^-1,C/h] for positive generalized eigenvalues, with C depending only on c and the domain.
The same statement covers perturbed MILU with eps=ch^2. Theorem 1.2 already states precisely this scope:
Section 4 proves the lower bound and Sections 5--9 the upper bound after reducing the mesh threshold.
The abstract's first sentence retains "condition-number" and names Byungjoon Lee and Chohong Min in full.

**C61 — IE-25, abstract: both dimensional conclusions.**
Report: P6.R2.
Made eps=ch^2 with every fixed c>0 common to both conclusions. Stated positive pivots on sufficiently fine grids,
the positive-spectrum convention, the fixed bounded connected smooth planar domain, and the fixed bounded
smooth convex spatial counterexample with h=m^-11 for all large integers m and C_c>0 independent of m.
Section 3 invokes companion Theorem 1.2 in the plane; Sections 5--8 give one domain independent of c and
energies at least c*m^20 and at most C_c*m^8. These yield the stated m^12=h^-12/11 bound, not an all-mesh law.
Both method expansions and the full Byungjoon Lee/Chohong Min credit occur in the abstract.

**C62 — Both papers, Question 1.1: notation at first use.**
Report: P8.R1, P8.R2.
Defined Omega, h, A, M and kappa_+ beside the question, retaining exactly the catalog's existential constants,
small-mesh range and, in IE-24, r<1. The ratio concerns largest and smallest positive generalized eigenvalues.
No mathematical condition is added or removed. The questions are labeled IE-24 and IE-25 after the credited openings.

**C63 — IE-25, Theorem 1.2: the common perturbation scale.**
Report: P6.R3.
Moved eps=ch^2 to the lead-in so it applies to both parts. Each part retains every fixed c>0;
the spatial domain is still chosen once, before c. Section 4 already sets eps=ch^2 for the entire spatial proof,
and Lemma 7.1 explicitly bounds its factor energy by C_c*m^8 at that scaling. All quantitative conclusions stay.

**C64 — Both papers, Section 1: question credit and prior result.**
Report: P9.R1, P9.R2.
Named Euntaek Lee and Byungjoon Lee in full at their first mentions, beginning with Byungjoon in the abstracts.
IE-24 locates Park's question on page 122, the restatement in Lee--Min Section 3/page 5, and their rectangle
Theorem 2/page 11. IE-25 locates the two-/three-dimensional question in Section 4/page 6 and places the catalog's
positive-pivot/lower-bound partial result beside it. The numbered Questions retain the catalog's precision.

**C65 — Both papers, Section 2.1: recurrence attribution.**
Report: P9.R3, P9.R4.
Gave Lee--Min Definitions 4 and 5 with Sections 3--4 and author-copy pages 4--5.
Distinguished Definition 5's planar display from the catalog's neighbor-sum recurrence in both dimensions.
The source's abbreviation is reserved for its one quotation in Section 2.2. Formulas and first-pivot exception stay.

**C66 — IE-24, Section 2.2: the two Park quantifiers.**
Report: P9.R5.
Quoted and attributed the source's mixture label, then distinguished page 122's "some moderate constant"
from page 123's "any constant" independent of h. Checked the local Park text at its printed pages 122--123.
The theorem's every-fixed-c result answers both readings; their historical difference is not erased.
Did not add the report's optional invertibility proposition: it is unnecessary to correct the question's quantifiers.
The mixture is described as modified and ordinary incomplete LU, in the author's vocabulary.

**C67 — IE-24, Section 2.2: Lee--Min history.**
Report: P9.R6.
Located the restatement after Definition 4 on page 5, rectangle Theorem 2 on page 11, and the perturbed MILU
question in Section 4/page 6. Quoted their label once with Definition 5/page 5.
These locators were checked against the local author copy; the journal citation remains unchanged.

**C68 — IE-25, Section 2.2: source labels and conjectures.**
Report: P9.R7.
Made the same source-label and some/any distinction as IE-24, and distinguished the planar Definition 5
from the conjecture in both dimensions. RILU was already expanded in the abstract, so it is not expanded again.
The paragraph names Euntaek Lee in full when Park and coauthors first enter this paper.

**C69 — Both papers, Section 2.2: range of the planar theorem.**
Report: P6.R4, P6.R5.
Replaced "every smooth domain" by each fixed bounded connected smooth planar domain, for every fixed c>0.
This repeats the precise hypotheses of IE-24 Theorem 1.2; it does not extend the theorem to another dimension.

**C70 — Both papers, Section 2.2: credit for catalog partial results.**
Report: P9.R8, P9.R9.
Identified the catalog's partial results as derived with artificial intelligence. The published sources retain
credit for the recurrences; the catalog is credited for the pivot-positivity/Poincare argument or slack transport identity.
Separated positivity for 0<r<1 or every eps>0 on fine grids from the spectral lower bound at parameter ch^2.
Checked both local catalog pages. The statements report that partial result rather than silently enlarging it.

**C71 — Both papers, Section 2 reading guides; IE-25 Section 3 heading.**
Report: P12.R1, P12.R2, P12.R3.
Printed the repository names, said no Lean knowledge is needed, and paired lean/Challenge.lean with
lean/Solution.lean. The pointers cover only Lemma 3.1 (two method declarations in IE-24).
Confirmed the two Solution files exist, without running or changing Lean. Theorem 1.2 and grid estimates
remain checked on paper. Matched the Section 3 heading "The pivot recurrence and its grid hypotheses".

**C72 — Both papers, face-weight sums and energy names.**
Report: P4.R1, P4.R2, P4.R7, P4.R8.
Named a_p "the sum of the face weights" and s_p "the sum of the forward face weights" in both settings.
The shallow outflow step and branching-probability discussion use that same a_p wording, replacing ambiguous row sum.
Named calA the energy of the Neumann matrix and calM the factor energy. The incoming/forward sums in the inflow
proof use the same face-weight vocabulary. Matrix row sums, where actually meant, retain that term.

**C73 — Both papers, Lemma 3.1 and its uses: one algebra vocabulary.**
Report: P4.R3, P4.R4, P4.R5.
Defined child, branch and sink at IE-24's first ordered-graph use. Named k the pivot slack, lambda the slack fraction,
and delta the source term; defined the indicator. Named eq:transport2 the slack transport identity in both papers.
IE-25 restates exactly that identity after substituting lambda=k/e. "For any solution" expresses the existing
universal conclusion; no hypothesis, recurrence, delta formula, positivity claim or lambda bound changes.
The first-pivot exception and both Lean tags remain. Display-by-display normalization checks Lemma 3.1's mathematics.

**C74 — IE-24, Section 6 and Lemma 6.1: slack fraction.**
Report: P4.R6.
Named the section's bound and lemma for lambda, the slack fraction, rather than the unscaled slack k.
The lead-in and all inequalities still concern lambda>=c_1*h at outflow.

**C75 — IE-24, proof idea and tangent-patch transition.**
Report: P6.R6, P6.R8.
Said forward edges go to the next diagonal level and the loss estimate compares transverse differences.
At tangency, stated the actual limitation: the outflow argument supplies no uniform order-h lower bound on lambda.
This no longer asserts that the pivot slack itself must be small. The proof uses the loss/difference estimate
in Section 8 instead of that unavailable outflow lower bound; its estimates and hypotheses are unchanged.

**C76 — IE-25, response, forcing and energy terminology.**
Report: P6.R7, P4.R9, P2.R2, P4.R10.
The page-one idea now says forcing produces a response with large energy of the Neumann matrix relative
to its factor energy. Section 7 names f as the forcing, one_F as the strip indicator and x as its response.
Lemma 7.1 is "Factor energy of the response". Section 8 uses "A large energy for the Neumann matrix"
in place of "Dirichlet energy", consistently with calA's name. The definitions and compared energies are unchanged.

**C77 — IE-25, Lemma 6.1: hypotheses of the tail bound.**
Report: P6.R9.
Added absolute increment bound 2 and nonnegative conditional mean, both used explicitly in its existing proof.
Stated net decrease at a fixed time and, separately, net increase at zero conditional mean, including stopped walks.
The chord/exponential-moment proof already assumes |Y|<=2 and conditional mean <=0 in the adverse direction,
then uses s=a/(32L) to obtain exp(-a^2/(64L)). All uses have increments +1 or -2, and the original drift assumptions.
This makes the necessary hypothesis explicit; it does not prove a simultaneous or two-sided event with that constant.

**C78 — IE-25, Lemma 6.3 and level-coordinate notation.**
Report: P2.R1, P8.R17.
Renamed the lemma "Strip probability at a fixed level" and made "each fixed integer level" explicit.
Defined U_r,V_r at their first use, and used U_{T_0},V_{T_0} in the statement instead of ambiguous U_0,V_0.
The proof now fixes j at its start. Its deterministic-start union over trials proves probability >=1/2
separately for each j; no event covering all levels at once is asserted. Starting ranges and all bounds stay.

**C79 — IE-25, Sections 6--7: containment and sign reversal.**
Report: P6.R10, P6.R11.
The strip lies in the stated U interval at T=2L; it does not fill that interval. The necessary lower margin
is eq:wallmargin, and lattice congruences still restrict its centers.
A shift V->V+2D reverses the sine, and reverses the forcing only if both points belong to F.
This is exactly what the sine formula and the strip indicator give. The later oscillation proof uses a V range
where the indicator restriction is automatic, so its conclusion is unchanged.

**C80 — IE-24, Section 10: limits of this proof.**
Report: P6.R12.
Said this proof leaves the growth rate and domain/ordering dependence undetermined, instead of a field-wide
claim that these questions remain open. The upper bound gives neither sharpness nor an ordering comparison.

**C81 — Both papers, page-one hand calculations.**
Report: P7.R1, P7.R2.
IE-24 describes the three-vertex branch in words before using weights: e1=1+1=2 and each later pivot is
1-[1+(1-r)]/2=r/2, giving 1/4 at r=1/2 and zero at r=0. The zero is an evaluation of the expression.
IE-25 retains its three-cell pivot calculation. M's row-sum example is moved to Section 3, after the source term
is defined, and cites Lemma 4.1: (0,2/2,1/2)=(0,1,1/2). This avoids an unexplained ones vector on page one and fits.

**C82 — Both papers, Section 2.1: chain recurrence and factor energy.**
Report: P7.R3, P7.R4.
Expanded e1=1, e2=2(1+eps)-1=1+2eps and e3=1+eps-1/(1+2eps)
=eps(3+2eps)/(1+2eps), without changing the formula or zero-perturbation observation.
Defined the all-ones vector and contrasted calA(1)=0 with calM(1)=0+1^2/2+1^2=3/2 at eps=1/2.
The factor formula gives (E+L_0^T)1=(0,1,1) and E=(1,2,1), so every number follows directly.

**C83 — IE-24, Section 3: branch slack arrays.**
Report: P7.R5.
Worked the page-one branch through Lemma 3.1: s=(2,0,0), e=(2,1/4,1/4), k=delta=(0,1/4,1/4),
lambda=(0,1,1). These are direct e-s and k/e calculations; the one incoming RILU source term is
(1/2)*1*(2-1)/2=1/4 at each sink. The existing perturbed-chain arrays follow as the other method's example.

**C84 — IE-24, Section 3: motivation and cell energy contributions.**
Report: P7.R6, P7.R7.
Motivated the energy decomposition by what the factor controls. Named calN the weighted mass and calE
the forward error energy. For the existing unit-weight children 1,3 and parent 2, the full interior cell
contributes 2*0^2=0 to calE and 4*2^2=16 to calN. The weighted mean is 2 as already calculated.

**C85 — IE-24, Section 4: mass, offset and interpolation.**
Report: P7.R9, P7.R10, P7.R11.
Motivated both the localization mass estimate and the mean-subtracted mass estimate before Lemma 4.2.
Illustrated Omega_{3h} by the unit disk at h=1/10: its radius is 1-3/10=7/10.
The bilinear interpolant of corner values 0,1,1,2 has center value (0+1+1+2)/4=1.
Expanded the square derivative integral as integral_0^1 ((1-t)a+tb)^2 dt=(a^2+ab+b^2)/3,
with t the fraction of square height. Integration gives coefficients 1/3,1/3,1/3 and the old estimate follows.
These are illustrations/substitutions in the existing proof, not extra mesh assumptions.

**C86 — IE-24, Section 5: localized array and inflow sum.**
Report: P7.R12, P7.R13.
Defined phi_p and X_p=phi_p*x_p, with 1/2*4=2. Used f_p(X) where the array changes.
For S's unit-weight children 1,3 and parent 3, the weighted mean is 2 and the parent contribution
is 2*3*(3-2)=6. This checks the new scalar S definition, not an energy claim about a different graph.

**C87 — IE-24, Section 7: thin-cell replacement example.**
Report: P7.R14.
Assigned X_p=5 and right neighbor value 2 in the existing thin-cell example. The proof shows that neighbor
is unchanged, so Y_p=2, Z_p=5-2=3 and F_p=2-2=0. This illustrates exactly the replacement already defined.

**C88 — IE-24, Section 8: branching index and loss numbers.**
Report: P7.R15, P7.R16.
For g(x)=x, the strict top-face test is 2i>t, hence j0=j1=1 and j2=2; equality still gives zero length.
For l=j, a=1/2 and z=(2,0,...), the first row is (1-a)*2=1 and the remaining rows vanish.
Thus R_t*z=(1,0,...) and D_t=2^2-1^2=4-1=3. The example lies in the stated parameter range.

**C89 — IE-25, Section 4: killed mass and motivation.**
Report: P7.R17, P7.R18.
Motivated locating killed source mass, bounding the factor energy and using M*1=delta for the lower endpoint.
For the chain at eps=1/2, k^2/e=(0^2/1,1^2/2,1^2/1)=(0,1/2,1).
The sum is 3/2=0+1+1/2, equal to the existing source-term sum. No transport probability is changed.

**C90 — IE-25, Sections 5--6: coordinates, scales and drift.**
Report: P7.R19, P7.R20, P7.R21.
Expanded the coordinate determinant along its first row as 2+2+2=6.
At m=2 the powers give (H,L,W,B,D)=(2048,1024,512,64,32); this is explicitly only a definition example,
not evidence for the large-m estimates. The powers remain (11,10,9,6,5).
If w2=0 in the wall patch, the two available directions each have Delta U=1, so the drift is 1.
This follows from the existing increments and w1=w3>0, not a new geometric assertion.

**C91 — IE-25, Section 7: finite inverse and sine average.**
Report: P7.R23, P7.R24.
Wrote Q^N=0 and (I-Q)^-1=I+Q+...+Q^(N-1) for N vertices, from its already stated strict upper triangularity.
Kept N as the vertex count rather than introducing another name. This explains the walk interpretation.
Expanded the fair-sign sine average as [sin(theta*(V+1))+sin(theta*(V-1))]/2=sin(theta*V)*cos(theta)
before the existing independent-sign product. The forcing and response are unchanged.

**C92 — IE-25, Section 8: lattice example.**
Report: P7.R25.
For the congruences alone, (T,U,V)=(0,3,1) gives (n1,n2,n3)=((1+1)/2,-1,(1-1)/2)=(1,-1,0).
The point (0,3,0) fails parity. This is explicitly a lattice example, not a starting point in the asymptotic strip.

**C93 — Both figures: first-use symbols and keys.**
Report: P8.R3.
IE-25 uses level, height and strip instead of T,U,F before their definitions, and points the strip label
to the colored strip. Both captions explain the formerly unkeyed marks: IE-24's arrow/dots mean diagonal
direction/tangency; IE-25's box contains starts. Its second transverse oscillation is described in words.
This also answers the report's other-stumbles figure-key point. The figures remain schematic.

**C94 — IE-24, later notation.**
Report: P8.R4, P8.R5, P8.R6, P8.R7, P8.R8, P8.R9, P8.R10, P8.R11, P8.R12.
Placed p>1 before both recurrence rows, rather than after only the second; defined distance to the boundary
before the depth bound, f_p(x) with a stated suppressed-argument convention, and v_+=max(v,0).
Named the minimizing b and the existing mass constant C_Omega. Declared beta,gamma>0 at the barrier definition,
and distinguished coordinate vector e_i from the pivot e_i. Defined right/top weights w_R,w_T at the variance.
Replaced the shorthand sqrt(NM) in assembly by sqrt(calN(X)*calM(X)), with the same scalar inequality.
No mathematical hypothesis or estimate changes; the qualifier and all bounds are the original ones.

**C95 — IE-25, later notation.**
Report: P8.R13, P8.R14, P8.R15, P8.R16, P8.R18.
Defined a sink by s_p=0 when Q's zero-row convention first appears. Defined probability and expectation
for the Q walk from q. Linked u=t^2 to U=b(T)=T^2/H, with b(0)=0 and b(L)=L^2/H=W.
Named log(cosh(x)) and x^2/2 as the antiderivatives that vanish at zero in the tail proof.
Distinguished coordinate vectors e_i in the final full-weight paths. These clarify existing quantities.

**C96 — IE-24, lower spectral bound: exact Rayleigh statement.**
Report: other in-paper points / page-fit ruling.
Answered the report's other-stumbles IE-24:418--421 point. Stated that lambda_min,+ is the minimum
of calA(x)/calM(x) over nonzero x with x^T*M*1=0, instead of identifying the finite eigenvalue set
with a whole range of Rayleigh quotients. The existing symmetric conjugation y=M^(1/2)x and positive
M give this minimum principle. The resulting lower bound and every subsequent use are unchanged.

**C97 — Declined review rows, with reasons.**
Report: P3.R4, P7.R8, P7.R22, P12.R4.
P3.R4: disclosure-heading change is expressly reserved for the author by ruling 7.
P7.R8: omit the optional K=1, alpha/J pair; the path proof already gives explicit general inequalities for both.
P7.R22: omit the optional T=0 box-membership example; the defining level ranges make this membership immediate.
P12.R4: disclosure wording/order is expressly reserved for the author by ruling 7.
The titles use no gloss, and source labels remain quoted once, as the author's rulings require; these are
applied rows with author-directed wording, not declined title/terminology corrections.

**C98 — Both papers, layout and protected parts.**
Report: other in-paper points / page-fit ruling.
Kept all theorem/lemma labels, order and numbers, both styles, both bibliographies, and the full AI disclosure
heading/text byte for byte. In particular the pinned planar entry in IE-25 is untouched for the author's update.
Page-one spacing after maketitle is -12pt in IE-24 and -24pt in IE-25. IE-25's schematic vertical unit is
0.14cm instead of 0.17cm; its word-label pointer ends at (2.5,6.6), inside the unchanged colored strip.
Both Lemma 3.1 statements use 6pt display gaps (0pt above and 3pt below short displays), locally,
so the Lean pointer stays with the displayed conclusion rather than alone on the next page.
IE-24 separates its idea paragraph from the planar-IE-25 sentence. The historical method tags lengthen text
but do not change formulas. Both first pages retain the theorem, idea, keyed figure and hand calculation.
No repository, checker, README, YAML, earlier progress record, snapshot or proof file is edited.


**C99 — both abstracts, the perturbed MILU gloss (Claude, 22 December).** After C60–C61, "perturbed modified
incomplete LU (MILU)" read as if MILU abbreviated the whole phrase. IE-24 now reads "the perturbed modified incomplete
LU preconditioner (perturbed MILU)", and IE-25 opens "For the perturbed modified incomplete LU preconditioner
(perturbed MILU)", so the gloss names the term the papers use. Wording only.

**C100 — both papers, the AI disclosure (Claude, 22 December).** This replaces C55's version, following the author's
choice and the principles review (rows P12.R4, P3.R4, declined by the writer under ruling 7): "GPT 6.3 Astra
constructs the proof. Claude Opus 5.5 checks the proof line by line in a combined preprint, then its split into this
paper and its companion, and their revision. GPT 6.1 Sol writes this paper and formalizes its pivot lemma in Lean."
The last two sentences are unchanged. The checking sentence holds only once the referee's third addendum covers the
revision. Heading unchanged.

**C101 — IE-25 paper, the reference to the revised IE-24 (Claude, 22 December).** The `planar` entry of `refs.bib`
now carries IE-24's catalog title and pins the revised paper by the SHA-256 of its PDF (`fa2a659d…`, built after
C99–C100). It links the repository for now; once IE-24 is committed, the link becomes that commit's
`paper/preprint.pdf`, with no change to the hash or the title. Theorem 1.2 of IE-24 is still the cited theorem.
Hashes: IE-24 tex `074ef085ca8af44ec7783fe46413e036904a5a6ec4c3778be95baeaeca2d3be6`, PDF
`fa2a659d0885e0aa294cc050820ccad767f64f7af7c45e1752f6dc38f6bcd242`, 14 pages; IE-25 tex
`fb4284883cc2641c2407a61d2e248de8948787b84b2ca320d74fc71d048b3c62`, `refs.bib`
`fbb3ade0a3b946d426cb8f03850b586a6da389da92ea61f01e2c531dcc81d810`, PDF
`879e6c75b795c9b78180168919ffaf0fe223f19c0c9c25f0f7e28f53e3606e4f`, 11 pages. Both build with no warnings or bad
boxes; both first pages fit.

**C102 — both papers, the referee's wording findings 10–17 (Claude, 22 December).** Applied from the third addendum
of `ie2425-referee/2026-12-21-ai-referee.md`, each quotation first checked against the source. Wording only; no
statement or proof changes.
- F10 (one name for h): "grid width" throughout. IE-24's abstract reads "RILU on the lexicographically ordered
  cut-cell Neumann matrix has positive pivots for all sufficiently small grid widths $h$ when its mixing ratio is
  $r=ch^2$" (C60 had made the grid, not the matrix, the thing with pivots). Beyond the three lines the referee
  listed, the same second name is removed where it remained: "the theorem's mesh threshold" becomes "the theorem's
  threshold for $h$" (IE-24 §2.3, IE-25 §2.3), "On these meshes" becomes "On these grids" (IE-24 §3), and "a mesh
  subsequence" becomes "a subsequence of grid widths" (IE-25 §9). No "mesh" remains in either paper.
- F11: IE-25 §4, "the killed source mass" becomes "the killed mass".
- F12: IE-24 §3 restores the sentence C83 dropped, keeping the array names: "Use the pivot slack $k$, the slack
  fraction $\lambda$ and the source term $\delta$ from Lemma 3.1." The chain example now names its method
  (perturbed MILU).
- F13: both papers, "\texttt{lean/Solution.lean} proves it from \texttt{lean/Proof/PivotRecurrence.lean}."
- F14: IE-24 §4, the second of two consecutive "Thus" becomes "Hence".
- F15: IE-24 §2.1, "Lee and Min give these recurrences, in the plane, in Definitions 4 and 5" (both are written on
  planar indices (i, j), checked in the authors' copy, pp. 4–5). IE-25's citation already says "planar"; unchanged.
- F16: IE-25 §3 computes the row sums instead of citing a lemma one section ahead: "Directly,
  $M\one=(E+L_0)E^{-1}(E+L_0^T)\one=(E+L_0)\lambda=(0,2\cdot\frac12,1-\frac12)=\delta$; Lemma 4.1 shows
  $M\one=\delta$ in general." This uses $(E+L_0^T)\one=e-s=k$ (C102, F17) and $\lambda=k/e$.
- F17: both papers §2.1: "$\calA(\one)=0$, while $(E+L_0^T)\one$ has entries $e_p-s_p=(0,1,1)$, so formula (2.2)
  gives $\calM(\one)=0+1^2/2+1^2=3/2$: the factor does not vanish on constants."

**C103 — record: five writer edits the log did not name (Claude, 22 December).** The referee's third addendum found
these in C57–C98's diff; all wording, recorded here so the log names every change: IE-24 §3 deleted "Use
$k,\lambda,\delta$ from Lemma 3.1." (restored by C102); IE-24's abstract dropped "At inflow and outflow the estimates
are local" (the idea paragraph keeps it); IE-25's abstract dropped its closing sentence on the wall and the
oscillation (the idea paragraph keeps it); IE-24 §1 shortened "catalog problem IE-25" to "IE-25"; IE-25 §2.2 moved
the catalog paragraph after the Hwang paragraph.

**C104 — IE-25 `refs.bib`, re-pinned to the rebuilt IE-24 (Claude, 22 December).** C102 changes IE-24's PDF, so the
`planar` entry now gives its SHA-256 prefix `d3de966ac2f9a02f`; the 16-digit prefix is kept (a 64-digit string
cannot break in the reference list). Hashes: IE-24 tex `f47990abf80fbb7bb18f04b0bc0e5a7d422a846e175b1fe55da0a4e4785d7eb8`,
PDF `d3de966ac2f9a02f248e7136d63444eac14e7b4cfb055edd12c97eb7fa2ae293`, 14 pages; IE-25 tex
`a4fe366b7d4273e335ea1d1645efe9e6a859cda2e9ab12c27959fbfca4965628`, `refs.bib`
`831d6c53ca803bafc0f3fa0392fea512bc26ca7ccb13711d6186427e52a4dc2d`, PDF
`56b8e288601e0c3ebf2d6bd4314db97a8681c066a51fa5dfbc8dda4e0e5de42b`, 11 pages. Both build with no warnings or bad
boxes; both first pages fit (rendered and viewed).
