# 47　最小分叉，带权树秩，以及最后一个等号

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

**状态。** 本篇给出必要条件及一条条件反证。第六节有明确缺口，尚未从这里推出 rank Berkeley 不存在。按 ZF 论证，无选择公理。参考[低标签树](../programs/low-tag-tree.zh-CN.md)、[主线第 104 篇](../main/104-fork-spectrum.zh-CN.md)、[第 85 篇](../main/85-unselected-tails.zh-CN.md)及[第 93 篇](../main/93-product-rank.zh-CN.md)。

## 一　搭设最小分叉

令 $\delta$ 为 rank Berkeley，$h$ 为低标签树第一节的首个无界外移点，$\nu\in[\delta,h)$ 是极限序数。以下用第 104 篇的高度区间。记

$$
Z(x)=h\cdot 2+\omega^2\cdot x,\qquad G(x)=Z(x)+\omega^2.
$$

对无限序数 $\xi$，记 $\mathcal E_\xi$ 为所有 $V_\xi$ 的初等自图，要求固定 $h,\nu,\delta$ 且临界点小于 $\delta$。下文高度均高于 $h+\omega$。考虑满足

$$
d\in\mathcal E_\sigma,\quad e\in\mathcal E_\tau,\quad
d\restriction V_\nu=e\restriction V_\nu,\qquad
\nu<x\le d(x)=k<e(x)=L<h,\qquad \sigma\ge G(k),\quad\tau\ge G(L)
$$

的分叉，取 $L$ 最小的一组。存在性由低标签树第二节给出，先取足够高公用域即可。

实际上 $x=k$。否则取 $t\in\mathcal E_{Z(x)}$ 中固定 $x$ 的最小临界点实现者。这种图的存在性由[第 27 篇第一节](27-rank-berkeley-finite-obstructions.zh-CN.md)在高处固定有限标记再限制得到。$d(t)$ 固定 $k$，$e(t)$ 固定 $L$。两者在 $V_\nu$ 上相同，因为在每个更小的 $V_\gamma$ 上 $t$ 的限制是 $V_\nu$ 的元素，再用 $d[\nu]=e[\nu]$ 在 $\nu$ 中共尾。若 $e(t)(k)=k$，则 $e(t)$ 在 $V_{Z(L)}$ 内固定由 $k,h,\nu,\delta$ 定义的 $Z(k)$ 处相应的最小临界点 $d(\operatorname{crit}(t))=e(\operatorname{crit}(t))$，矛盾。这里 $Z(L)$ 对 $Z(k)$ 留下至少 $\omega^2$ 的余量。若 $e(t)(k)>k$，须用域至少 $G(k)$ 的低图才能直接援用最小性，所以在这一步改取 $t\in\mathcal E_{G(x)}$，相应结论完全相同。$G(x)<G(k)$，$G(k)<G(L)$ 各有 $\omega^2$ 的秩差。这样 $d(t),e(t)$ 在 $k$ 分叉且上目标严格小于 $L$，仍矛盾。下文总是 $d(k)=k$。

还可在定义分叉时允许 $x\le\nu$，只要所有成员在 $V_\nu$ 上相同并固定 $\nu$，这不会添加任何合法分叉。因此若两张候选图 $u,v$ 在 $V_\nu$ 上相同，对某个 $i$ 有 $u(i),v(i)<L$，而各自域至少达到 $G(u(i)),G(v(i))$，就有 $u(i)=v(i)$。特别是 $d,e$ 在所有 $i<k$ 上相同。它们的分歧也说明 $k$ 正则。若 $\eta=\operatorname{cf}k<k$，则 $d(\eta)=e(\eta)=\eta$。对共尾映射 $\eta\to k$ 沿 $e$ 取像，可知 $e[k]$ 在 $L$ 中共尾，矛盾。此处用 $k$ 为极限序数，若它是后继，其前驱已给出更早分歧。

令 $Z=Z(k)$，$A=\{u\in\mathcal E_Z:u(k)=k\}$，并把恒等映射作为辅助字母加入 $A$。在 $A$ 上用普通复合 $\circ$ 和[完整应用](../main/83-synchronous-tails.zh-CN.md)

$$
u\cdot v=\bigcup_{\gamma<Z}u(v\restriction V_\gamma).
$$

两种操作都封闭，$u\cdot v$ 在 $u$ 的值域上满足 $(u\cdot v)\circ u=u\circ v$，应用满足左分配律。根据上段，$A$ 中具有相同 $V_\nu$ 限制的图在 $k$ 以下的序数上相同。恒等映射的情形由临界点单独处理。

## 二　树及其带权秩

对 $u\in A$ 写

$$
s(u)=(F_u,S_u),\qquad F_u:\mathcal P(k)\to\mathcal P(k),\quad F_u(Y)=u(Y),\qquad S_u=\{i<k:u(i)>i\}.
$$

用 $X$ 表示这些签名的集合。对由 $A$ 元素组成的有限词 $w$，令 $[w]$ 表示按原次序的普通复合，空词对应恒等图。对字母 $u$ 及词 $w$，用

$$
M(w,u)=F_{[w]}(S_u)=S_{[w]\cdot u}.
$$

设 $D$ 为 $k$ 上超滤。定义树 $T_D$，其中词 $w$ 属于 $T_D$ 当且仅当每个非空初段 $z^\frown u$ 都满足 $M(z,u)\in D$。定义 $T_i$ 为主超滤集中于 $i$ 时的树。它们都含根。如用签名替代字母，判别式只用 $X$。

对 $v\in A$，若树良基，对节点递归定义

$$
r_v(T,w)=\min\{\alpha:\forall u\ (w^\frown u\in T\ \Longrightarrow\
r_v(T,w^\frown u)<((v\circ[w])\cdot u)(\alpha))\}. \tag{1}
$$

权重取值在 $k$ 以下时，可凭签名计算。具体地，$u\restriction k$ 的图可编码为 $k$ 的子集，沿 $v\circ[w]$ 的作用就是变换该编码，再求值。此处用在极限初始序数 $k$ 上由序数可定义的配对，初等图均固定 $k$。在 $k$ 处统一用权重 $k$。需要讨论上界时，只用截断公式：若没有 $\alpha\le k$ 满足上式，写 $r_v(T,w)=\infty$，其中 $\infty$ 大于 $k$。以下根秩 $r_v(T)$ 允许这一记号。若树在压缩签名上良基，全部截断秩都能在 $V_{k+\omega\cdot2}$ 的余量中验证，无需有一个装下未截断序型的模型。事实上候选秩函数的图和递归检验都只多有限层。压缩签名不影响计算。只要给定了一个词的具体代表，下一步可用指定签名的任意一个代表。若一个版本有无末端非空子树，另一版本也有，只须取代表词的全部原像或像。因此签名版本与实际图版本同时良基，同节点秩一致。没有对全部签名一起选代表。

**逐点估计。** 对所有 $i<k$，有 $r_{\mathrm{id}}(T_i)\le i$。

证明。良基性由第 85 篇。若存在最小的失败位置 $i$，取 $u\in A$ 使 $u(i)>i$ 且

$$
r_{\mathrm{id}}(T_i,(u))\ge u(i).
$$

把第一字母 $u$ 之后的词 $z$ 逐项改标为 $u(z)$。在签名层面，这把子树嵌入以 $u(X)$ 为签名集、种子仍为 $i$ 的树。原因是 $i\in u(M(z,t))$ 正是目标检验条件。两边以下的权重相同，因为

$$
(u\circ[z])\cdot t=u\cdot([z]\cdot t)=[u(z)]\cdot(u\cdot t).
$$

在此 $u(z)$ 指逐个字母签名沿 $u$ 的集合像，等于取 $u\cdot t$ 的签名。故沿子树归纳，目标树根秩至少为 $u(i)$。但“每个 $j<i$ 的根秩至多为 $j$”沿 $u$ 搬运后，在 $u(X)$ 处对每个 $j<u(i)$ 成立，特别在 $j=i$ 成立，矛盾。

## 三　两个共享限制的图

用第一节的 $e$ 在 $k$ 导出超滤

$$
D=\{Y\subseteq k:k\in e(Y)\}.
$$

签名词逐项沿 $e$ 取像，把 $T_D$ 保初段地送入以 $e(X)$ 及种子 $k$ 得到的树。后者良基，所以前者良基。

取 $t\in A$，要求有临界点，且

$$
t(D)=D,\qquad t(X)=X,\qquad \{i<k:t(i)=i\}\in D. \tag{2}
$$

如此的图存在。按第 93 篇，取足够高的初等自图固定 $k,h,\nu,\delta,Z$ 及乘积秩 $R(D)$，再限制到 $V_Z$。此处 $R(D)$ 有定义由 $[f]\mapsto e(f)(k)$ 给出。宽度递归的秩界见下。高图固定 $D$ 及 $X$。还需解释为何其不动点集属于 $D$。一般若 $q(D)=D$ 且 $B=\{i:q(i)>i\}$ 属于 $D$，递归定义 $Y\subseteq k$，在每个 $i\in B$ 让 $i\in Y$ 与 $i\in q(Y\cap i)$ 反值，其他处任取。于是 $Y,q(Y)$ 在 $B$ 上反值，和 $q(D)=D$ 冲突。

第 93 篇的宽度 $\theta_\xi$ 在每个 $\xi<h$ 都小于 $h$。理由与低标签树第一节相同：若某个 $\theta_\xi\ge h$，沿任意高的图移动，$\xi$ 的像有界，故同一递归在各像处所得的宽度有共同序数上界，却要盖住无界的 $h$ 的像。递归对固定长度是集合计算，先取足够高的正确秩段即可。这里 $k<h$，故对 $\xi\le k$ 有共同界 $\theta_k<h$，所用乘积和商等都在 $V_Z$。下文对其他 $k$ 上导出超滤也可使用这个宽度界。

令 $c$ 为 (2) 中最小的临界点，取达到此值的 $t$。置

$$
w=d(t),\quad p=e(t),\quad P=p\restriction V_Z,\quad E=d(D).
$$

$p$ 固定 $L$ 及 $k$，故固定 $Z$。于是 $w,P\in A$，它们有相同的 $V_\nu$ 限制。注意这里 $d(k)=k$，$d(Z)=Z$，且 $X$ 由 $k,Z,h,\delta,\nu$ 决定，$d(X)=X$。三个图 $p,P,w$ 都固定 $X$。由于 $w(E)=E$，若还有 $P(E)=E$，则 $p$ 在较高域中固定 (2) 沿 $d$ 传来的最小值 $d(c)$，而该值等于 $e(c)=\operatorname{crit}p$，矛盾。因此 $P(E)\ne E$。

## 四　应用尾消去一处权重

记 $w^n$ 为普通复合的 $n$ 次幂，置

$$
P_n=w^n\cdot P,\qquad Q_n=w^n\cdot w.
$$

由于 $w(E)=E$，有

$$
P_n(E)=w^n(P(E))\ne E,\qquad P_n(X)=X.
$$

$P_n,Q_n$ 在 $V_\nu$ 上相同，因此在 $k$ 以下序数上相同。$Q_{n+1}=Q_n\cdot Q_n$。任一固定序数 $x<Z$ 最终被 $Q_n$ 固定。若否，取无穷多次被移动的最小 $x$，截断到共同不动高度内，沿 $w$ 搬运关于“无穷多次移动”的断言即得 $w(x)=x$。再迭代取像，所有项都固定 $x$，矛盾。这里实际只用 $x<h$，截断可取 $h$。对 $i<k$ 的不动点集合

$$
B_n=\{i<k:Q_n(i)=i\}
$$

因此递增且并为 $k$。递增由 $(Q_n\cdot Q_n)\circ Q_n=Q_n\circ Q_n$。

**引理。** 固定 $v\in A$ 和 $\beta\le k$，则所有充分大的 $n$ 满足

$$
P_n(\beta)=\beta,\qquad ((P_n\cdot v)\cdot P_n)(\beta)=\beta. \tag{3}
$$

$\beta=k$ 时直接成立。若 $\beta<k$，取

$$
U=\{Y\subseteq k:\beta\in v(Y)\}.
$$

这是可数完备超滤，乘积商由 $[f]\mapsto v(f)(\beta)$ 良序。因 $R(U)<h$，充分晚的 $Q_n$ 都固定它，于是固定 $U$。此时又有 $Q_n(\beta)=\beta$，故 $Q_n\cdot v$ 在 $\beta$ 导出的超滤正是 $U$。由可数完备性，充分晚的 $B_n$ 属于 $U$，即 $\beta\in(Q_n\cdot v)(B_n)$。这正是 $((Q_n\cdot v)\cdot Q_n)(\beta)=\beta$。最后将此式中的 $Q_n$ 都改成 $P_n$，所得图和原图仍有相同的 $V_\nu$ 限制，故在 $k$ 以下序数上相同，得到 (3)。

此处不需要、一般也没有 $(P_n\cdot v)\cdot P_n=P_n\cdot(v\cdot P_n)$。右边按左分配实际等于 $(P_n\cdot v)\cdot(P_n\cdot P_n)$。

## 五　条件矛盾

写 $\beta(E)=\min_{v\in A}r_v(T_E)$，用第二节的截断版本。若 $\beta=\beta(E)\le k$，令 $v$ 为一个实现者，并取充分晚的 $P_n$ 满足 (3)。由于 $P_n$ 固定签名集合 $X$，沿它转移秩计算，有

$$
r_{P_n\cdot v}(T_{P_n(E)})=\beta .
$$

$P_n(E)\ne E$ 说明 $\{i<k:P_n(i)>i\}\in P_n(E)$。在 $T_E$ 上先插入字母 $P_n$，后面所有字母原样保留，就得到 $T_{P_n(E)}$ 中的词。事实上对后面的每一步，移动集只是沿 $P_n$ 取像。根的第一步由 (1)(3) 给出

$$
r_{P_n\cdot v}(T_{P_n(E)},(P_n))
<((P_n\cdot v)\cdot P_n)(\beta)=\beta.
$$

而后面的权重恰是以 $(P_n\cdot v)\circ P_n$ 作为外图的权重。故

$$
r_{(P_n\cdot v)\circ P_n}(T_E)<\beta,
$$

违反最小性。由此 $\beta(E)=\infty$，按 $d$ 的初等性也有 $\beta(D)=\infty$。

## 六　等号的障碍

对 $D$，取 $v=d\restriction V_Z$。每个 $u\in A$ 均有

$$
(v\cdot u)(i)=e(u)(i)\qquad(i<k).
$$

理由是 $d(u),e(u)$ 有相同的 $V_\nu$ 限制，且其在 $i$ 处的值分别小于 $k,L$。于是 $Z(k),Z(L)$ 的域余量满足第一节的比较条件。

将 $T_D$ 的词沿 $e$ 逐字取像，得到以 $e(X)$ 为签名、种子 $k$ 的树中的词。后者根秩按第二节至多为 $k$。若其根秩严格小于 $k$，通过上式就直接得到 $r_v(T_D)<k$，与第五节矛盾。

然而，若母节点的标号恰为 $k$，则 $e([w]\cdot u)$ 可把 $k$ 移到更大处，而 $(v\circ[w])\cdot u$ 固定 $k$。前者允许子节点继续取标号 $k$ 或更大，后者却不允许。因而不能直接把树的逐点估计应用到 $D$。这正是本篇所余的等号问题。
