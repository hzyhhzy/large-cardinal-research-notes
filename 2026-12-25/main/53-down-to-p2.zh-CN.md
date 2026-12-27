# 53　可数共尾障碍一直回到两轮 $P_2$

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

原来以为[第 52 篇](52-countable-cofinality.zh-CN.md)需要长吸收行。这里把长行完全去掉。这个变动使它适用于早期的两轮乘法表、交叉嵌入、两张互相吸收中的单向等式。**得到的是必要条件，没有反证这些原则。**

## 一　只要两个方向的局部信息

令 $h$ 是封闭高度。需要

1. 一张足够高的初等嵌入 $e:V_a\to V_b$，临界点为 $h$，$a>h+\omega\cdot2$，$L=e(h)$ 为封闭高度。
2. 对一个 $\gamma>\Theta(V_{h+1})+\omega\cdot3$，在 $V_\gamma$ 上点名 $h$ 和任给有限个参数之后，仍有一张固定这些参数、临界点低于 $h$ 的初等自嵌入。

这里 $X=V_{h+1}$，$B=\{e(f)(h): f:h\to V_h\}$，$U$ 为 $e$ 导出的正规测度，$\Omega$ 是 $h$ 上全部正规非主测度的 $o$ 值上确界。$o,\pi$ 的定义及薄层界见[第 46 篇](46-thin-slices.zh-CN.md)前两节，它们不使用局部捕获，也不依赖长行。

## 二　一层中只需辨认当前测度

给定 $\mathcal Q\subseteq\mathcal M_h$，$|\mathcal Q|<h$，$D\in\mathcal Q$。有单个 $A\subseteq h$ 满足

$$
A\in D,\qquad \forall E\in\mathcal Q\setminus\{D\}\quad A\notin E .
$$

把非空族 $D\setminus E$ 按不足 $h$ 个下标排好。[第 48 篇](48-normal-but-not-derived.zh-CN.md)第四节的小范围收集只用 $e$ 就给出 $\mathcal T\subseteq D$，同时碰到每个差集，且由某个 $V_\rho$ 的子集编号，$\rho<h$。取 $A=\bigcap\mathcal T$，空交为 $h$。按各点属于 $\mathcal T$ 中哪些成员分块，块按首次出现排序，因封闭性而少于 $h$ 块。$D$ 选中的那一块包含在每个成员中，故 $A\in D$。每个 $E$ 漏掉一个包含 $A$ 的成员，所以也漏掉 $A$。这与[第 38 篇](../extensions/38-ordinal-parameters.zh-CN.md)中的单层编码相同。

因此若 $\mathcal Q\in B$，则其每个成员都在 $B$，因为 $A\in X\subseteq B$，而 $D$ 可从 $\mathcal Q,A$ 唯一定义。此前同时良序的第一个作用就这样消去了。$U\notin B$ 仍由[第 51 篇第二节](51-low-code-exclusion.zh-CN.md)的递归对角式直接得到。故 $o(U),\pi(U)$ 均不在 $B$。

第二个作用是定义一列统一的部分满射。对 $\eta<\Omega$，令 $\zeta$ 为大于 $\eta$ 的首个实际 $o$ 值。把输入编码成 $(A,g)$，$A\subseteq h$，$g:h\to h$。若 $\zeta$ 层中恰有一个 $D$ 含 $A$，则取 $g$ 在其商内的位置，只在输出低于 $\eta$ 时定义。所有有用的输入都可编码到 $X$，且每个 $\eta$ 都得到了满射。这列 $\phi$ 仅由 $h$ 定义。没有为所有 $\zeta$ 指定某张测度，也没有为每个测度指定隔离集。

于是[第 52 篇](52-countable-cofinality.zh-CN.md)的证明仍然成立。第一节末尾的初等性旁注若要保留，只要先取可行测度见证的最小 $o$ 值，再用该层的隔离码选具体见证。主定理为

$$
\boxed{\operatorname{cf}\Omega=\omega,\quad
B\cap\Omega=\sigma,\quad \operatorname{cf}\sigma\ge h,\quad
\sigma\le\pi(U)<o(U)<\Omega.}
$$

而且 $\Omega$ 没有从 $h$、$X$ 中任一元素和有限个小于 $\Omega$ 的序数参数在 $V_L$ 内可定义的短共尾序列。

## 三　原来各原则满足哪些要求

**两轮 $P_2(\delta)$。** 依[原来的定义](../early/diagonal.zh-CN.md)，可要求在足够高的秩段上得到临界点 $h<\delta$ 本身是 club Berkeley 的一张初等自图。这就给了第一条。临界点是封闭高度，且图对 $h$ 的像同样封闭。第二条由 $h$ 自身的 club Berkeley 性给出。第一轮可指定 $\delta$ 中任一闭无界集，故上面结论对平稳多个 $h<\delta$ 成立。原自下标 $P_\delta(\delta)$ 包含这项要求。

**交叉 Berkeley。** [原交叉规则](../early/crossing.zh-CN.md)在高处有临界点 $h$ 的 $i$ 把 $h$ 送到 $\kappa$。在 $\kappa$ 处可固定任给的秩段、参数并取临界点低于 $\kappa$ 的自图。令 $\gamma=\Theta(V_{h+1})+\omega\cdot4$。只要起始挑战够高，$i$ 的目标就能正确判断在 $V_{i(\gamma)}$ 上任意参数的上述性质。用 $i$ 拉回即得到第二条。$\kappa$ 本身为封闭高度，因为它是 $i$ 对封闭临界点的像，起始高度可事先取到高于 $\kappa+\omega$。也适用于 $\omega$ 交叉版本。

**同临界点的两张吸收图。** 若 $j,k$ 是足够高的同一秩段上的初等自嵌入，临界点均为 $h$，且 $jk=k$，取 $e=k$。对给定的 $\gamma$ 和附加参数 $p\in V_\gamma$，$j$ 固定 $k(\gamma),k(h),k(p)$。将 $j$ 限制到 $V_{k(\gamma)}$，即见证 $k(h)$ 处对这份参数的要求。用 $k$ 拉回就有第二条。高度足够这里指所给秩段包含 $\gamma+\omega$，因为 $k$ 固定该大秩段的界且在其中初等，所需的目标判断有足够余量。真类版只需在足够高的共同不动高度截断，也可直接对有界段计算。

## 四　当前结论的范围

此前[第 47 篇](47-no-tower.zh-CN.md)排除的是保行图的临界点命中老行端点。这里不需要两行，甚至在 $P_2$ 情况完全没有吸收式。要真正排除这些更早的条件，还需另证不可数共尾，或改进像重建以覆盖外部可数共尾的情形。
