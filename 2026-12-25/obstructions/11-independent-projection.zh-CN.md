# 任选向外图，且不要求它导出原先的端点测度

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇使用[上一稿](10-lower-high-measure.zh-CN.md)的 $A_{<\gamma}(h,U),A(h,U),D\prec W$。在 ZF 中，$A(h,U)$ 配合任意一张足够高的外图，即能得到该图导出测度的严格前驱，保留一段高处回应能力。外图不必有固定像的行。

## 一　一条行给出尾段所有小高度的测度良序

设 $K=(k_i)_{i<h}$ 是一个 $V_h$ 上的吸收行，临界点 $d$，且 $k_i(d)=b_i$。不要求有任何大端点集。给任意封闭高度 $d<\alpha<h$，取 $j=k_\alpha$。

$$
\kappa=j(\alpha)>j(d)=b_\alpha\ge\alpha.
$$

$\kappa$ 也是封闭高度。对 $\alpha$ 上的任意正规测度 $M$，定义

$$
s_\alpha(M)=\min\bigcap_{X\in M} j(X).
$$

这是有定义的。每个 $j(X)$ 属于 $\kappa$ 上的正规测度 $j(M)$，但这些集合一般有不可良序的下标。为在无选择条件下检验，用

$$
p_\beta=\{X\in M:\beta\in j(X)\}\quad(\beta<\kappa).
$$

可能出现的不同 $p_\beta$ 都属于 $V_{\alpha+3}$。它们按首次出现的下标排列，该下标在 $\kappa$ 中有界，否则就有 $V_{\alpha+3}$ 的子集共尾映到 $\kappa$，违反封闭性。故按相同 $p_\beta$ 划分的各块不足 $\kappa$ 个，且给出了实际良序。由 $\kappa$ 完备性，有一块属于 $j(M)$。对于该块中每个 $\beta$，必有 $p_\beta=M$，否则这块会与某个 $j(X)\in j(M)$ 不交。交集不仅非空，而且属于 $j(M)$。

若 $M\ne M'$，取 $X\in M$ 且 $\alpha\setminus X\in M'$，两个下标就落在 $j(X)$ 的两侧。所以 $s_\alpha$ 单射。这给出所有封闭 $d<\alpha<h$ 上正规测度族的**同时良序**。无须在各 $\alpha$ 另选图或另选良序。

这种用最小交点区分测度的思路与 Goldberg 的 [Measurable cardinals and choiceless axioms，第 3.6 引理](https://arxiv.org/pdf/2106.05916#page=13) 相近。这里直接利用行的第 $\alpha$ 张图会移动 $\alpha$，既没有假设超滤之间可比较，也没有使用一般的选择原理。

## 二　只给一张外图

假设 $A(h,U)$，并给定

$$
e:V_{\gamma+\omega}\longrightarrow V_\eta,\qquad \operatorname{crit}(e)=h,\qquad
V=\{X\subseteq h:h\in e(X)\},
$$

其中 $\gamma>h+\omega\cdot 4$。$V$ 在此公式及下文表示正规测度，秩段仍写为 $V_\alpha$。不要求 $e(h)>\gamma$，也不要求 $V=U$。

由 $A(h,U)$ 取任意一行限制到 $V_h$，使用第一节所得的同时良序。对 $d<\alpha<h$ 定义

$$
\mathcal B_\alpha=\{M:M\text{ 是 }\alpha\text{ 上的正规测度，且 } A_{<\gamma}(\alpha,M)\}.
$$

只在 $\alpha$ 为封闭高度时使用这一族。令 $R$ 为这些位置中 $\mathcal B_\alpha\ne\varnothing$ 的位置。在 $V_\eta$ 中，$U$ 可证 $A_{<e(\gamma)}(h,U)$，因为它在实际宇宙中成立，见证只需各目标之上有限层秩。于是 $h\in e(R)$，即 $R\in V$。

对 $\alpha\in R$ 取第一节良序下 $\mathcal B_\alpha$ 的最小项 $F_\alpha$，其他位置填空。沿 $e$ 搬运，得

$$
D=e(F)(h)=\Sigma_V F,\qquad D\prec V,\qquad A_{<e(\gamma)}(h,D).
$$

这里 $e(F)(h)=\Sigma_V F$ 仍由 $e(X)\cap h=X$ 直接检验，严格不同由截断对角证明。关于 $A_{<e(\gamma)}$ 的断言从 $V_\eta$ 向外绝对。这次根本无须让回应行点名 $e$。

## 三　所有外图及其局限

若对无界多个 $\gamma$ 存在上述外图，就可取同一对 $V,D$ 使

$$
D\prec V,\qquad A(h,D)
$$

且 $V$ 本身可由无界高定义域的外图导出。理由是所有测度对只组成一个集合，每一对若只有有界适用范围，合取其最小上界就会有总上界。若最初那些图都可导出 $U$，可直接取 $V=U$。

设 $A(h,U)$，而 $h$ 是任何测度能支持 $A$ 的最小高度。如果有上述任意高定义域的外图，则对每个 $\gamma$ 都有更小的 $\alpha<h$ 和 $M$ 满足 $A_{<\gamma}(\alpha,M)$。再次按集合多个候选取上界，得到更小的固定 $\alpha,M$ 满足 $A(\alpha,M)$，矛盾。因此这个最小高度没有定义域任意高的外图。相同想法也表明，若 $U$ 是同一 $h$ 上支持 $A$ 的 $\prec$ 极小测度，则 $U$ 不可由任意高定义域的外图导出。

本篇没有使 $D$ 自动保留任意高外图。第二节外图若不是导出 $U$，所得严格前驱位于 $V$ 之下，未必位于原 $U$ 之下。第一节同时良序也没有给每个局部测度在 $\alpha$ 以下的编码，它给出的界是严格更大的 $k_\alpha(\alpha)$。
