# 移去外部 $\Theta$ 正则性的相对 HOD 秩界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿在 $M\models\mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}$ 中工作。令 $X$ 为一个非空、序数可定义、可由实数满射枚举的集合。设 $H=\mathrm{HOD}_X^M$，即允许有限多个 $X$ 元素和序数作参数，并假设 $X\in H$。例如 $X=\mathcal P_\delta(\mathbb R)$，$\delta<\Theta$ 是 Solovay 极限项。记 $K=\mathrm{HOD}^M$。

## 1. 一个固定序数界

置 $W=\omega\times X^{<\omega}$。有限多个 $W$ 元组可编码成一个 $W$ 元素，用自然数标签记录原有标签及各段长度。把 $W$ 的全部 $\mathrm{OD}^M$ 子集按最小定义码列为

$$
                        \langle U_i:i<\eta\rangle .
$$

最小定义码通过秩段满足关系检索。表本身未必在 $K$ 中，但在 $M$ 中可由序数定义。固定一个满射 $p:\mathbb R\to W$。所有 $p^{-1}[U_i]$ 是互异的 $\mathrm{OD}^M(p)$ 实数集。按 [71 第 1 节](71-small-hod-forcing.md)，可用一个实数集的全部连续原像覆盖它们，故 $\eta<\Theta$。

**引理。** 若 $\eta<\lambda\le\Theta$ 且 $\lambda$ 在 $K$ 中是不可达基数，则

* 对每个 $\gamma<\lambda$，在 $M$ 中有一个序数可定义的部分满射

$$
                p_\gamma:\tau_\gamma\times W
                               \dashrightarrow V_\gamma^H,
                            \qquad \tau_\gamma<\lambda.
$$

  这些表可以按 $\gamma$ 统一定义。
* 对于任意 $Y\in V_\lambda^H$，若 $g$ 是在 $M$ 中从序数和有限多个 $X$ 元素定义的、以 $Y$ 的某子集为定义域的序数值函数，则

$$
                         \operatorname{otp}(\operatorname{ran}g)
                                                 <\lambda .          \tag{1}
$$

  若其值均小于 $\lambda$，还必在 $\lambda$ 中有界。
* $N=V_\lambda^H$ 是 ZF 的传递集合模型，每个非空 $Y\in N$ 在 $M$ 中是实数的满射像。若 $H$ 有 DC，则 $N$ 也有 DC。

注意 (1) 中的 $g$ **不必事先在 $N$ 中**，其值也可高于 $\lambda$。

## 2. 后继步只需在普通 HOD 中取幂集

由空表起步。已有 $p_\gamma$，考虑 $y\in V_{\gamma+1}^H$。存在一个 $M$ 中的序数可定义关系 $B\subseteq W\times V_\gamma^H$ 及某个 $c\in W$，满足

$$
                          y=\{z:B(c,z)\}.
$$

取 $y$ 的定义，放开其中的有限 $X$ 参数，在非唯一情形补空集即可。

对每个 $\xi<\tau_\gamma$，关系

$$
          (b,a)\mapsto
             \bigl(p_\gamma(\xi,a)\text{ 有定义且 }B(b,p_\gamma(\xi,a))\bigr)
$$

在 $M$ 序数可定义。按第 1 节的约定将 $(b,a)$ 编码成一个 $W$ 元素。

逐个 $\xi$ 取所对应的下标，得到函数 $h_B:\tau_\gamma\to\eta$。这整个函数在 $M$ 中序数可定义且由序数组成，故属于 $K$。在 $K$ 里，全部 $\tau_\gamma\to\eta$ 函数的势严格小于 $\lambda$。取一个在 $M$ 中序数可定义的枚举，可用 $K$ 中基数长度的所有枚举中最小 $M$ 的 OD 码选取。每个 $K$ 的元素都有相应码，不要求 $K$ 自己满足 $V=\mathrm{HOD}$。

对这样枚举的每个 $h$ 及每个有限参数 $c$，取

$$
                \{p_\gamma(\xi,a):
                   p_\gamma(\xi,a)\text{ 有定义},\
                   (c,a)\in U_{h(\xi)}\}.
$$

它在 $M$ 中从序数和 $c$ 可定义，又是 $V_\gamma^H$ 的子集，所以属于 $V_{\gamma+1}^H$。在 $h=h_B$ 时正好给出 $y$。这提供了下一阶段的统一枚举。

在极限 $\beta<\lambda$ 取以前各域的带下标不交并。序数部分 $\langle\tau_\gamma:\gamma<\beta\rangle$ 在 $M$ 中由序数定义，故在 $K$ 中。由 $K$ 的正则性，可在 $K$ 中把各序数下标对重编为一个小于 $\lambda$ 的序数，仍按上段的方式统一选相应重编码。递归完成。整个过程中没有要求外层 $M$ 的 $\lambda$ 正则。

## 3. 序数函数的值域

取 $\gamma<\lambda$ 使 $Y\subseteq V_\gamma^H$。把 $g$ 的有限 $X$ 参数也放开，得到一个在 $M$ 中由序数定义的部分函数

$$
               (b,\xi,a)\longmapsto g_b(p_\gamma(\xi,a)).
$$

只保留定义确切且值是序数的输入。对每个固定 $\xi$ 和任何值 $\alpha$，相应非空纤维

$$
                   \{(b,a):g_b(p_\gamma(\xi,a))=\alpha\}
$$

均在 $U_i$ 的枚举中。不同的值有不同的非空纤维。所有这些值的全体是 $M$ 中序数可定义的序数集，在 $K$ 中，并可在 $K$ 中单射进 $\tau_\gamma\times\eta$。例如把每个值送到最小的可用下标对，所得图全部由序数构成且在 $M$ 中由序数定义。这给出 (1)。若只保留小于 $\lambda$ 的值，它们的上确界严格小于 $\lambda$，也由 $K$ 中正则性得到。

取 $N$ 上任一公式和给定参数，在 $M$ 中用集合满足关系求其在 $Y$ 上给出的函数的各值秩。这个秩函数符合上段条件，所以秩有共同界。像集由 $H$ 中的替换公理先取出，再由秩界得到属于 $N$，这给出 $N$ 的替换。其余各项如 [81 第 2 节](81-determinacy-rank.md)。各层的实数满射由 $\tau_\gamma<\Theta$ 和第 2 节的表得到。

## 4. 应用于 Solovay 截段

任意给定 $\delta=\theta_\alpha<\Theta$ 为极限项，取 $X=\mathcal P_\delta(\mathbb R)$。由 [80 第 2 节](80-solovay-reflection.md) 所引 Solovay 序列结果，$H$ 有 $\mathrm{AD}_{\mathbb R}$、$\Theta^H=\delta$ 及 $\mathcal P(\mathbb R)^H=X$。这三项还不需 $\delta$ 共尾性不可数。由 [71 第 5 节](71-small-hod-forcing.md) 的 Woodin 定理，任一高于 $\eta$ 及 $\delta$ 的 Solovay 后继项 $\lambda<\Theta$ 都可用于以上引理，且有无界多这样的 $\lambda$。

若 $\operatorname{cf}^M(\delta)>\omega$，则由 [80 第 2、3 节](80-solovay-reflection.md) 还有 $H$ 中的 DC 及 $\omega_1$ 对 $\mathcal P(\mathbb R)$ 的超紧性。那两节只要求 $M$ 中有 DC 和实数确定性，且所取极限项共尾性不可数。于是

$$
                  N=V_\lambda^{\mathrm{HOD}_{X}^{M}}
$$

满足 [81](81-determinacy-rank.md) 全部结论。该稿第 3、4 节只要求 $N$ 中的集合在 $M$ 里有实数满射，所用闭包由相对 HOD 结构及秩界直接给出。因此对这些高度不再需要外层 $\Theta$ 的正则性。

若 $\delta=\theta_{\beta+\omega}$，则 $H$ 中有序数序列 $\langle\theta_{\beta+n}:n<\omega\rangle$，因为它在 $M$ 中是序数可定义的。$N$ 内也有它。此时 $\operatorname{cf}^N(\Theta^N)=\omega$，因而 $N$ 一定没有 DC，见 [根稿 45](../main/45-real-regularity-necessary.md)。下一稿另行处理这种情形的普遍 Baire 性。
