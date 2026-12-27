# 递减临界点集迫使出现唯一的首个无界像

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇不再只用[有限积滤子](repeat-matrix.zh-CN.md)，直接使用初等自图的截段作用。以下是必要条件，不是反证。

## 1. 设定与结论

设 $t:V_\lambda\to V_\lambda$ 为初等自嵌入，$\mu=\operatorname{crit}(t)$。取被 $t$ 固定的三个极限序数

$$
\mu<L<A<\Theta<\lambda,
$$

留出 $L+\omega<A$、$A+\omega<\Theta$、$\Theta+\omega<\lambda$。要求 $\operatorname{cf}(A)>\mu$。更高阶的封闭条件只在后文指定时使用。允许另给 $P\in V_\Theta$ 且 $t(P)=P$。令 $R$ 是所有满足下述要求的 $r:V_\Theta\to V_\Theta$。

$$
r(L)=L,\qquad r(A)=A,\qquad r(P)=P,\qquad \operatorname{crit}(r)<L.
$$

$R$ 包含 $t\restriction V_\Theta$，且 $t(R)=R$。可换成任意满足这两条、且各成员仍通过上述要求的集合。

递归定义 $H:\ A\to\mathcal P(L)$。在第 $\alpha$ 步设

$$
R_\alpha=\{r\in R:r(H\restriction\alpha)\restriction\alpha=H\restriction\alpha\},\qquad
H(\alpha)=\{\operatorname{crit}(r):r\in R_\alpha\}.
$$

对动过的 $\alpha$，像的定义域是 $r(\alpha)$，因此确实能再截到 $\alpha$。所有被取像的截段都在 $V_\Theta$。把递归过程放在 $V_\lambda$ 中，得到 $t(H)=H$，因为 $R,A,L$ 都被固定。对 $\alpha\le\beta<A$，

$$
r(H\restriction\beta)\restriction\beta=H\restriction\beta
\ \Longrightarrow\
r(H\restriction\alpha)\restriction\alpha=H\restriction\alpha.
$$

由 $\alpha\le r(\alpha)$ 即得。于是 $R_\alpha,H(\alpha)$ 均递减，而 $t\restriction V_\Theta$ 在每个 $R_\alpha$ 中。

写 $d(\alpha)=\min H(\alpha)$。这是非降函数，且 $d(\alpha)\le\mu$。由共尾性假设，它最终恒等于某个 $c$，记首个到达时刻为 $\sigma$。两者由 $H$ 唯一定义，因而

$$
t(c)=c<\mu,\qquad t(\sigma)=\sigma.
$$

此处 $c\ne\mu$ 因为后者被 $t$ 移动。

对每个 $\sigma<\alpha<A$ 以及任一 $r\in R_\alpha$ 满足 $\operatorname{crit}(r)=c$，均有

$$
r(\sigma)\ge\alpha,\qquad
\forall \xi<\sigma\quad r(\xi)<\sigma,\qquad
\operatorname{cf}(\sigma)=c.
$$

## 2. 证明

若 $r(\sigma)<\alpha$，则在 $r(H\restriction\alpha)$ 的 $r(\sigma)$ 处取最小元，得到

$$
r(c)=d(r(\sigma))=c,
$$

与临界点为 $c$ 矛盾。因此 $r(\sigma)\ge\alpha$。首个时刻不可能是零。

对 $x<c$ 置

$$
\delta_x=\min\{\xi<A:d(\xi)>x\}.
$$

每个 $\delta_x\le\sigma$。在 $r(H\restriction\alpha)$ 中从固定参数 $x$ 出发读出第一处最小元大于 $x$ 的位置，仍是 $\delta_x$。故 $r(\delta_x)=\delta_x$。于是所有 $\delta_x$ 都严格小于 $\sigma$。它们非降且在 $\sigma$ 共尾，否则其上界已使 $d$ 达到 $c$。而 $c$ 是正规测度的临界点，特别是正则基数，故 $\operatorname{cf}(\sigma)=c$。$r$ 固定共尾序列的每一项，因而 $r[\sigma]\subseteq\sigma$。

若用 $\delta$ 记 $x\mapsto\delta_x$，则还能得到

$$
r(\delta)(c)\ge\alpha .
$$

在搬运后的历史中，这个时刻的最小元第一次严格大于 $c$，此前低于 $\alpha$ 的整段最小元都不超过 $c$。

因此 $\sigma$ 确为这些临界点为 $c$ 的候选中的首个无界像位置。即使只取通过任意预设长度初段检验的候选仍然如此。

## 3. 额外信息

若 $A$ 是极限基数，$\sigma$ 为初始序数。否则取一个从 $\xi<\sigma$ 到 $\sigma$ 的满射，沿 $r$ 搬运后得从 $r(\xi)<\sigma$ 到 $r(\sigma)$ 的满射。这与可以让 $r(\sigma)$ 超过 $\sigma^+$ 矛盾。若 $\sigma$ 本身是后继基数，也可沿 $r$ 搬运它的前一基数，得同样矛盾。

还可取 $A$ 为不可数正则基数，要求对 $\rho<A$ 没有 $V_\rho$ 的子集满射到 $A$。这时能把 $r$ 在 $V_\sigma$ 上的限制完全固定。确实，每份限制都有界的最高通过程度会诱导从限制族到 $A$ 的共尾映射，除非已经有一份限制的通过程度在 $A$ 中无界。为使最后一步成立而无需选择，还应要求不存在低秩部分函数到 $A$ 有无界像。对正则 $A$，这个条件可由无满射推出，把无界像按自然序数次序编号即可。限制图的集合秩在 $\sigma+\omega$ 以下，所以能应用该条件。由此存在一张

$$
p:V_\sigma\longrightarrow V_\sigma
$$

它是任意高处通过者的共同限制，且 $p[\sigma]$ 在 $\sigma$ 共尾。不经额外证明，这里不声称 $p$ 对 $V_\sigma$ 完全初等。在 $\delta_x$ 处的限制则确实初等。

## 4. 为什么还差一步

$H$ 的最终最小元 $c$ 来自每个 $R_\alpha$。如果有同一张临界点为 $c$ 的图属于所有 $R_\alpha$，它将固定 $H$，从而固定 $c$，矛盾。实际已经算出候选如何变化。为通过愈来愈长的测试，$\sigma$ 的像必须逃过相应长度。不能把 $\bigcap_\alpha H(\alpha)$ 看成 $\bigcap_\alpha R_\alpha$ 的临界点集。即便固定了 $p$，$\sigma$ 仍是第一个不受该限制控制的输入。
