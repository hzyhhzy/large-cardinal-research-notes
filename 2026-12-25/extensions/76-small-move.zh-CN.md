# 76　自由延拓只动一下就够，但所有正集不能同时用作顶点挑战

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

以下重新分析[第 68 篇末节](68-coherent-stationary.zh-CN.md)的正性。结论对未加共同标记的 [第 69 篇](69-top-in-the-image.zh-CN.md)已经有约束。仍在 ZF 中，$\delta$ 正则不可数，$\mu>\delta$ 为封闭高度，$D\subseteq\mu$ 仅含封闭高度且各项高于 $\delta$。

## 76.1　两个表面上不同的版本

$G(\delta,\mu,D)$ 是指对每个 $A\subseteq V_\mu$，有某个 $\lambda\in D$ 及 $R\subseteq V_\lambda$ 满足两条要求。

1. 对任何 $Q\subseteq V_\lambda$ 及闭无界 $C\subseteq\delta$，有临界点落在 $C$ 中、固定 $\delta$ 的 $V_\lambda(R,Q)$ 自嵌入。
2. 对每个保持 $R$ 的适用 $u:V_\lambda\to V_\lambda$，都有 $V_\mu(A)$ 上的适用延拓 $j$ 使 $j(\lambda)$ 任意高于事先给出的界 $\eta<\mu$。

定义 $G_{\rm small}$，在给出 $A$ 时还可要求 $\lambda$ 落在任意指定的闭无界集 $E\subseteq\mu$ 中，第二条则只要求某次 $j(\lambda)>\lambda$。

这两者等价。

正向。把 $E$ 编入 $A$，则 $(V_\lambda,E\cap\lambda)\prec(V_\mu,E)$。证明是对任意给出的低参数用第一条固定它，再用第二条把 $\lambda$ 移过一个高处见证，拉回即得。因此 $E\cap\lambda$ 在 $\lambda$ 无界，$\lambda\in E$。

反向。假设某个 $A$ 不能用原规则响应。对每个 $\lambda\in D$ 和每个满足第一条的 $R$，总有某个适用的 $u$，其所有适用延拓 $j$ 在 $\lambda$ 的像有界于 $\mu$。取**可以找到这样的 $u$ 的最小严格界** $b(\lambda,R)<\mu$。对 $R\subseteq V_\lambda$ 取上确界再加一，得到 $F(\lambda)<\mu$。这里用 $\mu$ 封闭，因为全部 $R$ 落在一个有界秩段内。无此类 $R$ 的位置与其他下标填零。

令 $E$ 为 $F$ 的极限封闭点所成的闭无界集。用小移动版同时给 $A,E$ 两个谓词并要求 $\lambda\in E$。对所得守卫 $R$，取一张实现上段所给坏界的 $u$。按小移动版存在 $j$，既保留 $E$ 又有 $j(\lambda)>\lambda$。于是 $j(\lambda)\in E$，故

$$
j(\lambda)>F(\lambda)\ge b(\lambda,R).
$$

这与相应坏界矛盾。全段没有对所有守卫同时选择 $u$。

## 76.2　每个正集都有一个在自身各点都不按正性反射的正子集

若 $G(\delta,\mu,D)$，令

$$
D_0=\{\lambda\in D:\neg G(\delta,\lambda,D\cap\lambda)\}.
$$

那么

$$
G(\delta,\mu,D_0).
$$

给定 $A,E$ 如小移动版。取满足以下要求的最小 $\lambda\in D\cap\operatorname{acc}(E)$：某个守卫 $R$ 满足第一条，而且每个允许的 $u$ 都能延拓到 $V_\mu(A)$，使 $\lambda$ 至少严格移动一次。这种位置由 76.1 存在。

若 $G(\delta,\lambda,D\cap\lambda)$，因 $E\cap\lambda$ 是 $\lambda$ 上的闭无界集，用小移动版选择

$$
\rho\in D\cap\operatorname{acc}(E\cap\lambda)
$$

并让此时的高谓词是 $R$。于是有低处守卫 $R'$，每个 $V_\rho(R')$ 上的适用图先延拓为 $V_\lambda(R)$ 的适用自图并将 $\rho$ 严格移动，再延拓到 $V_\mu(A)$ 上。这个最后的延拓在 $V_\lambda$ 上与中间图逐点相同，故仍使 $\rho$ 严格移动，且 $\rho\in D\cap\operatorname{acc}(E)$。与最小性矛盾。

因此 $\lambda\in D_0$。这对每个 $A,E$ 成立，故得 $G_{\rm small}$，再转为 $G$。关键是中间图在 $\rho$ 的像小于 $\lambda$；若一开始就取要求能越过任意界的最小位置，串接两次并不能满足那个要求。

显然 $\lambda\in D_0$ 时也有 $\neg G(\delta,\lambda,D_0\cap\lambda)$。这里的反射针对 $G$。普通平稳性恰好相反，按第 68 篇，$D_0$ 必有平稳多个普通的自身反射点。

## 76.3　对顶点家族的后果

若 $K(\delta,L)$ 由 $\mathscr C$ 见证，则每个 $D\in\mathscr C$ 都是 $G$ 正的。按 76.2 所得 $D_0$ 仍正，但它不含任何 $\mathscr C$ 的成员。否则对这样的 $T\subseteq D_0$ 应用第 69 篇 69.3，得到 $\lambda\in T$ 且 $G(\delta,\lambda,T\cap\lambda)$，矛盾。

更强地，在 $D$ 的挑战中把 $D$ 本身编入谓词。此时每个响应 $T$ 的每个 $\lambda$ 都有 $G(\delta,\lambda,D\cap\lambda)$。因为对 $T$ 用 69.3 得到至少一个这样的位置，而 $\lambda<\nu$ 属于 $T$ 时有保持 $D$ 的自图把前者送到后者。该断言在 $V_L$ 内判定准确，所以在整个 $T$ 上等值。

因此，即使允许家族按挑战缩小，也不能要求它在全部 $G$ 正集内稠密。这个限制比排除一切平稳集都能作挑战更强，且没有对原先那个存在性的家族本身给出反证。
