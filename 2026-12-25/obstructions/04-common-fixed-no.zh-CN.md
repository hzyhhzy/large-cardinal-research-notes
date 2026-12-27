# 共同不动点反证。修订后的高处有界重排也失败

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

**定理。** 在 ZF 中，若 $d$ 上的全部 $d$ 完备超滤组成的集合可良序，则 $A^{\rm wf}_{\rm var}(d)$ 不成立。特别地，[移动极限的有界重排版](../main/16-moving-limits.zh-CN.md) $\mathsf{ML}_{\rm bd}(H)$ 也矛盾。于是含有它的 $A_{\rm bd}$、$A^{\rm app}_{\rm bd}$、$A^\uparrow_{\rm bd}$ 一并排除。

本篇只在**低位置** $d$ 使用所有重排。高位置 $H$ 上的重排只需有界支持。

## 一　由秩得到一套同时存在的满射

设 $X=V_{d+1}=\mathcal P(V_d)$，令 $\Theta=\Theta(X)$ 为第一个不存在从 $X$ 的子集到它的满射的序数。$X$ 能编码 $X\times X$，也能编码带自然数标签的元素。这些编码在 ZF 中用 $V_d$ 中的有限元组直接完成。

反设 $A^{\rm wf}_{\rm var}(d)$。依[第 26 篇](../main/26-higher-motion.zh-CN.md)采用 $\rho_d$ 作为良基超滤的比较秩。[满射界定理](03-exact-theta.zh-CN.md)给出两项事实。

1. 每个这样的超滤 $U$ 都有 $\rho_d(U)<\Theta$。而且只要给定 $U$，就由 $\Sigma_U$ 在低处代码上的取值及其秩，规范地得到一张从 $X$ 的子集满射到 $\rho_d(U)$ 的函数。
2. 可以支持可变测度原则各次挑战的良基正规测度的秩在 $\Theta$ 内共尾。

取 $d$ 上全部 $d$ 完备超滤的一张良序。对每个 $0<\eta<\Theta$，取这张良序中第一个满足良基且比较秩不小于 $\eta$ 的超滤。它必存在，因为可变测度原则产生的测度都 $d$ 完备。将第 1 条的满射限制到小于 $\eta$ 的输出，其余输入填零。这样得到**同一个集合**

$$
s=\langle s_\eta:X\longrightarrow\eta:0<\eta<\Theta\rangle,
$$

其中每项均为满射。此处使用的是一张固定的超滤良序，绝没有从无穷多个单独的满射存在断言作无依据的选择。

## 二　所有输入的轨道有共同上界

任意 $b:X\to\Theta$ 的值域都有界。否则

$$
(P,Q)\longmapsto s_{b(P)}(Q)
$$

在 $b(P)>0$ 的部分满射到 $\Theta$，从而 $X$ 也部分满射到 $\Theta$，矛盾。同理任意可数序列在 $\Theta$ 内有界。这里只需 $X$ 可满射到 $\omega$。此外 $\Theta$ 是极限序数，因为 $X$ 有足够多的标签，任何到一个无限序数的满射均可改造成到其后继的满射。

现在取一次充分高的挑战，点名 $s,\Theta,\rho_d$ 及第 26 篇移动升秩引理所需的全部参数。得到一个共同的良基正规测度 $U$ 和一张表。对每个 $P\in X$，令 $j_P$ 是这张表中对应输入 $P$ 的全后继移位。每张图都固定 $P$，保持全部被点名的参数。令 $\beta=\rho_d(U)$。由于每个 $j_P$ 移动 $U$ 几乎所有点，均有

$$
j_P(\beta)>\beta.
$$

而 $\beta<\Theta$。定义

$$
\gamma_0=\beta+1,\qquad
\gamma_{n+1}=\sup_{P\in X}j_P(\gamma_n)+1 .
$$

由上界引理及 $\Theta$ 被所有 $j_P$ 固定，每项均小于 $\Theta$。再令 $\lambda=\sup_{n<\omega}\gamma_n<\Theta$。整条可数序列在充分高的作用域内，每张图固定 $\omega$ 的各成员，故

$$
\lambda\le j_P(\lambda)=\sup_{n<\omega}j_P(\gamma_n)
\le\sup_{n<\omega}\gamma_{n+1}=\lambda .
$$

所以所有 $j_P$ 同时固定 $\lambda$。这个位置由一整张表的共同上界得到，可能依赖所选的测度和整张表。

## 三　最后一个输入

因 $\beta<\lambda$，取 $P\in X$ 满足 $s_\lambda(P)=\beta$。其对应的图 $j_P$ 同时固定 $s,\lambda,P$，必有 $j_P(\beta)=\beta$。这与第 2 节矛盾。

## 四　从修订后的移动极限得到矛盾

假设 $\mathsf{ML}_{\rm bd}(H)$，用[第 22 篇第 4 节](../main/22-variable-measure.zh-CN.md)和[第 26 篇第 1 节](../main/26-higher-motion.zh-CN.md)的下移。这里补上一项能在同一 $d$ 处获取的结论。

选取一次在 $M=V_{H+H}$ 上的作用 $L$，固定 $H$，令 $d=a_0$ 为首个标记。对任意给定 $Z\in V_H$，取 $F(t)=L_{t_t}(Z)$。用一张固定 $F$ 的低处表 $T$，再取高处作用 $K$ 固定 $F,T$。选择 $\ell\in D_K\cap D_L$。第 22 篇在 $\ell$ 处给出一张低参数表，它对任意 $P\subseteq V_\ell$ 由 $T(\widehat P)$ 导出，测度取自 $K$ 的插入。

在截取到 $\operatorname{Inc}(\ell)$ 以前，**保留全部 $T(\widehat P)$ 在 $V_H$ 上的作用**。若只保留了有界支持，按[有界支持补全](../main/15-bounded-support.zh-CN.md)先补全。列 $s$ 满足 $s_\ell=\ell$，而每个 $D_s\cap\ell$ 都属同一插入测度。又因作用保持 $\widehat P$，

$$
T(\widehat P)_{t_\ell}(P\cap V_{s_0})
=\widehat P\cap V_\ell=P.
$$

因此这张完整表还见证 $K(\ell,H)$。该断言只用 $H$ 上方有限层的编码，故在 $M$ 中正确。沿 $L_{t_\ell}$ 拉回存在性，可得 $K(d,H)$。这一结论只需取一次 $Z$，例如空集。对所有 $Z$，原下移另行给出

$$
V_H\models A^{\rm wf}_{\rm var}(d).
$$

由[第 6 篇](../main/06-marked-reindex.zh-CN.md)的 $K(d,H)$ 推出 $V_H\models G(d)$。或者只用其首个标记 $s_0$ 到 $d$ 的平移，限制到 $V_{s_0+\omega\cdot 2}\to V_{d+\omega\cdot 2}$，直接得到[小源图引理](02-small-source.zh-CN.md)所需的嵌入。后一做法只要求在 $s_0$ 和 $d$ 上方有限层有余量，且 $s_0+\omega\cdot 2<d$。故 $V_H$ 内 $d$ 上全体 $d$ 完备超滤可良序。

在 $V_H$ 的 ZF 中应用前三节，得到矛盾。这里既没有用外部选择来加强 $V_H$，也没有假定下移后对不同高处挑战能沿用同一测度。
