# 87　任给一列界，可以得到一整个完美族最终逐项超过它

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇把 [84](84-a-perfect-set-of-rank-ladders-with-the-same-jumps.zh-CN.md) 的分歧与 [固定方程路线 123](../stronger-ranks/123-a-common-divergent-pair-and-two-missing-full-actions.md) 的逐点分歧结合。输入是 [79](79-the-whole-family-as-an-incoming-seed.zh-CN.md) 的 $a,R,A,p,N,L',\vec\tau,\sigma$。还有给出 M 的原图 h，$b=h(d)$，取 b 足够大。本篇重新选 q，不再要求 $q=p(t)$。因此保留的是指定的可数切点列，不承诺与原族 R 中的每一张图交换。

## 一　所得到的序列

给定任意有限的标准检验初段和任意函数 $F:\omega\to K_a$。有一个以二进制列为指标的完美族

$$
                     ((s_n^x,D_n^x):n<\omega)\qquad(x\in{}^\omega 2)
$$

满足以下条件。

* 各 $s_n^x$ 为正则基数，严格递增且上确界 $K_a$，$s_{n+1}^x=\rho_a(D_n^x)$，各 $D_n^x$ 为 a 完备超滤。各列保留所给初段。
* 从一个共同的自然数起，每条列都逐项满足 $s_n^x>F(n)$。不同列的值域交只有有限多项。
* 每个有界于 $K_a$ 的种子段都能由 d 上一整族真正的两式图实现。它们仍有共同临界点 a、共同测度 $U_R$，保持 A 作谓词，首跳无界且包含所有 $\tau_n$，$n>0$。若只取这些首跳处的成员并限制到 $V_\sigma$，每次便是同一组共尾切点。
* 用同一 p 搬运，任给 $\omega\to K_d$ 的界也有目标处的相应结论。每个有限段可用降低临界点的实际 Q 入射图搬运。这里的目标是对有界检验的实现，未取得一个同时实现全部无穷要求的入射图。

## 二　构造一张在 $K_a$ 的尾段上没有不动点的图

在 123 中将其 $d,L$ 分别取为这里的 $a,b$。所需的短外图可取 p 在 $V_{a+\omega\cdot2}$ 上的限制，目标 $V_{d+\omega\cdot2}$ 属于 $V_b$。共同测度为 $U_R$。低处 [119](../stronger-ranks/119-the-model-pattern-from-one-stationary-family.md) 的逐张支撑 $P^\circ(a,U_R)$ 由 N 给出。具体地，对每个 $x\subseteq V_a$，N 几乎所有族保持 x，全部成员的固定点集属于 $U_R$。

要在 123 的参数中固定

$$
             a,d,U_R,U,L',A,\vec\tau,\sigma
$$

及任意给定有限个标准秩。核对该篇式 (1)。任给 $x\in V_{a+1}$ 和小于 a 的临界点下界，用 N 取一张低图 t，临界点高于该界，保持 x 和 $A\cap V_a$ 作谓词，$F_t\in U_R$。令

$$
                     v=p(t),\qquad Q=h(v).
$$

由 80 第一节，v 固定 a 和所有 $\tau_n$，在 a 处保持 x，且保持 A 作谓词。又 $F_v=p(F_t)\in U$，故 Q 固定 d，在 $V_d$ 上限制为 v，特别地它固定集合 A。用 Q 的足够晚应用尾项再固定全部指定的有限个序数以及 $\rho_a(U_R),\rho_d(U)$，就同时固定两张测度。尾项在 a 以下的固定点集仍属 $U_R$，因而由 [80 第三节](80-commuting-internal-families-for-the-same-incoming-map.zh-CN.md) 也固定 $L'$。这验证了 123 所需的条件。

取 $d+\omega\cdot3<T<b$ 为另一封闭首跳，要求第二节上述参数及指定的序数都在 $V_T$ 内。由 123 第一节，得两张 $V_T$ 自图，均具有所需的固定性，在某个 $[\zeta,K_a)$ 上逐点不同。取它们的普通复合，限制到 $V_d$ 记作 q。若该复合固定一个序数，两因子必须都固定它，故

$$
          q(\alpha)>\alpha\qquad(\zeta\le\alpha<K_a).
\tag{1}
$$

原来的上延长使 q 仍能作为作用于 U 的图使用。全部应用尾图 $q_i$ 可先在 $V_T$ 上求，再限到 $V_d$。它们保留所有已固定参数，且满足

$$
       q_i(\alpha)>\alpha\quad(\zeta_i\le\alpha<K_a),
                   \qquad \zeta_i=q^i(\zeta).
\tag{2}
$$

这是把 (1) 的有界计算沿 q 的普通迭代搬运。$\zeta_i$ 严格递增共尾于 $K_a$，否则其上确界是下方的 q 固定点。对每个 $\alpha\in[\zeta_i,K_a)$，同理有 $\sup_j q_i^j(\alpha)=K_a$。

## 三　确保各条列可区分

写 $s_n,D_n$ 为 R 的原标准列。选第二节两张图时，把临界点的下界预先加到超过所有下列基数，

$$
      \left|\{D:D\text{ 是 a 完备超滤且 }\rho_a(D)=s_n\}\right|
                   \qquad(n\ge1).
$$

这些基数由[早期稿 25 第一节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 逐个小于 a，故可同时越过，不需同时选择各个枚举。

用 [85](85-exact-finite-support-and-all-range-intersections.zh-CN.md) 的有限集 $I(\alpha)=\{i:\alpha\notin\operatorname{ran}q_i\}$。有

$$
                 I(s_n)\subseteq I(s_{n+1}),\qquad
                       \bigcup_n I(s_n)\ \text{无限}.
\tag{3}
$$

若 $s_{n+1}\in\operatorname{ran}q_i$，则相应的整个超滤层在值域中。该层大小低于临界点，故每一项都在值域中，尤其是 $D_n$。这里对一个已取定的层，把它的原像层按同一个小基数枚举即可。由 $D_n$ 和 a 可读出较早的标准秩，故 $s_n$ 也在值域中。后一断言用 (2)，对每个 i 都有 n 使 $q_i(s_n)>s_n$，而再往后各尾图最终固定这个 $s_n$，故某个 $j\ge i$ 满足 $q_j(s_n)\ne q_{j+1}(s_n)$，即 $j\in I(s_n)$。

## 四　逐块超过函数

令 $n_i=\min\{n:s_n\ge\zeta_i\}$，它们不降且趋于无穷。对每个 i 取最小自然数 $m_i$ 使

$$
                q_i^{m_i}(s_n)>F(n)\qquad(n_i\le n<n_{i+1}).
$$

区间有限，存在性由 (2)。空区间可取零。枚举 (3) 中的并为 $i_0<i_1<\cdots$。对每条二进制列 x，将 $m_{i_j}$ 增加 $x(j)$，其余项不动，所得记为 $m_i^x$。用

$$
       f_x(i)=i+\sum_{l\le i}m_l^x ,
                 \qquad s_n^x=J_{f_x}(s_n),\quad D_n^x=J_{f_x}(D_n).
$$

按 [83](83-all-increasing-maps-act-on-the-stable-model.zh-CN.md)，这里的作用是普通复合

$$
                        q_0^{m_0^x}\circ q_1^{m_1^x}\circ\cdots
$$

对每项的最终值。序数不被任何因子降低，所以对每个 $n\ge n_0$，负责其所在区间的那一个因子已经保证所需不等式。其余有限计算和每张测度的最终稳定同 84。

若 $x,y$ 首次在 j 不同，取 $k=i_j$，不妨 $f_x(k)<f_y(k)$。$f_x(k)$ 不在 $f_y$ 的值域中。由 (3)，所有充分大的 n 都有 $k\in I(s_n)$，于是 85 式 (2)、(4) 排除 $s_n^x$ 属于整个 $J_{f_y}$ 的值域。故两条列只可能交于有限多项。每个自然数坐标由有限个二进制位决定，又每个二进制位由有限个秩坐标决定，闭性及无孤立点同 84。

## 五　真实实现的范围

有限段选定后，用上述足够长的有限复合 w。它在 d 上固定 a，固定每个 $\tau_n$ 并保持 A 作谓词，在更高处固定 U。对 $R$ 取 $\{w\cdot i:i\in R\}$，得所说的两式真族，首跳为 $w[S_R]$，包含所有指定的 $\tau_n$，且逐张固定点集仍在 U 内。每个有界种子段的实现由 84 第三节的同一读取计算给出。

若需要在目标处超过 $G:\omega\to K_d$，对每个 n 取最小 $\alpha<K_a$ 使 $p(\alpha)>G(n)$，作为 F 的值。存在性由 79 式 (4) 及目标标准列共尾而得。对任一有限段，$p\circ w$ 在共同源上是实际入射图，必要时可再在 w 的右端加一张足够晚的尾图使它非平凡而不改变这些值。w 固定各切点，复合图把它们送到 79 的共同目标。由 $w(U_R)=U_R$、$w(L')=L'$ 得 80 的整列普通测度检验，且按初等性把 N 的像按相同的有限计算抬到目标。这里没有用 $q=p(t)$，也不由此对新 q 引用 82 的整个尾段遗漏定理。
