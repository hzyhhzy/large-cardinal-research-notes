# 116　统一控制应用尾项，不用同时选择见证图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

由 [115](115-returning-to-the-original-transition-maps.md) 已得到每个区间可单独使用的秩列。这里安排一批区间，使较早处抬起的图最终同时固定所有较晚处的列。对有限多区间只需 $\mathsf{Span}$。对任意给定的序数长度，先用 [108](108-one-row-and-one-extra-level.md) 的 $\mathsf{Row}$，下文单列实际需要的测度性质。

## 一　序数长度的统一化

设 $\mathsf{Span}(d,L,H)$，首跳集 $S$，要求区间数为 $\tau<d$。另有一个 $L$ 上的非主超滤 $U$，满足

$$
         S\in U,\qquad
         U\text{ 对以任意 }I\in V_L\text{ 编号的交封闭}.             \tag{1}
$$

由 $\mathsf{Row}$ 可以取 $U=q(D)$。因为 $D$ 在 $d$ 处有相应封闭性，直接用导出它的 $q$ 固定低秩下标。这个性质在 $V_{d+2}$ 可表达，一批 $d$ 子集用 $I\times d$ 上的一个关系码即可，所以沿 $q$ 搬运得到 (1)。若起初 $\tau\ge d$，先用 115 第一节换起点，首跳集只丢失一个有界段，原 $U$ 仍合格。

对于 $l\in H$，$t:V_{l(d)}\prec V_{l(d)}$，取

$$
               Q=P_l(t),\qquad Q_0=Q,\quad Q_{n+1}=Q_n\cdot Q_n .
$$

所有 $Q_n$ 仍从同一个 $l$ 抬起，因为有界应用满足一阶的图谓词定义，亦可在各首跳处截断核对。由 [113 式 (1)](113-one-family-fixes-all-measures-but-no-long-list.md)，对每个 $A\in S$ 有自然数

$$
          m_Q(A)=\min\{m:(\forall n\ge m)\
                     Q_n(A)=A,\ Q_n(\lambda_A)=\lambda_A\},
$$

其中 $\lambda_A$ 是 115 第五节的最小秩。故有唯一 $m_Q^*$ 使 $m_Q(A)=m_Q^*$ 在 $U$ 大集上成立。

给定 $\alpha<L$，可对所有 $l(d)\le\alpha$ 的这些 $Q$ **同时**要求上式。取 $\alpha$ 之后的一个首跳 $B$，各 $l$ 可由 $l\restriction V_B$ 区分。事实上按 [09](09-external-coding.md)，后面从 $B$ 出发的过渡图都保持更早的 $l$，所以从该截段恢复所有后续截段。连同 $t$，整批 $Q$ 由 $V_{B+\omega}$ 的一个子集编号。于是 (1) 给出

$$
    C_\alpha=\{A\in S:\forall l,t\ \big(l(d)\le\alpha
                 \ \Rightarrow\ m_{P_l(t)}(A)=m_{P_l(t)}^*\big)\}\in U.
                                                                    \tag{2}
$$

这里 $C_\alpha$ 的定义中 $l,t$ 按上一段量化。

递归取

$$
                  A_i<T_i<A_j<T_j\qquad(i<j<\tau)
$$

都在 $S$ 内。第 $j$ 步取前面各 $T_i$ 严格以上且属于 $\bigcap_{i<j} C_{T_i}$ 的最小 $A_j$，然后取其后首个 $T_j\in S$。按 (1) 及 $L$ 正则，这样的点存在。由 (2)，若 $l(d)=T_i$，则任何从 $l$ 抬起的 $Q$ 均有

$$
                (\forall n\ge m_Q^*)(\forall j>i)\quad
                    Q_n(A_j)=A_j,\quad Q_n(\lambda_{A_j})=\lambda_{A_j}.
                                                                    \tag{3}
$$

若 $\tau$ 有限，直接取分离区间即可，(3) 只用有限个自然数的最大值。这时全篇不需额外的 $U$。

## 二　一次命中全部区间

每个区间按 115 第五节取最小可行 $\gamma_i\in(A_i,T_i)$ 及相应的非空列族 $\mathcal A_i=\mathcal A(A_i,T_i)$。这是一列有界于 $V_L$ 的集合。即使经历了高图的外部检验，每个输出仍只是 $K_{\gamma_i}$ 中的一条可数列，且 $\tau<L$。

在 $H$ 中取首跳高于整批资料秩的一张图。它固定下标 $i<\tau<d$。将这张图作用在各 $\mathcal A_i$ 上，在目标用所有原来可能的列的逐点像作一个命中族。这批像可由秩低于首跳的原集合编号。拉回可得

$$
 \begin{gathered}
       \zeta<d,\qquad I\subseteq V_\zeta,\qquad
             F:I\longrightarrow\bigcup_{i<\tau}(\{i\}\times\mathcal A_i),\\
                        (\forall i<\tau)(\exists y\in I)\quad
                                   F(y)\in\{i\}\times\mathcal A_i .
 \end{gathered}                                                       \tag{4}
$$

这里先给各列加区间标签，再作小收集。没有从每个 $\mathcal A_i$ 选出指定的一项。记 $F_{>i}$ 为保留标签大于 $i$ 的表项，定义域也相应限制。

按 115 第四、五节，若 (3) 的 $Q_n$ 还具有临界点高于 $\zeta,\tau$，则 $Q_n$ 逐项固定 $F_{>i}$，也固定表本身。每个表值的各坐标都是被固定的序数，表值的定义域为 $\omega$，故没有额外坐标。整表的定义域又逐点在临界点以下。

## 三　每处可单独保护的表

固定一个 $i$。在该处临时取一组 115 的见证，特别有 $l\in H$ 满足 $l(d)=T_i$ 及

$$
              J:V_{\gamma_i+1}\prec V_{T_i+1},\qquad
                    M_i=U_J,\qquad P(\gamma_i,M_i).
$$

任给 $x\in V_{\gamma_i+1}$ 和临界点下界 $\xi<\gamma_i$，取 $P(\gamma_i,M_i)$ 的一次响应成员 $u$，保持 $x$ 作谓词并使临界点高于 $\xi,\zeta,\tau$。用下界作标记，再取首跳高于下界的成员即可。它的固定点集属于 $M_i$。于是

$$
                            Q=P_l(J(u))
$$

在 $V_L$ 上初等，限制到 $V_{\gamma_i}$ 为 $u$，且固定 $\gamma_i,x$。这是因为 $J(u)$ 固定 $\gamma_i$，在 $V_{\gamma_i+1}$ 上按有界段延长 $u$，再沿 $P_l$ 延长时更低的值都不变。

取任意预定的有限个 $\alpha_k<L$。应用尾项 $Q_n$ 仍固定 $\gamma_i,x$，临界点在同一下界和 $\gamma_i$ 之间，并最终固定所有这些 $\alpha_k$。由 (3) 和第二节，它们最终还固定 $F_{>i}$。这就逐个 $i$ 验证了 114 的 $(\ast)$，其中用 $d=\gamma_i,\ F=F_{>i}$。该处所需的有界长外图在 115 第三节已经给出。

## 四　同时作用于所有区间

另取 $x\in V_{d+1}$ 和任意小于 $d$ 的下界，仍使下界超过 $\zeta,\tau$。对 $P(d,D)$ 取 $u$ 如前，令

$$
                         Q=\bigcup_{h\in H}h(u).
$$

这次由 107 有 $h\cdot Q=Q$，$Q$ 固定 $d,x$，并和每张 $h\in H$ 交换。所有应用尾项仍有这些性质，且都固定每一个原首跳。取 $n$ 充分大，使 $Q_n(D)=D$，方法同 113。于是

$$
               Q_n(h(D))=h(Q_n(D))=h(D)\qquad(h\in H)
$$

同时成立，故 115 第四节使 $Q_n$ 同时固定所有 $\gamma_i$ 以及整张 $F$ 的每一项。它也固定每一张 $F_{>i}$。

这次的图不是第三节逐区间取的图。第三节用于逐个验证本高度的正则性，本节给出所有模型**实际共用**的作用。两者的临界点范围不同。
