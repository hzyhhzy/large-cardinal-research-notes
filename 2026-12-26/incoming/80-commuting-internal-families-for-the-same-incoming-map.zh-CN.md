# 80　同一入射图的整批内部作用，与外层每张图交换

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

固定 [79](79-the-whole-family-as-an-incoming-seed.zh-CN.md) 的样本 R、列、$A,p,N,L'$，写 $a=a_R$。本篇用 [固定方程路线 131](../stronger-ranks/131-finite-left-application-stabilizes-the-entire-family.md) 的有限复合结论。先把所需的有限多个序数固定下来，以后每次可任换一整族低处图。复合给出的入射图满足 [交叉核查  Q](../cross-checks/incoming/02-club-cuts.zh-CN.md)，也保留任意预定的有限段标准种子检验。

## 一　所有低图的共同扩张

给定 $\xi<a$，记 I 为满足如下条件的 $V_a$ 初等自图 t，

$$
 t\text{ 保持 } A\cap V_a\text{ 作谓词},\qquad
 t|V_{\xi+1}=\operatorname{id},\qquad F_t\in U_R .
$$

这里 $F_t=\{\beta<a:t(\beta)=\beta\}$。允许恒等图。I 对复合及应用封闭，因为两图的共同固定点仍被复合与应用固定，谓词保持在任意高的共同固定截段上计算即可。对应用所得全图的展开初等性，可再使所用截段对当前固定的有限组公式反射。

由 N 的取样性质，N 几乎每个 T 都有 $a_T>\xi$ 且其全部成员都在 I 中。对每个 $t\in I$，

$$
                      q=p(t)=P_R(t):V_d\prec V_d .
$$

这里 t 的图是 $V_a$ 的子集。由 $F_t\in U_R$ 和 $P_R$ 在 a 处导出的测度，得 $q(a)=a$，且 $q|V_a=t$。它保持 A 作谓词，因 $p(A\cap V_a)=A$。对每个 $i\in R$，

$$
                    i\cdot q=q,\qquad i\circ q=q\circ i .
\tag{1}
$$

确实对任意更晚 j，$q|V_{j(a)}=j(t)$，而 i 固定 $j(a),j(t)$。取并得第一式，随即得到第二式。于是 q 固定整个 $S_R$ 中的每个点。特别地它固定 $\vec\tau,\sigma$，能限制到 $V_{\sigma+\omega\cdot2}$ 上。

## 二　一次准备，保留全部低族选择

固定 $m<\omega$ 及任一有限个小于 d 的序数。还把 $s_j^R$ 对 $j\le m+1$ 加入序数表。在 d 处对族 $\{p(t):t\in I\}$ 使用 131 第二节。它由 $V_{a+1}$ 的子集编号，d 封闭。故有 I 中图的一个有限普通复合 w，允许恒等图，使对每个 $t\in I$，

$$
                   q_t=p(w\cdot t)=p(w)\cdot p(t)
$$

都固定表中所有序数。p 保持应用和普通复合，因相应有界定义可在其定义域中计算。由[早期稿 63 第三节](../../2026-12-25/main/63-countable-test.zh-CN.md)，固定各个相应的秩就固定超滤，因此

$$
                q_t(D_j^R)=D_j^R\quad(j\le m),\qquad
                         q_t(U_R)=U_R .
\tag{2}
$$

式 (1) 对每个 $q_t$ 仍成立，故 $q_t$ 同时固定所有 $i(s_j^R),i(D_j^R)$，其中 i 遍历 R 而下标仍在各自已固定的范围。这些是 [78 第三节](78-every-low-mark-has-a-homogeneous-unbounded-family.zh-CN.md) 在各个首跳上的真实标准列的前缀。

对 N 几乎每个 T，其成员均属 I，且 $a_T\in F_w$。于是

$$
                         \{q_t:t\in T\}
$$

是 $V_d$ 上临界点同为 $a_T$ 的一整族真图，首跳在 a 中无界。因为 $\operatorname{crit}(w\cdot t)=w(a_T)=a_T$，而首跳为 $w(t(a_T))$。该族仍满足两式。有限复合 w 的左应用保持第二式，第一式把有界的全称陈述沿 w 搬运，再用 p。这里所得图在 $V_d$ 上作用，首跳只要求在 a 中无界。

## 三　复合后的入射性质

任取上述 T 及 $t\in T$，记 $q=q_t$，令

$$
             e=p\circ(q|V_{\sigma+\omega\cdot2}).
$$

有

$$
 \begin{gathered}
  e:V_{\sigma+\omega\cdot2}\prec V_{\gamma+\omega\cdot2},\quad
  \operatorname{crit}(e)=a_T,\quad e[a]\subseteq a,\quad e(a)=d,\quad
                      e(A\cap V_a)=A,\\
  e(\tau_n)=u_n,\qquad e(D_j^R)=D_j\quad (j\le m),\qquad
  e(U_R)=U,\quad e(L')=L .
 \end{gathered}
\tag{3}
$$

这里 $e(\tau_n)=u_n$ 对所有 n 都成立，有限上界只限制标准超滤列。证明最后一式时，用 $F_{q|V_a}\in U_R$，且 $q(U_R)=U_R$。$L'$ 和 $q(L')$ 都可数完备，各坐标边际都等于 $U_R$，故均集中在逐项被 q 固定的序列上。对每个事件 E，E 和 $q(E)$ 在这些序列上相同，所以 $E\in L'$ 等价于 $E\in q(L')$。故 $q(L')=L'$。

还得到

$$
 \{X\subseteq a:\tau_n\in e(X)\}=U_R,\qquad
 \{Y\subseteq{}^\omega a:\vec\tau\in e(Y)\}=L'.
\tag{4}
$$

这是先在 p 处按 79 式 (5) 计算，再用 q 对这两张测度的不动性。因此限制到 $V_\sigma$ 的 e 确实给出 Q 的入射图。给定 d 上任一 club，可将其加入 A，79 给出所需样本。由 $p(U_R)=U$ 和 $p(C\cap a)=C$，有 $C\cap a\in U_R$，再由 N 的临界点投影可取 $a_T\in C$。同样可用任意 U 大集代替 C。

对 79 第三节无界多个共同目标，若已固定 $A,R,\vec\tau,N,L'$，则 I 和 $p(t)=P_R(t)$ 都不再随目标变化。因此 w、低族合格条件以及 $q_t$ 整体都可共用。这里未把 $p(N)=M$ 偷换成 $e(N)=M$。下一篇说明后一式确实不可能。
