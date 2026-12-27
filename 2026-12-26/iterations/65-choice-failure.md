# I1 有界种子交模型中一个精确的选择失败

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [62](62-i1-intersection.md) 的 I1 设定。令 $M_\cap=\bigcap_{n<\omega}L(T_n)$，$T_n=R(u^{\circ n})$，$u_{n+1}=u_n\cdot u_n$。凡只用 62 前两节的结论亦适用于 [63](63-two-low-parts.md) 中的 $P_\cap$。

**定理。** 存在 $H\in M_\cap$，定义域为 $\omega^\omega$，每个 $H(f)$ 非空、可良序、大小至多 $\lambda$，且对任意 $\mathcal F\subseteq\omega^\omega$，

$$
  H|\mathcal F \text{ 在 } M_\cap \text{ 有选择函数}
             \iff \mathcal F\text{ 在 }\le^*\text{ 下有上界}.
                                                                    \tag{1}
$$

每个 $H(f)$ 的所有成员均可用 $T_\infty$ 的成员编码。$\mathcal F$、有上界的检验、$\mathfrak b$ 和所需实数良序都在共同 $V_\lambda$ 中。因此 $M_\cap$ 违反 $\mathrm{AC}_{\mathfrak b}$，也违反 $\mathrm{DC}_{\mathfrak b}$，其中 $\mathfrak b$ 是最小无界函数族的大小，并且 $\mathfrak b<\kappa_0$。

## 1. 每个单独的类及整个参数族

对 $f\in\omega^\omega$，在外部取

$$
             w_f(n)=u_n|V_{\kappa_{f(n)}} .
$$

整列 $w_f$ 在 $M_\cap$，用 62 式 (3) 下的说明。取 $H(f)$ 为所有与 $w_f$ 逐项最终相等的 $V_\lambda$ 值序列。由于任意有限改动都在 $M_\cap$ 可作，这个类作为集合在所有模型中相同。它可由 $V_\lambda^{<\omega}$ 满射，故在交内可良序，大小至多 $\lambda$。

关键是 $H$ 整体也属于交。逐个固定 $m$，$M_m$ 用参数 $u_m$ 便可统一对所有 $f$ 作出 $w_f$ 从第 $m$ 位开始的尾列，因为 $\vec\kappa$ 整列已在 $M_m$，只需把 $u_m$ 继续作自应用。对任何有限开头求最终相等类都是同一个 $H(f)$。因此每层计算出同一张 $H$。这里不要求逐个 $f$ 同时取得实际的有限开头。

若存在 $g$ 最终支配 $\mathcal F$ 的每个成员，取单个 $w_g\in M_\cap$。要给 $f\in\mathcal F$ 选代表，在 $f(n)\le g(n)$ 时取 $w_g(n)$ 限于 $V_{\kappa_{f(n)}}$，其余位置填空集。所得代表逐项最终正确，且在交内统一计算。

## 2. 任何选择表迫使有上界

反设 $\mathcal F$ 无界，$c\in M_\cap$ 是相应的选择表。在外部定义

$$
    N(f)=\min\{m:\forall n\ge m\quad c(f)(n)=w_f(n)\}.
$$

整张 $N$ 的秩远小于 $\lambda$，故也在 $M_\cap$，尽管上式用于定义它的实际 $u_n$ 不在该处。

若每个 $n$ 对应的

$$
                  \{f(n): f\in\mathcal F,\ N(f)\le n\}
$$

都有有限界，逐点取界即得对 $\mathcal F$ 的最终支配函数，矛盾。所以某个 $n$ 的该集合无界。在交内用 $c,N$ 取

$$
                 \bigcup\{c(f)(n):f\in\mathcal F,\ N(f)\le n\}.
$$

它恰是 $u_n$，这与 $u_n\notin T_\infty$ 矛盾。得到 (1)。

## 3. 更强的外部交与边界

在外部 ZFC 的 I1 情形，若改取 62 §3 的 $\bigcap_n\mathcal V_n$，上述论证也逐字成立。各层从内部延伸子及其有限继续迭代统一定义尾交，故该交满足 ZF，且 $V_{\lambda+1}$ 仍是 $T_\infty$。因此即使每个 $\mathcal V_n$ 都满足 ZFC，交仍不满足 $\mathrm{AC}_{\mathfrak b}$。特别它不能是 $\mathcal V_\omega$ 的通常集合强迫泛型扩张。这一点区分了这里的迭代和 [Hayut §3.1](https://arxiv.org/pdf/2308.05553#page=11) 中长度低于临界点第一像并有额外闭包要求的延伸子。

上述结论只对包含整张 $H$ 的交模型作出。逐个 $f$ 的每个选择项都可以放入 $L(T_\infty)$，因为其平坦码在 $T_\infty$。仅凭此处的证明，不能将 $H$ 整体也放入该模型。同样，(1) 判定这一个族的所有限制，不声称交模型满足更短长度的一般选择公理。
