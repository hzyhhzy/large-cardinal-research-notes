# 91　要求固定限制的像高本身无界

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 90 篇](90-fixed-bounds.zh-CN.md)。对任意封闭 $\alpha$，记 $S_\alpha(P,C)$ 为 $Z(\alpha)$ 这一次输入所有可用固定限制 $G$ 的 $\sup G[\alpha]$ 组成的类。若 $\alpha$ 不封闭，或输入不合法，取空类。$Z^\uparrow(\lambda)$ 表示对每个合法 $P,C$ 这都是无界真类。不是先挑一个 $G$ 又要求它的一个固定序数无界。

以下不能把 $Z$、$Z^\uparrow$ 的最小高度混同。前者的最小高度不可能满足后者，结论见第 90 篇。

## 91.1　上方的真超 Reinhardt 位置

设有一个可用 $G$，源顶 $\lambda$，像的上确界为 $\delta$。取一张外图 $e$，记 $H=e(\lambda)$。已有

$$
V_\delta\prec V_H,\qquad G:V_\lambda\to V_\delta.
$$

对任一初等自图 $u:V_\lambda\to V_\lambda$，都有

$$
e(u)[V_\delta]\subseteq V_\delta.
$$

因为给定 $x\in V_\delta$ 可取 $\xi<\lambda$ 使 $x\in V_{G(\xi)}$，于是 $e(u)(x)\in V_{G(u(\xi))}$。所以 $e(u)\restriction V_\delta$ 是一张初等自图。最后一步用了 $V_\delta\prec V_H$，**没有**断言 $e(u)(\delta)=\delta$。

若取内图 $u=j_i$，则新图临界点为 $\lambda$，把它送到 $G(i)$。这些值在 $\delta$ 中无界。即使 $\delta$ 不是封闭高度，在完整的秩段 $V_\delta$ 上也足以验证这种超 Reinhardt 形式的自图要求。

由此 $Z^\uparrow(\lambda)$ 同时给出：

* 任意高的 $V_\delta\models\mathrm{ZF}$，其上的非平凡初等自图有同一临界点 $\lambda$，该点的可能像在 $\delta$ 中无界；
* 外部真正的 $Y_\infty$ 高度组成无界真类，每个都兼有 extendible 和 totally Reinhardt。理由是每个 $\delta$ 内都有共尾多个，见 90.3。

没有在高处允许事后任意加入一个集合参数。这一点与通常 Berkeley 截然不同。

## 91.2　正确性可以传到每个更小的输入

现在令 $\lambda$ 为最小的 $Z^\uparrow$ 高度。对每个 $\alpha<\lambda$，取一份使 $S_\alpha(P,C)$ 有界的输入。这句话只在固定 $\alpha$ 下使用，不同时选出全部输入。

**定理。** 对任意 $\alpha<\lambda$ 和任意合法 $P,C$，若 $S_\alpha(P,C)$ 有界，则

$$
\sup\{\beta+1:\beta\in S_\alpha(P,C)\}<\lambda.
\tag{1}
$$

更强地，$V_\lambda$ 对“这一类是否无界”的判断与外部完全相同。

设外部上界为 $b$。利用 $Z^\uparrow(\lambda)$，取外图的可重复限制 $G$，使 $\kappa=\operatorname{crit}(G)>\alpha+\omega$，且 $\delta=\sup G[\lambda]>b+\omega$。在 $V_\delta$ 中，固定限制是否真正可用，由 [90.2](90-fixed-bounds.zh-CN.md) 的逐输入绝对性可知。每个外部可用限制又都在 $V_\delta$ 内，因为其秩有 $b$ 加有限余量的上界。因此 $V_\delta$ 正确计算上式左边的序数。沿 $G$ 拉回，$V_\lambda$ 内也认为有界，记其内部算出的序数为 $b_0<\lambda$。

再作一次同样选择，这次额外要求 $\kappa>b_0$。该选择的 $G$ 固定 $b_0,\alpha,P,C$，故外部真实上界恰为 $b_0$。这就是 (1)。

反之，若外部无界而内部给出了某个上界 $b_0<\lambda$，就先挑出超过 $b_0$ 的一份具体固定限制，再要求 $\kappa>b_0+\alpha+\omega$ 且 $\delta$ 足够高装下这份限制。$G$ 传去的上界与 $V_\delta$ 见到的这份具体见证矛盾。

上述双向证明并不用最小性，任意 $Z^\uparrow(\lambda)$ 即足够。最小性用在结论

$$
V_\lambda\models\text{“不存在 }Z^\uparrow\text{ 高度”。}
$$

因为 $\alpha<\lambda$ 处的所有输入本身都是低秩对象。

## 91.3　最小者尚需满足的稀疏性

利用 $Z^\uparrow(\lambda)$ 和替换，可取一个序数 $b$ 使每个 $\lambda$ 处合法输入都已有一份上确界小于 $b$ 的固定限制。任一充分高的可用 $\delta$，都有 $V_\delta\models Z(\lambda)$。沿 $G$ 把这句话拉回，有 $V_\lambda\models Z(\kappa)$。所以在 $V_\lambda$ 内有无界多个 $Z$ 高度，同时没有 $Z^\uparrow$ 高度。

对最小的 $Z^\uparrow(\lambda)$ 及每个这样的 $\delta$，必有

$$
V_\delta\models\neg Z^\uparrow(\lambda),
$$

否则沿 $G$ 即与前一节冲突。也即对某个 $P,C$，所有低于 $\delta$ 的 $S_\lambda(P,C)$ 成员在 $\delta$ 内有界。

特别地，定义类函数 $b(\rho)$ 为每个输入都能取到一个上确界在 $(\rho,b(\rho))$ 内的固定限制时的最小界。它按各输入可行的最小上确界取总上界再加一即可。若 $\delta$ 是任何可用限制的上确界，不可能还满足

$$
\forall\rho<\delta\quad b(\rho)<\delta .
$$

否则所有输入的可用上确界在 $\delta$ 内都无界。这一条件排除了最小高度同时要求其上确界遇到所有这类封闭点类，却没有排除仅要求无界。
