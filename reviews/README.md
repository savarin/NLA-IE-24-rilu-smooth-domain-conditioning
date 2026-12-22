# Reviews

Audits of the written proof in `paper/`. Catalogs and registries ask who checked the argument;
this folder is the answer. Each file name gives the date, AI or human, and the kind of check:
`2026-12-13-ai-reader-test-1.md`.

## Audits in this folder

| Audit | Read | Verdict |
|---|---|---|
| [Referee](2026-12-21-ai-referee.md), 12-21 and 12-22 | the combined IE-24/IE-25 preprint (`61797a9b…`, then its revision `487b0a74…`), its split into this paper (`8dce84fa…`) and the IE-25 paper (`c9cc2cb0…`), both catalog questions, and `lean/Challenge.lean` at `8964bbb` | correct: the planar theorem, the theorem against IE-24, the pivot recurrence lemma and its Lean statement; citations correct after fixes |

Until 22 December this paper and the IE-25 paper were one preprint, so one report covers both; its verdicts on the
spatial counterexample concern the companion repository. Claude Opus 5.5, which took no part in writing the papers
or the Lean, read the combined preprint line by line on 21 December and wrote its verdicts before opening the
author's log; it read no other review. It re-derived every load-bearing step by hand and found no error or gap. Its
findings were all wording: who first posed the planar RILU conjecture, source locators, and two phrasings. On 22
December it re-checked the revision that fixed them, and then the split, comparing the moved text with the reviewed
preprint by its own script. It checked that this paper's pivot recurrence lemma, with the grid lemma beside it, gives
everything the combined preprint's pivot lemma gave, and that `lean/Challenge.lean` states the lemma, no weaker. Its
scripts and their outputs are in [2026-12-21-ai-referee/](2026-12-21-ai-referee/); the numerical runs, which include
RILU on a disk and an ellipse down to h = 1/2048, are supporting evidence only. No human has reviewed the proof.

Every revision it read is kept byte for byte in [revisions/](revisions/): the first revision at the top level,
the second in `fixes-1/`, and the two split papers in `split-1/`, with the author's frozen sources in
`split-1/frozen/`. The report's first table names the first revision by the paths it had when read
(`paper/preprint.tex` and so on); the copies are those files. `IE-24.tex` and `IE-25.tex` are the earlier proofs the
preprint was written from, by GPT 6.3 Astra; the report notes that the files themselves do not name their writer. The author's
logs (`changes.md` in each folder) name the folders they were written in: `second-pass/proofs/` held those two
proofs, and `../ie2425-sources/` held the Lee–Min authors' copy listed below. The logs call their writer "Codex
(GPT-6)"; it is GPT 6.1 Sol. The report and every kept file are unchanged.

## What changed since the last audit

The referee last read `8dce84fa…`. Since then the AI disclosure section replaces the placeholder that ended the
source, before the references. Nothing else in the paper, `paper/refs.bib`, `paper/style.sty` or
`paper/figures/idea.tex` has changed.

## Records kept with the revisions

- `revisions/fixes-1/sha256.json`: the author's SHA-256 list of the files of the second revision.

## Cited files kept elsewhere

| SHA-256 | File | Where |
|---|---|---|
| `399fa7aa3d510b2ca9a090302a749eb836e54db40ebc9ed6fa652cdcfb4f07b6` | IE-24 `README.md`, the catalog question | [OpenProblemsInNLA at `2276c87c`](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/2276c87c04c85b6ecf18a35b2acc8a8a99266e57/linear-systems-and-elimination/IE-24/README.md) |
| `f75eb637b2e1519233a7745086622db7bffca8dd77c2c369898b57d827b61e8f` | IE-25 `README.md`, the catalog question | [OpenProblemsInNLA at `2276c87c`](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/2276c87c04c85b6ecf18a35b2acc8a8a99266e57/linear-systems-and-elimination/IE-25/README.md) |
| `a1959868a97e717d68882128349d1b387bafe2e8dc778b4fd88bf1a0d4bdcf18` | Park, Kim, Jung, Lee and Min (2018), the publisher's PDF | not published: the publisher's copyright; [doi:10.1016/j.jcp.2017.11.028](https://doi.org/10.1016/j.jcp.2017.11.028) |
| `81f2e94732fb2c860e83b8d4b89634c3403bda4d8c0d7396ce1542b4d17fd773` | the same, as extracted text | not published: the publisher's copyright |
| `668bd8fc8f1261670ffc40aa819aa36247ad351c18128919a40e552e486fbe44` | Hwang, Park, Lee, Hahn and Kang, arXiv:2501.00245v1 | not published: arXiv's licence does not allow it; [arXiv:2501.00245v1](https://arxiv.org/abs/2501.00245v1) |
| `0cb23155ba331486cb5f97907bc4f0a1f1009313d45c1252864452065ada5d9f` | the same, as extracted text | not published: arXiv's licence does not allow it |
| `0d95aa92e488ec649bb2d3256150f397b17c84e0b4c8e3d9570fe75caf8e6b1e` | Lee and Min (2021), the authors' copy | not published: the authors' copy; [doi:10.1016/j.jcp.2021.110189](https://doi.org/10.1016/j.jcp.2021.110189) |
