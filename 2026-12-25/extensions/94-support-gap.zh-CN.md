# 94　一个小的临界点像，为什么在两个高度上的延伸能力完全不同

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这一篇给出[第 91 篇](91-many-images.zh-CN.md)稀疏性的更强限制。用“超 Reinhardt 点”指相对于指定秩段 $V_\lambda$，有共同临界点的初等自图，且这个临界点的像在 $\lambda$ 以下无界。

## 94.1　任何上方的超 Reinhardt 点都能把支持推走

在 $V_\lambda\models\mathrm{ZF}$ 内，对 $\kappa<\lambda$ 及合法 $P,C$，考虑 [91.2](91-many-images.zh-CN.md) 的

$$
S=S_\kappa(P,C)^{V_\lambda}.
$$

这是用 $\kappa,P,C$ 定义的类。若 $S$ 在 $\lambda$ 中有界，设 $b=\sup\{\delta+1:\delta\in S\}$。则对 $V_\lambda$ 的任何超 Reinhardt 点 $\nu>\kappa$，都有

$$
b<\nu.
$$

因为临界点为 $\nu$ 的图固定 $\kappa,P,C$，故固定 $b$。若 $b\ge\nu$，把 $\nu$ 移到 $b$ 上方即得矛盾。

特别地，若 $\kappa$ 本身是 $V_\lambda$ 的超 Reinhardt 点，且 $\lambda$ 封闭，则 $b$ 小于**每一个**初等自图 $j:V_\lambda\to V_\lambda$ 在临界点 $\kappa$ 处的像。事实上 $j(\kappa)$ 仍是超 Reinhardt 点。对每个 $u$ 的有界截段取 $j$ 的像再求并，所得 $j^+(u)$ 是初等自图，临界点为 $j(\kappa)$，其像为 $j(u(\kappa))$。这些值无界。

最后一步的初等性也可逐公式核验。把 $u$ 的图作为类谓词，在 $V_\lambda$ 中取对这张有限公式表及相关子公式反射的闭无界多层，并要求它们对 $u$ 封闭。每个这样的层 $V_\theta$ 上 $u$ 的限制对所需公式初等。沿 $j$ 搬运，再在无界多个这样的 $V_{j(\theta)}$ 上读回初等性即可。这里没有把类图 $u$ 当作 $V_\lambda$ 的元素。

## 94.2　在最小 $Z^\uparrow$ 高度下的后果

令 $\lambda$ 是最小的 $Z^\uparrow$ 高度。按 [91.3](91-many-images.zh-CN.md)，有无界多个 $\kappa<\lambda$ 同时是 $V_\lambda$ 的超 Reinhardt 点，且在 $V_\lambda$ 中满足 $Z(\kappa)$ 而不满足 $Z^\uparrow(\kappa)$。

对任何这样的 $\kappa$，取一对坏输入 $P,C$，使 $S_\kappa(P,C)$ 有界。由 91.2，内部和外部算得的这个类相同。取其中一项 $t$，由某份可重复限制 $g$ 实现。在 $V_t$ 中，$\kappa$ 是超 Reinhardt 点，且对每个实际的内图 $w_i$，其像恰是 $g(i)<t$。更强地，任意高的 $\zeta$ 上都有

$$
u_i:V_\zeta\to V_\zeta,\qquad\operatorname{crit}(u_i)=\kappa,\qquad
u_i(\kappa)=g(i)<t.
$$

这里的“任意高”指这类 $\zeta$ 无界。实际取 $g$ 的每次延伸 $a$ 的 $\zeta=a(\kappa)$ 与 $u_i=a(w_i)$ 即可。

但是，每个 $V_\lambda$ 上同临界点的自图都把 $\kappa$ 送到 $t$ 以上。故不可能将前面任何一张高处 $u_i$ 直接限制到 $V_\lambda$ 得到自图。具体地，

$$
u_i(\lambda)>\lambda\qquad(\zeta>\lambda).
$$

即使只有 $u_i[\lambda]\subseteq\lambda$ 且 $V_\lambda\prec V_\zeta$，也会导出同样矛盾。

## 94.3　用正确目标向外推

还有一条不必置于支持集上方的 $V_\lambda$ 中的版本。若外部 $S_\kappa(P,C)$ 有界，且含 $t\ge\nu>\kappa$，则不可能对任意大的 $\gamma$ 都有

$$
r:V_\theta\to V_\eta,\quad
\theta>\max(\gamma,t+\omega),\quad
\operatorname{crit}(r)=\nu,\quad r(\nu)>\gamma,
$$

并使两个秩段都正确判断**给定限制**是否可重复。这里源只须对实现 $t$ 的 $g$ 正确，目标只须对 $r(g)$ 正确。因为 $r$ 固定 $\kappa,P,C$，就会把 $g$ 送到实际可用的 $r(g)$，其上确界为 $r(t)\ge r(\nu)>\gamma$。

这个限制说明一个具体障碍。要从第 92 篇得到的高处轨道或许多真正的 extendible 点引出反证，不能只取把像送高的任意图。还必须控制目标中某一条任意高延伸要求是否能带回外部。对源高、目标正确性的这两条限制不能省去。
