# 30　同一高度自图把递归化为序数栈

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[第 29 篇](29-persistent-forks-and-stable-tail.zh-CN.md)的一个简化，不给出 rank Berkeley 矛盾。采用主线提出的额外高度，把当前最低点与实际进行局部计算的高度分开。

## 一　只需一张自图

仍设 $\delta$ 是最小 rank Berkeley。固定 $h>\delta$，并可用有限个额外序数参数。对高度 $\nu$，令 $a_\nu$ 为所有固定 $h,\delta$ 及额外参数、临界列共尾于 $\delta$ 的 $V_\nu$ 初等自图的最小临界点。没有时填 $\delta$。以下选取的高度均足够高且封闭，所以 $a_\nu<\delta$。

任取一族候选高度 $D$，先要求它在文中所用的较高高度 $\theta$ 上有

$$
D^{V_\theta}=D\cap\theta.
$$

此外须能在 $V_\theta$ 中准确读出更低候选高度的 $a_\nu$。最简单的选择是全部封闭高度，外加一个固定起点。若只在 almost extendible 的高度上检查，也可取 $D$ 为全部 almost extendible 高度。

对每个 $\theta$ 和 $i\le\delta$，递归定义

$$
b_i^\theta=\min\bigl(\{\delta\}\cup
\{a_\nu:\nu\in D\cap\theta,\quad b^\nu\restriction i=b^\theta\restriction i\}\bigr).
$$

先对 $\theta$ 递归，再对 $i$ 递归。最后用同一公式定义全局的 $b_i$，将 $\nu$ 允许取遍 $D$。

在第 29 篇的图表转移中，若改为 $d$ 是固定 $\theta$ 的足够高自图，则 $d(b^\theta(h))=b^\theta(d(h))$ 自动成立，对先前表的要求就只剩下这里的前缀等式。此时 $V_\theta$ 的低临界点自图 $t$ 固定 $h$ 已足以保持 $b^\theta$，无须借助 $e(t)$。这也是仅用一张自图的理由。

## 二　加入一个候选时的更新规则

设 $\theta$ 是一个有最大前候选 $\nu$ 的高度。即 $\nu=\max(D\cap\theta)$。若 $b^\theta\ne b^\nu$，记首个不同的下标为 $i$。则

$$
b_i^\theta=a_\nu<b_i^\nu,\qquad
\forall j\ (i<j\le\delta\ \Longrightarrow\ b_j^\theta=\delta).
$$

第一式因为 $\theta$ 这一段只多了候选 $\nu$。若还有更早候选 $\mu<\nu$ 与新的前缀在 $i$ 处相等，并且于位置 $j>i$ 参与计算，则

$$
b_i^\mu=b_i^\theta<b_i^\nu.
$$

而算 $b_i^\mu$ 时用到的更早候选，也都与 $b^\nu$ 在 $i$ 之前相同，可参与算 $b_i^\nu$，矛盾。因此第二式成立。

等价的描述是把表中所有 $\delta$ 先略去，保留一个单调不减的序列。加入 $a_\nu$ 时，找到首个严格大于 $a_\nu$ 的位置，将这个位置及其后全部删除，在末尾加上 $a_\nu$。长度达到 $\delta+1$ 且没有严格更大位置时不再增加。若前一表的所有非空值有界于 $\delta$，则其上确界在 $V_\nu$ 中由低参数定义，从而严格小于 $a_\nu$。这时除长度限制外就是直接在末尾追加。

任意两个高度 $\nu<\theta$ 的表满足 $b^\theta\le_{\mathrm{lex}} b^\nu$，证明只要看首个不同位置。全局表同样是全部表的字典序下界。对任何固定的下标 $i\le\delta$，在所有充分高的高度上 $b^\theta\restriction(i+1)=b\restriction(i+1)$。从各位置的全局最小值取最早见证高度，再用替代公理取共同上界即可。这一论证要求使用同一外部 $D$，并在需要用到 $V_\theta$ 时核实上节的绝对性条件。

## 三　反例形态

凡在 $\nu\in D$ 处有自图 $t$ 实现 $a_\nu$，它都保持整张 $b^\nu$ 表。若某个 $b_j^\nu=a_\nu$，则

$$
b^\nu_{t^n(j)}=t^n(a_\nu)\qquad(n<\omega).
$$

必须有 $j\ge a_\nu$，否则 $t$ 固定 $j$。故下标与值均在 $\delta$ 中共尾。于是

$$
(\forall i<\delta\quad b_i^\nu<\delta),\qquad
\sup_{i<\delta} b_i^\nu=\delta.
\tag{*}
$$

若 $\nu$ 在 $D$ 中有最大前候选，第二节立即排除 (*)。若与上一张表不同，由于缺口会在下一位置出现，不能在 $\delta$ 前共尾且一直非空。若相同，上一高度作为候选从头到尾提供同一个严格小于 $\delta$ 的上界。

所以一旦 $b_j=b_i=a_\nu$，$j<i<\delta$，且 $\nu$ 实现全局第 $i$ 步的最小值，$\nu$ 必是 $D$ 枚举的极限项。在 $D$ 无界且满足第一节条件时，终点值 $b_\delta<\delta$，且全局表在 $\delta$ 以下有末平台，证明同第 29 篇。故不可忽略这种极限项。

把 $D$ 改成原候选族的所有后继项不能直接排除它。在新的枚举顺序中仍有极限项，检验“有最大前候选”必须使用同一个 $D$。

## 四　almost extendible 高度

定义同 [Goldberg, Lemma 2.4 前后](https://arxiv.org/pdf/2106.05916#page=6)。只用两件事。若 $L$ 是 almost extendible，则它也是 almost supercompact，参见该文 Lemma 2.6。对 $\alpha<L$，

$$
V_L\models\text{“}\alpha\text{ 是 almost extendible”}
\iff
\alpha\text{ 是 almost extendible}.
$$

由左向右，给定任意 $\nu>\alpha$，取 $j$ 固定 $\alpha$ 且 $j(L)>\nu+\omega$，其源高于 $L+\omega$ 和 $\nu+\omega$。则 $V_{j(L)}$ 看到 $\alpha$ 是 almost extendible，故在真实的 $V_\nu$ 上有高于 $\nu$ 的相应外射见证。由右向左，对给定 $\gamma<\alpha<\nu<L$，在足够高的秩段中有相应见证。利用 almost supercompact 的下降图同时固定 $\gamma,\alpha,\nu$，就把见证搬回某个 $L$ 以下的秩段。固定参数时可用标准序数配对并在目标额外留有限秩余量。

这条绝对性只关系到 $L$ 以下的候选高度，并没有断言某个真实见证必在 $L$ 以前出现。尤其不能把最小的 almost extendible 当作一个会把“存在 almost extendible”向下反射的高度。
