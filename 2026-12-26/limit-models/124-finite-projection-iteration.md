# 有限测度投影控制所有非零极限步的序数作用

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $N_J=M[J], N_U=M[U]$ 如 [123](123-same-iteration-fixed-sets.md)，标准测度分别记为 $\mu_J,\mu_U$。假设 $U\in N_J$，且对某个正整数 $r$ 有 $f:X^r\to X$ 属于 $N_J$，使

$$
                    f_*\mu_J^{\otimes r}=\mu_U.                   \tag{1}
$$

两侧只比较实际原底集上的集合。$M,N_J,N_U$ 有相同的 $X$ 的幂集，因此逐次有限积分的截面检验相容。

**定理。** 对所有序数 $\rho,\alpha$ 有

$$
          D_\rho^U(\alpha)\le D_{r\cdot\rho}^J(\alpha).            \tag{2}
$$

特别在每个非零极限长度 $\rho$ 上，有 $D_\rho^U\le D_\rho^J$。对任意正的长度 $\rho$ 有

$$
             \operatorname{Fix}D_\rho^J
                       \subseteq\operatorname{Fix}D_\rho^U.        \tag{3}
$$

此处长度和序数值均不截在 $\Theta$。若只在 $\Theta$ 以下使用 (1)，那里的结论也可不要求 $N_U\subseteq N_J$，只要各低阶函数和有序积分关系一致。

## 1　逐位置换成有限块

在 [118 §1](118-veblen-iteration.md) 的有限支撑模型中，把位置 $i<\rho$ 换成长 $r$ 的连续块

$$
                    [r\cdot i,r\cdot i+r).
$$

在每块上先施 $f$，再把结果代入原来用到该位置的函数。若两个项比较，就在共同有限支撑的每个位置都这样作。原项、原比较所用的函数皆在 $N_U\subseteq N_J$ 中，且新项的函数在 $N_J$。

从最后一块开始依次用 (1)，就知新旧项的比较结果完全相同。这给两个良序间的序嵌入，从而得到 (2)。该构造在 $N_J$ 中可作，源一侧只需按相对化的类 $N_U$ 取项，它的良序坍缩不变。若 $\alpha<\Theta$，全部所需函数以 $X$ 的子集编码即可。

非零极限长度满足 $r\cdot\rho=\rho$。一般取 $\rho=\eta+n$，其中 $\eta=0$ 或为极限，$n<\omega$。则 $r\cdot\rho=\eta+rn$。由 [118 式 (1)](118-veblen-iteration.md)，

$$
          D_{r\cdot\rho}^J=D_\rho^J\circ J^{\circ((r-1)n)}.
$$

当 $\rho>0$ 时，$D_\rho^J$ 的不动点已是 $J$ 的不动点，因此右边与 $D_\rho^J$ 不动点集相同。(2) 就给出 (3)。

## 2　保留极限参数的真见证

若 $U$ 是 [24](24-finite-factorization.md) 的保参数真见证，则 (1) 成立。具体地，在 $H$ 上有 $d\circ U=J^{\circ r}$，$d$ 在 $N_J$ 内。记 $u=U|V_\lambda$ 为平坦种子，对 $A\subseteq X$ 有

$$
        A\in\mu_U\ \Longleftrightarrow\
              u\in U(A)
            \ \Longleftrightarrow\
               d(u)\in J^{\circ r}(A).
$$

这里第二步的 $d$ 取 24 式 (3) 所给完整 $D$ 的限制，因此可直接用于 $M$ 的任意这类参数，无须先从低图推出在高参数上的等式。由 $J^{\circ r}$ 的有限种子表示，将 $d(u)\in X$ 写成 $J^{\circ r}(f)$ 在 $r$ 个有限终点种子上的值，得到 (1)。

若 $U$ 还是 $J$ 的有限项，按 [主稿 32 §1](../main/32-linear-support.md) 有 $U\circ J^{\circ m}=J^{\circ(m+c)}$ 对某个 $m$ 及正整数 $c$ 成立。由 [116 §1](116-finite-right-padding.md) 的证明，此时

$$
                  \mu_U\otimes\mu_J^{\otimes m}
                             \simeq\mu_J^{\otimes(m+c)}.
$$

这里按原始起点应用 116 的种子计算，同构表在地面 $M$ 中。若同时在两边用 $N_J$ 的全部代表，则逐块转换能保完整的有限分布。并未由这一式自动得到 $\mu_J$ 是 $\mu_U$ 某个有限幂的投影。

## 3　第一次数值约束

每个非零极限长度的 (2) 给

$$
                D_\rho^U(\lambda)\le D_\rho^J(\lambda).
$$

特别是第一次迭代极限的高度不等式。对 $\rho=\omega$ 同时还有 [123](123-same-iteration-fixed-sets.md) 从原始不动点谱给出的更一般证明。这里新增的是同一个有限投影同时控制所有非零极限长度以及在任意序数上的不等式。
