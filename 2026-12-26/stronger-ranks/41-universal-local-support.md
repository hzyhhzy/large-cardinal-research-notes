# 41　一张测度同时包含所有低图的固定点集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

继续在 [37](37-all-bounded-predicates.md) 的 $k$ 上。这次所得超滤不同于 [40](40-critical-point-spectra.md) 的 $D_*$。记

$$
             \mathcal J=\{t:\mathfrak H_k\prec\mathfrak H_k:
                                      \operatorname{crit}(t)<d\}.
$$

这里没有为低图另添谓词。幂集和全部候选在 $W'$ 中取。

**定理。** 在 $H$ 内有可数完备、弱正规、包含 $k$ 上所有闭无界集的超滤 $B$，满足

$$
                         \forall t\in\mathcal J\quad F_t\in B .
                       \tag{1}
$$

因此 (1) 针对所有低图，同时 [37](37-all-bounded-predicates.md) 已保证即使加入任给 $Y\subseteq H_k$，仍有临界点在 $d$ 下任意高的低图。还可要求 $B$ 属于 [39](39-internal-predecessors.md) 的 $H_b$，故满足那里的系数表结论。

## 一　有一张在较大初等段上移动 $k$ 的局部图

现在只考虑 $k<\theta<K$，使 $H_\theta$ 传递、序数高度为 $\theta$，且 $H_\theta\prec\mathfrak H$。一张候选图是

$$
               s:\mathfrak H_\theta\prec\mathfrak H_\theta,\qquad
               \operatorname{crit}(s)<d,\qquad
               k<s(k),\quad s[k]\subseteq k.
               \tag{2}
$$

由于 $s$ 保持 $E,X$，它将 $H_k$ 映入 $H_k$。由 $H_k\prec\mathfrak H_\theta$，其限制属于 $\mathcal J$。

取临界点最小的 $t\in\mathcal J$，记这个最小值为 $c$。按 [40](40-critical-point-spectra.md) 对常值空集表的结论，$F_t\notin D_*$。因此 $s=v(t)$ 是在 $H_\ell$ 上移动 $k$ 的图。它将每个 $v(\alpha)$ 送到 $v(t(\alpha))<k$，其中 $\alpha<k$。由于 $v[k]=u[k]$ 共尾于 $k$，它满足 (2)。这张图是 $H$ 的成员，整个候选定义可在 $W'$ 内使用。

## 二　固定下高度，最小化上像

在所有 (2) 的图中，取 $s(k)=h$ 最小的一张 $s$，其域是 $H_\theta$。$s(H_k)=H_h$。从 $H_k\prec\mathfrak H_\theta$ 得

$$
                       H_h\prec\mathfrak H_\theta\prec\mathfrak H.
$$

可对每个有限公式把 $H_k$ 及相应谓词的限制作为集合参数在 $\mathfrak H_\theta$ 中相对化，再沿 $s$ 搬运。$H_h$ 也传递且序数高度为 $h$。这些判断都不需要 $H_\theta$ 对自身有满足谓词。

任一 $t\in\mathcal J$ 都属于 $H_\theta$。事实上，$t\restriction k$ 的图是 $k\times k$ 的子集。该积有以 $k$ 编号的双射，可由 $H_\theta\prec\mathfrak H$ 在 $H_\theta$ 内取到。又由 [32](32-uniform-coding.md)，$\mathcal P(k)$ 在 $H_\theta$ 内完整，故这张序数图也在其中。配合 $t\restriction V_d\in X$ 给出的 $X$ 上作用，再用 $E$ 读出 $H_k$ 上全部取值。由 $H_\theta\prec\mathfrak H$，整张图就在 $H_\theta$ 内。一般的 $t$ 只保留 $\Pi$ 在 $H_k$ 上的限制，未要求它能在高度 $k$ 本身作用于 $\pi_k$。

令 $r=s(t)$。这张图是 $\mathfrak H_h$ 的初等自图，临界点为 $s(\operatorname{crit}(t))<d$。对于 $\alpha<k$，

$$
                      r(s(\alpha))=s(t(\alpha))<k .
$$

而 $s[k]$ 在 $k$ 中共尾，所以 $r[k]\subseteq k$。倘若 $r(k)>k$，就有 $k<r(k)<h$，从而 $r$ 也是 (2) 中的候选，违反 $h$ 最小性。于是

$$
                                s(t)(k)=k
                        \qquad(t\in\mathcal J).
$$

取 $B=\{A\subseteq k:k\in s(A)\}$，即得 (1)。这里 $H_\theta$ 所包含的 $\mathcal P(k)$ 正确，因为 $k<\theta$ 并有 [32](32-uniform-coding.md) 的满射。弱正规性由 $s[k]$ 共尾得到，包含闭无界集也同理。可数完备由 $s$ 固定所有自然数及 $\omega$ 得到。$B\in H$ 由 $\mathcal P(k)\in H$ 即得。

(1) 连同这些超滤性质在 $\mathfrak H$ 中由 $k$ 及原初给定的类表述。故再用 [39](39-internal-predecessors.md) 的初等性，可将满足它们的一张 $B$ 取入 $H_b$。这最后一步没有要求最小化用的 $\theta$ 或 $s$ 也在 $H_b$ 内。

## 三　最小图的临界点和一项严格区别

第一节的最小临界点 $c$ 等于第二节最小图的临界点。因为 $s\restriction H_k\in\mathcal J$，只需排除 $\operatorname{crit}(s)>c$。若成立，取临界点等于 $c$ 的 $t\in\mathcal J$。则 $r=s(t)$ 固定 $k$，且临界点 $s(c)=c$。可是 $r$ 在 $H_h$ 内能从 $k$ 和原初给定的类计算 $\mathcal J$ 的最小临界点。因此 $r(c)=c$，矛盾。

于是这个 $B$ 和 37 的 $D_*$ 在 $F_t$ 上正好相反。第二节的 $s$ 在 $H_k$ 上临界点为 $c$，所以它本来就移动 $c$。虽然 $r=s(t)$ 固定 $c$，其临界点为 $s(c)>c$，这不直接冲突。
