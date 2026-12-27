# 单 Berkeley 的不可编码定理，不需要良序化所有超滤

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[一致满射列的反证](../obstructions/14-no-uniform-scales.zh-CN.md)。核心改动是把同一层的全部可能输出排好序，而无须排列产生输出的高参数。

背景为 ZF。设 $\delta$ 为一个普通 Berkeley 基数，$X=V_{\delta+1}$，$\Lambda=\Theta(X)$。$\Theta$ 采用允许部分满射的惯例，即最小的不能由 $X$ 的子集满射到的非零序数。以下论证只用可任意指定固定参数的低临界点自图。

## 1　只给定一个大集合的逐点固定

若 $j:V_\tau\to V_\tau$ 为初等图，$j(A)=A$ 且 $j\restriction A=\mathrm{id}$，$h=\operatorname{crit}(j)$，则 $A$ 的任意子集到任意序数的像的序型至多为 $h$。此处 $\tau$ 足够大，包含 $A$ 上的全部二元关系并能正确算出它们的良序商及其序型。

确实，将该序数上的良序沿给定函数拉回，得到 $A$ 子集上的预良序 $\preceq$。由假设，$\preceq$ 及定义域都被 $j$ 固定。每个位置由任一位于该位置的 $a\in A$ 和 $\preceq$ 唯一指定，故各个位置的序号都被 $j$ 固定。因此序型不超过 $h$。不需要 $j$ 固定起初给定的序数值函数，也没有选取一个代表序列。

## 2　哪些参数适用

称一个集合 $u$ 对 $\delta$ **不变**，若存在极限序数 $\theta$ 及有限序数列 $s\in V_\theta$，$\delta,u\in V_\theta$，使得每个

$$
q:V_\theta\to V_\theta,\qquad
q(\delta)=\delta,\quad q(s)=s,\quad\operatorname{crit}(q)<\delta
$$

的初等图都固定 $u$。允许 $\theta,s$ 因 $u$ 而异。令 $A_{\theta,s}$ 为对这两个指定参数满足条件的全部集合。它是 $V_\theta$ 的一个子集。可以额外在 $\theta$ 下给 $u$ 留出任意有限的秩余量。

对每个 $\theta,s$，第 1 节适用于 $A_{\theta,s}$，并给出严格低于 $\delta$ 的序型界。取足够高的 $j$，要求其固定 $\theta,s,\delta$。由于 $j\restriction V_\theta$ 属于定义中所用的图，故 $j$ 逐点固定 $A_{\theta,s}$。又由定义及对集合满足关系的绝对性，$j(A_{\theta,s})=A_{\theta,s}$。选取外部高度时同时超过所用各种预良序的序型即可。

这包括下面的参数。

* 任何序数，及可由被要求固定的那几个序数唯一指定的集合。
* 在某个极限序数 $\gamma$ 上、属于[可数检测](../proof-drafts/Proof.md)所用 $\mathcal W_\gamma$ 的超滤 $D$。令 $s$ 含 $\gamma$ 和局部 Ketonen 秩 $\rho_\gamma(D)$，将 $\theta$ 取得足以正确计算这些秩。固定 $\gamma,\rho_\gamma(D)$ 的自图必固定 $D$，由[可数检测的移动比较](../proof-drafts/Proof.md)即得。也可直接使用 [Goldberg，Lemma 4.6](https://arxiv.org/pdf/2106.05916#page=18) 对全局良基超滤的结论。
* 由上述不变参数组成的有限元组。把各自所用的高度和序数参数都当作高图需要固定的有限个序数即可。

不能不加条件地将第二点替换为“任意可数完备超滤”。在 ZF 中良基性是实质条件。

## 3　不变参数与一个低参数不能覆盖共尾多个长度

**定理。** 对某个 $\eta_0<\Lambda$，凡 $\eta_0\le\eta<\Lambda$，都不存在这样的部分满射 $X\rightharpoonup\eta$。它可从有限个不变参数、一个 $z\in X$ 和有限个序数参数，在某个足够高的秩段中一阶唯一定义。

“足够高”可以直接读成存在某个 $V_\sigma$ 含全部输入及该满射，公式在其集合结构中给出唯一值，且外界验证这个值确为指定满射。于是这是一个统一的 ZF 谓词，无需宇宙的真值概念。

**证明。** 若可能长度在 $\Lambda$ 共尾，则可以逐个截断到任意较短的长度。固定 $\xi<\Lambda$。先在所有可行方案中取最小的目标长度 $\eta\ge\xi$，再固定使该长度可行的最小序数资料。资料包含 $\theta,s$、定义所在的高度 $\sigma$、额外的序数、公式码。有限序数列先比较最大项，再比较长度，然后逐项比较，即得每个初段都是集合的良序。有限个不变参数已合为一个 $u\in A_{\theta,s}$，资料中没有选定 $u$，也没有选定 $z$。

对指定的 $z,x\in X$，收集所有 $u\in A_{\theta,s}$ 在这些资料下给出的合法部分满射在 $x$ 处可能输出的、严格小于 $\xi$ 的值。记这个集合为 $B_{\xi,z,x}$。由于每个 $u$ 最多给出一个输出，它是 $A_{\theta,s}$ 的某个子集到序数的像。由第 1、2 节，

$$
\operatorname{otp}(B_{\xi,z,x})<\delta.
$$

因此可用 $(z,x,i)$ 指定一个输出，方法为取 $B_{\xi,z,x}$ 中第 $i$ 个值，$i<\delta$。当该值不存在则不定义。三元输入可用一个 $X$ 元素编码，因为 $\delta$ 是无穷极限，$V_\delta$ 对带标签的有限元组封闭。对任意 $\zeta<\xi$，固定资料仍然有某个合法满射见证，故有 $z,x$ 使 $\zeta\in B_{\xi,z,x}$。由此获得 $X$ 到 $\xi$ 的部分满射。

整个构造仅由 $\xi,\delta$ 定义，替代公理给出所禁止的统一部分满射列。取固定 $\delta$ 的足够高的低临界点自图，用[一致满射列反证](../obstructions/14-no-uniform-scales.zh-CN.md)即矛盾。

## 4　具体的禁止形式

$\delta$ 为封闭高度时，不可能对每个 $R\subseteq X$ 都找到一个 $D\in\mathcal W_\delta$ 和一张局部表 $z_\alpha\subseteq V_{\alpha+1}$，满足

$$
x\in R\quad\Longleftrightarrow\quad
\{\alpha<\delta:x\cap V_\alpha\in z_\alpha\}\in D.
$$

局部表可编码为一个 $X$ 元素。若以上规则成立，将 $X$ 的任意子集上的预良序编码为 $R$，便可从 $z$ 和不变参数 $D$ 读出到相应商序型的满射，违反第 3 节。甚至只要求能覆盖商序型共尾的一族预良序也已经矛盾。这里根本不需要统一选取 $D$ 或 $z$。

这排除了一些看起来高于[单公式反射](shrewd.zh-CN.md)的方案，例如要让一次超滤读取同时保留每个 $x\subseteq V_\delta$ 在任意高阶关系中的归属。原反射只规定来自 $V_\kappa$ 的低参数。此处两种量词安排的差异有具体后果。
