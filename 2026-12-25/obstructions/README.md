# Guide to the obstruction notes

[Full catalogue](CONTENTS.md) · [Research archive](../README.md) · [中文导读](../README.zh-CN.md)

These are research notes in ZF, mostly in Chinese. Numbers refer to files in this folder. The hypotheses vary between notes. In particular, an obstruction to a stronger proposed axiom does not settle the rank Berkeley hypothesis.

## Results to read first

- [02](02-small-source.zh-CN.md) gives a local argument for well-ordering the relevant ultrafilters under its small-source assumptions. [04](04-common-fixed-no.zh-CN.md) and [05](05-reindex-collapse.zh-CN.md) apply related methods to bounded reindexing and the principles called $G$ and $K$.
- [20](20-countable-obstruction.zh-CN.md) constructs a countable ultrafilter test from a single external embedding. [22](22-transitive-target.zh-CN.md) gives a transitive-target variant. The separate [two-embedding draft](../proof-drafts/SingleDraft.md) treats proto-Berkeley. Its argument uses more than the existence of rank-segment self-embeddings.
- [27](27-rank-berkeley-finite-obstructions.zh-CN.md) explains the finite ordinal parameter trick. [33](33-variable-direct-limits.zh-CN.md) treats low direct limits. [38](38-history-of-traces.zh-CN.md) includes the check for full application at singular heights.
- [45](45-ordinal-laver-prediction.zh-CN.md) proves finite ordinal-tuple prediction under the least rank Berkeley hypothesis. [46](46-ordinal-hulls.zh-CN.md) develops its consequences for elementary substructures. The proof does not allow arbitrary countable targets.
- [The main Mahlo note](../Rank-Berkeley-Mahlo.md) gives the positive consequence of the least-upper-image argument. It does not depend on the unfinished weighted-rank comparison below.

## Earlier drafts and cautions

| Notes | Scope and status |
| --- | --- |
| 01–16 | Individual proposed principles concerning rows, measures, or their terminal maps. Several intermediate results were superseded by shorter arguments. The nonnormal pullback in [07](07-minimal-and-commuting.zh-CN.md) cannot simply replace a normal measure. |
| 17–19 | Preliminary attempts at a local obstruction. [18](18-movable-prefix-plateaux.zh-CN.md) leaves an equality case open. A first fixed point of a sequence need not be its first closure point. See 20 for a different method. |
| 21–26 | Historical necessary conditions and partial-choice failures. Claims about what was still open describe that stage of the investigation. |
| 28–37 | Conditional consequences, reflection attempts, and prediction arguments. Use the strengthened endpoint in 38 in place of the weaker estimate in [37](37-second-prediction.zh-CN.md). |
| 39–44 | Local results on recurrent traces, counting, and outward maps. [40](40-exact-roots.zh-CN.md) requires its stability hypothesis. [42](42-counting-by-target.zh-CN.md) does not justify turning all its strict bounds into weak bounds. |

## Unresolved comparison

[47](47-shifted-tree-rank.zh-CN.md) gives a pointwise weighted-tree estimate and a conditional contradiction. Section 6 identifies the gap. The two weights agree **below** $k$. At $k$ the transported weight can move $k$ while the comparison weight fixes it. A child labelled $k$ may then pass the first strict inequality and fail the second. The required upper bound on the minimum weighted rank of the ultrafilter tree remains unproved.

The application identity $P\cdot(v\cdot P)=(P\cdot v)\cdot(P\cdot P)$ does not permit replacing the final factor by $P$. No fixed-set inclusion based on that substitution is used as a result here.

[48](48-terminal-and-mahlo.md) records the last alternative via terminal words and exact Mahlo levels. The uniformity needed for that approach is also open. This folder contains no proof that rank Berkeley is inconsistent.
