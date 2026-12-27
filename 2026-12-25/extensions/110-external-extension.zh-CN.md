# 110　哪些内部完备超滤确有外部延拓

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

设 $\nu<h$，$h$ 封闭，沿用[109](109-fixed-star.zh-CN.md)的记号。另有初等外移

$$
p:V_a\to V_b,\qquad \operatorname{crit}(p)=h,\quad p(h)=L,
\qquad a>h+\omega\cdot2,
$$

且 $L$ 封闭。这里 $V$ 仍表示一个充分高的原宇宙。若有需要，把上述一切当作这个原宇宙内的集合。所有 $h$ 完备超滤都属于 $\mathcal W_h$，理由见[超滤层列](../obstructions/25-canonical-regular-ladder.zh-CN.md)第一节，下面也会用到同一方法。

## 1　四个等价条件

设 $W\in N$，$N$ 认为 $W$ 是 $h$ 上 $h$ 完备超滤。下述四项等价。

1. 对外部任一列 $(A_n:n<\omega)$，若每个 $A_n\in W$，则 $\bigcap_n A_n\ne\varnothing$。
2. 存在外部 $h$ 完备超滤 $D$ 使得 $D\cap N=W$。它必唯一，而且可取 $p$ 的一个种子导出。
3. 在 $N$ 中，$f=k\restriction h$ 给出的 $f_*W$ 被 $T$ 固定。
4. 在 $N$ 中有 $T[h]\in T(W)$。

特别是，只要外部的可数列交非空，就自动有真正的 $h$ 完备延拓。第一项没有要求外部交仍属于 $W$，因为交本身可能不在 $N$。第四项完全是在 $N$ 中用 $T$ 作类参数的判断。

## 2　用可数多个小族覆盖全部要求

证明 $1\Rightarrow2$，这是主要步骤。取 $M=V_{h+\omega}^N$。[108](108-descent-and-image.zh-CN.md)已说明从某个 $n_0$ 起都有 $i_n(h)=h$。于是

$$
g_n=i_n\restriction V_{h+\omega}:V_{h+\omega}\to M
\qquad(n\ge n_0)
$$

是初等图，且 $M=\bigcup_{n\ge n_0}\operatorname{rng}(g_n)$。在直极限中一项有原像后即可把原像继续前推至任一晚阶段。因目标高度 $h+\omega$ 有原像 $h+\omega$，目标中的这批元素可用同一低秩段的原像。

令 $C=p[\mathcal P(h)]$，这是 $V_{L+\omega}$ 的元素。它由 $V_{h+1}$ 的一部分满射覆盖，因而在 $L$ 下可由一个低秩集合编号。对每个 $n\ge n_0$，形成

$$
C_n=p(g_n)(C)\in p(M).
$$

$C_n$ 在 $p(M)$ 中也由某个低于 $L$ 的秩段的子集编号。这一步沿 $p(g_n)$ 传递 $C$ 的低秩编号，使用 $p(g_n)(L)=L$。若 $A\in\mathcal P^N(h)$，取 $n$ 和 $B\subseteq h$ 使 $A=g_n(B)$，则

$$
p(A)=p(g_n)(p(B))\in C_n.
$$

这里把 $C$ 整个代入 $p(g_n)$，没有假定外部点像集 $p[\mathcal P^N(h)]$ 本身属于 $p(M)$。

在 $p(M)$ 中，$p(W)$ 是 $L$ 完备超滤。故

$$
H_n=\bigcap (C_n\cap p(W))\in p(W),
$$

空交时取 $L$。具体而言，若一个族由 $V_\xi$ 某子集编号，$\xi<L$，按每个点属于哪些成员把 $L$ 分型，型可以按首个出现位置良序。不同型的数目小于 $L$，因为它们是低秩集合，$L$ 封闭。$L$ 完备性选出的测度一型须属于全部成员。这一推理在 $p(M)$ 里只需秩在 $L+\omega$ 以下的集合。

条件 1 的断言对所有真可数列量化，是关于 $W$ 的一条低秩公式，故由 $p$ 得到对 $p(W)$ 的同一断言。在目标外部的序列 $(H_n:n\ge n_0)$ 属于 $V_b$，虽未必属于 $p(M)$，仍有某个 $\eta\in\bigcap_n H_n$。于是

$$
A\in W \quad\Longrightarrow\quad \eta\in p(A).
$$

外部超滤 $D_\eta=\{A\subseteq h:\eta\in p(A)\}$ 为 $h$ 完备，且与 $W$ 在 $\mathcal P^N(h)$ 上完全相等。唯一性由[107](107-traces.zh-CN.md)的迹单射。反过来，条件 2 显然给 1。

## 3　不动点的判准

条件 2 经过[109](109-fixed-star.zh-CN.md)式 (3) 直接给 3。若 3 成立，$f_*W$ 在 $N$ 中为 $h$ 完备超滤，故由 (2) 得它等于某个外部 $h$ 完备超滤的星像。这里 $N$ 内所有 $h$ 完备超滤都有良序的 $h$ 值函数商，因该断言在原宇宙成立且 $i_n(h)=h$。由 $f$ 单射便知该外部超滤的迹为 $W$。

最后，由 $T(f)(T(\alpha))=T(f(\alpha))=f(\alpha)$ 可知

$$
T(f)^{-1}[f[h]]=T[h].
$$

若 $f_*W$ 固定，因其含 $f[h]$，取其 $T$ 像得 $T[h]\in T(W)$。反之若 $T[h]\in T(W)$，则对任何 $A\subseteq h$ 属于 $N$，$T(f)^{-1}[A]$ 在 $T[h]$ 上与 $T(f^{-1}[A])$ 相同。故

$$
A\in T(f_*W)\quad\Longleftrightarrow\quad
f^{-1}[A]\in W\quad\Longleftrightarrow\quad A\in f_*W .
$$

## 4　正规测度及障碍

对非主正规 $W$，上述条件又等价于 $T(W)=W$。若 $T[h]\in T(W)$，则 $T[h]$ 中那些 $T(\alpha)>\alpha$ 的像点形成 $T(W)$ 零测集，因为逆函数在此为退行单射。故 $\operatorname{Fix}(T)\cap h\in T(W)$，这迫使 $T(W)=W$。反方向用[第 63 篇](../main/63-countable-test.zh-CN.md)末节，$\operatorname{Fix}(T)\cap h$ 为 $W$ 测度一且包含于 $T[h]$。

若 $W$ 是被 $T$ 移动的正规测度，以上证明甚至给出具体的外部失败位置。第二节的 $H_n$ 在 $p(W)$ 中逐个为测度一，交却必为空。虽然 $p(W)$ 在 $p(M)$ 里 $L$ 完备，也不能把这条外部列当作内部列。

尚不能由此推出所有 $N$ 内部的 $h$ 完备超滤都可延拓。
