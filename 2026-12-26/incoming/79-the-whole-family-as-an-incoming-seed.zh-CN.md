# 79　用一整个两式族作入射种子，同一低图迹可在无界多个目标复原取样测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是 [38](38-measured-incoming-cuts.zh-CN.md) 的入射分解与 [76](76-one-measure-on-all-responding-families.zh-CN.md) 的结合。原假设为一族平稳两式 K，临界点 d，所在封闭高度 $\Lambda$，首跳集 S。沿用 76 的高处族码 $R_*$ 和共同测度 U。本篇给出第一张入射图 p。下一篇再在低端复合一族内部自图，得到 [Q](../cross-checks/incoming/02-club-cuts.zh-CN.md) 所需的小临界点。

## 一　重复使用同一张 M

在 76 第二节合格的每个 $b=h(d)$，令

$$
       M_{b,h}=\{Y\subseteq\mathscr R_d:R_b\in h(Y)\},
                 \qquad R_b=R_*\cap V_b.
$$

取合格 b 时只要求与一个指定 club 相交，故其集合在 $\Lambda$ 中平稳。所有 $M_{b,h}$ 属于 $\Lambda$ 以下一个固定秩段。因此有一张 M 在无界多个合格 b 处这样得到。否则按各 M 取所有可能 b 的上确界，用封闭性同时越过这些界即可矛盾。此处只声称同一个值无界次出现，不要求其出现位置平稳。

对 $R\in\mathscr R_d$，记 $a=a_R$，令

$$
                      P_R(X)=\bigcup_{i\in R}i(X)\quad(X\subseteq V_a).
$$

在每个合格 b 处有

$$
                     P_{R_b}(X)=h(X)\qquad(X\subseteq V_d).
\tag{1}
$$

因为所有较早首跳在 b 中共尾，且 $i(X)=h(X)\cap V_{i(d)}$。此处的 $P_{R_b}$ 按上端 b 计算。

## 二　入射图及整族种子

取任一列

$$
                d=u_0<u_1<\cdots,\qquad u_n\in S\ (n>0),
                     \quad\gamma=\sup_n u_n<\Lambda .
$$

若要高处的截段仍保留指定局部图测度的无界见证子族，可把正下标各项取自该子族的首跳。给定 $A\subseteq V_d$。对 M 几乎每个 R，可以取严格递增列

$$
             a=a_R=\tau_0,\quad \tau_n\in S_R\ (n>0),\qquad
             \sigma=\sup_n\tau_n<d
$$

和实际初等图

$$
 \begin{gathered}
          p:V_{\sigma+\omega\cdot2}\prec V_{\gamma+\omega\cdot2},
                  \qquad \operatorname{crit}(p)=a,\\
          p(\tau_n)=u_n,\quad p(\sigma)=\gamma,\quad
          p|V_{a+1}=P_R,\quad p(A\cap V_a)=A,\\
          p(R\cap V_\sigma)=R_*\cap V_\gamma .
 \end{gathered}
\tag{2}
$$

记 $\mathscr R_a$ 为高度 a 的同类样本空间。要求同时满足

$$
 \boxed{\qquad
       N=\{Y\subseteq\mathscr R_a:R\in p(Y)\},\quad p(N)=M,\quad
       p(U_R)=U .
       \qquad}
\tag{3}
$$

因此 N 在低处也具有 76 相应的结构性质。还可要求

$$
          p\big((s_n^R,D_n^R)_{n<\omega}\big)
                 =(s_n,D_n)_{n<\omega},
\tag{4}
$$

右边是原族 K 的整条标准检验列，见 [77](77-every-prefix-splits-and-forbids-disintegration.zh-CN.md)。

若 $L=(\vec u)_h$ 表示

$$
             L=\{E\subseteq{}^\omega d:\vec u\in h(E)\},
$$

此处任选首跳高于 $\gamma+\omega\cdot 3$ 的 h，所得测度不依赖 h。还可加入

$$
       L'=\{E\subseteq{}^\omega a:\vec\tau\in p(E)\},
                           \qquad p(L')=L .
\tag{5}
$$

L 与 $L'$ 的逐坐标边际分别为 U 和 $U_R$。在低处这也可直接由 $\tau_n\in S_R$、(1) 的同型计算及首式得出。具体地，对 $X\subseteq a$，若 $\tau_n=i(a)$，则取任一更晚 j，$i(j(X))=j(X)$，故 $\tau_n\in p(X)$ 等价于 $a\in p(X)$。

**证明。** 将合格 R 的集合记作 Y。取第一节重复给出 M 的合格 $b=h(d)$，使 $b>\gamma+\omega\cdot3$。证明 $R_b\in h(Y)$。在此处取

$$
             a_{R_b}=d,\quad \vec\tau=\vec u,\quad
             \sigma=\gamma,\quad p=h|V_{\gamma+\omega\cdot2}.
$$

目标恰为 $V_{h(\gamma)+\omega\cdot2}$。低处谓词截段是 $h(A)\cap V_d=A$。由 (1) 已有要求的整个第一幂集图。又 $R_b\cap V_\gamma=R_*\cap V_\gamma$，其像就是 h 后的目标参数，故族码等式成立，不要求 h 固定 $R_*$。

式 (3) 的 N 现在就是 M 本身，因为这里的原始取样种子为 $R_b$，所需输入全在 $V_{\gamma+\omega\cdot2}$ 内。因此目标上的取样测度正为 $h(M)$。同理 $U_{R_b}=U$。77 第一节已算出 $R_b$ 的整列等于右侧原列，故 (4) 成立。式 (5) 在此处是 $L'=L$ 后直接沿 h 取像。由 M 的定义即得 $Y\in M$。涉及 76 中低端响应和检验的条件可直接把相应的有界秩要求加入 Y，因在当前低端 d 它们均对 M 成立。没有把整个 $V_\Lambda$ 的真值表当低秩参数。

## 三　固定样本后的大幅度升高

令 $\vec u$ 和 $\gamma$ 按上节要求在 $\Lambda$ 中变化，$\gamma$ 可任意高。对每个目标记录全部满足 (2) 至 (5) 的

$$
                       (A,R,\vec\tau,N,L')
$$

的表。可能的表都在 $\Lambda$ 以下的一个固定秩段内。和第一节相同，某个表值在无界多个 $\gamma$ 处出现。这里可以保留所有给出该表的目标列，不必为每个 $\gamma$ 选一列。

于是有无界多个共同目标，使对每个给定 A，M 几乎每个 R 都有**同一** $\vec\tau,N,L'$ 可用于这些目标。尤其 $P_R$ 和源 $V_{\sigma+\omega\cdot2}$ 始终固定。在每个目标得到的 p 都以 R 为种子导出同一张 N，也都把 N 送到同一张 M。高处指定的 $R_*\cap V_\gamma$ 可以随 $\gamma$ 变化。

这里没有要求不同目标的 p 在整个共同源上相同，也没有选择一列 p。事实上它们在 $\sigma$ 处的值就已不同。式 (3) 也未证明只由 $P_R$ 就能读出 N，因为取样事件 $Y\subseteq\mathscr R_a$ 可能高于 $V_{a+1}$。
