# 下降过程精确保留哪些实数集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用手稿 *A canonical model of set theory* 和 [04](04-real-sets.md)、[05](05-canonical-image-tables.md)、[07](07-descent.md)。以下的「内部普遍 Baire」对任意集合强迫量化，见 [Larson–Sargsyan–Wilson, §2](https://paulblarson.github.io/every-set-uB.pdf#page=3)。辅助树坐标可取序数。各模型中的 $\mathbb R$ 记作 $\omega^\omega$。

## 1. 一步等式

设 $M$ 满足 07 的输入，$D=F(M)$。记 $\Gamma^\infty_M$ 为在 $M$ 中普遍 Baire 的实数集。则

$$
                       \mathcal P(\mathbb R)^D=\Gamma^\infty_M.      \tag{1}
$$

这一等式对 AC 与非 AC 两种输入均适用。右向包含使用 05 的高像表，左向包含不用 05。后文主要用左向包含。

### 1.1 从 $M$ 的互补树降到 $D$

取 $A\in\Gamma^\infty_M$，取任一充分高的选取点 $\lambda$，令 $G$ 为 $Q_\lambda$ 的泛型，$U_\lambda=(M[G])_\lambda$。各层实数相同。要证 $U_\lambda$ 认为 $A$ 普遍 Baire，再由 04 得 $A\in N^{U_\lambda}=D_\lambda$。

任取 $P\in U_\lambda$ 为非空强迫。取一个 $M$ 中的 $Q_\lambda$-名 $\dot P$ 和一个 $G$ 中的条件 $q$，迫使它是非空强迫。对 $M$ 中的两步强迫

$$
                        (Q_\lambda\!\upharpoonright q)*\dot P
$$

取 $A$ 及其补的一对互补树 $T^+,T^-$。它们在 $M[G]$ 中仍对 $P$ 强迫互补，秩可以远高于 $\lambda$。这里可把两步强迫的第二坐标限制到由 $\dot P$ 的域中出现的名字所得的稠密表示。无须调用 ZF 中的一般最大原则。

取更高的选取点 $\tau$，包含两树、所有相关名字、条件和序数界，令 $G*G'$ 是 $Q_\tau$ 泛型。记 $U_\tau=(M[G*G'])_\tau$。由 [07 式 (2)](07-descent.md)，

$$
                       (U_\tau)_\lambda=U_\lambda.
$$

且 $\lambda$ 在 $U_\tau$ 不可达。$U_\tau$ 也认为两树经 $P$ 后互补。事实上，任一 $U_\tau$ 上的 $P$ 泛型 $H$ 也是 $M[G]$ 上的泛型，因为全部属于 $M[G]$ 的 $P$ 稠密集秩小于 $\lambda$。在 $U_\tau[H]$ 中，每个实数有一个低于 $\lambda$ 的 $P$-名，故在 $M[G][H]$ 中已有。反过来，$M[G][H]$ 的实数也有低秩名字。把每位可能的数及其决定条件收集起来即可。

两棵树的分支可以用序数的可数列记录。为使从 $M[G][H]$ 到 $U_\tau[H]$ 的这一步完全明确，设两树辅助序数都小于 $\gamma<\tau$。若 $M[G][H]$ 给出一条分支，就可取名为 $\omega\times\gamma\times P$ 的子集，仍由决定条件收集。这个名字在 $M[G]$ 中，因而也在 $M[G*G']$ 中。它的秩小于 $\tau$，故属于 $U_\tau$。这证明覆盖。互斥还可直接用两树同时分支的搜索树良基性，或在 $U_\tau$ 内注意到已有分支若互相冲突就给出一条地面序数列，因 $Q_\tau$ 可数闭而不可能。这里后一种说法先在 $U_\tau$ 检验两树无共同投影，再把该良基性传到 $U_\tau[H]$。

最后在 $U_\tau$ 的 ZFC 中把见证降到 $\lambda$ 以下。对每个实数的低秩标准 $P$-名（可限于 $\omega\times\omega\times P$ 的子集）取一条被迫存在的分支的名字及其正负号名字，允许正负号随泛型变化。把各分支名字的每一位可能取到的序数收集到一个集合 $B$。标准实数名的总数小于 $\lambda$，每一位可能值的数目不超过 $|P|$。所以 $|B|<\lambda$。将两树一同限制到 $B$ 的有限列，并把 $B$ 保序重标成小于 $\lambda$ 的序数。这样得到的树属于 $U_\lambda$，仍然互斥且对所有上述名字给出覆盖。若需同时保留地面投影，可在收集 $B$ 时也对每个地面实数加一条地面分支。

这两树在 $U_\lambda$ 中具有所需性质。若 $U_\lambda$ 内某个条件迫使反例，在 $U_\tau$ 取穿过该条件的泛型。低秩标准名一致，且序数树上截面的有无分支在两边绝对，矛盾。故对任意 $P$ 都取得低秩的见证，证完左向包含。

### 1.2 从 $D$ 回到 $M$ 的任意强迫

设 $A\in\mathcal P(\mathbb R)^D$，$P\in M$。选 $\lambda$ 高于 $A,P$ 的秩并留足有限余量。$D_\lambda=N^{U_\lambda}$。在 $U_\lambda$ 中，由 04 对 $A$ 及其补的尺度树构造，它们各有一棵属于 $D_\lambda$ 的序数辅助树。用 [05 第 5 节](05-canonical-image-tables.md)，取 $\kappa$ 足够高，得到两棵属于 $D_\lambda$ 且在 $U_\lambda$ 中经 $P$ 后互补的树，地面投影在 $M$ 中仍为 $A$ 及其补。

它们在 $M$ 中也见证 $A$ 是 $P$-Baire。否则取一个反例条件，取穿过它的 $M[G]$ 上的泛型 $H$。这同时是 $M$ 和 $U_\lambda$ 上的泛型。反例实数有一个 $M$ 中秩低于 $\lambda$ 的 $P$-名，所以属于 $U_\lambda[H]$。两边可用共同扩张 $M[G][H]$ 比较该实数在两棵树的截面上的判定。序数辅助树有无分支绝对，即使 $P$ 不保留 DC 也如此。矛盾。

## 2. 在确定性模型中保留实数集

若 $M$ 另满足 $\mathrm{AD}^+$ 和 $\omega_1$ 超紧，由 [Larson–Sargsyan–Wilson, Remark 1.2](https://paulblarson.github.io/every-set-uB.pdf#page=3) 回顾的 Woodin 结论，所有实数集在 $M$ 中都普遍 Baire。因此仅用第 1.1 节就有

$$
                     \mathcal P(\mathbb R)^M=\mathcal P(\mathbb R)^D. \tag{2}
$$

反过来，在 07 的一般输入中，若 (2) 成立，则由第 1.2 节 $M$ 的所有实数集都是内部普遍 Baire 的。对于直接来自手稿的原始 $M=N^V$，亦可用 04、05 在 $V$ 中直接完成内部普遍 Baire 性的证明。

两模型因此具有相同的 $\Theta$。实数满射像能达到的序数由实数上的预良序的长度决定，预良序及长度在两边相同。若 $Y\in D$ 有一个属于 $D$ 的实数满射，则

$$
                         \mathcal P^M(Y)=\mathcal P^D(Y).
$$

沿满射取逆像即可。特别是所有 $\xi<\Theta$ 都有 $\mathcal P^M(\xi)=\mathcal P^D(\xi)$。更一般地，在 $M$ 内传递闭包可由实数满射的任一对象，也有这个性质且属于 $D$。把含该对象的传递闭包上的成员关系、相等关系和相应标记通过满射编码为实数集，$D$ 中取商再作传递坍缩即可。

没有由此证明 $\mathcal P(\Theta)$ 相同。不能在 $\Theta$ 处使用同一满射。

## 3. 全列保留

在 [08](08-all-games.md)、[09](09-i0-low-ranks.md) 中，令 $R$ 为相应起始外层 $V_\theta$ 或 $V_\lambda$。对已验证的每个 $t\ge1$ 都有

$$
        \mathcal P(\mathbb R)^{M_t}
                =\mathcal P(\mathbb R)^{M_1}=\Gamma^\infty_R.        \tag{3}
$$

这是外层 $R$ 中按全部集合强迫计算的普遍 Baire 集。最终的普遍弱准确定性模型因此保留整个原始点类。

先同时补足各阶段的 $\omega_1$ 超紧性。对 $X\in M_t$，考虑从 $R$ 的 club 判定得到的迹

$$
 \mu_{X,t}=\{A\in\mathcal P^{M_t}([X]^{\le\omega}):
                                     R\models A\text{ 含 club}\}.
$$

各内模型相对于 $R$ 可数闭。在后继 $t=s+1$，任一这样的值域游戏在 $M_s$ 有获胜弱准策略，且获胜方由 07 的 $U_\nu$ 中的 club 判定给出，取足够大的选取点 $\nu$。在 $R$ 中用 AC 固定裁判回应，得到普通获胜策略。因为对局与裁判答复的列均未新增，$R$ 的 club 判定及 $U_\nu$ 的判定一致。手稿 Theorem 2.8 给出这个迹属于 $N^{U_\nu}$，所以属于 $M_{s+1}$，且在其中是正规细且可数完备的超滤子。

对极限 $t$，$\mathcal P^{M_t}([X]^{\le\omega})$ 是交模型的集合，从而在一切 $M_s$ 中，$1\le s<t$。在每个这样的 $M_s$ 中限制 $\mu_{X,s}$ 到这族事件，得同一 $\mu_{X,t}$。故其属于交。测度性质对交中的族仍成立。这里只需 08、09 已验证各步 ZF 和可数闭性。

在 $M_1$ 有手稿的 $\mathrm{AD}^+$ 及 $\mathrm{AD}_{\mathbb R}$。若至 $M_t$ 为止实数集相同，$\mathrm{AD}_{\mathbb R}$ 的实数游戏和策略均由实数集编码，故仍成立。$\mathrm{AD}^+$ 也可用手稿 Corollary 2.11 的途径。每个实数集 $A$ 对应的 $L(A,\mathbb R)$ 在各模型相同，因此各自都可在同样的 $L(A,\mathbb R)$ 中取所需的 $\infty$-Borel 见证。对 $\xi<\Theta$ 上连续前像的确定性，可从 $\xi$ 的实数满射及其可数列编码看出相关参数和策略亦都相同。具体地，连续映射从 $\xi^\omega$ 到 $\mathbb R$ 的逆像开集由有限前缀集编码，所有这些集及 $\xi$ 上的普通策略只涉及有实数满射的棋盘和有限元组。故可应用第 2 节，下一步实数集相同。若是极限步，实数集相同从取交立即得到。这完成归纳。

于是 [22](22-restriction-of-measures.md) 中若有第一个序数集分歧位置，它不能小于共同 $\Theta$。而且各阶段的超滤子比较可以取这同一个外层 club 判定的迹。
