# Paper

*RILU conditioning for the Neumann problem on smooth planar domains*

A preprint dated 22 December 2026, not peer reviewed: [preprint.pdf](preprint.pdf), 14 pages.
[BLUEPRINT.md](../BLUEPRINT.md) maps each step to its Lean file.

## Highlights

- **The question.** Does relaxed incomplete LU (RILU) with mixing ratio r = ch² keep the condition number of the
  singular Neumann cut-cell matrix at O(h⁻¹) on every smooth planar domain, as Park, Kim, Jung, Euntaek Lee and
  Chohong Min asked? Section 1 states it with the answer, yes, for perturbed MILU too; Section 2 says what was known:
  positive pivots, the lower bound, and rectangles.
- **The idea.** Section 3 rewrites the pivot recurrence as slack carried forward along the grid, the one step also
  proved in Lean; Sections 5 to 8 bound the largest eigenvalue near the boundary, where the normal decides whether
  slack flows in, flows out, or the boundary is tangent to a grid diagonal.
- **Left open.** Section 10: whether the order h⁻¹ is attained on a given domain, and how the growth depends on the
  domain and the ordering.

## Contents

- **1** The RILU question on smooth planar domains
- **2** The matrices, earlier bounds, and scope
- **3** The pivot recurrence and its grid hypotheses
- **4** Mass, interpolation, and the lower spectral bound
- **5** Localizing the upper bound
- **6** Outflow: a bound on the slack fraction
- **7** Tangency: removing thin cells
- **8** A difference estimate across grid diagonals
- **9** Assembling the planar estimate
- **10** What the proof leaves open
- AI disclosure

## Files

| File | What it is |
|---|---|
| [preprint.pdf](preprint.pdf) | the paper, 14 pages |
| [preprint.tex](preprint.tex) | its source, SHA-256 `f47990ab…` |
| [refs.bib](refs.bib) | the references |
| [style.sty](style.sty) | the style shared by papers made from the template |
| [figures/idea.tex](figures/idea.tex) | a figure's source |

Build the PDF here with `latexmk -pdf preprint.tex`.

## Checks

Who checked this paper, what each audit read, and what changed since: [reviews/](../reviews/README.md).
