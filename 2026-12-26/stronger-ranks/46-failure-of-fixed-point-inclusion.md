# 46　停用稿中固定点包含式的强反例

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[旧稿的无效推导](../../2026-12-25/withdrawn/tail-traces.zh-CN.md) 已指出不能把
$(R\cdot A)\cdot R$ 和 $(R\cdot A)\cdot(R\cdot A)$ 混为一谈。以下从 [10](10-outer-measure.md) 得到更具体的限制。记 $F_A=\{\alpha<d:A(\alpha)=\alpha\}$。在 [26](26-inner-feedback-model.md) 的较大模型 $V_L$ 中，存在 $V_d$ 上非平凡初等自图 $A$，使

$$
                    F_{(A\cdot A)\cdot A}\setminus F_{A\cdot A}
                    \tag{1}
$$

同时属于秩共尾于 $K_d$ 的非主正规 $d$ 完备超滤。这些超滤还满足 [19](19-separating-the-support-from-the-outer-map.md) 的 $P,Q$。图、差集、超滤与所需秩表在 $W'$ 内也可见。

这是条件反例。若其他办法能证明对所有这类自图都有相反的包含式，即会排除 10。以下没有使用任何停用稿的固定点比较结论。

## 一　每一项应用尾图都移动一整个序数尾段

记 $K=K_d$。按 [31](31-two-external-actions.md) 取 $u,v$ 使

$$
            u(k)=k<v(k)<K,\qquad
            u(\alpha)\ne v(\alpha)\quad(k\le\alpha<K).
$$

可要求两图都保持 $d,K,\mathscr U_d$、[28](28-bounded-sequences.md) 的秩表 $R$ 以及满足 $P,Q$ 的正规测度族。这些关系的秩及比较计算取在足够高的固定秩段内。将两图都限制到同一座这样的秩段后，令

$$
                 z=u\circ v,\qquad a_0=k,\quad a_{n+1}=z(a_n).
$$

若 $\sup_n a_n<K$，则这个上确界被 $z$ 固定。因两图都不减小序数，它会被 $u,v$ 同时固定，矛盾。故 $(a_n)$ 在 $K$ 中共尾。

使用足够大的共同固定高度 $\eta<L$，使较高的 $z$ 域含 $V_{\eta+\omega}$，并使 $z(\eta)=\eta$。在 $V_\eta$ 上取

$$
        z_0=z\restriction V_\eta,\qquad z_{n+1}=z(z_n)=z_n\cdot z_n .
$$

应用等式可由逐个限制取像及左分配归纳得到。特别地 $z_{n+1}\circ z_n=z_n\circ z_n$。由
$z_n\circ z^n=z^n\circ z$，有 $z_n(a_j)=a_{j+1}$ 对每个 $j\ge n$ 成立。故

$$
                         z_n(\alpha)>\alpha
                         \qquad (a_n\le\alpha<K).
                    \tag{2}
$$

因为从 $a_n$ 出发的 $z_n$ 普通迭代已共尾至 $K$，一个更大的固定点会挡住这列。各 $z_n$ 均保持上述秩表和族。

## 二　低图的固定点在内部穷尽

写 $t_n=z_n\restriction V_d$，$F_n=F_{t_n}$。图 $t_n$ 的整列可编码为 $V_d$ 的子集，因此属于 $W'$。有

$$
                     F_n\subseteq F_{n+1},\qquad
                     \bigcup_{n<\omega}F_n=d .
                 \tag{3}
$$

前者由 $z_{n+1}\circ z_n=z_n\circ z_n$ 即得。后者也可直接验证。$z$ 将整列 $(z_n)$ 送到删去首项的列。若某个小于 $d$ 的序数被无穷多项移动，则首个这样的序数必被 $z$ 固定，故由前一包含式从第一项起就固定，矛盾。

令 $\mathcal A$ 为上述满足 $P,Q$ 的正规测度族。其 $R$ 秩共尾于 $K$，由 [20](20-virtual-support-at-the-first-target.md) 与 [28 第五节](28-bounded-sequences.md) 的计算。全部这些超滤、$R$ 与这张表均在 $W'$ 内，$W'$ 认为 $K$ 正则。每个 $B\in\mathcal A$ 都含某个 $F_n$，因为它可数完备且有 (3)。所以存在 $n_0<\omega$，使

$$
             \sup\{R(B)+1:B\in\mathcal A,\ F_{n_0}\in B\}=K .
                  \tag{4}
$$

这里必须在 $W'$ 内用正则性。第一节的 $a_n$ 本身并不在这个模型中组成一张共尾表。

## 三　差集甚至有共尾高秩的见证

任取 $m\ge n\ge n_0$，用 (4) 取任意高秩的 $B\in\mathcal A$ 含 $F_n$，并要求 $R(B)\ge a_m$。由 (2)，

$$
                    R(z_m(B))=z_m(R(B))>R(B).
$$

因而 $z_m(B)\ne B$。必有 $d\setminus F_m\in z_m(B)$。否则任意 $Y\subseteq d$ 与 $z_m(Y)$ 在 $F_m$ 上一致，故

$$
                   Y\in B\iff z_m(Y)\in z_m(B)\iff Y\in z_m(B),
$$

与两者不同矛盾。又 $z_m(F_n)\in z_m(B)$，且

$$
                        z_m(F_n)=F_{t_m\cdot t_n}.
$$

因此

$$
                  F_{t_m\cdot t_n}\setminus F_m\in z_m(B).
                     \tag{5}
$$

各 $z_m(B)$ 仍在 $\mathcal A$，且秩共尾。取 $m=n+1$ 及 $A=t_n$，就是 (1)。同一条列上的每个 $n\ge n_0$ 都能用。

取 $m=n$ 则 $F_{n+1}\setminus F_n$ 本身有这样的共尾高秩见证。故 (3) 的可数个互不相交的新增部分，从某项起每一部分都包含足够多的正规测度大集。准确地说，每一部分自身属于共尾高秩的多张测度。这里没有说这些互不相交的部分属于同一张测度。
