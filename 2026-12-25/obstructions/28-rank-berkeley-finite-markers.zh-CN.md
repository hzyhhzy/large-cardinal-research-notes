# 28　分叉图无法在任何有限组序数标记上封闭

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇延续[第 27 篇](27-rank-berkeley-finite-obstructions.zh-CN.md)及[单点稿](../proof-drafts/SingleDraft.md)。只假设 ZF 及 rank Berkeley，先取最小的 rank Berkeley $\delta$。不使用 proto-Berkeley。

可把第 27 篇的有限测试增强成对函数的限制。这里的标记函数在任意预先指定的大序数域上有定义，值却落在一个事先固定的小序数里。

## 1　分叉图和标记函数

按第 27 篇选择封闭 $h>\delta$，令 $\chi$ 大于 $h+\omega$ 及 $h$ 上局部比较秩 $\rho_h$ 的全部值。任取 $R\ge\chi$。选该篇中的 $d,e$，使 $d$ 的源高于 $R+\omega+\omega$，而 $e$ 的源高于 $d(R)+\omega+\omega$。于是

$$
d\restriction\delta=e\restriction\delta,\qquad
k=d(h)<d(R)<e(h)=L .
$$

可以这样选择，因为任意高见证有一个共同的低处序数限制类型，可先选 $d$，再选 $e$。

对 $\xi\le R$ 定义

$$
U_\xi=\{A\subseteq h:d(\xi)\in e(A)\},\qquad
f(\xi)=\rho_h(U_\xi)<\chi.
$$

与单点稿相同，评价函数直接给出 $U_\xi\in\mathcal W_h$。比较秩递归图在源、靶及计算用的高结构中均正确，故

$$
d(f(\xi))=\rho_k(d(U_\xi)).
$$

可额外增大 $\chi$ 使比较秩递归所用的全部辅助对象都属于 $V_\chi$。

## 2　任意一个有限标记集都有无法读出的值

取有限 $A\subseteq R+1$，要求 $h,R\in A$。对 $\gamma<\delta$ 定义 $H_\gamma(A)$ 如下。其成员是可在 $V_{R+\omega}$ 上用 $\delta$、$A$ 的各个成员及任意有限个来自 $V_\gamma$ 的参数唯一定义的序数。

**定理。** 对每个这样的 $A,\gamma$，

$$
f[A]\nsubseteq H_\gamma(A).
$$

特别地，有限个标记不可能以其自身为输入将全部标记值都还原出来。后一个结论也可把 $V_\gamma$ 换为 $V_\delta$，因为一次只需处理有限个定义，各参数秩有共同的严格上界 $\gamma<\delta$。

**证明。** 设结论失败。用 $Z$ 表示所有 $V_h$ 的初等自图 $t$ 中固定 $\delta$、临界点严格介于 $\gamma,\delta$ 之间、且对每个 $\xi\in A$ 都有 $\operatorname{Fix}_h(t)\in U_\xi$ 的图。用第 27 篇的有限序数点名法，同时固定所有 $f(\xi)$，再由比较秩移动引理可知 $Z\ne\varnothing$。

取临界点 $c$ 最小的 $t\in Z$，令 $r=e(t)$。标记测试使 $r$ 逐点固定 $d[A]$，特别固定 $k$ 和 $d(R)$。它还固定 $\delta$，且临界点 $e(c)=d(c)>d(\gamma)$。所以 $r$ 固定 $V_{d(\gamma)}$ 的每个元素。于是，凡是用上述参数在 $V_{R+\omega}$ 唯一定义的序数 $\alpha$，其 $d(\alpha)$ 都由 $r$ 固定。理由是 $d$ 把该定义搬到 $V_{d(R)+\omega}$，而 $r$ 保持这一结构和全部搬运后的参数。

特别地，$r$ 固定每个 $d(f(\xi))$，故固定各 $d(U_\xi)$。于是 $r$ 固定 $d(Z)$ 的最小临界点 $d(c)$。这里 $Z$ 只需用有限个超滤、$\delta,h,\gamma$ 定义，无须把分叉图作为参数。可是

$$
r(d(c))=e(t(c))>e(c)=d(c),
$$

矛盾。$\square$

## 3　有限测试还会给出高处的自图

对任意有限 $A\subseteq R+1$ 含 $h,R$，定义

$$
A'=A\cup f[A].
$$

令 $c(A)$ 为上面 $Z$ 的最小临界点，这次取 $\gamma=0$。则 $c(A)<c(A')$。更强地，在 $V_{R+\omega}$ 上存在临界点正好为 $c(A')$ 的初等自图，固定 $\delta$、$A$ 的所有标记和每个 $U_\xi$，$\xi\in A$。

证明是取通过 $A'$ 测试且临界点最小的 $t$。$r=e(t)$ 固定各 $d(\xi),d(f(\xi))$，故固定 $d(U_\xi)$。把 $r$ 限制到 $V_{d(R)+\omega}$ 后，所得自图的存在性沿 $d$ 拉回即得。该限制及检验其初等性所用的全部对象都在 $d$ 的靶里，因为预先留有另一段 $\omega$ 的高度。若 $c(A)=c(A')$，按上一节最后的论证就有矛盾。

特别地，若 $R$ 预先超过所有 $\lambda<\delta$ 不是 rank Berkeley 的最小反例的检验界，则这一高处自图的临界列在 $\delta$ 共尾。因此，每个在 $V_{R+\omega}$ 中可从 $\delta$、$A$ 中各标记、各 $U_\xi$ 唯一定义的 $\delta$ 以下序数，都严格小于 $c(A')$。这个结论比单纯的最小临界点严格增长更强。

## 4　尚未排除的情况

非封闭性自身不足以给出矛盾。例如，若有一个高处临界点小于 $\delta$ 的自图 $q$，固定 $\delta,h,R$，其临界列在 $\delta$ 共尾，那么对于任意有限序数集 $A$，存在某个应用尾项 $q_n$ 固定 $A$ 的所有成员。最早能做到的 $n$ 及 $\operatorname{crit}(q_n)$ 可以依赖整个 $A$，并不只依赖其中的一个标记。

所以还须利用同一个函数 $f$ 同时给全部标记赋值的特殊性。只把上面得到的有限不可读性重述成“任意序数有限组均可加一个无法读出的低参数”会漏掉这一点。
