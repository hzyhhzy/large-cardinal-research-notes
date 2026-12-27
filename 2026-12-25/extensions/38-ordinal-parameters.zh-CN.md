# 38　允许任意序数关系作参数，得到一个精确的满射界

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

先提出一个真正扩大参数种类的候选。区别于[第 35 篇](35-agreement.zh-CN.md)末尾已排除的全参数版，这里给出的关系本身必须可由序数编号。

对封闭高度 $h$，要求对任何充分大的 $\theta$、任意有限组有限元序数关系 $a$（底集为某个 $\gamma<\theta$），存在一份 $\mathsf B(h,\theta)$ 记录，把理论相同的要求改为

$$
(V_{k_\alpha(\theta)},\in,\alpha,k_\alpha(a),P\cap V_\alpha)
\equiv_{V_\alpha}
(V_{e(\theta)},\in,H,e(a),P).
$$

其中先给 $a$，再取整份记录，最后对每个 $P\subseteq V_H$ 单独取 $\alpha\in S$。$\equiv_{V_\alpha}$ 的含义、$H,S$ 的定义见第 35 篇。不要求不同 $a$ 的图相同。暂记全体要求为 $\mathsf B_{\rm ord}(h)$。

以下得到一个可供检验的精确必要条件。这里没有证明该候选一致。

## 38.1　一个低描述的秩界

取 $r=h,H$，写 $X_r=V_{r+1}$，$\mathcal C_r$ 为所有延拓闭无界滤子的 $r$ 完备超滤。对 $D\in\mathcal C_r$ 定义

$$
o_r(D)=\operatorname{otp}(r^r/D),\qquad
\pi_r(D)=\operatorname{otp}\{[f]_D:[f]_D<[\tau]_D\},\qquad
\tau(\alpha)=\Theta(V_{\alpha+1}).
$$

这里 $\tau(\alpha)<r$，闭高度保证这一点。各商良序，见[第 49 篇](../main/49-large-gap.zh-CN.md)。定义

$$
\Omega_r=\sup_{D\in\mathcal C_r} o_r(D).
$$

$\mathcal C_h$ 包含直接导出的正规测度，因而非空。下文所用的 $\theta$ 均大于 $\Theta(X_h)+\omega\cdot 20$，可正确计算函数商、这些序型和它们的上确界，相应地 $e(\Omega_h)=\Omega_H$。

按第 35 篇，在加上指定序数关系的版本下，也可取一个 $H$ 完备超滤 $W$ 包含 $S$ 和每个新 $P$ 的全部通过点。合并小族 $P$ 的论证没有动到额外常元。$W$ 延拓闭无界滤子。

**引理。** 若 $R$ 是 $X_H$ 的某一子集上的预良序，且它在 $V_{e(\theta)}$ 上由常元 $H,e(a)$ 和任意 $P\in X_H$ 一阶定义，则

$$
\operatorname{len}(R)\le \pi_H(W)<o_H(W).
$$

后一不等式因 $\pi_H(W)$ 恰为商中元素 $[\tau]_W$ 的位置。

给 $\alpha\in S$，按同样定义在 $V_{k_\alpha(\theta)}$ 用 $\alpha,k_\alpha(a),P\cap V_\alpha$ 定义当地关系 $R_\alpha$。由理论相同，$W$ 几乎所有地方都得到预良序。对每个 $x$ 在 $R$ 定义域内，令 $g_x(\alpha)$ 是 $x\cap V_\alpha$ 在当地关系中的位置，无效处填零。这个值严格小于 $\tau(\alpha)$。给任意两个 $x,y$，对合并谓词 $P,x,y$ 用同一超滤的通过点，得到

$$
[x]_R\longmapsto[g_x]_W
$$

为保序单射。这里 $x,y$ 既可不在 $e$ 的像中，又不必在反射前就定下一个共同的名单。证毕。

于是若 $R_0$ 在 $V_\theta$ 中由 $h,a,p$ 一阶定义，其中 $p\in X_h$，则 $e(R_0)$ 符合引理。故

$$
\operatorname{len}(R_0)<\Omega_h. \tag{1}
$$

同样的证明允许任意固定有限个这样的参数。

## 38.2　反向，每个较小序数都可低描述

首先要证明每个 $o_h$ 同值层的大小严格小于 $h$。这部分只需单份足够高的 $D(h,\theta)$，不用新参数条件。由该记录，[任意有限常元都有高处自图](../main/32-range.zh-CN.md)。对有界序数 $\xi$，可给一张 $o_h^{-1}(\xi)$ 的良序作为参数，另点名 $h,\xi$，得到一张临界点 $d<h$ 的初等自图 $j$，作用高度足以覆盖上述序型与集合。

[第 46 篇的移动引理](../main/46-thin-slices.zh-CN.md)的证明适用于整个 $\mathcal C_h$，因它只用上界超滤含全部闭无界集、函数商良序，不需正规性。故若 $j(D)\ne D$，就有

$$
o_h(D)<\pi_h(j(D))<o_h(j(D)).
$$

这与 $j(\xi)=\xi$ 冲突。所以整层逐点固定，所给良序的序型不得大于 $d$，否则第 $d$ 项的指标虽移动而该项本身不动。这里使用该篇的局部移动计算，没有假定该篇已遭排除的共同测度前提。

每个 $D\in\mathcal C_h$ 因而能由序数 $\xi=o_h(D)$ 和一个 $A\subseteq h$ 唯一指定。取 $A\in D$ 使所有同层其他成员都不含它，做法是把 $D$ 与每个其他成员的差集作[小范围收集和分块](36-no-isolated-points.zh-CN.md)，取中一份共同交。没有同时替所有 $D$ 选 $A$。这说明 $D$ 在任一足够大的 $V_\theta$ 都能用允许的参数定义。

于是在 $h^h$ 上取 $D$ 的函数商可得长 $o_h(D)$ 的低描述预良序。函数用在 $V_h$ 中的有序对编码，故是 $X_h$ 的成员。由 (1)，$o_h(D)<\Omega_h$ 对所有 $D$ 成立。给定任何 $\delta<\Omega_h$，选一个 $D$ 使 $o_h(D)>\delta$，取这个商在 $\delta$ 以前的前段，或者取其位置映射的相应部分，即可从 $X_h$ 的子集满射到 $\delta$。这里 $\xi,\delta$ 均为允许的序数参数。因为任意部分满射的值序给出同长度预良序，我们得到

$$
\boxed{\begin{gathered}
\Omega_h=\sup_{D\in\mathcal C_h}o_h(D)\\
=\text{第一个不能由下面这种部分满射得到的序数} .
\end{gathered}}
$$

所指的部分满射以 $X_h$ 为输入，在某个充分大的真秩段 $V_\theta$ 中由 $h$、任意有限个有界序数关系和任意 $p\in X_h$ 定义。若定义先在特别小的真秩段里作出，可以把该段高度作为另一个序数参数，在更大段内相对化同一公式。

## 38.3　正则性与真实间隙

$\Omega_h$ 是正则基数。若有短于它的共尾序列 $f:\nu\to\Omega_h$，取一个 $D_*$ 使 $o_h(D_*)>\nu$。对每个 $i<\nu$ 取首个出现在 $o_h$ 的值域内且大于 $f(i)$ 的序数 $\xi_i$。这一步只对序数取最小，不选择任何超滤。

用序数关系编码 $f$ 及 $(\xi_i:i<\nu)$。先用 $D_*$ 的商给输入 $x\in X_h$ 指定任意 $i<\nu$。再用两个 $X_h$ 输入，前者在第 $\xi_i$ 层中指定一个超滤，后者指定该超滤商中的一个位置。按第 2 节，所有有效输入合起来能覆盖每个 $\xi_i$ 以下的全部序数。三个输入可以合并成一个 $X_h$ 输入，于是得到到 $\Omega_h$ 的低描述部分满射，矛盾。因此 $\operatorname{cf}(\Omega_h)=\Omega_h$，这也排除了任何较小基数与它等势。

每个 $\mathcal C_h$ 成员的序型小于 $\Theta(\mathcal P(h))$。由[第 29 篇](29-two-rows-no.zh-CN.md)中用到的 Goldberg 定理及小源良序，$|\mathcal C_h|<\Theta(X_h)$。由于其序型在正则的 $\Omega_h$ 中共尾，必有 $\Omega_h\le|\mathcal C_h|$。反向用所取的一张良序在每层中的位置，得到 $\mathcal C_h$ 到 $\Omega_h\times h$ 的单射。$\mathcal C_h$ 中已有非主正规测度，每个商的常值类及恒等类给出 $o_h(D)>h$，故 $\Omega_h>h$。综上

$$
\boxed{h<\Omega_h=|\mathcal C_h|\le\Theta(\mathcal P(h))
\le\Theta(X_h),\qquad\Omega_h<\Theta(X_h).}
$$

所以从 $X_h$ 的子集到 $\Omega_h$ 的部分满射**确实存在**，但均不属于上面的低描述类型。这是一个具体的可定义性缺口。甚至 $\Omega_h$ 也不能单射到 $\mathcal P(h)$，否则将该单射的图编码成 $\Omega_h\times h$ 上的序数关系，便可反查得到被排除的低描述部分满射。

## 38.4　尚未被覆盖的参数

本篇只对序数集或有限元序数关系使用标记。任意 $Z\subseteq X_h$ 本身通常无法这样列出。若能用这些序数参数和单个 $X_h$ 输入把所有这种 $Z$ 一齐覆盖，或者把上一节的实际满射变为这种描述，就会反证新候选。此处得到的是检验条件，未得到相容性。
