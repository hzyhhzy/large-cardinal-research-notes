# 同一扩张决定全部迭代长度下的不动点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在同一 $M=L(X)$、$X=V_{\lambda+1}$、$\Theta=\Theta^M$ 上取两个原始真见证 $J,U$ 及其 proper 延拓。设 $N_J=M[J],N_U=M[U]$。沿用 [119](119-all-veblen-levels.md)–[122](122-absorbing-lengths.md) 的记号，在各图及长度类上加上标 $J$ 或 $U$。记

$$
                 C_\rho^J=\{\xi<\Theta:D_\rho^J(\xi)=\xi\}.
$$

每个 $C_\rho^J$ 按其对应的模型计算。全稿不预设 $U$ 保持 $J$ 的首次极限基底，也不要求任何形式的极限模型包含。

**定理。** 下列条件等价。
1. $N_J=N_U$。
2. $C_\rho^J=C_\rho^U$ 对每个序数 $\rho$ 成立。
3. 对某个 $1\le n<\omega$ 有 $C_n^J=C_n^U$。

更精确地，若扩张相同，则

$$
 \begin{gathered}
    W^J\cap\Theta=W^U\cap\Theta,\qquad
    T^J\cap\Theta=T^U\cap\Theta,\qquad
    a_\nu^J=a_\nu^U\quad(\nu\le\Theta),\\
         D_\tau^J|\Theta=D_\tau^U|\Theta
                \quad(\tau\in T^J,\ 1<\tau<\Theta).            \tag{1}
 \end{gathered}
$$

这里 $W$ 是 121 的长度类。尚未由这些公式证明任意非零极限长度的**全部**序数作用都相同。

## 1　计算长度

据 [30](30-stationary-generation.md)，两模型相同恰好给出相同的 $C_1$。这也给出共同的临界点 $\kappa$，即所漏掉的第一个序数。

每个 $\rho,\alpha<\Theta$ 给 $D_\rho(\alpha)<\Theta$，且 $D_\rho(\Theta)=\Theta$，见 [118 §4](118-veblen-iteration.md)。故 $\Theta$ 对 $\star$ 封闭。对 $\nu<\Theta$ 归纳，从零开始用少于 $\Theta$ 个先前位置函数作可数次共同闭包，因 $\Theta$ 在扩张中正则，可知 $a_\nu<\Theta$。又 $\Theta\in T$，故 $a_\Theta=\Theta$。

相同的 $C_1$ 给出相同的 $F_1|\Theta$。此后对 $0<\nu<\Theta$ 逐层枚举共同不动点，第一层以后已无须再调用 $F_0$，因为 $F_1$ 的不动点已属 $C_1$。前段给出的界保证每层在 $\Theta$ 以下的全图都能如此确定。因此

$$
                   F_\nu^J|\Theta=F_\nu^U|\Theta
                          \quad(0<\nu<\Theta).
$$

由 119 式 (2)，较早长度用 $\omega^\nu$，此后用 $F_\nu(\kappa)$，于是有长度的等式。由 122，$T$ 恰由 $a_\nu$ 枚举，故两边的 $T$ 在 $\Theta$ 以下相同，同时给出 (1) 第二行。$W$ 恰为 $T$ 对非空上确界的闭包。确实 $W$ 自身闭，且其首项及每个后继下标的项都属于 $T$。这证明 (1)。

## 2　逐个长度

给定 $0<\rho<\Theta$，令 $\tau$ 为第一个严格高于 $\rho$ 的 $T$ 点。由前节 $\tau<\Theta$，它在两边相同。于是

$$
           C_\rho^J=D_\tau^J[\Theta]
                    =D_\tau^U[\Theta]=C_\rho^U
$$

由 122 式 (5) 及 (1) 得到。当 $\rho\ge\Theta$ 时，$D_\rho(\kappa)=c(\rho)\ge\rho$，而每个阶段均逐点固定 $\kappa$ 以下的序数。因此 $C_\rho$ 恰是 $\kappa$。长度零自动相同。

反向若仅知一对正的有限长度有相同 $C_n$，用 $D_n=J^{\circ n}$ 及相应的 $U$ 公式，则 $C_n=C_1$，所以两模型相同。两边所取的有限长度甚至可以不同。

例如 [26](26-different-grounds.md)、[27](27-incomparable-grounds.md) 的 $p,J$ 就有全长的 $C_\rho$ 相同，而两者的首次极限扩张基底不可比较。因此这些不动点集不能用来反读极限底集本身。

## 3　只有一个方向包含时

若 $N_U\subseteq N_J$，则 $C_1^J\subseteq C_1^U$，所以 $\kappa_J\le\kappa_U$。正的层次上有

$$
 \begin{split}
 F_\nu^J[\Theta]&\subseteq F_\nu^U[\Theta],\\
 F_\nu^U(\xi)&\le F_\nu^J(\xi)
                 \qquad(0<\nu<\Theta,\ \xi<\Theta).
 \end{split}
$$

归纳时只用递增枚举把包含换成逐点大小，且被逐点较大图固定的点也被较小图固定。
此外

$$
                   a_\nu^U\le a_\nu^J\qquad(\nu\le\Theta).
$$

在两临界点以下都是 $\omega^\nu$。当 $\kappa_J\le\nu<\kappa_U$ 时，用 $\omega^\nu<\kappa_U<\lambda\le F_\nu^J(\kappa_J)$。最后一个不等式由于 $J$ 在 $[\kappa_J,\lambda)$ 没有不动点。对 $\kappa_U\le\nu<\Theta$，$F_\nu^J(\kappa_J)$ 在较大临界点之上，而且是 $F_\nu^U$ 的一个值，所以不小于 $F_\nu^U(\kappa_U)$。在 $\Theta$ 处两个长度都是 $\Theta$。

此处若要直接由 122 式 (5) 断言 $C_\rho^J\subseteq C_\rho^U$，还需控制第一个越过 $\rho$ 的长度的**下标**。以上长度不等式让 $U$ 一侧可能要走到更晚的层次。
