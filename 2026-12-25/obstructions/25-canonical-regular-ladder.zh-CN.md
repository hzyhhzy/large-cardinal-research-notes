# 25　临界点的可数层列恰好爬完全部完备超滤的秩

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 24 篇](24-first-gap.zh-CN.md)的假设与记号。本文只需一张高处的低临界点自图 $q$ 固定 $h$。假设可以由一个普通 Berkeley 基数给出，并且可在其下无界多个 $h$ 处得到。这里的所有结果均为必要条件。

用 $\mathscr U_h$ 表示 $h$ 上所有 $h$ 完备超滤，包含主超滤。取[第 63 篇](../main/63-countable-test.zh-CN.md)的比较秩 $\rho$，它按整个 $\mathcal W_h$ 求秩。记

$$
o(D)=\operatorname{otp}({}^hh/D),\qquad
K=\sup_{D\in\mathscr U_h}(\rho(D)+1).
$$

若 $Y$ 是一个集合，$\Theta(Y)$ 记为所有从 $Y$ 的子集满射可及的序数的上确界。这里的 $Y$ 都可把有限标签编码进去。

**结论。** 对向外图 $p$，令

$$
D_\eta=\{A\subseteq h:\eta\in p(A)\},\qquad
s_0=h,\qquad s_{n+1}=\rho(D_{s_n}).
$$

则此列由严格递增的正则基数组成，且

$$
K=\sup_{n<\omega}s_n=\sup_{D\in\mathscr U_h}o(D)<\Theta(\mathcal P(h)),\qquad
\operatorname{cf}K=\omega.
$$

特别地，列本身可依赖 $p$，但其极限只依赖 $h$。这里从 $q$ 推出了可数共尾，不能因 $K$ 的定义而先验地把它当作正则基数。

## 一　所有完备超滤及其层

[第 24 篇](24-first-gap.zh-CN.md)第二节的证明全程只需 $D$ 是 $h$ 完备的。具体而言，$p(D)$ 为 $L$ 完备，按 $\eta<L$ 所定义的 $D_\eta$ 分型。每种型由其首次出现位置良序，且总型数小于 $L$。每个不同于 $D$ 的型有某个 $A\in D$ 在该型取值为假，故那个型的补集属于 $p(D)$。于是 $D$ 本身在 $p(D)$ 几乎处处出现。由此每个 $D\in\mathscr U_h$ 都有种子，$\mathscr U_h$ 可良序且包含于 $\mathcal W_h$。每个 $\rho$ 层在 $\mathscr U_h$ 中大小小于 $h$，并且其中每个成员都能用一个 $A\subseteq h$ 隔离。

由第 63 篇中的临时秩构造，对 $D$ 的所有前驱有一个严格尊重比较关系的映射到 $o(D)$，故 $\rho(D)\le o(D)$。在 $h$ 上用序数配对编码函数，有

$$
o(D)<\Theta(\mathcal P(h))<L.
$$

因此 $K\le\Theta(\mathcal P(h))$。第 24 篇已证明 $h<\rho(D_h)$。

## 二　按种子读取每个初段

对 $h\le\eta<K$，令

$$
B_\eta=\{p(f)(\eta):f:h\to V_h\},\qquad
\sigma_\eta=\min(\mathrm{Ord}\setminus B_\eta).
$$

和第 24 篇一样，$B_\eta$ 对 $V_L$ 内以有限个本集合参数作的唯一定义封闭。因 $\eta\in B_\eta$ 且 $h$ 是首个满足 $\Theta(\mathcal P(\alpha))>\eta$ 的序数 $\alpha$，可得 $h\in B_\eta$。对 $x\subseteq V_h$ 取 $\alpha\mapsto x\cap V_\alpha$，在 $\eta$ 处搬运后再与 $V_h$ 相交，故 $X=V_{h+1}\subset B_\eta$。

若 $\gamma\in B_\eta\cap K$，从 $\gamma$ 读出首个不小于 $\gamma$ 的已实现的 $\mathscr U_h$ 秩 $\mu$，则 $\mu\in B_\eta$。该层任何 $D$ 都可用隔离集和 $\mu$ 读出，故属于 $B_\eta$。因为 $o(D)\ge\mu$，每个 $\beta<\gamma$ 都可由 $D$ 和一个 $h\to h$ 的代表函数读出，故属于 $B_\eta$。这就证明 $B_\eta\cap K$ 是初段。

另一方面 $D_\eta\notin B_\eta$。否则写 $D_\eta=p(w)(\eta)$，再取 $g:h\to h$ 满足 $p(g)(\eta)=h$。按递归定义

$$
\alpha\in A\iff A\cap\min(\alpha,g(\alpha))\notin w(\alpha).
$$

沿 $p$ 搬运，在 $\eta$ 处得 $\eta\in p(A)\iff A\notin D_\eta$，矛盾。由层隔离亦有 $\rho(D_\eta)\notin B_\eta$。因此

$$
\boxed{\quad B_\eta\cap K=\sigma_\eta,\qquad
\eta<\sigma_\eta\le\rho(D_\eta)<K.\quad}
$$

再给定任意 $D\in\mathscr U_h$，取 $\eta=\max(h,\rho(D))$。此时 $D\in B_\eta$。所以 $o(D)$ 以下所有序数在 $B_\eta$，而 $o(D)$ 本身也在 $B_\eta$，故 $o(D)<\sigma_\eta<K$。由 $\rho(D)\le o(D)$ 和 $K$ 无最大层即得 $\sup_D o(D)=K$。

## 三　全部测试的极限必须是 $K$

对 $\beta<\sigma_\eta$，择任意一个代表函数 $f:h\to h$，使其在 $D_\eta$ 商中的序号为 $\beta$。把函数商送到 $B_\eta\cap\mathrm{Ord}$ 的映射 $[f]\mapsto p(f)(\eta)$ 是保序双射，且在 $\sigma_\eta$ 以下恒等。因此

$$
D_\beta=f_*D_\eta
$$

可从 $D_\eta,\beta$ 唯一定义，与代表选择无关。

令 $\lambda=\sup_n s_n\le K$。若 $\lambda<K$，则 $\lambda<\sigma_\lambda$，可以从单个 $D_\lambda$ 读出每个 $D_{s_n}$。具体地，从 $h$ 起逐次取商中给定序号的代表所导出的像超滤，再取其 $\rho$。这里不必把 $\lambda$ 作为额外参数。

按第 24 篇第二节，取 $q$ 的应用尾项固定 $\rho(D_\lambda)$。它便固定 $D_\lambda$ 及所有 $D_{s_n}$，又固定 $h$ 而临界点小于 $h$。这与第 63 篇矛盾。故 $\lambda=K$。

## 四　每个标准种子的下一层恰是首个遗漏，并且正则

证明 $\sigma_{s_n}=s_{n+1}$。首步是第 24 篇。设 $\eta=s_n$ 且 $n>0$，归纳假设给出 $\sigma_{s_{n-1}}=\eta$。因 $\rho(D_{s_{n-1}})=\eta$，层隔离给出 $D_{s_{n-1}}\in B_\eta$。第三节的读取公式说明，利用它和 $\eta$ 就可在 $B_\eta$ 内定义整张表

$$
A\longmapsto p(A)\cap\eta
=\{\beta<\eta:A\in D_\beta\}\qquad(A\subseteq h).
$$

若 $E\lhd D_\eta$ 由 $w$ 见证，则 $p(w)(\eta)\in B_\eta$，且

$$
A\in E\iff p(A)\cap\eta\in p(w)(\eta).
$$

因此 $E\in B_\eta$。对任意 $W\in B_\eta\cap\mathcal W_h$，其每个前驱亦在 $B_\eta$，因为地方超滤表可编码在 $X$。沿比较关系归纳得 $\rho(W)<\sigma_\eta$，证明同第 24 篇第三节。应用于 $D_\eta$ 的所有前驱，便有 $\rho(D_\eta)\le\sigma_\eta$，从而等号成立。

此时第 24 篇第四节的连续性证明也适用。改用 $D_\eta$ 取商，并在测试集的定义中额外允许参数 $\eta$。具体地，若 $\nu=\operatorname{cf}(\sigma_\eta)<\sigma_\eta$，取所有非平凡 $t:V_h\to V_h$ 满足 $\mathrm{Fix}(t)\in D_\eta$，商映射 $b_t([f])=[t^+(f)]$ 把 $\sigma_\eta$ 映入自身且在 $\nu$ 连续。此集非空，因为可取 $q$ 的尾项同时固定 $\eta,\sigma_\eta$，从而固定 $D_\eta$。对测试集中临界点最小的 $t$，有 $r=p(t)$ 固定 $\eta$，由 $\eta$ 读出 $h$，故也固定 $h$。在 $\sigma_\eta$ 以下 $b_t$ 恰是 $r$ 的作用，故由连续性得到 $r(\sigma_\eta)=\sigma_\eta$。于是 $r$ 固定 $D_\eta$ 及整个测试集，与移动最小临界点矛盾。这就证明每个 $s_n$ 正则。

## 五　$\Theta(\mathcal P(h))$ 的共尾性不同

令 $Y=\mathcal P(h)$。证明 $\operatorname{cf}\Theta(Y)\ge h$。否则取长度 $\nu<h$ 的共尾列，对每项 $\beta_i$ 考虑所有 $Y$ 上部分满射到 $\beta_i$ 的集合 $F_i$。这些集合及其列可能超过 $V_{h+\omega}$，改用 $Y$ 的子集上的预良序作编码，均可置于 $V_{h+\omega}$。在源中只对编码集合求小命中族，不需要初等搬运 $\beta_i$。

对 $\langle F_i:i<\nu\rangle$ 这些非空编码集合应用第 24 篇第二节的小收集。具体地，$\bigcup_i F_i$ 本身的秩小于 $L$，其逐点 $p$ 像组成的集合可被秩小于 $L$ 的域编号，且命中全部 $p(F_i)$，故源中有能被某个 $V_\xi,\xi<h$ 的子集编号的命中族 $F$。把 $F$ 限制在 $\bigcup_i F_i$ 内。

对每个 $x\in Y$，求所有 $R\in F$ 给它的预良序序号之集。这个序数集的序型小于 $h$，否则低秩域可部分满射到 $h$。故 $Y\times h$ 可通过先给 $x$，再按序号取其中一值，部分满射到 $\Theta(Y)$。但 $Y\times h$ 可编码在 $Y$ 内，与定义矛盾。因此 $K<\Theta(Y)$。

## 六　共尾列不能统一定义

不能在 $V_L$ 中由 $h$、任意有限个 $X$ 参数和任意有限个序数参数定义一个 $X$ 的子集上的函数共尾到 $K$。若有，先按给定公式对所有可行序数参数元组取最小元组，再得一个仅用 $h$ 和那些 $X$ 参数定义的共尾函数。其每个输入都在 $B_h$，每个输出便在 $B_h\cap K=s_1$，矛盾。这也排除了自然数列的同类定义。

所以 $K$ 的特殊性在于，它在外部可数共尾，但低参数只读到有界初段。第 63 篇的测试在此恰好利用了整条外部共尾列。
