# 47　高秩正集的同时分割和有限子集编号

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

以下在 $W'$ 中，记 $K=K_d$。取任何一族 $\mathcal A$ 非主正规 $d$ 完备超滤，要求其 [28](28-bounded-sequences.md) 的 $R$ 秩共尾于 $K$。[46](46-failure-of-fixed-point-inclusion.md) 使用的满足 $P,Q$ 的族是一例。定义

$$
                 I=\big\{Y\subseteq d:
       \sup\{R(B)+1:B\in\mathcal A,\ Y\in B\}<K\big\}.
$$

由 $K$ 正则，$I$ 是真 $d$ 完备正规理想，包含全部非平稳集。具体地，对一列 $I$ 中的集合 $(Y_\alpha:\alpha<d)$，各自的秩界有共同的严格上界。更高秩的 $B$ 不含其中任何一项，由正规性也不含它们的对角并。

## 一　同时分割

**定理。** 给定任意序数 $\eta$ 和 $I$ 正集列 $(Y_i:i<\eta)$，有一个 $d$ 的可数分割，使每个 $Y_i$ 和每个分块的交都 $I$ 正。更一般地，可以把下标集换成 $\eta\times Z$，其中 $Z\in V_d$。

在 [46](46-failure-of-fixed-point-inclusion.md) 的证明中，先要求 $u,v$ 保持 $\mathcal A$、$\eta$ 和整列。若还有 $Z$，使临界点高于它的秩。这些都是 [31](31-two-external-actions.md) 允许的有限组标记，可用在 $V_L$ 中的定义参数给出。作尾图的固定高度选到超过整列。于是 $z_m$ 保持整列。对每个 $i<\eta$，按 46 第二节的最小反例论证，所有充分晚的 $z_m$ 都固定 $i$，从而也固定该处的 $Y_i$。这一步不需 $\eta$ 小于临界点或小于 $K$。有 $Z$ 分量时它的每个可能值自始就固定。

按 46 第二节分别看含 $Y_i$ 的子族，对每个 $i$ 有 $n_i$，使 $Y_i\cap F_m$ 在 $m\ge n_i$ 时都 $I$ 正，并使 $z_m(Y_i)=Y_i$。不假设有统一自然数上界。后一项只在外部计算中使用。

对每个 $m\ge n_i$，用 46 第三节的 $z_m$ 计算得

$$
                       Y_i\cap(F_{m+1}\setminus F_m)
                         \quad\text{为 }I\text{ 正集}.
$$

把自然数分成可数个无限集，相应地合并这些差集，并把 $F_0$ 放入首块，即有结论。

## 二　固定一次选择后使用全部有限子集

若只给一个正集 $Y$，可要求 $z_m(Y)=Y$ 并从足够晚的项开始重新编号，使 $Y\cap F_0$ 正。以下用重新编号后的 $z_m,t_m,F_m$，仍有 $z_m(F_\ell)=F_{\ell+1}$ 及 $z_m(t_\ell)=t_{\ell+1}$ 对 $m\le\ell$ 成立。后一式来自

$$
                    z_m\cdot z_\ell=z_{\ell+1}\quad (m\le\ell),
$$

先在 $\ell=m$ 用平方，再用左分配归纳。

对每个有限集 $a\subset\omega$ 定义

$$
           A_\varnothing=F_0,\qquad
           A_{a\cup\{m\}}=t_m^+(A_a)\setminus F_m
                               \quad(a\subseteq m).
                    \tag{1}
$$

对于每个 $m$，$\{A_a:a\subseteq m\}$ 是 $F_m$ 的分割。由 $F_m$ 上 $t_m$ 逐点恒同，

$$
               t_m^+(A_a)\cap F_m=A_a\quad(a\subseteq m).
$$

再用 $t_m^+(F_m)=F_{m+1}$，即得从 $m$ 到 $m+1$ 的分割归纳。由 $\bigcup_m F_m=d$，全体 $A_a$ 给出 $d$ 的一个分割。

每个 $Y\cap A_a$ 都 $I$ 正。若此前一项已正，则取含它的任意高秩 $B\in\mathcal A$。在 46 的 $a_m$ 这类移动界以上，

$$
               Y\cap t_m^+(A_a)\cap(d\setminus F_m)\in z_m(B),
$$

且像超滤秩仍任意高。这就对 (1) 完成归纳。所有分块及低图在 $W'$ 内，不需要 $z_m$ 的整图也属于 $W'$。

## 三　应用对分割的精确作用

记 $\sigma_m(i)=i$ 当 $i<m$，$\sigma_m(i)=i+1$ 当 $i\ge m$。则对全部 $a\in[\omega]^{<\omega}$，

$$
                   t_m^+(A_a)=
                    A_{\sigma_m[a]}\ \cup\
                    A_{\sigma_m[a]\cup\{m\}} .
                      \tag{2}
$$

当 $a\subseteq m$ 时已在第二节证明。否则令 $\ell=\max a\ge m$，$b=a\setminus\{\ell\}$。沿 $z_m$ 搬运 (1) 得

$$
                 t_m^+(A_a)=t_{\ell+1}^+(t_m^+(A_b))
                                           \setminus F_{\ell+1}.
$$

在内层用归纳假设，将两项分别代入 (1)，即得 (2)。

从而在 $d$ 的这组分割上，低图的作用正好对应于把第 $m$ 个位置留空，并允许新位置取任一布尔值。等式针对集合的像，未规定单个 $\alpha\in A_a$ 的像在右侧哪一项。
