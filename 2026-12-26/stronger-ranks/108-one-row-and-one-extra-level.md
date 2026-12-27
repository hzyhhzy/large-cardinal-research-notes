# 108　一族图、共同不动谓词的高一层延长，以及一次支撑检验

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇给出一个表述很短的加强。它只需要**一族**图，及由这族图已经决定的共同不动谓词对应再向上延长一层。相对上界是 [12](12-return-of-the-jump-set.md) 的一次 (R) 响应。下界有 [107](107-fixed-predicates-with-internal-responses.md) 的两种自图和 [103](103-two-jumps-and-a-square-of-actual-embeddings.md) 的实际方块，而且逐步给出传递模型。

## 一　原则

在封闭高度 $L$ 有一族 $H$ 的 $V_L$ 初等自图，具有共同临界点 $a$ 及无界的首跳集 $S$，满足 07 两式。按 107 已有规范对应

$$
                 E(X)=\bigcup_{h\in H}h(X)
                       \quad(X\subseteq V_a),\qquad
                 D=\{Y\subseteq a:a\in E(Y)\}.
$$

要求

$$
       \boxed{\quad
        \exists q:V_{a+2}\prec V_{L+2}\quad
           q\restriction V_{a+1}=E,\qquad S\in q(D).
               \quad}                                          \tag{1}
$$

称为 $\mathsf{Row}(a,L,H,q)$。这里 $\operatorname{crit}(q)=a,\ q(a)=L$ 由对应本身得到，$D=U_q$ 也是每张 $h$ 的临界点测度。$E$ 由 $H$ 唯一决定，未要求它的第二层延长唯一。由 (1)，$S$ 自动平稳。

## 二　只多一层便能恢复任意输入的支撑

取任意 $X\subseteq V_a$。每个 $h\in H$ 保持 $E(X)=q(X)$ 作为谓词，且 $S\in q(D)$。在 $V_{L+2}$ 中可表述“对于谓词 $q(X)$ 有一族满足 07 两式、首跳集属于 $q(D)$ 的响应”，见证正是 $H$。因此沿 $q$ 得到源端相应断言。故

$$
                            P(a,D),\qquad P(L,q(D)).
                                                               \tag{2}
$$

第二项再由第一项沿 $q$ 搬运。

核对秩。每张自图的图是 $V_L$ 的子集，族是 $V_{L+1}$ 的子集，故都可在 $V_{L+2}$ 中量化。图作为初等自图的检验可用集合 $V_L$ 的真值表，对带给定谓词的版本，按公式码和有限参数元组编码同样只需 $V_L$ 的一个子集。应用在图的有界截段上检验即可，所得图也只是 $V_L$ 的子集。测度是 $\mathcal P(L)$ 的子集，它的不可主、正规和完备性只需在上述层次检验。源端同理。于是 (2) 无需为 $q$ 再增加任何秩余量。

不能把“每张 $h$ 保持每个 $q(X)$”扩大为任意 $Z\in V_{a+2}$ 上的 $q(Z)$ 也都由某张非平凡图同时保持。特别若高处延长的图固定 $L$ 且作用高度足以检验高一层参数，单取旧稿 63 的可数检验列的低秩编码，沿 $q$ 下拉这类要求就会遇到那里的障碍。本规则只在 $X\subseteq V_a$ 上要求上述不动性，(1) 的高一层只用于测度和初等搬运。

具体地，把所有 $(n,Y)$ 且 $Y\in B_n^q$ 用标签子集编码成 $Z\subseteq V_{a+1}$。若存在一张 $s:V_{L+1}\prec V_{L+1}$ 临界点低于 $L$，保持 $q(Z)$ 的成员判定，则这件事可在 $V_{L+2}$ 中说出。两个或有限个 $V_{L+1}$ 元素可用标签编码成 $V_L$ 的一个子集，因此 $s$ 的图和所需真值表均可编码成 $V_{L+1}$ 的子集。沿 $q$ 下拉，得到 $s_0$ 在 $a$ 处逐个保持 $Y\in B_n^q$ 的判定。旧稿 63 第五节的对角只用 $Y\in B_n^q\iff s_0(Y)\in B_n^q$，于是给出矛盾。此处不必要求 $s$ 自己有更高的定义域。

## 三　相对下界

由 (2) 及 107 已有同一 $L$ 上的 $\mathsf{Span}(a,L,H)$。还可下降到 $V_L$ 内。由 [19 第三节](19-separating-the-support-from-the-outer-map.md)，$D$ 满足第一幂集真值检验，因为 $q$ 本身在 $a$ 处作证。该检验在 $V_{a+2}$ 内可用有标签的真值表表示，故 $q(D)$ 在 $L$ 处也通过它。实际只需对“$S$ 平稳”这一个固定的第一幂集公式作反射，因而

$$
           \{\gamma\in S:S\cap\gamma
                            \text{ 在 }\gamma\text{ 中平稳}\}\in q(D).
                                                               \tag{3}
$$

也可直接对该固定公式先在 $a$ 处证明所有参数的正确截点集属于 $D$，再沿 $q$ 搬运。

对每个这样的 $\gamma$，取 $k\in H$ 首跳为 $\gamma$。此前的成员都固定 $\gamma$，其限制构成 $H_\gamma$。两式保留，且首跳集就是 $S\cap\gamma$。由于 $P(a,D)$ 和共同测度仍相同，按 107 式 (5)，

$$
                      V_L\models\mathsf{Span}(a,\gamma,H_\gamma).
$$

这些较低族的 $E_\gamma$ 甚至都等于 $k\restriction V_{a+1}$，因而具有真实的完全初等延长到更高的有界余量。这里没有声称 $S\cap\gamma\in k(D)$。若加上这一项，就在较低处再得到 (1)，这在最小的 $\mathsf{Row}$ 目标高度以下不可能。

## 四　相对上界

在 $R(\Theta)$ 的一次响应中，记 $K$ 的共同临界点为 $a$，令 $j$ 见证 (R)，$L=j(a)$。取

$$
        q=j\restriction V_{a+2},\qquad
                  H=K_{<j}\restriction V_L .
$$

由第一式，$H$ 保持全部 $q(X)$ 作为谓词。由 (R)，其首跳集在 $q(D)$ 中，尤其无界。各有界截段的两式均由原族得到。于是 107 的唯一性给 $q\restriction V_{a+1}=E$，证得 (1)。这些数据已在 $V_\Theta$ 内。允许对每个输入取响应时，以序数或闭无界集为标记，还能使 $a$ 任意高。

综上有一条逐步给出传递集合模型的链：

$$
        R\Longrightarrow \mathsf{Row}
         \Longrightarrow \mathsf{Span}
         \Longrightarrow \mathsf{Fork}^+
         \Longrightarrow \mathsf{Grid}
         \Longrightarrow \mathsf{Fork}
         \Longrightarrow 10^+ .
$$

$\mathsf{Row}$ 这一步只由同一族的共同不动谓词和第二层的一次支撑检验定义。其余高度和相容的方块都是下界推导所得。未由这条链给出任何一项独立的相容性证明。
