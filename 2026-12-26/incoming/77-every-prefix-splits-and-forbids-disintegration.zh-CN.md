# 77　每个有限前缀都真实共尾分叉，且不能按前缀分解下一位的测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [76](76-one-measure-on-all-responding-families.zh-CN.md) 的同一个 M。以下限制对这一张 M 的每个大集成立，允许大集通过任意外部条件给出，不必是 74 的可定义检验。所用比较结果见[早期稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。

## 一　族码的序数列

对样本 R，置 $a=a_R$，$K_a=\sup_D(\rho_a(D)+1)$，其中 D 遍历 a 上 a 完备超滤，允许主超滤。任选 R 的一张图 u，定义

$$
 s_0^R=a,\qquad D_n^R=\{X\subseteq a:s_n^R\in u(X)\},\qquad
 s_{n+1}^R=\rho_a(D_n^R).
$$

这里所有 $s_n^R$ 都低于首跳 $u(a)$，因该处封闭，且整个超滤秩计算在该处以下。首式使不同 u 对 $X\subseteq a$ 的像在较低首跳以下相同，因此所得列和各 $D_n^R$ 与所用 u 无关。两图同首跳时仍可借更晚成员比较。记 $p_n(R)=(s_0^R,\ldots,s_n^R)$。

在 76 的种子 $R_b$ 处，这正是原图 h 的标准检验列 $s_0=d,s_1,\ldots$，读数也与原族 K 的任一成员一致。对 $n<\omega$，记

$$
 D_n=\{X\subseteq d:s_n\in h(X)\},\qquad
 B_n=\{h(f)(s_n):f:d\to V_d\}.
$$

应用早期稿 25，得到

$$
 V_{d+1}\subseteq B_n,\qquad
 B_n\cap K_d=s_{n+1},\qquad
 D_n\notin B_n,\qquad
 \sup_n s_n=K_d ,
\tag{1}
$$

每个 $s_n$ 为正则基数，严格递增。另有 $B_n$ 对 $V_b$ 中以有限个本集合参数作的唯一定义封闭。这里早期稿所需的低临界点自图确实存在。按 [65 第三节](65-a-normal-measure-at-the-critical-limit.zh-CN.md) 取固定 d、临界点小于 d 的足够高初等自图即可。所用外图为 h 的适当有界限制。因而在 M 几乎处处，各个样本的整列也严格递增、逐项正则，且共尾于相应的 $K_{a_R}$。

有一项方便的读取规则。高处有限元组 $p=(s_0,\dots,s_n)$ 属于 $B_n$。若低处有一张按有限元组给值的表 f，值全在 $V_d$，则

$$
                             h(f)(p)\in B_n
\tag{2}
$$

只要定义域适用。因为 p 有一个代表 $h(g)(s_n)$，把 f 与 g 复合即可，在无效处给默认值。这里没有把整张 $h(f)$ 当作 $V_b$ 中的一个参数。

## 二　任意大集内所有前缀的真实分叉

固定 $Y\in M$。对 $p=p_n(R)$ 写

$$
              T_p(Y)=\{s_{n+1}^Q:Q\in Y,\ p_n(Q)=p\}.
$$

则对 M 几乎每个 $R\in Y$，同时对每个 n 有

$$
 \boxed{\quad
       \sup T_{p_n(R)}(Y)=K_{a_R},\qquad
       \sup\big(T_{p_n(R)}(Y)\cap s_{n+1}^R\big)=s_{n+1}^R .
       \quad}
\tag{3}
$$

特别地，严格在当前下一项以下的真实实现，按下一项取值已有序型 $s_{n+1}^R$。而严格在它以上的真实实现，甚至在 $K_{a_R}$ 中共尾。

在 $R_b$ 处给定 n。将低处的表 $p\mapsto T_p(Y)$ 沿 h 搬运，对高处 $p=(s_0,\ldots,s_n)$ 取值为 T。由 (2) 有 $T\in B_n$，同时 $s_{n+1}\in T$，因为 $R_b\in h(Y)$。若 $\sup T<K_d$，则该上确界在 $B_n$ 内，又不小于 $s_{n+1}$，与 (1) 矛盾。若 $T\cap s_{n+1}$ 有一个严格低于 $s_{n+1}$ 的上界，取这样的上界 $\xi$，则 $\xi\in B_n$。在 T 中取首个严格超过 $\xi$ 的值即得 $s_{n+1}\in B_n$，仍矛盾。各 n 都在同一个种子处成立，故 (3) 成立。

## 三　下一位不能由任何逐纤维判定规则积分

记 $M_n=(p_n)_*M$ 为前缀分布。对 $p=(a,\dots)$ 允许任意判定族 $L_p\subseteq\mathcal P(K_a)$，不要求它是超滤或滤子。只考虑可能的 p，表可延拓到其余输入并填默认值。

**定理。** 不存在一张这样的表，能对每一张事件表 $p\mapsto Z_p\subseteq K_a$ 都给出

$$
  \{R:s_{n+1}^R\in Z_{p_n(R)}\}\in M
              \quad\Longleftrightarrow\quad
                       \{p:Z_p\in L_p\}\in M_n .
\tag{4}
$$

特别地，$M_{n+1}$ 不能分解成 $M_n$ 对各个下一坐标条件超滤的求和。对保留整张族码的条件超滤作同一断言也不可能，因为可先投影到下一坐标。

**证明。** 假定有表 L。在高处 $p=(s_0,\ldots,s_n)$ 处，$L^*=h(L)(p)\in B_n$，由 (2) 可知。对每张低处事件表，记 $Z^*=h(\vec Z)(p)$，则 (4) 意味着

$$
                      s_{n+1}\in Z^*\quad\Longleftrightarrow\quad
                      Z^*\in L^*.
\tag{5}
$$

由早期稿 25 第一节的同秩隔离，取 $X\subseteq d$，使 $D_n$ 是 d 完备超滤中秩为 $s_{n+1}$ 且含 X 的唯一一张。对 $\beta<K_d$，若有且仅有一张 d 完备超滤秩为 $\beta$ 且含 X，记作 $E_\beta$，否则置 $E_\beta=\varnothing$。此表用 $d,X$ 在 $V_b$ 内定义，故属 $B_n$。

任取 $A\subseteq d$。集合

$$
                     Z_A=\{\beta<K_d:A\in E_\beta\}
$$

是 (5) 中允许的 $Z^*$。具体地，在低处按 p 的首项 a 取 $X\cap a,A\cap a$，用 a 处秩按同一定义作表。抬到高处即用 $h(X)\cap d=X,h(A)\cap d=A$。于是

$$
                  A\in D_n\quad\Longleftrightarrow\quad Z_A\in L^* .
$$

现在 $D_n$ 已由 $d,X,L^*$ 在 $V_b$ 内唯一定义。这些参数都在 $B_n$ 中，和 (1) 的 $D_n\notin B_n$ 矛盾。

## 四　与上一层的关系

$n=0$ 时 (3) 已给出 U 几乎所有 a 上真正出现的共同测度秩在 $K_a$ 中共尾。76 式 (1) 仍把这些不同的测度平均成同一 U。(4) 排除了用一张按 a 排列的局部判定表来完成对所有下一项事件的平均。

这和 [66](66-a-deletion-invariant-sequence-measure.zh-CN.md) 的上确界纤维障碍不同。当前各步只问有限个序数，在每一步即使不要求判定族有任何完备性，仍被同秩隔离和首漏点排除。
