# 109　迭代模型中的不动超滤精确对应原宇宙的超滤

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[107](107-traces.zh-CN.md)、[108](108-descent-and-image.zh-CN.md)。简记 $i_n=i_{n\omega}$，$N=N_\omega$，$T$ 为 $N$ 上的移位图，$k:N\to N'$ 为 $N$ 沿 $T$ 迭代到本身的第一极限处所给的箭头。取 $h>\nu$ 封闭，$\nu$ 为原图 $q$ 的临界列上确界。星号代表 $i_n$ 处的最终像，下箭头代表与 $N$ 相交。两者须分清。

## 1　全部不动点

称 $x$ 稳定，若从某个 $n$ 起所有 $Q_m$ 固定 $x$。这一条不要求 $x$ 的成员稳定。于是

$$
x\longmapsto x^*=\text{最终的 }i_n(x)
$$

把稳定对象与 $N$ 中 $T$ 的不动点一一对应。对任何有限多个稳定参数，该映射保持并反映纯集合论公式在 $V,N$ 中的真值。

事实上，$T(i_n(x))=i_n(Q_n(x))$。每个 $y\in N$ 可写成 $i_n(x)$，若 $T(y)=y$ 则 $Q_n(x)=x$。由 $Q_n\cdot Q_n=Q_{n+1}$，

$$
Q_{n+1}(Q_n(x))=Q_n(Q_n(x)),
$$

故 $Q_{n+1}(x)=x$，依次得到稳定性。反向直接。对给定的有限个参数取同一充分大的 $n$，即得单射及所说的公式双向保持。这些等式可用 [Schlutzenberg，Lemma 3.3–3.4](https://arxiv.org/pdf/2002.01215#page=6) 的极限箭头。对序数，另由 [Lemma 3.6](https://arxiv.org/pdf/2002.01215#page=7) 有 $\alpha^*=k(\alpha)$，故

$$
\operatorname{Fix}(T)\cap\mathrm{Ord}= k[\mathrm{Ord}].
\tag{1}
$$

特别地，[107](107-traces.zh-CN.md) 给出 $\mathcal W_h$ 全部成员的稳定性，[108](108-descent-and-image.zh-CN.md) 给出 $h^*=h$，故

$$
\boxed{\quad\mathcal W_h^V\ \overset{*}{\cong}\
\{W\in\mathcal W_h^N:T(W)=W\}.\quad}
\tag{2}
$$

它保持反映 $\lhd$，以及正规性、$h$ 完备性等性质。上述右边的集合在 $N$ 内形成，因 $T$ 在 $N$ 内可作类参数。若另有外部 $h$ 完备超滤全属于 $\mathcal W_h$ 的结论，这些超滤就精确对应于内部 $T$ 固定的 $h$ 完备超滤。

在 $N$ 中把 $\lhd_N$ **限制到右边这批超滤后**重新求秩。其值在 $D^*$ 上恰好是 $\rho_h^V(D)$，因 (2) 是同构且给定良基关系的秩函数绝对。未限制的秩则为 $k(\rho_h^V(D))$。这样即使不以 $V$ 作参数，$N$ 也可用 $T$ 和 $h$ 恢复原比较秩。它还能在同一批对象上算出每个外部超滤的迹，见下一节。

## 2　仅换了底集的编号

对 $D\in\mathcal W_h$，记 $W=D^*$，$f=k\restriction h$。由 [63 的末节](../main/63-countable-test.zh-CN.md) 在 $N$ 中用于 $T,W$，有 $\operatorname{Fix}(T)\cap h\in W$。由 (1) 和 $k(h)=h$，即

$$
f[h]\in W.
$$

而 $D^\downarrow=\{A\in\mathcal P^N h:k(A)\in W\}$。在 $f[h]$ 上，$k(A)$ 恰与 $f[A]$ 相同。所以

$$
\boxed{\quad D^*=f_*D^\downarrow .\quad}
\tag{3}
$$

这里 $f_*D^\downarrow=\{B\in\mathcal P^N h:f^{-1}(B)\in D^\downarrow\}$。$f$ 在 $N$ 中是严格递增单射。因此在 $N$ 中对同一目标序数取函数商，$W$ 和 $D^\downarrow$ 有同一序型。与 107 的外部等号联用，得到

$$
\boxed{\quad k(o_h^V(D))=o_h^N(D^*)=o_h^N(D^\downarrow)=o_h^V(D).\quad}
\tag{4}
$$

特别地，**一个** $k$ 同时固定 $h$ 上每个可比较超滤的 $h$ 值函数商序型。这是关于商序型的结论，不能把比较秩直接代进去。原因在于 (3) 的换编号未必保留以全部前驱计算的秩。108 的主超滤例子仍成立。

对非主正规测度，(3) 还给出 $D^*=D^\downarrow$。否则 $\{f(\alpha):\alpha<f(\alpha)\}$ 属于 $W$，而 $f(\alpha)\mapsto\alpha$ 在其上为退行单射，违反正规性。更一般地，

$$
 D^*=D^\downarrow\quad\Longleftrightarrow\quad
 \{\alpha<h:k(\alpha)=\alpha\}\in D^\downarrow .
$$

反方向用 (3)。正方向若右边失败，在 $h$ 上按序数递归取二染色，使 $f(\alpha)>\alpha$ 时 $\alpha$ 与 $f(\alpha)$ 异色。因 $f$ 单射，这个递归可行。于是两个超滤不可能相同。

## 3　能读出哪些集合

在 $N$ 中，$T,h$ 给出全部 $\mathcal W_h$ 成员的迹、真实的 $\lhd$ 关系和真实的秩表，做法为先求 (2)，再按 (3) 拉回。即使不知道 $D^\downarrow$ 在 $N$ 内的全部前驱，也能求出其外部秩。这里没有说任意外部的超滤序列的迹序列也在 $N$。

若 $Z$ 为所有 $o_h^V(D)$ 组成的集合，则 $Z\in N$，因为它由 $h$ 在 $V$ 中定义且每个成员都是序数。$k(Z)$ 正好是 $N$ 内所有商序型组成的集合。由 (2)–(4) 得到

$$
Z=\{o_h^N(W):W\in\mathcal W_h^N,\ T(W)=W\}\subseteq k(Z).
$$

以上论证对任意固定的纯集合论公式定义的超滤子族成立，只须其参数被 $i_n$ 最终逐项送回原值。尤其可限于 $h$ 完备超滤。这没有证明 $k(Z)=Z$，也不能从每个成员被 $k$ 固定推出集合本身被固定。
