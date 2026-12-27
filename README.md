# Large Cardinal Research Notes

[中文首页](README.zh-CN.md) · [Companion repository](https://github.com/hzyhhzy/large-cardinal-research)

Working notes on large cardinals, elementary embeddings and determinacy. Each batch includes proposed proofs, counterexamples, and explanations of where particular approaches failed. Start with the guide for a date to find the latest version of an argument.

## Archive

| Start date (UTC) | Research questions | Contents |
| --- | --- | --- |
| [2026-12-26](2026-12-26/README.md) · [中文](2026-12-26/README.zh-CN.md) | What survives iteration of an elementary embedding? How much choice is needed to combine individual witnesses? Which stronger embedding principles survive the known obstructions? | 958 notes in total, including 12 series and a separate comparison of Power Set axioms. One finite verification program. |
| [2026-12-25](2026-12-25/README.md) · [中文](2026-12-25/README.zh-CN.md) | What changes when embeddings are required only on rank segments, or when the background theory has fewer power sets? | 410 Markdown files, including guides, drafts and withdrawn arguments, plus 96 Python files. |

Dates mark the start of each research batch. Individual notes may be later. The texts retain their original English or Chinese, and numbering starts afresh in each series.

## Where to start

- **Rank Berkeley.** [Weakly Mahlo cardinals above a rank Berkeley cardinal](2026-12-25/Rank-Berkeley-Mahlo.md) gives the reflection argument. [Finite approximations](2026-12-26/rank-forks/65-tree-of-approximations.md) examines why extensions at every finite stage need not combine into one extension.
- **I0 and choice.** [The intersection of the finite expansions](2026-12-26/main/22-intersection.md) and [the threshold for choice](2026-12-26/iterations/69-choice-threshold.md) study what remains in an intersection of models.
- **Determinacy.** [The Solovay measure](2026-12-26/determinacy/145-rank-without-dc.md) studies the order type of a quotient under real determinacy without assuming full dependent choice.
- **Stronger hypotheses.** [Iterating a measure test](2026-12-26/stronger-ranks/165-iterating-the-measure-test-inside-one-family.md) proposes a hierarchy of families of embeddings and derives a conditional lower bound at each successor stage.
- **Failed arguments.** [Four withdrawn drafts](2026-12-25/withdrawn/README.md) share one invalid substitution. The guide gives a finite counterexample.

## Status

These are research drafts. The notes leave I0, I1, Reinhardt and rank Berkeley open. The [separate Berkeley argument](https://github.com/hzyhhzy/large-cardinal-research/blob/main/berkeley/No-Berkeley.md) and [its Lean verification](https://github.com/hzyhhzy/large-cardinal-research/tree/main/berkeley/lean) live in the companion repository, which also retains the [first batch of notes](https://github.com/hzyhhzy/large-cardinal-research/tree/main/research-notes).
