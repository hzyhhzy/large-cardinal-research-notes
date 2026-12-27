# 有界种子和有限种子积的相交估计

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [极限模型 71 §1](../limit-models/71-shifted-measures.md) 和 [03](03-prikry-presentation.md)。在 $G=P[k]$ 中，$Y=V_{\lambda_*}^P,\ X_*=V_{\lambda_*+1}^P$，$q:G\to G_1$ 为 $k$ 的扩张一步，$a=k|Y$ 是种子，$Q$ 为 $Z\subseteq X_*$ 上的相应测度。令

$$
    \lambda_l=k^{\circ l}(\lambda),\quad Y_l=V_{\lambda_l}^P,
            \quad Q_1=q(Q).
$$

$\lambda_l$ 在 $G$ 中不可达，$\sup_l\lambda_l=\lambda_*$，$q(Y_l)=Y_{l+1}$。有限各步的模型在 $Y,X_*$ 及 $X_*$ 的子集上一致。$Q^m$ 表示有限有序 Fubini 积，前项为外量词，$m=0$ 用空元组的主测度。

给定低图 $u$ 和 $h<\omega$，约定

$$
    B_h(u)=\{u^+(F)(c):F:Y\to X_*\text{ 用平坦码表示},\
                                                     c\in Y_h\}.
$$

这只对 $u^+$ 合法时使用，坏码可补默认值。$B(u)=\bigcup_h B_h(u)$。

**定理。** 给定 $m,n,h<\omega$，令 $D:Z^m\to\mathcal P(X_*)$ 在 $G$ 中，每个 $D(\vec u)$ 大小至多 $\lambda_n$。则在 $G$ 中有 $C\subseteq X_*$，大小 $<\lambda_*$，使

$$
         (Qz)(Q^m\vec u)\qquad D(\vec u)\cap B_h(z)\subseteq C .   \tag{1}
$$

量词顺序要保留，$D$ 不使用最左的变量 $z$。$C$ 允许随 $h$ 变化。没有断言对整个 $B(z)$ 都用同一个小集。

## 1. 低秩投影的正集

固定 $r$。令 $\pi_r:X_*\to T_r$ 取 $\pi_r(y)=y\cap Y_r$，其中 $T_r=\mathcal P^P(Y_r)\in Y$。令 $U=Q^m$，把 $E\subseteq T_r$ 称为正集，若

$$
               (U\vec u)\qquad \pi_r[D(\vec u)]\cap E\ne\varnothing .
$$

每族两两不交的正集在 $G$ 中的大小至多 $\lambda_{n+m}$。

事实上该族可在 $Y$ 内良序。以 $\langle E_i:i<\beta\rangle$ 列出。取扩张有限迭代 $q_{0,m}:G\to G_m$ 和 ad 71 的有序种子 $\vec t^{\,m}$。按有限积种子判据，

$$
     q_{0,m}(\pi_r)[q_{0,m}(D)(\vec t^{\,m})]\cap q_{0,m}(E_i)
                          \ne\varnothing\quad\text{对每个 }i<\beta .
$$

左侧所用的投影集大小至多 $q_{0,m}(\lambda_n)=\lambda_{n+m}$，右侧各集互不相交。使用 $Y$ 中的良序逐个取最小命中点，即得所需上界。这里对 $\beta$ 的像按逐个 $i$ 检验，不用 $q_{0,m}[\beta]$ 属于 $G_m$。有界迭代在 $G$ 中可算。

令

$$
                  L=\max(n+m,h)+1 .
$$

对 $l\ge L$，若 $E\subseteq T_r$ 的大小严格小于 $\lambda_{l+1}$，取 $E$ 内所有大小 $<\lambda_l$ 的正集中一极大两两不交族。它可在 $G$ 中按 $Y$ 内良序递归选出。记其并为 $E'$。由上界、$\lambda_{n+m}<\lambda_l$ 和正则性，

$$
       |E'|<\lambda_l,\qquad
       \text{$E\setminus E'$ 无大小 $<\lambda_l$ 的正子集}.          \tag{2}
$$

## 2. 降低投影大小的界

把 (2) 施 $q$。在 $G_1$ 中，$q(E)\setminus q(E')$ 的任何大小 $<\lambda_{l+1}$ 的子集，都对 $q(U)=Q_1^m$ 和 $q(\pi_r),q(D)$ 给出的判据为零。考虑

$$
       H(E)=\{q(f)(c): f:Y_h\to E\text{ 在 }G\text{ 中},\
                                                   c\in Y_{h+1}\}.
$$

这个集合属于 $Y$，因 $H(E)\subseteq q(E)\subseteq T_{r+1}$ 且先在 $G$ 中构造。它在 $G$ 和 $G_1$ 中的大小均 $<\lambda_{l+1}$。确实 $|E|<\lambda_{l+1}$，且 $\lambda_h,\lambda_{h+1}<\lambda_{l+1}$。不可达性给出

$$
                      |E|^{\lambda_h}\cdot\lambda_{h+1}
                                             <\lambda_{l+1}.
$$

这些集合和大小检验均在共同的 $Y$ 中可作。

在 $G_1$ 中记 $B'=q(u\mapsto B_h(u))(a)$。这就是 $a=k|Y$ 在 $X_*$ 上的有界种子底集里把参数限于 $Y_{h+1}$ 的部分，函数码仍取全 $X_*$。有

$$
                    q(\pi_r)[B']\cap q(E)\subseteq H(E).          \tag{3}
$$

若 $y\in B'$，写 $y=k(F)(c)$，$c\in Y_{h+1}$，$F:Y\to X_*$ 由 $X_*$ 中平坦码给出。该码属于 $P$，自然延拓在此与 $k$ 一致。若 $q(\pi_r)(y)\in q(E)$，取 $\pi_r\circ F$ 限于 $Y_h$，将不在 $E$ 的值换为 $E$ 内某固定值，得 $f:Y_h\to E$。则 $q(f)(c)=q(\pi_r)(y)$。空集时 (3) 平凡。

把 $H(E)\setminus q(E')$ 代入前面的零集判据，用 (3) 即得

$$
   (Q_1^m\vec u)\quad
       q(\pi_r)[q(D)(\vec u)\cap B']\cap q(E)\subseteq q(E').       \tag{4}
$$

这一步只在 $T_{r+1}$ 上作小集检验。没有把整个 $B'$ 当作小集。

从 $E=T_r$ 开始，$|T_r|<\lambda_{r+1}$。当 $r\ge L$，先用 $l=r$，每次把 $E$ 换为 $E'$，再把 $l$ 减一，直到做完 $l=L$。严格界 $|E'|<\lambda_l$ 正是下一步的输入。$r<L$ 时不作改变。由 (4) 的有限次合并，有 $C_r\subseteq T_r$，$|C_r|<\lambda_L$，满足

$$
          (Q_1^m\vec u)\qquad
                   q(\pi_r)[q(D)(\vec u)\cap B']\subseteq q(C_r).
                                                                    \tag{5}
$$

## 3. 同时取全部截段

$G$ 中可选一列如上 $C_r$。例如先选 $Y$ 的一个良序，按它在每个有界秩段作第 1 节的极大族。令

$$
             C=\{y\in X_*:(\forall r<\omega)\ \pi_r(y)\in C_r\}.
$$

仅用 $Y$ 中的截段及 $\lambda_L$ 的不可达性，$|C|<\lambda_L$。具体地，取 $C_r$ 的良序枚举为整列，把每个 $y$ 送到其截段下标列，得到从 $C$ 到一族 $\lambda_L$ 以下基数之可数积的单射。枚举可在 $Y$ 各有界秩段统一用预定良序取得，所有下标列在 $Y$ 中。各段合起来恢复 $y$。

$Q_1^m$ 在 $G_1$ 中可数完备，且 $\langle q(C_r):r<\omega\rangle$ 就是 $q$ 作用于已选整列的结果。交 (5) 得

$$
               (Q_1^m\vec u)\qquad q(D)(\vec u)\cap B'\subseteq q(C).
$$

这恰是在 $q$ 的种子 $a$ 处检验 (1) 的外量词。故得定理。
