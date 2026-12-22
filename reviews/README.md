# Reviews

Audits of the written proof in `paper/`. Catalogs and registries ask who checked the argument;
this folder is the answer. Each file name gives the date, AI or human, and the kind of check:
`2026-12-13-ai-reader-test-1.md`.

## Audits in this folder

| Audit | Read | Verdict |
|---|---|---|
| [Referee](2026-12-21-ai-referee.md), 12-21 and 12-22 | the combined IE-24/IE-25 preprint (`61797a9b…`, then its revision `487b0a74…`), its split into this paper (`8dce84fa…`) and the IE-25 paper (`c9cc2cb0…`), both catalog questions, and `lean/Challenge.lean` at `8964bbb`; then the revision of both papers before publication (this paper `074ef085…`) and the edits after it (`f47990ab…`, this paper as it stands) | correct: the planar theorem, the theorem against IE-24, the pivot recurrence lemma and its Lean statement; citations correct after fixes; the revision correct, its wording findings applied and re-read |

Until 22 December this paper and the IE-25 paper were one preprint, so one report covers both; its verdicts on the
spatial counterexample concern the companion repository. Claude Opus 5.5, which took no part in writing the papers or
the Lean, read the combined preprint line by line on 21 December and wrote its verdicts before opening the author's log;
it read no other review. It re-derived every load-bearing step by hand and found no error or gap. Its findings were all
wording: who first posed the planar RILU conjecture, source locators, and two phrasings. On 22 December it re-checked
the revision that fixed them, and then the split, comparing the moved text with the reviewed preprint by its own script.
It checked that this paper's pivot recurrence lemma, with the grid lemma beside it, gives everything the combined
preprint's pivot lemma gave, and that `lean/Challenge.lean` states the lemma, no weaker. Then it checked the revision of
both papers made before publication, after a review of their naming and style: every changed line, every new number in
exact arithmetic by its own script, the credits against the sources, and Lemma 3.1 against `lean/Challenge.lean`, which
states the same thing, no weaker and no stronger (this corrects its earlier "if anything stronger"). It found eight
wording items; once they were applied, it read those edits too and found nothing wrong. Its scripts and their outputs
are in [2026-12-21-ai-referee/](2026-12-21-ai-referee/); the numerical runs, which include RILU on a disk and an ellipse
down to h = 1/2048, are supporting evidence only. No human has reviewed the proof.

Every revision it read is kept byte for byte in [revisions/](revisions/): the first revision at the top level, the
second in `fixes-1/`, the two split papers in `split-1/`, with the author's frozen sources in `split-1/frozen/`, the
revision before publication in `revision-1/`, and the edits after it in `revision-2/`. Files identical to ones now in
`paper/` are left out: the first revision's `refs.bib`; the split's `refs.bib` and `style.sty` of this paper;
`revision-1/`'s `refs.bib`, `style.sty` and figure of this paper; all of `revision-2/`'s copy of this paper; and every
copy of the IE-25 paper's `style.sty`, which is this paper's. The split's figure of this paper is the one `paper/` held
until the revision, at commit `0d18e17`. The report's first table names the first revision by the paths it had when read
(`paper/preprint.tex` and so on); the copies are those files. `IE-24.tex` and `IE-25.tex` are the earlier proofs the
preprint was written from, by GPT 6.3 Astra; the report notes that the files themselves do not name their writer. The
author's logs (`changes.md` in each folder) name the folders they were written in: `second-pass/proofs/` held those two
proofs, `../ie2425-sources/` held the Lee–Min authors' copy listed below, `ie2425-paper/` held the papers while they
were revised, and `ie2425-referee/` holds the report, here `2026-12-21-ai-referee.md`. Entries C57–C98 cite rows
(`P3.R4` and so on) of the naming and style review and follow the author's rulings on it; both are working notes and are
not kept here. The logs call their writer "Codex (GPT-6)"; it is GPT 6.1 Sol. The report and every kept file are
unchanged.

## What changed since the last audit

The referee last read this paper as it stands: `paper/preprint.tex` `f47990ab…`, with `paper/preprint.pdf`
`d3de966a…`. Nothing in `paper/` has changed since.

## Records kept with the revisions

- `revisions/fixes-1/sha256.json`: the author's SHA-256 list of the files of the second revision.
- `revisions/revision-1/progress-4.md`: the writer's summary of the revision before publication, which the referee
  read in full.

## Cited files kept elsewhere

| SHA-256 | File | Where |
|---|---|---|
| `399fa7aa3d510b2ca9a090302a749eb836e54db40ebc9ed6fa652cdcfb4f07b6` | IE-24 `README.md`, the catalog question | [OpenProblemsInNLA at `2276c87c`](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/2276c87c04c85b6ecf18a35b2acc8a8a99266e57/linear-systems-and-elimination/IE-24/README.md) |
| `f75eb637b2e1519233a7745086622db7bffca8dd77c2c369898b57d827b61e8f` | IE-25 `README.md`, the catalog question | [OpenProblemsInNLA at `2276c87c`](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/2276c87c04c85b6ecf18a35b2acc8a8a99266e57/linear-systems-and-elimination/IE-25/README.md) |
| `a1959868a97e717d68882128349d1b387bafe2e8dc778b4fd88bf1a0d4bdcf18` | Park, Kim, Jung, Lee and Min (2018), the publisher's PDF, and its text extraction (`81f2e947…`) | not published: the publisher's copyright; [doi:10.1016/j.jcp.2017.11.028](https://doi.org/10.1016/j.jcp.2017.11.028) |
| `668bd8fc8f1261670ffc40aa819aa36247ad351c18128919a40e552e486fbe44` | Hwang, Park, Lee, Hahn and Kang, arXiv:2501.00245v1, and its text extraction (`0cb23155…`) | not published: arXiv's licence does not allow it; [arXiv:2501.00245v1](https://arxiv.org/abs/2501.00245v1) |
| `0d95aa92e488ec649bb2d3256150f397b17c84e0b4c8e3d9570fe75caf8e6b1e` | Lee and Min (2021), the authors' copy | not published: the authors' copy; [doi:10.1016/j.jcp.2021.110189](https://doi.org/10.1016/j.jcp.2021.110189) |
