# Finite searches and rank Berkeley notes

[Full catalogue](CONTENTS.md) · [Research archive](../README.md) · [中文导读](../README.zh-CN.md)

[Chinese guide](README.zh-CN.md) · [Weakly Mahlo cardinals above a rank Berkeley cardinal](../Rank-Berkeley-Mahlo.md)

This is a research archive. Many notes record intermediate hypotheses that later failed. The statements below distinguish the arguments worth reusing from the abandoned ones.

## Rank Berkeley

* [Simultaneous lifts](simultaneous-lifts.zh-CN.md) develops the first ordinal whose images are unbounded in height. [The low-label tree](low-tag-tree.zh-CN.md), especially Sections 1–5, proves that two embeddings can agree on a prescribed low segment yet disagree about a fixed point. The argument uses the [choice-free tail lemma](../main/85-unselected-tails.zh-CN.md). It was the starting point for the [first-disagreement bound](../main/105-exact-od-cut.zh-CN.md) and the [weakly Mahlo result](../Rank-Berkeley-Mahlo.md). The last link is the recommended English exposition.
* [Virtual forks](virtual-fork.zh-CN.md) studies a weaker demand on the lower embedding. At the least upper image for that version, the upper embedding sends some ordinal below the lower endpoint across it. Sections 3–5 pinpoint the obstruction to applying the earlier argument. [Uniform bounds](profile-gap.md) explains an attempted repair and the missing reflection step.

These notes do not settle the consistency of a rank Berkeley cardinal. The [model audit](model-check.zh-CN.md) and [earlier proof drafts](../proof-drafts/Proof.md) concern the separate, stronger Berkeley hypotheses.

## Finite graph searches

[Glint](glint.zh-CN.md) and [its small example](example_glint.py) give a compact introduction. [Vault](vault.zh-CN.md), [Prism](prism.zh-CN.md) and [Weave](weave.zh-CN.md) explore other embedding requirements. The growth arguments are conditional on the corresponding arithmetic soundness assumptions. Explicit finite witnesses only certify the stated small inputs.

The reusable calculations include [pair coloring](mesh.zh-CN.md), [readback in ZF without a free ultrafilter](zf-readback.zh-CN.md) and [proof-depth estimates](depth.zh-CN.md). The Python searches are idealized algorithms. Use the small witness checks in the Chinese guide for practical tests.

The [listed-row obstruction](listed-boundary.zh-CN.md) rules out several extensions of Prism. The older searches that would yield models with ordinary Berkeley cardinals, including Ink and its club variant, are retained as failure records. The Chinese guide lists their variants and the separate obstruction for absorption towers.

## Withdrawn arguments

Do not use [Word fixed sets](../withdrawn/word-fixed-sets.zh-CN.md), [Tail traces](../withdrawn/tail-traces.zh-CN.md), [Rank first fork](../withdrawn/rank-first-fork.zh-CN.md) or [Exact fork](../withdrawn/exact-fork.zh-CN.md) as proofs. They depend on an invalid use of left distributivity. With $R=a\cdot a$ and $T=R\cdot a$, one has $T\cdot T=R\cdot R$. The proposed $T\cdot R=R\cdot R$ fails in the eight-element Laver table, where $a=1$ gives $3\mathbin{*}2=8$ and $2\mathbin{*}2=4$. The low-label tree does not use that identity.
