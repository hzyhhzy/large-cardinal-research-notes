# Withdrawn arguments

[Research notes](../README.md) · [Current rank Berkeley result](../Rank-Berkeley-Mahlo.md)

These four arguments rely on the same invalid substitution. They are kept so the failure can be checked.

- [Word fixed sets](word-fixed-sets.zh-CN.md)
- [Tail traces](tail-traces.zh-CN.md)
- [The rank first fork](rank-first-fork.zh-CN.md)
- [The exact fork](exact-fork.zh-CN.md)

Put $R=a\cdot a$ and $T=R\cdot a$. By left distributivity,

$$
R\cdot R=R\cdot(a\cdot a)=(R\cdot a)\cdot(R\cdot a)=T\cdot T .
$$

The drafts need $T\cdot R=R\cdot R$. In the eight-element Laver table on $\{1,\ldots,8\}$, take $a=1$. Then $R=2$ and $T=3$, but

$$
T\cdot R=3\cdot 2=8,\qquad R\cdot R=2\cdot 2=4 .
$$

The substitution fails even in a finite left-distributive algebra. The [low-label tree](../programs/low-tag-tree.zh-CN.md) and the [weakly Mahlo argument](../Rank-Berkeley-Mahlo.md) do not rely on it.

**撤回说明。** 以上四篇草稿把左分配律给出的 $T\cdot T$ 换成了 $T\cdot R$。八元 Laver 表已经能区分两者。此处撤回的是四份证明，不能据此判定它们希望证明的所有命题都是假的。
