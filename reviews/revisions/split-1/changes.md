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
