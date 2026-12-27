# 160　同一个固定族上存在闭的极限行空间，每个前缀都可实现同一批无界的精确失败层次

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [156](156-full-measures-between-adjacent-predicate-levels.md) 的 $P^{(n)}$ 记全部参数上的 $\Sigma^1_n$ 真值保持。记

$$
                     e(A)=\min\{n:\neg P^{(n)}(A)\},
$$

没有失败时以 $\infty$ 记。第零层恒通过。

固定 $a<b$、行族 $G$ 和第二层图 $q_2$，考虑全部满足 $\mathsf{Row}_\omega(a,b,G,Q)$ 且 $Q\restriction V_{a+2}=q_2$ 的图。以固定某个有限截段为基本邻域。由 [154](154-a-canonical-tower-with-no-branch-between-two-compact-towers.md) 第一节，相容的各有限截段总给真正的极限行。因而对一族图取闭包时，可直接取所有有限截段均在该族中实现的图。

用 $\mathsf{DenseRow}$ 表示存在上述一份固定资料和该空间内的非空闭集 $\mathcal F$，对每个 $n<\omega$，满足 $P^{(n)}$ 的图在 $\mathcal F$ 中稠密。这里允许一张完全初等的延长单独构成 $\mathcal F$。下文会给出完全没有这种延长的实例。

## 一　从一次可定义正规取样下降

若 $\mathsf{RowDef}_\omega(d,D)$，则

$$
                       V_d\models\mathsf{DenseRow}.                  \tag{1}
$$

用 [149](149-a-definable-ultrafilter-and-genuine-branches-through-every-level.md) 的 $\mathcal E$ 及其有限层投影 $\mathcal G_m$。令

$$
           S_m=\mathcal A_m(d,D)^2,\qquad
            \mathcal L_m=\mathcal G_m^{[2]}.
$$

这是相容的可数完备超滤族，采用先首坐标后次坐标的 Fubini 积。对每个 $n$，令 $\mathscr B_n$ 包含一切由 $A\triangleleft C$ 且 $P^{(n)}(A),P^{(n)}(C)$ 的真实极限行对指定的分支。

给任意一列 $Y_m\in\mathcal L_m$。令

$$
         E_m=\{u\in\mathcal A_m(d,D):(Y_m)_u\in\mathcal G_m\}
                              \in\mathcal G_m.
$$

以 149 的统一取交及 150 第二节，先取 $A$ 满足 $P^{(n)}$，使所有 $\pi_m A\in E_m$。再要求 $C$ 在 $A$ 之上，满足 $P^{(n)}(C)$，并令其各截段属于 $(Y_m)_{\pi_m A}$。由 149 式 (7) 及同一统一取交条件即可。故 [159](159-a-stable-family-of-approximations-by-synchronizing-rank-comparisons.md) 第一节引理适用，得到同一批逐层大集 $T_m$，每个节点都能在这些大集内部向任意 $n$ 接续。

先固定一对位于 $T_2$ 的第二层截段。取全部通过该对且所有截段都在 $T_m$ 中的 $A\triangleleft C$，收集中间图 $Q_{A,C}$。端点 $a_A,a_C$、中间族 $G_{A,C}$ 及中间图第二层都由该对截段唯一确定。若给定其中任意中间图的第 $k$ 层截段，取一组给出它的行对。由引理，保持该对的第 $k$ 层不变，可接续至任一 $\mathscr B_n$。中间图的第 $k$ 层也不变，而由

$$
                         Q_A^+=Q_C^+\circ Q_{A,C}^+
$$

得新的中间图满足 $P^{(n)}$。将这些中间图的集合取闭包，即得 (1)。全部中间图及整个闭包均在 $V_d$ 内。还可预先指定两个 $D$ 大集，分别要求 $a_A,a_C$ 落在其中。

## 二　在最小源处同时指定首次失败的精确层次

进一步取 $d$ 最小使 $\mathsf{Row}_{\omega+1}(d,L,H,p)$ 成立。如 151，取 149 的 $\mathcal E$ 及其投影。存在无界 $I\subseteq\omega\setminus\{0\}$，使对每个 $s\in I$ 都有一张可数完备全域超滤 $\mathcal K$，投影为全部 $\mathcal G_m$，且

$$
                            e(A)=s\quad\mathcal K\text{ 几乎处处}.
$$

确实 156 第三节对每个 $n$ 用同一 $p$ 给出满足 $\mathcal N_n$ 的 $\mathcal K$，它包含全部有限层种子判定，故投影正是上述 $\mathcal G_m$。每张 $A$ 的 $e(A)$ 都有限，否则有更小的 $\mathsf{Row}_{\omega+1}$ 源。按可数完备性，某个固定 $s>n$ 在该测度下必几乎处处成立。取全部如此可能的 $s$ 即可，不选一列超滤。

对每个 $s\in I$ 改用分支集合

$$
                  A\triangleleft C,\qquad e(A)=s,\qquad P^{(s)}(C).
$$

仍满足 159 引理的假设。取首坐标 $A$ 时以该 $s$ 对应的任一 $\mathcal K$ 命中全部 $E_m$ 并要求 $e(A)=s$。取次坐标时用 $\mathcal E$ 同第一节。因 $Q_C^+$ 保持所有 $\Sigma^1_s$ 真值，普通复合等式逐层给

$$
                             e(Q_{A,C})=s.
$$

所以在 (1) 还可要求

$$
     \boxed{\quad
       \forall s\in I\quad
       \{Q\in\mathcal F:e(Q)=s\}
                           \text{ 在 }\mathcal F\text{ 内稠密}.
             \quad}                                                  \tag{2}
$$

但 $\mathcal F$ 内没有任何 $e(Q)=\infty$ 的图，甚至整个 $V_d$ 都没有完全延长的行。于是每个非空基本邻域中均有无界多个互斥的首次失败层次。这里没有由稠密性的可数交推断非空，也没有对这些集合假定开性。

## 三　同一个底测度上相互逼近的全域超滤

用 $\mathsf{DenseN}(a,B)$ 表示存在 $\mathcal A_\omega(a,B)$ 上非空的全域超滤族 $\mathfrak K$，每个成员都是 $\mathcal N_0(a,B)$ 的见证，而且

$$
 \begin{split}
   \forall\mathcal K\in\mathfrak K\ \forall m\ge2\ \forall n\
      \exists\mathcal K'\in\mathfrak K\quad
       [\,(\pi_m)_*\mathcal K'=(\pi_m)_*\mathcal K,\
                  \mathcal K'\text{ 见证 }\mathcal N_n(a,B)\,].
 \end{split}
$$

一个给定有限层的相等已经保证更低的全部层相等。

若 $\mathsf{DenseRow}$ 由 $a,b,G,q_2,\mathcal F$ 见证，令 $B=U_{q_2}$，则

$$
                           V_b\models\mathsf{DenseN}(a,B).             \tag{3}
$$

取所有如下的 $\mathcal K$ 组成 $\mathfrak K$：它见证 $\mathcal N_0(a,B)$，且其投影是一张 $\mathcal F$ 内行图的规范塔。非空性由取满足 $P^{(1)}$ 的图及 156 第三节。给定 $\mathcal K$ 和对应图，固定该图的第 $m+2$ 层，取同一闭集内满足 $P^{(n+1)}$ 的新图。用 156 第三节给出 $\mathcal K'$。按 158 式 (1) 的第一项，新超滤各层投影正是新图的规范塔。第 $m$ 层投影只读至多第 $m+2$ 层的图，故保持所需相等。虽然构造时提到外部给定的 $\mathcal F$，所得整个超滤族的秩仅在 $a+\omega$ 以上有限余量内，因而属于 $V_b$。

目前得到以下逐步给传递 ZF 集合模型的链，对所有固定的 $n$ 成立

$$
   \mathsf{Row}_{\omega+1}
      \Longrightarrow \mathsf{RowDef}_\omega
      \Longrightarrow \mathsf{DenseRow}
      \Longrightarrow \mathsf{DenseN}
      \Longrightarrow \mathcal N_n.
$$

最后一步用 $\mathsf{DenseN}(a,B)$ 先取得同高度的 $\mathcal N_{n+1}$，再用 156–157 得较低的 $\mathsf{Row}_\omega^{(n+1)}$，从而在 $V_a$ 内得到 $\mathcal N_n$。这些下界没有要求把不同图的高阶真值视为同一张图的真值。
