# Reviews

Independent audits of the written proof in `paper/`. Catalogs and registries ask who checked the
argument; this folder is the answer.

One file per audit, named `<yyyy-mm-dd>-<reviewer>.md`. Each says, in this order:

1. **Verdict**, in one line: correct, correct after fixes, or gap found.
2. **What was read**: the file, its revision and its SHA-256.
3. **Who**: the reviewer, and that they took no part in writing the proof.
4. **What was checked**, step by step, and how: by hand, numerically, or in Lean.
5. **What was not checked**, said plainly.

An example verdict line:

> Correct. Read `paper/paper.tex` at `1b4fde1` (SHA-256 `3f2a…`); every step re-derived by hand;
> the remark in Section 3 not checked.
