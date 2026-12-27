# 正规滤子的精确刻画，只需在阵列以后再让 II 下一手实数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)
>
> 后续版本见 [127](127-all-filter-extensions.md)。

本稿是 [124](124-array-quotient.md) 的反向定理。对 $\kappa<\Theta$ 的正规滤子，要求所有大集不变胜集的游戏在棋盘以后仍能接**最后一手实数**，刚好刻画可数多个正规测度的交。反向只需要把前面的 $\kappa$ 位全部交给 I，下完以后 II 给一个实数。

## 1. 等价的四条陈述

在 ZF、DC 和 $\mathrm{AD}_{\mathbb R}$ 下，令 $\kappa<\Theta$ 为不可数正则基数，$\mathcal F$ 为 $\kappa$ 上包含所有尾段的正规真滤子。写 $I$ 为对偶理想，$I^+=\mathcal P(\kappa)\setminus I$。约定正规含对角交封闭。特别地该滤子对少于 $\kappa$ 长的良序族的交封闭。对 $X,Y\subseteq\kappa$ 写

$$
                 X=_IY\quad\Longleftrightarrow\quad X\triangle Y\in I .
$$

称 $\mathcal A\subseteq I^+$ 预稠密，若每个 $X\in I^+$ 都有某个 $A\in\mathcal A$ 满足 $A\cap X\in I^+$。以下直接使用预稠密子族条件。没有借用选择公理下几种链条件的等价。

**定理。** 以下四条等价。

1. $\mathcal F$ 是非空可数族正规一致测度的交。可数包括有限。
2. 每个预稠密 $\mathcal A\subseteq I^+$ 都有可数预稠密子族。
3. I 先连续下 $\kappa$ 位产生一个 $X\subseteq\kappa$，再由 II 看完后给一个实数 $r$。凡胜负只依赖 $X$ 的 $=_I$ 等价类及 $r$ 的游戏，都有一方普通胜策。
4. 在 $L=[\kappa]^{<\omega}$ 上按最大不同坐标次序进行，每处指定一方下一手实数，然后 II 再下一手实数。设阵列为 $y$。若两张阵列在某一 $C\in\mathcal F$ 的整个 $[C]^{<\omega}$ 上相同，并且最后实数也相同，就要求它们胜负相同。除此以外任意的胜集，都有一方普通胜策。

第 4 条还可把末手换为任意固定可数序型的实数游戏，各步行棋人预定，允许任意依赖全部末段记录，只要求固定末段记录以后仍有上述不变性。第 3 条只用一手，恰好足以给出必要性。

## 2. 由第 3 条推出可数预稠密性

这里用到编码引理给出的满射 $\pi:\mathbb R\to\mathcal P(\kappa)$。在 $\mathrm{AD}_{\mathbb R}$ 下可直接用 [Goldberg《UA from determinacy》Theorem 4.1 及 Corollary 4.12 附近的说明](https://math.berkeley.edu/~goldberg/Papers/UAFromAD.pdf#page=13)，在 $\Theta$ 以下 Suslin 基数无界。下文不需要该书中更强的切分游戏结论。

给定预稠密 $\mathcal A$。取第 3 条中以下特定的 II 胜条件

$$
             X\in I
               \quad\text{或}\quad
             \bigl(\pi(r)\in\mathcal A\ \land\
                               X\cap\pi(r)\in I^+\bigr).            \tag{1}
$$

它显然对 $X$ 的 $=_I$ 等价类不变。I 绝无胜策，因为 I 的任何策略在 II 行动以前已经固定一份 $X$，由预稠密性和满射，至少存在一个实数使 II 胜。此处不用同时选择这些答复。

因此第 3 条给出一份 II 普通胜策 $g:\mathcal P(\kappa)\to\mathbb R$。假设 $\mathcal A$ 没有可数预稠密子族，沿 $\alpha<\omega_1$ 递归

$$
       X_\alpha=\kappa\setminus\bigcup_{\xi<\alpha}A_\xi,\qquad
       r_\alpha=g(X_\alpha),\qquad A_\alpha=\pi(r_\alpha).           \tag{2}
$$

按归纳，已有的 $\{A_\xi:\xi<\alpha\}$ 是 $\mathcal A$ 的可数子族。它不预稠密，于是有一份正集 $Y$ 和每个 $A_\xi$ 的交都在 $I$ 中。由可数完备性，$Y\cap X_\alpha\in I^+$。因此 $X_\alpha\in I^+$。这只是验证 (2) 合法，不把 $Y$ 当作递归参数。

由 (1)，$A_\alpha\in\mathcal A$ 且 $A_\alpha\cap X_\alpha\in I^+$，故 $A_\alpha$ 不会重复任何 $A_\xi$。于是 $r_\alpha$ 也绝不重复。(2) 给出从 $\omega_1$ 到实数的单射，违反 AD。具体说，该单射的值域有良序而不可数，按完美集性质将含有实数的一份一一像，从而使实数可良序。

故每个预稠密家族都能约到可数预稠密子族。特别地，只要给出一份不合此条件的 $\mathcal A$，(1) 就明确给出一场无普通胜策的游戏。不需要本来就有一列 $\omega_1$ 长的两两不相交正集，也不需要 II 的答复在 $=_I$ 代表之间相同。

## 3. 由第 2 条取得原子及可数多个测度

此处给出直接论证。相关的更一般结果可对照 [Goldberg，Theorem 4.22 及 Corollary 4.23](https://math.berkeley.edu/~goldberg/Papers/UAFromAD.pdf#page=19)。那里的定理处理 $\Theta$ 以下的 precipitous 理想。下面只用可数预稠密性与一个细测度。

先取得在 $[\mathcal P(\kappa)]^{\le\omega}$ 上的细、可数完备超滤 $\mu$。由编码满射，把 Turing 锥测度沿

$$
                           x\longmapsto
                         \{\pi(y):y\le_T x\}
$$

推前即可。这里简单说明所用的锥性质。在 AD 下，对于任意 Turing 度不变实数集，把两人交错写出的实数是否属于它作为胜负。若一方有胜策，则对手写任意 Turing 度高于该胜策实数码的实数，所得完整交错记录与之 Turing 等价，故该方的胜集含锥。可数多个锥有共同子锥，由可数选择取底再取它们的并码。上述映射在同一度上不变，且每个给定的 $\pi(y)$ 在 $y$ 以上的整个锥上出现，故像超滤具有所需的两项性质。

给任意 $X\in I^+$。对每个样本 $s$ 取

$$
                       p_X(s)=\min\left(X\cap
                                               \bigcap(s\cap\mathcal F)\right),
$$

其中空族的交为 $\kappa$。可数完备性保证有定义。则 $D_X=(p_X)_*\mu$ 是一个可数完备超滤，包含 $X$ 和 $\mathcal F$。这一步尚未要求 $D_X$ 正规。

称 $B\in I^+$ 是原子，若对每个 $Y\subseteq\kappa$，$B\cap Y$ 或 $B\setminus Y$ 至少一项在 $I$ 中。若 $D_X$ 不含任何原子，则

$$
                         \mathcal A_X=I^+\setminus D_X
$$

预稠密。确实，正集若不在 $D_X$ 内就已属于此族，若在 $D_X$ 内就可以分成两份正集，其中必有一份不在 $D_X$ 内。第 2 条给出可数预稠密子族 $\{B_n\}$。于是 $\kappa\setminus\bigcup_n B_n$ 属于 $D_X$，当然为正，而它与每个 $B_n$ 都不相交，矛盾。所以 $D_X$ 含原子，和 $X$ 取交后即知每个正集都包含一个原子。

全部原子组成预稠密族，再用第 2 条取可数预稠密原子族 $\{C_j:j\in J\}$。令

$$
                         D_j=\{A\subseteq\kappa:C_j\setminus A\in I\}.
$$

由原子性质这是超滤，包含原来的 $\mathcal F$ 以及所有尾段。因为对角并的每项误差在 $I$ 中时对角并仍在 $I$ 中，$D_j$ 也正规。它们之交等于 $\mathcal F$，否则某个遗漏的正集必与某个 $C_j$ 有正交集，从而属于 $D_j$。这证得第 1 条。

反过来，第 1 条直接蕴涵第 2 条。去掉重复测度后，给每个 $D_j$ 取一份 $H_j\in D_j$ 不在任何其他 $D_i$ 内，只需可数选择和可数交。给定预稠密族，为每个 $H_j$ 取一个与之有正交集的族中成员 $A_j$，则 $A_j\in D_j$。对原理想的每个正集，总有一个 $D_j$ 包含它，故 $\{A_j\}$ 已预稠密。

第 3 节中哪怕 $\kappa\ge\Theta$，只要另有 $[\mathcal P(\kappa)]^{\le\omega}$ 上的细可数完备超滤，第 2 条与第 1 条的等价仍成立。由第 3 条到第 2 条的证明则用到预稠密族可以用实数编码，其一般推广不能省略这一步。

## 4. 从可数多个测度的交到终局实数游戏

第 1 条给出 [124](124-array-quotient.md) 的商刻画。任意两张纯实数阵列是同一等价类，当且仅当所有有限测度串的极限读数都相同。由 [123](123-long-positions.md)，有一场固定可数序型的辅助实数游戏，双方均有相应的策略转换，且保留所有这些读数为**精确值**。$\kappa<\Theta$ 时所需的严格前缀比较由 [Goldberg，Corollary 4.12 及 Proposition 3.13](https://math.berkeley.edu/~goldberg/Papers/UAFromAD.pdf#page=16) 给出。

由第 4 条中的不变性，判胜是这整份可数实数读数和最后实数的某个确定关系。若有不可达的向量，关系任意延拓。把最后一手直接接在辅助游戏后面，保留原归约违例判 I 胜的规则。仍是固定可数序型实数游戏，故由 [88](88-fixed-length-equivalence.md) 所引定理确定。用 115 的双向转换先执行阵列，阵列结束时已经有一份相容的辅助记录，直接依它接续最后一手即可。对任意固定可数长度的额外实数游戏同理。这就从第 1 条得到了第 4 条。

最后，第 4 条中可将整个阵列都给 I，只按单元素位置所下实数的第一位奇偶读取 $X$。任意对 $=_I$ 不变的第 3 条游戏都这样得到。I 胜策产生固定阵列，取其 $X$ 即可。II 胜策则对每个 $X$ 采用上述最简单的阵列编码来读取答复。因此第 4 条推出第 3 条，全部等价证毕。

## 5. 哪一项要求造成了反例

如果第 2 条不成立，(1) 所给的反例里每一份固定 $X$ 都有合法实数答复，困难是由同一份普通策略对所有 $X$ 一起答复。因此本稿并不声称，即使没有末段实数行动，所有大集不变阵列游戏确定也必迫使第 1 条。对于能在阵列后再接固定可数序型实数游戏的陈述，最后一手已足以检测这里的精确限制。
