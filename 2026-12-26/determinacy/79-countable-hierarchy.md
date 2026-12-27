# 一个可数传递模型容纳任意给定可数序型的 Woodin 基数和嵌套的实数确定性模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

假设 $W$ 满足 ZF、DC、$\mathrm{AD}_{\mathbb R}$ 和普遍弱准确定性。本稿把 [72](72-game-formulas.md) 中的任意有限个 Woodin 基数加强到任意给定的可数序型，并使 [78](78-bounded-comparison.md) 的实数幂集解释出现在同一模型的任意进一步强迫中。这里要用到**完全 DC** 对 $\Theta$ 共尾性的约束，参见 [45](../main/45-real-regularity-necessary.md)。

## 1. 下界的可检验形式

任给 $W$ 中非零可数序数 $\tau$、实数集 $B$ 以及可数多个指定实数。在 $W$ 中有可数传递模型 $N$，含 $\tau$ 和这些实数，令 $B_N=B\cap\mathbb R^N$，则 $N$ 具有以下全部性质。

1. ZFC、CH 和 [72](72-game-formulas.md) 的 $\Psi(B_N)$ 成立。存在严格递增的 $\tau$ 长 Woodin 基数列。可要求这些 Woodin 高度的各个秩截段都满足相同的 $\Psi(B_N)$，使用同一份真值表、存在见证表和联合普通获胜策略表。
2. 有不可达基数 $\kappa$，可取在上述各 Woodin 之上。有一个实数集 $A$，$M=L_\kappa(A,\mathbb R)$ 满足 [78 第 1 节](78-bounded-comparison.md) 的有界条件，并有 $\Psi(A)$。$B_N$ 可写成 $A$ 的一个编码截面。特别地，每个 $M$ 中的实数集在 $N$ 中都真正普遍 Baire。
3. 有严格递增的实数集合族 $\langle\Gamma_i:i<\tau\rangle\in M$。置 $R=\mathbb R^N$，

$$
        D_i=L_\kappa(\Gamma_i,R),\qquad
        D_i\models\mathrm{ZF}+\mathrm{AD}_{\mathbb R},
        \qquad \mathcal P(R)^{D_i}=\Gamma_i .                    \tag{1}
$$

   $i<j$ 时 $D_i\subsetneq D_j\subseteq M$。每个 $\Gamma_i$ 由一列其中的实数集的连续逆像生成，即有一份统一在 $M$ 中的双重序列 $B_{i,n}$，使

$$
                  \Gamma_i=\bigcup_{n<\omega}
                                    \{E:E\le_W B_{i,n}\}.         \tag{2}
$$

4. 在 $N$ 的每个集合强迫扩张 $U$ 中，令 $R_U=\mathbb R^U$，置

$$
          \Gamma_i^U=
          \{(E^U)_x:\ E\subseteq R^2\text{ 的配对码在 }\Gamma_i,\ x\in R_U\}.
                                                                    \tag{3}
$$

   则存在共同高度 $\kappa_U$，使

$$
         D_i^U=L_{\kappa_U}(\Gamma_i^U,R_U)
$$

   仍满足 (1)、(2) 对新实数、新截面和解释后 $B_{i,n}^U$ 的版本。嵌套关系仍严格。每次进一步强迫 $U\subseteq U'$，有 [78 式 (2)](78-bounded-comparison.md) 的同一个初等映射，在每个 $D_i^U$ 上的限制都初等地进入 $D_i^{U'}$，逐点固定 $R_U$，将 $\Gamma_i^U$ 送到 $\Gamma_i^{U'}$，将每个 $(E^U)_x$ 送到 $(E^{U'})_x$。沿后续强迫这些图保持复合。

$\kappa_U$ 是项结构坍缩的高度，不要求强迫保存 $\kappa$。第 4 项中的模型及映射图都在相应扩张中作为集合存在，因而整个要求可用集合满足及强迫关系检验。$N$ 自身有实数良序。这里的实数确定性在明确指定的内模型中检验。

## 2. 为什么有足够长的 Solovay 序列

在 $W$ 中 $\operatorname{cf}(\Theta)>\omega$。否则取一列共尾的 Wadge 秩，并由 DC 为每一项选一个该秩的实数集。把这列实数集合并成一个实数集，每一项都可连续规约到它，矛盾。也可对一列向 $\Theta$ 共尾的序数分别选择从实数出发的满射，拼成一个满射到 $\Theta$ 的函数。

按 [71 第 1 节](71-small-hod-forcing.md)，$\Theta$ 是 Solovay 序列的极限项。由上段，它的下标有不可数共尾性。所以在任意给定的 $\Theta$ 以下的界之后，可以递增取任意给定可数序型的后继项，并再取更高后继项。各处可直接用序列的次序取合适的下标。

先取一列严格递增的非零可数极限下标 $\alpha_i$，$i<\tau$。例如取 $\omega\cdot(i+1)$。记 $\delta_i=\theta_{\alpha_i}<\Theta$，令 $\Gamma_i$ 是 $W$ 中 Wadge 秩小于 $\delta_i$ 的全部实数集。对每个 $i$ 取严格共尾的可数列 $\gamma_{i,n}<\delta_i$，并取 Wadge 秩为 $\gamma_{i,n}$ 的实数集 $B_{i,n}$。这一步在 $W$ 中用 DC 对可数多个任务取见证。由严格秩比较得 (2)。

## 3. 这些实数族在同高度构造模型内仍恰好是全部实数集

记 $H_i=\mathrm{HOD}^W_{\Gamma_i}$，允许有限多个 $\Gamma_i$ 元素及序数作参数。$\Gamma_i$ 自身由序数定义，所有实数均可用低阶单点集作为参数。由 [Caicedo 等，第 2 节 Remark 2.1 及 Theorem 2.4 前的说明](https://sites.math.rutgers.edu/~gs481/aim-pmax-square.pdf#page=6) 中关于 Solovay 极限处的结果，

$$
           \mathcal P(R)^{H_i}=\Gamma_i,\qquad
           H_i\models\mathrm{AD}_{\mathbb R}.                     \tag{4}
$$

这里的 $R$ 暂为 $W$ 的实数。第一项也可从每个允许参数都落在某个较低 Solovay 后继项以下，而该层关于允许参数的相对序数可定义实数集仍有相应 Wadge 上界得到。第二项使用极限处的实数确定性结论，不需要假设该极限点在 HOD 中正则。

因此只要一个传递 ZF 模型以 $R,\Gamma_i$ 为底，并由它们构造到足够的高度，它的实数集全在 $\Gamma_i$ 中，因为构造类包含于 $H_i$。反向由底集得到。由 (4)，每个相应实数游戏在 $H_i$ 中有真实的普通获胜策略。策略图可用实数集编码，而所有可数实数对局也可用实数编码。因此相同实数和相同实数幂集已经足以把 $\mathrm{AD}_{\mathbb R}$ 转到这些模型中。

## 4. 同时准备两类强迫见证

让 $A$ 编码原 $B$ 及全部 $B_{i,n}$，其中 $\tau$ 用一个实数良序码定位。故 $L(A,R)$ 中有这张双重序列。对固定的 $A$，用 [71 第 1 节](71-small-hod-forcing.md) 取 $C$，使所有从 $A$、实数和序数定义的实数集都可连续规约到 $C$。特别地，所有 $L(A,R)$ 的实数集均如此。再对 $C$ 所对应的 [78 式 (1)](78-bounded-comparison.md) 的关系用地面实数统一化，取一个逐位取值谓词 $D$。

在 [72 第 2 至 4 节](72-game-formulas.md) 的一次性准备中，把 $C,D$ 及两边的半尺度也一起放入编码，再为 $B,A$ 各自准备那里要求的所有表。因此有一个有界 $s\subseteq\xi<\Theta$，在 [71](71-small-hod-forcing.md) 的 $T_s$ 中满足以下要求。

* $C,D$ 均为普遍 Baire 集。它们对全部 $L(A,R)$ 的实数关系满足 78 的两个条件。这里 $L(A,R)^{T_s}=L(A,R)^W$，因为两边的 $A,R$ 和序数完全相同。
* $\Psi(B)$ 和 $\Psi(A)$ 成立。它们及 $C,D$ 的普遍 Baire 性在 $T_s$ 的每个充分高的不可达秩段中仍成立。此处要用 72 第 5 节把每个后续偏序的树实际放入秩段。
* 在 $T_s$ 中，充分高的地面 Solovay 后继项都是 Woodin。

现在取 $T_s$ 中这样一列 $\tau$ 长的 Woodin 基数，再取两个这样的 Woodin 基数 $\kappa<\lambda$，高于整列，令 $N^*=V_\lambda^{T_s}$。在 $N^*$ 中 $M=L_\kappa(A,R)$ 有 ZF，与 $N^*$ 具有相同实数，且其全部实数集满足 78 的条件。它含第 2 节的序列，故由连续规约码作分离和替换能恢复 (2) 中每个 $\Gamma_i$ 为一个集合，和原来的 $\Gamma_i$ 恰好相同。$M$ 也含整列，因为指标已用实数编码。

在 $N^*$ 中的 $D_i=L_\kappa(\Gamma_i,R)$ 都有 ZF，且按第 3 节满足 (1)。要看嵌套，给 $i<j$，取 Wadge 秩恰为 $\delta_i$ 的一个实数集 $P$，它属于 $\Gamma_j$。在 $D_j$ 中取所有可连续规约到 $P$ 而 $P$ 不可规约到它或其补的实数集。按严格 Wadge 比较，这正是 $\Gamma_i$。检查连续规约只用实数，所有实数及 $\Gamma_j$ 中各项均已在 $D_j$ 中。于是 $\Gamma_i\in D_j$，从而 $D_i\subseteq D_j$。它们的实数幂集不同，所以包含严格。

## 5. 判定新截面恰好生成相应的实数幂集

在 $N^*$ 中用 78 的项模型。给任意集合泛型扩张 $U$，记外层的项映射为 $j:M\to M_U$。有 $j(R)=R_U$，且 $j$ 把每个 $M$ 中的实数集送到它的通常普遍 Baire 解释。因为 $\tau$ 有实数良序码，所以 $j(\tau)=\tau$ 且各下标固定。由 (2)，

$$
                j(\Gamma_i)=
                    \bigcup_{n<\omega}\{E:E\le_W B_{i,n}^U\}.      \tag{5}
$$

等式右边既可在 $M_U$ 也可在整个 $U$ 计算。每个连续规约的码为实数，已属于 $M_U$，按该码取逆像亦在 $M_U$ 中。

若 $E$ 的配对码属于 $\Gamma_i$，则 $j(E)=E^U$ 的配对码属于 $j(\Gamma_i)$，在 $M_U$ 内用任何新实数固定截面仍在 $j(\Gamma_i)$。这是因为地面 $D_i$ 含 $E$ 和所有实数，能取所有这样的截面，且其全部实数集属于 $\Gamma_i$。故 (3) 右边包含于 (5)。

反之，对 $B_{i,n}$ 在地面取二元实数关系

$$
      P_{i,n}(c,x)\quad\iff\quad
        c\text{ 是总连续函数的有效实数码，且 }h_c(x)\in B_{i,n}.
$$

它可在 $D_i$ 中定义，因而配对码在 $\Gamma_i$。$j(P_{i,n})=P_{i,n}^U$ 在 $M_U$ 中仍是关于 $B_{i,n}^U$ 的相同定义，且所有码和函数赋值的检验在 $U$ 中相同。故 (5) 右边的每个集合都是所允许的一个新截面。这证明 $j(\Gamma_i)=\Gamma_i^U$。

对 $L(\Gamma_i,R)$ 相对化各个公式，就得到 $D_i$ 与 $D_i^U$ 之间的初等性。这里 $D_i$ 在 $M$ 中作为类定义，整个 $D_i$ 在 $N^*$ 中是集合。后续扩张用 78 的同项映射即可，故有第 1 节第 4 项的全部性质。每个 $\Gamma_i^U$ 中的集合还可由 $B_{i,n}^U$ 连续逆像定义，而原 $B_{i,n}$ 都是 $A$ 中的指定截面，故 [72](72-game-formulas.md) 的外层变长游戏及其任意可数嵌套也有相应的统一普通策略。这里没有要求这些额外策略在 $D_i^U$ 内出现。

## 6. 取可数坍缩及与全实数幂集的区别

对 $N^*$ 取可数初等子结构，纳入上述集合、原题指定实数及 $\tau$ 的一个良序码。作传递坍缩，所选实数和 $\tau$ 保持不变。按 72 第 6 节由第一次强迫的可数闭性，整份实数码在 $W$ 中已经存在。坍缩得到第 1 节的 $N$。

式 (2) 的共同生成序列在 $M$ 中，未要求在 $D_i$ 中。实际上若这列实数集本身属于 $D_i$，把它们并成一个实数集，会在 $\Gamma_i$ 中产生一个 Wadge 秩上界，与严格共尾性矛盾。故不能直接把外层的全部 DC 当成 $D_i$ 对其任意集合也有的性质。这是本稿与 [45](../main/45-real-regularity-necessary.md) 中关于全实数幂集所需正则性论证的一个关键区别。
