# math

A template for publishing one mathematical result per repository.

Every repository made from it holds the result twice:

    paper/   the proof written for people, as a PDF
    lean/    the same proof written for Lean, checked by machine

The two halves share names. Each lemma in the paper is proved in a Lean file of the same name:
Lemma "Example lemma" lives in `lean/Proof/ExampleLemma.lean`. `BLUEPRINT.md` lists every pair.

The placeholder result is 1 + 1 = 2 in the real numbers, carried through the whole pipeline: a
statement, a lemma, a proof, a two-page paper and the checks Palomar runs. If 1 + 1 = 2 gets
through, the pipeline works.

## Main results

- `Result.main_theorem`, stated in [lean/Challenge.lean](lean/Challenge.lean): 1 + 1 = 2 in ℝ.

In a result repository, list each theorem by its Lean name, with its statement in words.

## What is here

    README.md              the front page: the theorem, its status, how to check it
    BLUEPRINT.md           the proof route: each paper lemma, its Lean file, its status
    comparator.json        tells Palomar which theorem to check and which axioms are allowed
    formalization.yaml     authors, sources and AI use, in the formalization.yaml format
    lean-toolchain         the Lean version: v4.37.0-rc1
    lakefile.toml          the Lean build: three libraries, all read from lean/
    lake-manifest.json     the exact Mathlib commit: 31ce06ea
    .github/workflows/
      build.yml            builds the Lean proof and checks the boundary on every push
      palomar-preflight.yml  runs Palomar's own checks on demand; advisory, not a submission
    scripts/
      check_boundary.py    checks the boundary rules below and the axioms
      negative_control.sh  changes the statement and requires Comparator to reject it
      negative-control.json  the change it makes (here 1 + 1 = 2 becomes 1 + 1 = 3)
      run_comparator.sh    runs Lean's Comparator
    paper/
      README.md            how we write the paper; read it first
      paper.tex            the paper; paper.pdf is built from it and committed
      style.sty            the shared look
      refs.bib             references
      figures/             pictures, drawn in TikZ
    reviews/               independent audits of the written proof; README.md says what each records
    lean/
      Challenge.lean       the statement alone, ending in `sorry`
      Solution.lean        the same statement, proved from the library
      Proof.lean           imports the whole library
      Proof/               one file per paper lemma, plus Main.lean, which assembles them

## Trust boundary

`lean/Challenge.lean` is the only Lean file a reader has to trust: it says what is proved.
Everything else is checked by machine. So the Challenge keeps three rules:

- it imports only Mathlib;
- it defines inline every term it uses;
- it has exactly one `sorry` for each theorem in `comparator.json`.

`lean/Solution.lean` repeats the Challenge word for word and proves each theorem from the library
in `lean/Proof/`, using only Lean's three standard axioms: `propext`, `Quot.sound` and
`Classical.choice`.

## Build and verify

    lake exe cache get                     # Mathlib's prebuilt files
    lake build                             # the statement, the library and the Solution
    python3 scripts/check_boundary.py      # the boundary rules and the axioms
    bash scripts/negative_control.sh       # the check is not vacuous (below)
    cd paper && latexmk -pdf paper.tex     # the PDF; by-products are git-ignored

A pass means little if the checker would pass anything. The negative control changes the
statement and requires Comparator to reject it. Comparator sandboxes the build with bubblewrap,
which exists only on Linux; on a trusted checkout elsewhere, run
`LOCAL=1 bash scripts/negative_control.sh`.

## Verification

Each check on record, with its revision and date.

| Revision | Toolchain | Build | Boundary check | Negative control | Date |
|---|---|---|---|---|---|
| template before its first commit | v4.37.0-rc1 | 5 modules, 3.0 s | passed; axioms `Classical.choice`, `Quot.sound`, `propext` | baseline accepted; 1 + 1 = 3 rejected, 16 s | 2026-12-12 |

## Novelty and audience

In a result repository: what was searched and found, who has examined the proof, what AI did, and
who the result is for.

## Starting a new result

Name the repository `<catalog>-<ID>-<2 to 4 words from the problem's title>`: name the question,
not the answer, so the name stays right for a proof, a disproof or a partial result. Clone the
template instead of using GitHub's "Use this template" button, so that later fixes to the
template can still be pulled in:

    git clone git@github.com:savarin/math.git NLA-SP-01-subspace-rotation-threshold
    cd NLA-SP-01-subspace-rotation-threshold
    git remote rename origin template
    git remote add origin git@github.com:savarin/NLA-SP-01-subspace-rotation-threshold.git
    git push -u origin main
    # later: git pull template main

Nothing in the tree needs renaming. Replace the text: this README, the paper, the statement in
`lean/Challenge.lean` (and the namespace `Result`), the lemma files in `lean/Proof/`,
`BLUEPRINT.md`, `comparator.json`, `formalization.yaml` and `scripts/negative-control.json`.

## License

Apache-2.0; see [LICENSE](LICENSE).
