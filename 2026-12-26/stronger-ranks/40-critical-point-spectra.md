# 40　支持条件自动保持临界点集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [37](37-all-bounded-predicates.md) 与 [38](38-ordinal-closure.md)。给任一 $w:k\to H_k$ 属于 $W'$，把它作为图谓词。令

$$
 \begin{aligned}
 \mathcal J_w&=\{j:(\mathfrak H_k,w)\prec(\mathfrak H_k,w):
                             \operatorname{crit}(j)<d\},\\
 C_w&=\{\operatorname{crit}(j):j\in\mathcal J_w\},\\
 F_j&=\{\alpha<k:j(\alpha)=\alpha\}.
 \end{aligned}
$$

所有候选图都是 $W'$ 中的图。给定 $Z\subseteq d$，$j(Z)$ 表示在 $H_k$ 中取像，因为 $Z\in X\subseteq H_k$。

**定理。** 对每个 $j\in\mathcal J_w$，

$$
       F_j\in D_*\quad\Longrightarrow\quad j(C_w)=C_w.
                  \tag{1}
$$

特别地，若 $c=\operatorname{crit}(j)$ 且 $F_j\in D_*$，则

$$
           C_w\cap c\in\{A\subseteq c:c\in j(A)\}.
                  \tag{2}
$$

右侧是 $c$ 上的非主正规 $c$ 完备超滤。由是 $c$ 不可能为 $C_w$ 的最小成员或孤立成员。

## 一　证明

令 $r=v(j)$。由 $F_j\in D_*$ 知 $r(k)=k$，所以 $r$ 在 $H_\ell$ 上保持 $H_k$ 及 $\mathfrak H_k$ 所用的各谓词。又由 [38 第三节](38-ordinal-closure.md) 知 $v(w)\restriction k=u(w)$，故 $r$ 保持这一限制。作为 $k$ 长的 $H_k$ 值序列，$u(w)$ 在 $H_\ell$ 内，见 38 对 $\ell$ 的结论。

$u(C_w)$ 正是由 $\mathfrak H_k,u(w)$ 算出的临界点集。该计算在 $H_\ell$ 中正确，因为 $H_\ell\prec\mathfrak H$，且 $\mathfrak H_k$ 和 $u(w)$ 都是可用参数。于是 $r(u(C_w))=u(C_w)$。但 $C_w\subseteq d$，故 $u(C_w)=v(C_w)$。由

$$
                      v(j(C_w))=v(j)(v(C_w))=v(C_w)
$$

和 $v$ 单射得 (1)。将 $c\in C_w$ 代入并注意 $j(c)>c$，就得到 (2)。完备性和正规性可按临界点处的通常计算检验。有关 $c$ 的子集、序列和退缩函数均在模型内。

## 二　可以保持更多低处对象

同样的证明给出如下结论。设 $Z\in H_k$，能够从 $\mathfrak H_k,w$ 在 $\mathfrak H$ 里唯一定义，还可用 $j$ 固定的 $H_k$ 参数。则 $j(Z)=Z$。事实上 $u(Z)=v(Z)$，且 $r$ 固定附加参数的 $v$ 像，它们也等于对应的 $u$ 像。由 $H_\ell\prec\mathfrak H$ 可在 $H_\ell$ 中读出 $u(Z)$，再沿 $v$ 反推即可。

例如从 $C_w$ 开始，每次只允许同时固定先前全部临界点集的图，重新计算临界点集。每个 $F_j\in D_*$ 的 $j\in\mathcal J_w$ 都属于这些有限步后的候选族。更一般地，若每一步得到的集合按序数递归唯一规定，则对任意固定的递归长度 $\zeta<k$，只要 $j\restriction\zeta$ 为恒等，该图就逐项保持所有这些由较小下标定义的 $d$ 的子集。

## 三　为什么还没有最小临界点矛盾

按 [37](37-all-bounded-predicates.md)，每个 $w$ 都有通过 $D_*$ 的图。按 (2)，所有这类图之前都有同一 $\mathcal J_w$ 中临界点更低的图。它们未必仍然通过 $D_*$。

若对某个 $w$ 发现

$$
       C^*_w=\{\operatorname{crit}(j):j\in\mathcal J_w,\ F_j\in D_*\}
$$

也能如第二节一样只用 $\mathfrak H_k,w$ 定义，就会矛盾。取通过的图中临界点最小的一张，第二节要求它保持 $C^*_w$，故固定其最小成员。但 [36](36-the-seed-cut.md) 已有 $D_*\notin H_\mu$，不能在较低段里直接当作这样一个附加参数。
