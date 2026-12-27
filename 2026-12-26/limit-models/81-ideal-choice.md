# 理想模型的第一处选择失败

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [80](80-ideal-intersections.md)。称 $\mathcal I$ 有最大元，是指存在 $J\in\mathcal I$ 使每个 $B\in\mathcal I$ 都满足 $B\subseteq^*J$。这时 $T_{\mathcal I}=G[\vec u_J]$。否则令

$$
          \mu=\min\{|\mathcal F|:\mathcal F\subseteq\mathcal I
                \text{ 且在 }(\mathcal I,\subseteq^*)\text{ 中无上界}\}.
$$

在 $G$ 中 $\omega\le\mu\le 2^{\aleph_0}<\lambda$，且 $\mu$ 正则。正则性由取较小子族的上界再取一次上界即得，可用共同低秩中的选择。记 $\mathrm{AC}_\xi$ 为长度 $\xi$ 的选择。

**定理。** 在无最大元的情形，有

$$
             T_{\mathcal I}\models \mathrm{AC}_\theta
                               \quad\Longleftrightarrow\quad
                         \theta<\mu .                            \tag{1}
$$

并且 $T_{\mathcal I}\models\mathrm{DC}$ 当且仅当 $\mu>\omega$。有最大元时至少保留 $\mathrm{AC}_{\lambda_*}$ 和 $\mathrm{DC}$。这里 $\mathrm{DC}$ 仅指可数依赖选择。结论与 [迭代 74](../iterations/74-arbitrary-intersections.md) 的选择阈值一致，下面用可良序的树根给出较直接的证明。

## 1　整列扩张的选择和覆盖

由 78 §1，$G\models\mathrm{AC}_{\lambda_*}$。在 $K=G[\vec u]$ 的树强迫里，所有可能的根组成一个大小至多 $\lambda_*$ 的良序集合，同根条件两两相容。这给出以下三点。

第一，$K\models\mathrm{AC}_{\lambda_*}$。给定一个条件强迫长度 $\lambda_*$ 的非空集合列，取每个下标和每个可用根。若有该根的加强强迫某个名字属于对应的集合，则选一个这样的加强和名字。选择仅按 $\lambda_*$ 多个下标进行，名字可限制在一集合中，例如先逐项取最小可用秩。每一行所选条件在原条件下预稠密，因给定任一加强，还能再加强到有某个成员名字的条件，此时同根所选者与它相容。故实际泛型在每一行通过某个所选条件，可取第一个并求值。这给出选择函数。

第二，$K\models\mathrm{DC}$。给定一个条件强迫某集合上的关系处处可延续，并固定一个起点的名字。从一个已选前驱名字及保证它合法的条件出发，按第一段选择其后继名字和条件，所选条件在当前条件下预稠密，且每个条件强迫所选后继是合法的下一项。逐层作此构造，每一层至多 $\lambda_*$ 多个下标，作可数次用 $G$ 的 $\mathrm{DC}$，后者由 $N$ 的相应结论及 $\widehat I_0$ 得到。实际滤子内每次取第一个经过的后继条件，即得所需链。

第三，若 $\theta\le\lambda_*$，则任意 $K$ 中长 $\theta$ 的 $G$ 元素列，其值域可由 $G$ 中一个大小至多 $\lambda_*$ 的集合覆盖。取强迫该列取值于某个 $V_\alpha^G$ 的名字和条件，对每一下标和根记录该根下某条件能决定的确切值。它若存在就唯一，同根条件相容。真值引理保证实际每项都被记录。

以上三点对 $G[\vec u_J]$ 同样成立，可把未用位置替换为常值，见 79 §1。

## 2　达到 $\mu$ 时的失败

给出一列在 $\mathcal I$ 中无上界的 $J_\xi$，$\xi<\mu$。整张

$$
                   ([\vec u|J_\xi]_{=^*}:\xi<\mu)
$$

由 80 式 (1) 属于 $T_{\mathcal I}$。若该模型有选择表 $v_\xi$，在 $K$ 取最小 $m_\xi$ 使 $i\in J_\xi,\ i\ge m_\xi$ 时 $v_\xi(i)=u_i$。列 $(m_\xi:\xi<\mu)$ 在 $G$，因为这个低秩保持。此处对 77 的实际扩张直接用 $K\subseteq M$ 和 $V_\lambda^M=V_\lambda^G$。一般 78 的树强迫也保持 $V_\lambda$，见下文。

于是 $B=\bigcup_{\xi<\mu}(J_\xi\setminus m_\xi)$ 及 $\vec u|B$ 都在 $T_{\mathcal I}$，后者由给定的选择表逐项读取。用 80 式 (2) 得 $B\in\mathcal I$，与无上界矛盾。

为核对一般情形的低秩保持，对任意地面中大小小于 $\lambda$ 的集合和它的一个子集名，按 78 §2 逐项取同根决定条件，使用 $\mathrm{AC}_{\lambda_*}$。将它们在每个后继集求交仍是同根条件，因为每个测度至少 $\lambda$ 完备。故一个加强即决定整个子集。用 $V_{\lambda_*}^G\models\mathrm{ZFC}$ 且其中 $\lambda$ 不可达，按秩归纳得到低秩保持。

## 3　更短的列有可良序的共同候选集

设 $\theta<\mu$，在 $K$ 有长 $\theta$ 的列 $(z_\xi)_{\xi<\theta}$，每一项属于 $T_{\mathcal I}$。则存在一个 $T_{\mathcal I}$ 内可良序的集合，包含所有 $z_\xi$。这里不预设整列在 $T_{\mathcal I}$ 中。

事实上，在 $K$ 中用第 1 节的选择给每项取一套 80 §2 的解码。除了共同的 $O_{\mathcal I}$，用到一个地面码 $g_\xi\in G$ 和有限多个

$$
                 v_{\xi,l}\in [\vec u|J_{\xi,l}]_{=^*},
                                  \qquad J_{\xi,l}\in\mathcal I.
$$

各项的码可先按最小秩定界，再取整列选择。由第 1 节的覆盖，所有 $g_\xi$ 都落在一个地面可良序集合 $B$ 内。所有 $J_{\xi,l}$ 构成的表属于共同的 $V_\lambda$，故可取 $J\in\mathcal I$ 在模有限意义下包含每个 $J_{\xi,l}$。

在 $T_{\mathcal I}$ 中已有 $\vec u|J$。对任意 $A\in\mathcal I,\ A\subseteq^*J$，先把 $\vec u|(J\cap A)$ 向 $A$ 的有限其余位置补零，再允许任意有限修改。于是整个 $[\vec u|A]_{=^*}$ 由有限序数表枚举。令 $A$ 取遍这些下标集，枚举仍可良序，因为下标集族在共同低秩中可良序。最后用 $B$ 中的码、有限多个这样的函数及 $O_{\mathcal I}$ 一起解码，即得含全部 $z_\xi$ 的可良序候选集。解码失败用默认值即可。

对 $T_{\mathcal I}$ 中长 $\theta$ 的非空集合列，先在 $K$ 取一列选择，再用上段得到同一个可良序候选集。在 $T_{\mathcal I}$ 中各取第一个合格者就证明 $\mathrm{AC}_\theta$。与第 2 节合得 (1)。

若 $\mu>\omega$，在 $K$ 中沿所给的 $T_{\mathcal I}$ 内关系走一条可数链，仍用上段得可良序候选集。由它构成的合法有限链树若在 $T_{\mathcal I}$ 中良基，则在外面也良基，违背已经取得的链。树可良序，所以在 $T_{\mathcal I}$ 中由非良基性逐次取第一个可延长的坏节点即可得一条实际链。若 $\mu=\omega$，则第 2 节已经排除可数选择。
