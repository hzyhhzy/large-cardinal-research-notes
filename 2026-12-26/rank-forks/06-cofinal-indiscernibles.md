# 06　共尾正则基数列和 $\mathrm{HOD}(V_b)$ 上的相对正规超滤

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZF 下设 $\delta$ 为 rank Berkeley。沿用 [01](01-od-coding.md) 到 [03](03-outer-reflection.md) 的 $b,B=V_b,X=V_{b+1},\theta,N=\mathrm{HOD}(B),B_\eta=V_\eta^N$。把 $[\theta]^m$ 编为严格递增的 $m$ 元组。

## 1　结论和模型范围

存在一条外界严格递增的序列 $K=\langle\kappa_n:n<\omega\rangle$，每项为外界正则基数，且

$$
 \sup K=\theta,\qquad B_{\kappa_n}\prec B_\theta .
$$

第一项可以在 $\theta$ 中任意高。它有以下性质。

1. 任给 $A\subseteq\theta$ 属于 $N$，$\kappa_n\in A$ 最终恒真或最终恒假。因而

$$
   F_K=\{A\in\mathcal P(\theta)\cap N:\forall^\infty n\ \kappa_n\in A\}
$$

   是 $\mathcal P(\theta)\cap N$ 上的非主超滤。
2. 任给 $f:\theta\to\theta$ 属于 $N$，如果在 $F_K$ 大集上 $f(\xi)<\xi$，则 $f(\kappa_n)$ 最终恒定。任给 $N$ 中的 $\theta$ 的子集列 $\langle A_\xi:\xi<\theta\rangle$，有

$$
    \forall^\infty n\quad\forall \xi<\kappa_n\quad
      (\kappa_n\in A_\xi\ \longleftrightarrow\ A_\xi\in F_K).
    \tag{1}
$$

   因而相对于 $N$ 中的序列有正规性和 $\theta$ 完备性，也可以取 $B_\eta$ 编号的交，$\eta<\theta$。
3. 若 $\delta$ 是最小 rank Berkeley，则对每个 $\mathrm{OD}(V_\delta)$ 的 $A\subseteq[\theta]^{<\omega}$，存在一个 $n$ 使 $K$ 从第 $n$ 项起在每一固定元数上对 $A$ 齐性。特别允许按外界集合结构 $V_\zeta$ 的真值着色，$\zeta$ 可作序数参数。

第 3 条的参数范围小于前两条。没有断言 $K$ 或 $F_K$ 属于 $N$。在外界 $F_K$ 甚至对任取的可数长列也不完备，每个尾段 $[\kappa_n,\theta)$ 均属于它，全部这些尾段的交为空。符号 $\forall^\infty n$ 表示对所有充分大的自然数 $n$ 成立。

## 2　两组同时移动的图

预先取足够大的集合结构 $M=V_\zeta$，按 [03 §3](03-outer-reflection.md) 加上所需的固定 OD 常元，包括 $B_\eta$、覆盖及 $\pi,C$ 的表。对 $\mathcal P(\theta^{<\omega})\cap N$ 的所有关系，固定一张 OD 枚举

$$
 P:\Gamma\times B\rightharpoonup \mathcal P(\theta^{<\omega})\cap N .
$$

按最小成功的序数定义代码排列即可。相同方法加入 $B_\theta\times\theta$ 的属于 $N$ 的子集的统一表，以及 $[\theta]^{<\omega}$ 的 $\mathrm{OD}(V_\delta)$ 子集的统一表，最后一张只使用 $V_\delta$ 输入及序数下标。选 $\zeta$ 充分高使这些表均在 $M$ 中。

取极限高度 $Z>\zeta+\omega$。用 [02](02-separated-pair.md) 取得 $d,e$，在各自域中固定全部所需资料及 $Z$。域高函数记作 $G_*(y)=H+\omega^2\cdot(y+1)$，其中 $H>Z+\omega^2$ 的选取及标记照 [02 §3](02-separated-pair.md)，并取最小上像 $L$。记

$$
 u=(e\restriction V_{Z+\omega})\circ(d\restriction V_{Z+\omega}),\qquad
 D=d\restriction V_Z,\quad E=e\restriction V_Z,
$$

$$
 Q=E\circ D,\quad R=D\circ D,\qquad
 q_n=u^n(Q),\quad r_n=u^n(R),\quad
 \kappa_n=u^n(\kappa).
$$

$q_n,r_n$ 都是 $V_Z$ 的初等自嵌入，固定全部预定常元。$R$ 与 $Q$ 在 $B$ 上和 $\kappa$ 以下序数上相同，$R(\kappa)=\kappa<Q(\kappa)=L$。由 $u^n$ 搬运，

$$
 r_n(\kappa_n)=\kappa_n<\kappa_{n+1}=q_n(\kappa_n),\quad
 r_n\restriction B=q_n\restriction B,\quad
 r_n\restriction\kappa_n=q_n\restriction\kappa_n.
 \tag{2}
$$

在 $V_{Z+\omega}$ 中可计算各张集合图、序列和有关结构的满足性。由 [03](03-outer-reflection.md) 的 $G(\kappa)$ 沿 $u^n$ 搬运有 $G(\kappa_n)$。若 $\sup K<\theta$，则可数连续性使其为 $u$ 的不动点。由于 $e,d$ 都不减，它同时为两图的不动点，违反 [02 §4](02-separated-pair.md)。故 $K$ 共尾。

**最终固定。** 每个 $\alpha<Z$ 最终被 $q_n,r_n$ 同时固定。在 $V_{Z+\omega}$ 内，$u$ 将序列 $\langle q_n:n<\omega\rangle$ 送到去掉首项的序列。被无穷多项移动的序数集合因此被 $u$ 固定。若非空，其最小元 $\alpha$ 被 $u$ 固定，故 $q_n(\alpha)=u^n(Q(\alpha))=\alpha$ 对每个 $n$ 都成立，矛盾。再用

$$
 q_n=u^n(E)\circ u^n(D),\qquad r_n=u^n(D)\circ u^n(D).
$$

只要 $q_n$ 固定某序数，两个因子就都固定它，故 $r_n$ 也固定。这是[同步尾列论证](../../2026-12-25/main/83-synchronous-tails.zh-CN.md)的集合版。选 $Q$ 时纳入两个因子很重要，只用 $e$ 的迭代不会直接给出对另一因子的最终固定。

## 3　任意序数参数和有界参数的同时反射

对任意固定的有限个序数 $\vec\gamma$，各项低于 $\zeta$，有

$$
 \forall^\infty n\qquad
 (M,\kappa_n,\vec\gamma)\equiv_{B_{\kappa_n}}
 (M,\kappa_{n+1},\vec\gamma).
 \tag{3}
$$

事实上取 $n$ 充分大使 $q_n,r_n$ 都固定 $\vec\gamma$。将 [03 §4](03-outer-reflection.md) 用于 (2)。即使加入 $\vec\gamma$，有界参数的真值表仍是 $\mathrm{OD}(X)$ 短表。相应覆盖宽度小于 $\kappa_n$，可直接从 $\kappa$ 处的结论沿 $u^n$ 搬运。于是两图将整张表送到同一张表。这里只需 (2) 及固定常元，毋须在每一步重新最小化 $L$。

对 $A\in\mathcal P(\theta)\cap N$，用 $P(\gamma,x)$ 表示，$x\in B$，必要时用一元元组作输入。由 (3)，$\kappa_n\in A$ 与 $\kappa_{n+1}\in A$ 最终等价。这给出第 1 条。对序列 $\vec A\in N$，将 $(\xi,\beta)\mapsto(\beta\in A_\xi)$ 作为一个二元关系编码，一次使用 (3) 就有

$$
 \forall^\infty n\quad\forall\xi<\kappa_n\quad
 \kappa_n\in A_\xi\ \longleftrightarrow\ \kappa_{n+1}\in A_\xi .
$$

固定这样的 $n$ 和 $\xi<\kappa_n$ 后，以后每一步仍能使用同一 $\xi$。这就证明 (1)。特别若整列各项都在 $F_K$，其对角交也在 $F_K$。同理若用 $B_\eta$ 编号，使用 $B_\theta\times\theta$ 的关系表，取 $\eta<\kappa_n$ 后可同时允许全部 $B_\eta$ 参数。

对回归 $f$ 使用其图的编号，取 $\xi=f(\kappa_n)<\kappa_n$ 作参数。由 (3) 得 $f(\kappa_{n+1})=\xi$，故最终恒定。

## 4　保留早期各项而平移后缀

为证明第 3 条，还要用到最小上像。下述论证是对[低端边界分析](../rank-berkeley/06-fork-endpoint.md)的迭代使用。令 $T=G_*(\kappa)$，$d_0=d\restriction V_T$，令 $\mathcal A$ 为 $V_T$ 上固定全部所需序数标记 $p$ 及 $\kappa$、临界点低于 $\delta$ 的初等自图。于是 $d_0\in\mathcal A$。对所有 $t\in\mathcal A$，

$$
 d_0\cdot t\in\mathcal A,\qquad e(t)(\kappa)=\kappa,\qquad
 e(t)\restriction V_T\in\mathcal A .
 \tag{4}
$$

应用 $d_0\cdot t$ 是对 $t$ 的有界限制取 $d_0$ 像后求并。初等性按[有界真值表证明](../../2026-12-25/main/83-synchronous-tails.zh-CN.md)，该证明适用于任意极限高度。应用保持共同固定的标记。$d_0\cdot t$ 与 $e(t)$ 在 $B$ 上相同。若 $e(t)$ 移动 $\kappa$，则 $\kappa<e(t)(\kappa)<L$，因为 $e(t)$ 固定 $L$。两图的域高 $G_*(\kappa),G_*(L)$ 足够，违反 $L$ 的最小性。最后 $e(t)$ 固定 $\kappa$ 及 $H$，故固定 $T$ 并可限制。

若 $z=t\restriction V_Z$，$t\in\mathcal A$，则 $u(z)$ 也有这种形式。先用 $d_0\cdot t$，再用 (4) 后两项即可。这里 $Z$ 是固定标记，所以限制与这些操作相容。归纳得出每个 $u^n(D)$ 有这样的延拓，故固定 $\kappa$。当 $n\ge1$ 时，$u^n(E)$ 与 $u^n(D)$ 在 $\kappa_n$ 以下的序数上相同，故也固定 $\kappa$。无需 $u^n(E)$ 的相应延拓。于是 $q_n$ 在 $n\ge1$ 时固定 $\kappa$。又 $q_{n+1}=u(q_n)$，因而

$$
 q_n(\kappa_i)=
 \begin{cases}
 \kappa_i,&i<n,\\
 \kappa_{i+1},&i\ge n.
 \end{cases} \tag{5}
$$

后一行只用 $u^n(Q)(u^n(\kappa_{i-n}))=u^n(\kappa_{i-n+1})$。前一行由 $i=0$ 的结论沿 $u$ 搬运给出。

## 5　齐性

若 $\delta$ 是最小 rank Berkeley，可在最初的标记里纳入每个 $\lambda<\delta$ 不是 rank Berkeley 的反例表，对非基数等位置填默认值。设 $c=\operatorname{crit}(u)$。则 $\sup_{n<\omega}u^n(c)=\delta$。否则该上确界 $\lambda$ 是 $u$ 固定的不可数基数。对应反例 $\alpha<\lambda\le\beta$ 被 $u$ 逐点固定，故 $\alpha<c$，因为 $[c,\lambda)$ 上没有不动点。但限制到 $V_\beta$ 即得到反例禁止的图。所需高度在选图前界住即可。因此 $\operatorname{crit}(q_n)=u^n(c)$ 最终高于任何给定的 $\gamma<\delta$。

若 $A\subseteq[\theta]^{<\omega}$ 属于 $\mathrm{OD}(V_\delta)$，则 $q_n(A)=A$ 最终成立，序数输入由第 2 节最终固定，低输入由临界点固定，统一表是固定常元。式 (5) 说明，对任一充分晚的 $m$，考察 $K$ 的尾部有限递增元组时，可以保留 $m$ 前面的项，将从 $m$ 起的项全部向后平移一格，而不改变 $A$ 的真值。从某个固定尾部的最初 $k$ 个位置出发，反复使用这类平移可得到该尾部任意指定的 $k$ 个位置。先调首项，再调第二项，依此类推。所有元数共用同一尾部，证明第 3 条。
