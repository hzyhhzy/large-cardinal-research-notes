# 123　任意两共同基数之间的规范图与整张限制图的边界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[119](119-finite-terms-over-the-common-cardinals.zh-CN.md)。取 $\kappa=C_i<\lambda=C_j$，写 $\kappa^*=C_{i+1}$，$\lambda^*=C_{j+1}$。这里不要求 i 与 j 的初段包含初等。

**定理。** 存在一张规范图

$$
             P_{\kappa\lambda}:A_{i+1}^d\longrightarrow A_{j+1}^d
$$

逐点固定 $A_i^d$，把 $\kappa$ 送到 $\lambda$，且具有下列性质。

1. 在每一张起始 q 的 $N_\kappa(q)$ 上，它就是 $i^q_{\kappa,\lambda}$。在每个 $\beta<d$ 的 $V_{\kappa^*}^{L(V_\beta)}$ 上，它是到 $V_{\lambda^*}^{L(V_\beta)}$ 的全初等图。
2. 对每个 $X\in A_{i+1}^d$，整张限制 $P_{\kappa\lambda}\restriction X$ 属于 $A_{j+1}^d$。但 $P_{\kappa\lambda}\restriction\kappa^*$ 不属于整个 $\mathfrak L_d$。
3. 这张图对成员关系共尾，保持并反映有界公式和单层无界存在前缀接有界公式。它在两个并结构之间全初等，当且仅当 i 和 j 都是 $\omega^\omega$ 的正倍数。

## 一　定义与各分量

对任意 $x\in A_{i+1}^d$，按[118 第二节](118-uniform-bi-interpretation-at-every-common-successor.zh-CN.md) 在长度 $\kappa$ 处取一张低表，指定有限下标为 $S\subset\kappa$。把长度换为 $\lambda$，其余全部不动。对任何有限批表，取临界点高于全部低参数秩的 q。由[117](117-common-cardinals-are-simultaneous-indiscernibles.zh-CN.md)，$c_\kappa(q)=\kappa,c_\lambda(q)=\lambda$。$i_{\kappa,\lambda}^q$ 固定各表和指定下标，把长度 $\kappa$ 送到 $\lambda$，故结果合法且不依赖表示。

若给定任意一张 q 以及 $x\in N_\kappa(q)$，此时不再假定 q 的临界点超过 x 的表示参数。在 q 自身的有限下标系统中取 $x=[S,y]$，y 在 $V_d$ 内，由[115 第二节](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md) 构造一张足以给出该值的低表。在 $\lambda$ 处，同一表直接给出 $[S,y]$ 在该更长系统的值，即 $i^q_{\kappa,\lambda}(x)$。这就证得第一项前半，未要求该表属于原先的 $N_\kappa(q)$。后半只须选择临界点大于 $\beta$ 的 q，并用[116 式 (2)](116-tail-iterations-and-the-next-common-closed-ordinal.zh-CN.md) 识别两端完整的相对可构造模型。

因此 $P_{\kappa\lambda}$ 固定 $A_i^d$ 的每个对象，且 $P_{\kappa\lambda}(\kappa)=\lambda$。若 $\mu>\lambda$ 也是共同基数，则

$$
                       P_{\lambda\mu}P_{\kappa\lambda}
                                      =P_{\kappa\mu}.
$$

这些结论都可在同一 q 上按各阶段的线性迭代关系验证。

## 二　每个域对象上的完整图都有低表

固定 $X\in A_{i+1}^d$，取 q 使 $X\in N_\kappa(q)$，再用第一节的 q 自身表示，构造所有包含 S 的有限下标和相应标签的比较表，足以覆盖 X 的全部成员。这张表以及全部实际标签域都在某个 $V_\gamma$ 中，$\gamma<d$。

在 $L(V_\gamma)$ 中分别用长度 $\kappa$ 和 $\lambda$ 求坍缩。在第一边表示 X 的成员的每个带标签有限下标，在第二边仍为原来的下标和标签，因此可以直接在该低模型内列出两值组成的全部有序对。由第一节，它们恰好组成 $P_{\kappa\lambda}\restriction X$。图的秩低于 $\lambda^*$，因为它包含于 $X\times P_{\kappa\lambda}(X)$。故该图属于 $A_{j+1}^d$。

另一方面，$i^q_{0\lambda}[d]$ 在 $\lambda^*$ 中共尾，且包含于 $P_{\kappa\lambda}[\kappa^*]$。若 $\kappa^*$ 上的完整图属于任一 $L(V_\gamma)$，就在其中从 $\kappa^*<\lambda^*$ 共尾到 $\lambda^*$，违反 117 的封闭性。这是逐个集合上可取图和到达源高度之际之间的严格边界。

## 三　共尾与初等性的范围

对任意 $y\in A_{j+1}^d$，取 q 使 $y\in N_\lambda(q)$。取 $\alpha<d$ 使 $\operatorname{rank}(y)<i^q_{0\lambda}(\alpha)$。令 $X=V_{i^q_{0\kappa}(\alpha)}^{N_\kappa(q)}$，就有 $y\in P_{\kappa\lambda}(X)$。这给出成员意义的共尾。任何有限组参数都可在同一张 q 的两个传递模型中计算，故有界公式真值相同。若目标有存在见证，先用共尾性把它放进某个像集，再反映有界公式即可。这只声称前缀为一组无界存在量词、余下公式有界的情形，未把无界量词前的任意有界量词都消去。

若整张图初等，其共同基数下标作用必须把 i 送到 j，并逐点固定 i 以下。由[122](122-first-nonunique-lift-and-the-whole-order-factor.zh-CN.md)，这等价于 i 和 j 均为 $\omega^\omega$ 的正倍数。反向，满足这一条件时 121 按该下标作用和低分量恒等给出的图，正好在每张长度 $\kappa$ 的低表上只改变长度，因为其余参数均在 $A_i^d$ 中。故那张初等图就是 $P_{\kappa\lambda}$。

例如若 $i=l+1$，则源处 $C_l$ 与 $\kappa$ 之间没有基数，像处 $C_l$ 与 $\lambda$ 之间已有 $\kappa$。这也直接见到共尾和有界初等不能在这里自行升级。关于弱公理下共尾图不能升级的既有例子可对照 [Gitman、Hamkins、Johnstone](https://arxiv.org/abs/1110.2430)，他们讨论的公理系统与本篇这些并结构不同。
