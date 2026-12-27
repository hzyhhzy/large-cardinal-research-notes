# 62　用同一秩段内的跳跃得到一整类 $J$

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

以下沿用[第 61 篇](61-discontinuity.zh-CN.md)的记号。低处 $\delta$ 始终固定，不要求别的 Berkeley 基数，也不要求一张按输入选图的函数。

## 62.1　高处的候选 $W(\delta,L)$

取不可数正则 $\delta$ 和封闭高度 $L>\delta$。对每个 $P\subseteq V_L$，要求能找一个封闭高度 $\delta<\lambda<L$，满足下述条件。

给定任何 $\eta<L$、$Q\subseteq V_\lambda$ 和闭无界 $C\subseteq\delta$，有一张初等自嵌入

$$
j:(V_L,\in,P)\to(V_L,\in,P)
$$

使得

$$
\operatorname{crit}(j)\in C,\qquad j(\delta)=\delta,\qquad
j[\lambda]\subseteq\lambda,\qquad j(\lambda)>\eta,\qquad j(Q)\cap V_\lambda=Q.
$$

$\lambda$ 可以依赖高处谓词 $P$，但选好以后，必须接受任何低处挑战。自图本身不要求属于 $V_L$。

## 62.2　有见证的高度自动正确

给定 $x\in V_\lambda$ 及在 $(V_L,\in,P)$ 内成立的 $\exists z\,\varphi(z,x)$。取一名见证 $z$，以 $\eta>\operatorname{rank}(z)$ 为界，$Q=\{x\}$。对应图固定 $x$，且在 $V_L$ 内

$$
\exists z\in V_{j(\lambda)}\ \varphi(z,x).
$$

用 $j$ 拉回得到 $V_\lambda$ 中也有一名见证，所检验的仍是大结构的公式。有限元组可打包。由 Tarski–Vaught 判据，

$$
(V_\lambda,\in,P\cap V_\lambda)\prec(V_L,\in,P).
$$

同样，若 $E\subseteq L$ 为闭无界集，把 $P,E$ 同时装进高处谓词。正确性保证 $E\cap\lambda$ 共尾，故 $\lambda\in E$。因此原来只要求找一个 $\lambda$，实际有平稳多个。

## 62.3　下界

对任意这样的 $\lambda$，在 $V_L$ 里有 $J(\delta,\lambda)$。给定极限 $\eta>\lambda+\omega$ 且 $\eta<L$，取相应自图，限制为 $j\restriction V_\eta:V_\eta\to V_{j(\eta)}$ 即可。图属于 $V_L$，$j(\eta)$ 仍为极限。

由 62.2，有平稳多个 $\lambda$ 使 $V_\lambda\prec V_L$ 且 $V_L\models J(\delta,\lambda)$。所以 $V_L$ 满足

$$
\mathrm{ZF}+\text{“有任意高的 }\lambda\text{ 满足 }J(\delta,\lambda)\text{”}.
$$

每个这样的正确高度 $V_\lambda$ 也满足这一理论。同一模型里还有[第 61 篇](61-discontinuity.zh-CN.md)中由 $J$ 压下去的包含高参数的真值与嵌入反射，以及固定的 club Berkeley 基数 $\delta$。

## 62.4　反证时应保留的量词

若先固定一个 $\lambda$，再要求接受任意高处 $P$，则 $P=\{\lambda\}$ 就不允许 $j$ 移动它。故不能移换前两个量词。若把低处 $Q$ 的取迹置换成逐个固定所有常元，也会逼出[临界点禁区](../main/64-two-berkeley.zh-CN.md)。

还存在一条更细的限制。由 62.2，$(V_L,P)$ 内凡能用 $V_\lambda$ 中参数唯一确定的序数，都严格小于 $\lambda$。尤其不能只凭“选允许所有 $Q$ 的最小 $\lambda$”，就断言全部自图固定它。当前允许的自图是 $V_L$ 的外部子集，定义这种最小高度需要对它们量化。把旧的候选高度集作为新谓词时，新的 $\lambda$ 可以改变。

目前没有 $W$ 的一致性或相对一致性论证。把它作为新候选，是因为它需要一次同时协调低处临界点、任意低处新谓词和高处可移动的整段高度，从这些要求可以推出前两级的集合模型。
