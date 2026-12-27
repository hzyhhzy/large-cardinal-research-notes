# Research notes and drafts

[中文导读](README.zh-CN.md) · [Repository overview](../README.md) · [Current proof in ZF](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) · [Lean verification](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md)

Two questions survive the proof against ordinary Berkeley cardinals. One changes which structures must admit an embedding. The other changes which sets the ambient theory must provide. The papers and notes below keep these questions separate.

## 1. Restricting the structures to rank segments

**In ZF, a rank Berkeley cardinal implies a proper class of weakly Mahlo cardinals.** The [English proof](Rank-Berkeley-Mahlo.md) addresses [Goldberg’s Question 5.2](https://arxiv.org/pdf/2106.05916#page=26). It also gives two diagonal iterations of stationary reflection. A rank Berkeley cardinal requires embeddings of rank segments $V_\beta$. The [main obstruction](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) uses the freedom to choose other transitive sets.

Two additional results help locate the difference.

- **First disagreement.** Fix an allowed limit height $\nu$ and consider pairs agreeing on $V_\nu$. [Note 105](main/105-exact-od-cut.zh-CN.md) identifies the supremum of their *least upper images of disagreement* as the first ordinal $\theta$ onto which there is no ordinal-definable partial surjection from $V_{\nu+1}$. This statement uses the parameters and minimization specified in that note. In the ambient universe $\operatorname{cf}(\theta)=\omega$, but no cofinal sequence of that length is definable from ordinals and a member of $V_{\nu+1}$. See also the [tree argument](programs/low-tag-tree.zh-CN.md) and [the choice-free fixed-point lemma](main/85-unselected-tails.zh-CN.md).
- **Finite prediction.** Under the least rank Berkeley hypothesis, one critical point and one sequence suffice to predict arbitrary finite ordinal tuples below a prescribed bound, with the embedding allowed to vary. See [the proof](obstructions/45-ordinal-laver-prediction.zh-CN.md) and [the countable obstruction](programs/low-tag-tree.zh-CN.md).

We have no contradiction for rank Berkeley. The [weighted tree calculation](obstructions/47-shifted-tree-rank.zh-CN.md) leaves an equality case. The [attempt using successive tests](main/107-history-gap.zh-CN.md) needs a single witness satisfying every test.

## 2. Restricting Power Set

[Comparison and exact threshold](Power-Set.md) · [Construction of the model](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md)

Requiring Power Set in $L$, or even for every well-orderable set, preserves the arithmetic theorems and provable recursive well-orders of ZF. Under the extra embedding assumptions in the construction there is a model with a unique Berkeley cardinal $\lambda$, which is club Berkeley. The assumptions themselves remain open here.

In that model **every ordinal has its internal power set**. The first $\alpha$ for which subsets of $\mathcal P(\alpha)$ map onto arbitrarily large ordinals is exactly $\lambda$. Requiring a bound for each $\alpha$ suffices to exclude even proto-Berkeley. For the proofs see [94](main/94-ordinal-tests.zh-CN.md), [95](main/95-ordinal-powers.zh-CN.md), [99](main/99-powers-of-ordinals.zh-CN.md) and [128](extensions/128-first-theta-exact.zh-CN.md).

## 3. Finding a draft

Most original working notes are in Chinese. Numbers are local to each series. The English guides identify later corrections and open steps. Only the results described in the [Lean project](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md) have that verification.

| Folder | Contents |
| --- | --- |
| [Main sequence](main/README.md) | Ordered catalogue of the arguments, from absorption tests to the two questions above. |
| [Extensions](extensions/README.md) | Proposed axioms, models, quotient orders and the exact threshold for the conditional model. |
| [Obstructions](obstructions/README.md) | Independent arguments against proposed axioms, prediction lemmas and the remaining equality case. |
| [Early proposals](early/README.md) | Definitions of crossing, absorption, towers and uniform responses, with links to subsequent obstructions. |
| [Programs](programs/README.md) | Finite graph searches, small certificates, and auxiliary notes on embeddings. Large searches may never return. |
| [Proof drafts](proof-drafts/README.md) | Earlier paper versions, formalization plans and checks. |
| [Withdrawn](withdrawn/README.md) | Four invalid arguments and a finite counterexample to their common identity. |

A refuted hypothesis and an incorrect proof carry different information. Earlier proposals that were later ruled out remain next to the arguments about them. The four drafts with a known invalid deduction are filed separately.
