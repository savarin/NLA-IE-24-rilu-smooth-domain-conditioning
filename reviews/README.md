# Reviews

Audits of the written proof in `paper/`. Catalogs and registries ask who checked the argument;
this folder is the answer.

One file per audit, named `<yyyy-mm-dd>-ai-<kind>[-<n>].md` after what was checked, not the tool that
ran it (`2026-12-13-ai-reader-test-1.md`). The kinds: `referee` (the written proof, line by line),
`mathematics-check` (every derivation of the paper), `reader-test` (a fresh reader of the paper),
`statement-review` (the Lean statement against the problem), `lean-review` (the Lean proof's structure)
and `records-audit` (the public records). A human audit uses `human` in place of `ai`. Anything else an
audit produced or read, such as parts, input lists or scripts, goes in a folder of the same name beside
it, `2026-12-13-ai-reader-test-1/`. Each audit says, in this order:

1. **Verdict**, in one line: correct, correct after fixes, or gap found.
2. **What was read**: the file, its revision and its SHA-256. If that revision is not a commit of
   this repository, keep a byte-for-byte copy in `revisions/`, so anyone can check the hash. A cited
   file that is someone else's is linked at a fixed commit instead; one that is lost, or must not be
   published, says so with its reason. Both go in a `| SHA-256 | File | Where |` table under
   `## Cited files kept elsewhere`, after this folder's other sections.
3. **Who**: the reviewer as the subject, by model or name ("GPT 6.1 Sol read…"), and whether they
   took any part in writing the text they checked.
4. **What was checked**, step by step, and how: by hand, numerically, or in Lean.
5. **What was not checked**, said plainly.

After the audits, list what changed in the paper since the last one, so that no audit is credited
with text it never read. A record kept in `revisions/` beside the copies, such as the author's notes on
what changed between readings or the list of files a reader was given, is listed under
`## Records kept with the revisions`, one line each: `` - `revisions/<file>`: what it is ``.

An example verdict line:

> Correct. Read `paper/preprint.tex` at `1b4fde1` (SHA-256 `3f2a…`); every step re-derived by hand;
> the remark in Section 3 not checked.
