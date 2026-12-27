# 81　同一临界点边际下的双向测度列，逐项最终稳定的极限不能取样

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

固定 [79](79-the-whole-family-as-an-incoming-seed.zh-CN.md)、[80](80-commuting-internal-families-for-the-same-incoming-map.zh-CN.md) 的 p 和一张非平凡内部图 q。仍有

$$
          p(N)=M,\quad N=\{Y\subseteq\mathscr R_a:R\in p(Y)\},
       \qquad q(a)=a,\quad q(U_R)=U_R .
$$

记 $t=q|V_a$。在 80 中 $q=p(t)$，t 非平凡。取 $m$ 为事先指定的检验长度，因而 q 固定 $D_n^R$ 对所有 $n\le m$ 成立。

## 一　两个方向的真实取样

对每个 $j\in\mathbb Z$ 定义

$$
       N_j=q^j(N)\quad(j\ge0),\qquad
       N_{-r}=\{Y\subseteq\mathscr R_a:q^r(Y)\in N\}\quad(r>0).
$$

此处 $q^j$ 是普通函数迭代。所有这些对象都在 $V_d$ 以内，且

$$
                      Y\in N_{j-1}\iff q(Y)\in N_j .
\tag{1}
$$

各 $N_j$ 都是可数完备超滤，临界点投影同为 $U_R$。负下标的可数交用 q 固定所有自然数，投影用 $q(U_R)=U_R$。没有要求负下标的所有测度具有 N 的多值正规性。

令 $e_r=p\circ q^r$，限制到 80 的共同定义域。每个 $r>0$ 都给出 80 式 (3)、(4) 的入射图，因为固定点和已固定的参数在普通迭代后仍被保持，$F_{t^r}=F_t$。于是

$$
                 N_{-r}=\{Y\subseteq\mathscr R_a:R\in e_r(Y)\},
                 \qquad e_r(N)=p(N_r).
\tag{2}
$$

这两个方向均直接出现在实际入射图上。

对样本 T 记其临界点为 $a_T$，记 [77](77-every-prefix-splits-and-forbids-disintegration.zh-CN.md) 的标准测度为 $D_n^T$。定义

$$
          B_n^j=\{X\subseteq a:\{T:X\cap a_T\in D_n^T\}\in N_j\}.
$$

取样种子 R 的计算给出 $B_n^0=D_n^R$。再由 (1) 和正下标的初等性有

$$
       X\in B_n^{j-1}\iff q(X)\in B_n^j,\qquad
       B_n^j=q^j(D_n^R)\quad(j\ge0).
\tag{3}
$$

因此 $n\le m$ 时 $B_n^j$ 对所有整数 j 恒等于 $D_n^R$。特别地 $B_0^j=U_R$。

## 二　每一位向负端最终稳定

用[早期稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的比较类 $\mathcal W_a$ 和秩 $\rho_a$。每个 $B_n^j$ 都在 $\mathcal W_a$ 中，且

$$
 \begin{array}{lll}
    F_t\in B_n^j &\Longrightarrow& B_n^{j-1}=B_n^j,\\
    F_t\notin B_n^j &\Longrightarrow&
                    B_n^{j-1}\lhd B_n^j,\quad
                    \rho_a(B_n^{j-1})<\rho_a(B_n^j).
 \end{array}
\tag{4}
$$

第一行是因为在 $F_t$ 上 X 与 $q(X)$ 相同。第二行在 $t(\xi)>\xi$ 处用

$$
                 w_\xi=\{Y\subseteq\xi:\xi\in q(Y)\}.
$$

局部商以 $[f]\mapsto q(f)(\xi)$ 保序嵌入 a。该点处 $X\cap\xi\in w_\xi$ 恰好表示 $\xi\in q(X)$。故沿 $B_n^j$ 求和就得到 $B_n^{j-1}$。这同时证明由当前比较类成员得到的前一项仍在比较类中，见早期稿 63 第二节。非负下标已由初等性和 $D_n^R$ 在比较类中给出，遂对负下标也成立。

固定 n 后，不可能向负端一直严格降秩。一旦相邻值相同，再向左按 (3) 必定一直相同。因此存在唯一最终值

$$
        B_n^{-\infty}=\lim_{r\to\infty}B_n^{-r},
                    \qquad F_t\in B_n^{-\infty}.
\tag{5}
$$

此处极限指逐个 n 从某处起完全相等，绝不是取极限超幂。

## 三　每一整列都不同，极限整列没有任何可数完备实现

用 [固定方程路线 132 第一节](../stronger-ranks/132-no-countably-complete-sampling-law-in-any-common-world.md)。若一张可数完备取样超滤的临界点投影包含 a 上全部 club，就不能使 $F_t$ 同时属于它的全部 $B_n$。确实，取 $a_T>\operatorname{crit}(t)$ 且 $t|V_{a_T}$ 非平凡初等的 club，在该大集上再与所有 $F_t\cap a_T\in D_n^T$ 的要求取可数交，即违反早期稿 63。

因此由 (5) 得

$$
 \boxed{\quad (B_n^{-\infty}:n<\omega)
     \ \text{没有任何临界点投影含全部 club 的可数完备取样实现}.\quad}
$$

但它的每个有限前缀都能由 (2) 左侧的真实入射图和同一 R 取样得到。每次取样的临界点投影甚至都是同一张 $U_R$。

此外，对任意 $j<k$，若 $(B_n^j)_n=(B_n^k)_n$，则对每个 n 由 (3) 得

$$
                    X\in B_n^k\iff q^{k-j}(X)\in B_n^k .
$$

由 (4) 的严格比较，或直接用早期稿 63 第五节的对角化，这迫使 $F_t\in B_n^k$ 对所有 n 成立，仍与 132 冲突。故各整列两两不同，各 $N_j$ 也两两不同。特取 $r=1$，就同时得到

$$
                \{Y:R\in e_1(Y)\}\ne N,\qquad e_1(N)\ne M .
$$

后一项用 $e_1(N)=p(N_1)$ 和 $p(N)=M$。所以 79 由 p 给出的整个取样复原，在降低临界点后两个方向都会改变。与此同在的是 80 所有切点上的普通测度等式及任意预定长度的标准检验等式。

## 四　变动位置的精确读法

令 $t_r$ 为 t 的应用尾图，$q_r=p(t_r)$。在 a 固定的条件下 $q^r(t)=t_r$，可在各有界截段核对。于是

$$
 \begin{aligned}
     F_t\in B_n^{-r}
     &\iff q^r(F_t)\in D_n^R\\
     &\iff F_{t_r}\in D_n^R
       \iff q_r(s_n^R)=s_n^R .
 \end{aligned}
\tag{6}
$$

末式使用 $p|V_{a+1}=P_R$，即 $D_n^R$ 可在 p 的种子 $s_n^R$ 处计算。由 132，每个 r 都至少有一位不固定。由 (5)，每个给定位置最终固定。因而首次变动的位置必然越过任意预定自然数。

事实上每个 r 固定的标准位置恰为一个有限初段。若 $q_r$ 固定 $s_n^R$ 且 $n>0$，则它固定 $D_{n-1}^R$，因其秩为 $s_n^R$。由[早期稿 25 第三、四节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，用 $D_{n-1}^R$ 和 a 能读出更低种子的测度，从 a 起按秩递归，遂读出此前各 $s_i^R$。这些计算在 $V_d$ 中正确。所用早期稿的低临界点图在这里可直接取 q，因为 q 固定 a 且为 $V_d$ 上的自图，所有计算都在 d 以下有界。结合 (4)、(6)，沿负端每一步都有一个有限初段已稳定，其后的每一位在这一步均严格降秩。
