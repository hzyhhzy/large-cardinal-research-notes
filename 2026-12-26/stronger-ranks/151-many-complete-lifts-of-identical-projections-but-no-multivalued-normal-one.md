# 151　同一列有限投影有任意精确的全域完备延长，却没有合格的全域多值正规延长

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取能实现 $\mathsf{Row}_{\omega+1}$ 的最小源 $d$，定一份见证
$(d,L,H,p)$，$D=U_p$。记

$$
        \mathcal A=\mathcal A_\omega(d,D),\quad
        \mathcal E\text{ 为 149 的可定义事件超滤},\quad
        \mathcal G_m=(\pi_m)_*\mathcal E \quad(m\ge2).
$$

结论仍是条件性的。这里可用 [149](149-a-definable-ultrafilter-and-genuine-branches-through-every-level.md) 式 (2) 的 $\mathcal E$，也可用任意 $\mathsf{RowDef}_\omega(d,D)$ 见证。按 [150](150-arbitrary-finite-approximations-and-an-empty-countable-intersection.md)，$\mathcal E$ 判定的事件中有一个递减的可数大集序列

$$
                     R_k=\{A:P_k(A)\},\qquad
                         \bigcap_k R_k=\varnothing .                   \tag{1}
$$

此处 $P_k$ 取前 $k+1$ 条公式的完全参数检验。

本篇把另一种延长问题分开。每层的全部测度 $\mathcal G_m$ 已给出。能否同时保留它们，在**全部极限行的全幂集**上另外给出一张 $d$ 完备超滤？若能，它还能否保留基于值域的正规性？

## 一　一次真外图带来的两个小性事实

取任一 $h\in H$。它是 $V_L$ 上临界点 $d$ 的实际自图，$h(d)$ 仍封闭。以下事实只对 $V_L$ 内的集合使用。

* 若 $I\in V_d$，有一族非空集合 $(Z_i:i\in I)$ 且 $\bigcup_i Z_i\in V_{h(d)}$，则有一个能被 $V_d$ 中的集合部分满射的集合 $B\subseteq\bigcup_i Z_i$，与每个 $Z_i$ 相交。对 $Z=\bigcup_i Z_i$，在像端用 $h[Z]$ 同时命中每个 $h(Z_i)$。由假设可用 $Z$ 编号 $h[Z]$ 并沿 $h$ 拉回。全篇所取的证明码、有限参数及其集合都在 $d+\omega$ 以上有限余量内，满足该界。
* 令 $\mathscr F\subseteq\mathcal P(\mathcal A)$，假定其每个由 $V_d$ 中集合编号的子族都有非空交。则存在一张 $\mathcal A$ 上的全域超滤 $\mathcal K$，包含所有 $Y\in\mathscr F$，且对 $V_d$ 中集合编号的交完备。因为在 $V_L$ 内，$h[\mathscr F]$ 是 $h(\mathscr F)$ 的一个由 $V_{h(d)}$ 中集合编号的子族，取

$$
              z\in h(\mathcal A)\cap\bigcap_{Y\in\mathscr F}h(Y).
$$

再令 $\mathcal K=\{Y\subseteq\mathcal A:z\in h(Y)\}$ 即可。完备性用 $h$ 逐点固定低指标。空子族的交以给定母集为准。

以下把能由 $V_d$ 中的集合部分满射简称为小。上述事实均为对集合参数的一次搬运，没有调用超滤引理或选择公理。

## 二　任意给定有限复杂度都能完整延长

令 $\mathscr F_n$ 为 $\mathcal E$ 中所有可以用二类量词至多 $n$ 个交替块及任意有限参数定义的事件，见 150 第二节。可给 $n$ 先加一个统一固定常数，使所有 $\pi_m^{-1}[Y]$ 对 $Y\in\mathcal G_m$ 和所有 $m$ 同时在内，也使每个

$$
             \{A:x\in\operatorname{ran}Q_A^+\}\qquad(x\in X_d^+)
$$

都在内。限制图、有限层码和自然延长的检验都有统一的固定公式。这里 $X_d^+=V_{d+\omega+1}$。

每个 $\mathscr F_n$ 的小子族都具有非空交。确实，若小子族已经逐项带有公式和参数说明，直接用 150 第二节的统一取交即可。若只给出事件本身，对每个事件考虑全体符合复杂度界的说明。由第一节的小命中事实，取一个小的说明族命中各项。把说明族全部用上，便得到加强后的共同交。每个说明只对所给小子族中的某个事件作证，所以没有加入外来的小集条件。

由此可对任意给定 $n$ 取一张全域超滤 $\mathcal K$，包含 $\mathscr F_n$，且有

$$
 \begin{gathered}
              \mathcal K\text{ 对所有小指标的交完备},\qquad
                 (\pi_m)_*\mathcal K=\mathcal G_m\quad(m\ge2),\\
              (A\mapsto a_A)_*\mathcal K=D,\qquad
               x\in\operatorname{ran}Q_A^+
                   \text{ 对每个固定 }x\in X_d^+
                   \text{ 在 }\mathcal K\text{ 几乎处处}.              \tag{2}
 \end{gathered}
$$

投影等式由包含全部上拉大集及超滤性得到。有限复杂度下，$\mathcal K$ 与 $\mathcal E$ 的判定双向一致，因为补集的检验也可纳入同一有限余量。没有要求同时选取一列 $\mathcal K$。

## 三　相同投影有许多彼此不同的全域完备延长

由 (1)，每一张 (2) 的 $\mathcal K$ 都遗漏某个 $R_k$。记其首个遗漏下标为 $k(\mathcal K)$。而给定任一有限界 $k_0$，只要在第二节使 $n$ 足够大，就能要求 $\mathcal K$ 包含 $R_0,\ldots,R_{k_0}$。因此即使进一步要求保留任意预定的 $\mathscr F_{n_0}$，可能的 $k(\mathcal K)$ 仍在 $\omega$ 中无界。

故同一份所有有限层投影不能唯一决定全域的完备延长。不同首个遗漏下标对应互相分开的超滤，第 $k$ 个差集 $R_{k-1}\setminus R_k$ 即为分离事件，约定 $R_{-1}=\mathcal A$。没有从这种无界性选出一列全域延长。

还有一条不依赖全域延长具体取法的结论。固定任一 $\mathcal K$ 如 (2)，取 $k=k(\mathcal K)$。对任一给定序列 $Y_m\in\mathcal G_m$，都有

$$
       \{a<d:\exists A\in\mathcal A\
            [a_A=a,\ \neg P_k(A),\ \forall m\ge2\ \pi_m(A)\in Y_m]\}
                                                                  \in D .   \tag{3}
$$

这是对 $\mathcal K$ 的可数交取投影。另一方面，若给定一项 $l$ 而希望 $P_l(A)$ 成立，换用另一张包含 $R_l$ 的 $\mathcal K'$ 就能把 (3) 的 $\neg P_k$ 改成 $P_l$，其余条件不变。这对同一份 $Y_m$ 成立。因此任何指定的各阶大集都不足以筛掉某个固定复杂度的失败，却仍有通过任意指定有限复杂度的真实极限行。

## 四　缺失的是哪种正规性

若 $\mathcal K$ 满足 (2)，则它不可能对
$A\mapsto\operatorname{ran}Q_A^+$
满足多值正规性。否则给 149 式 (1) 的任意候选表 $F(A)$，考虑

$$
                    \{Q_A^+(y):y\in F(A)\}.
$$

取同一个几乎处处命中的 $Y\in X_d^+$。对每个局部 $y\subseteq X_{a_A}$，由自然延长的定义和低段初等性，有
$Q_A^{-1}[Q_A^+(y)]=y$。故 $Q_A^{-1}[Y]\in F(A)$ 几乎处处。把 $\mathcal K$ 限到可定义事件代数，就得 149 的全部三条，且对任意外部可数族交非空。这违反 150 第四节。

实际上，对任意满足 (2) 的 $\mathcal K$，都能指出一个由**单个公式**给出的多值关系使之失败。若所有可定义的多值关系都可统一命中，上段已经足够反证。因此第二节的每个预给有限复杂度都可被适当选择的全域完备延长保留，但每张这样的延长都有一个公式暴露失败。这里没有把多值正规性的失败直接说成单值正规性的失败。

本篇给出了真正的全域高完备超滤。它们的所有有限层投影完全一致，投影各自满足 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的强选择条件。可定义事件上的原始 $\mathcal E$ 则有高一层选元，却不能保留所有非统一可数交。两种完成方式的分界发生在同一批真正的极限行上，前提仍只是 $\mathsf{Row}_{\omega+1}$ 的存在。
