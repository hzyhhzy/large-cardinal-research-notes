# 变长块插入第二极限的标准种子，分解原来的首次极限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [71](71-shifted-measures.md) 至 [73](73-expanded-block-limit.md)，本稿取 $d_i$ 非降无界。简记 $t_h=t_h^\omega$。关键的两个模型是

$$
               P=G_\omega[\vec t]=L(X_*),\qquad G=P[k].
$$

首式由 $\widehat I_0:N\to G$ 把 $M=G[\vec x]$ 送到下一段。$G_\omega$ 的下标相对于从 $G$ 开始的第二次极限。

在列 $\vec t$ 中，把每个 $y_i=q_{d_i,\omega}(p_i)$ 插入 $t_{d_i}$ 之前。多个同高度的 $y_i$ 按 $i$ 排列。所得列记为 $\vec z$，其中 $t_h$ 出现的位置构成 $A$，$y_i$ 出现的位置为 $c_i=d_i+i$。记

$$
    R_z=G_\omega[\vec z],\quad R_y=G_\omega[\vec y],\qquad
        B_z=(V_{\lambda_*+1})^{R_z},\quad B_y=(V_{\lambda_*+1})^{R_y}.
$$

则有 $N$ 中可定义的初等嵌入

$$
 \begin{gathered}
     H_z:M\longrightarrow R_z=L(B_z),\qquad
     \widehat H_z:N\longrightarrow N_z\subseteq N,
                      \qquad H_z(\vec x)=\vec z,\\
     H_z(\lambda)=\lambda_*,\qquad
 \boxed{\quad H_z\circ\Pi_A=I_0,\qquad
               \widehat H_z\circ\widehat\Pi_A=\widehat I_0.\quad}   \tag{1}
 \end{gathered}
$$

其中 $\Pi_A,\widehat\Pi_A$ 用 $A$ 的递增枚举，复合的目标分别按稀疏子模型的定义取像。进一步，

$$
 \begin{aligned}
           X_*&\prec B_z,\qquad X_*\subsetneq B_z,\qquad
                B_y\prec B_z,\quad B_y\subsetneq B_z,\\
           R_z\cap G&=P,\qquad
                R_y\cap G=R_y\cap P=G_\omega,\\
           R_z&=P[\vec y]=P[\vec p],\qquad
                 G[\vec p]=G[\vec z].
 \end{aligned}                                                       \tag{2}
$$

$N_z$ 是 $R_z$ 由真见证 $\widehat H_z(J)$ 得到的扩张模型。其临界列在 $A$ 上正是 $(\lambda_h:h<\omega)$，在 $c_i$ 处为 $\rho_i$。因而这里的分解同时控制了不属于 $A$ 的位置。

## 1　合列的精确性

仍用 72 §1 对 $y_i$ 的 $\mathscr C_i$。在 $t_h$ 的位置，令 $m(h)$ 为满足 $d_i>h$ 的最小 $i$，使用初等子类

$$
               q_{h,\omega}[G_h\cap\mathscr R_{b_{m(h)}}].
$$

这些子类和 $y_i$ 处的子类按合列顺序递增并穷尽 $G_\omega$。具体地，迭代高度与所用的 $b$ 下标都非降，有限步的迭代在每个 $\mathscr R_b$ 内可计算。每处都包含全部较早的变量。对 $t_h$ 这是前面各低图的块下标小于 $b_{m(h)}$，而对 $y_i$ 是已经出现的 $t_h$ 都有 $h<d_i$。在 $t_h$ 处，第 $h$ 步的标准种子判据相对于整个 $q_{h,\omega}[G_h]$ 成立。因此 72 的精确截面、泛型性及 $\mathscr R_0$ 上的完整有序类型证明逐字适用，给出 $H_z$。

为提升到 $N$，在 73 式 (3) 的第三段改放 $\vec z$ 从 $y_r$ 起的尾列。第一段仍为 $q_{0,\omega}(x_i)$（$i<b_r$），第二段仍为 $t_h$（$h<d_r$）。替换后的前两段恰在第三段最初的初等子类中，故类型和泛型性证明不变。在相邻过渡中，只删除 $x$ 块之间及内部的空位。原来要删去的 $t_h$（$d_r\le h<d_{r+1}$）现在全部保留。73 式 (2) 读出最初 $d_r$ 个标准种子及 $y_r$ 以后，正好接上这一段保留的标准种子，再接 $y_{r+1}$ 及以后各项。

各阶段像仍穷尽 $G_\omega$，因为两段有限开头已给出所需参数。第一阶段在 $\vec z$ 以前只多出 $b_0$ 个低图，删去它们得 $\vec z\in H_0[M]$，再由 73 式 (4) 属于每个 $H_r[M]$。起点预先跳过这 $b_0$ 步即可。因此 73 的直极限给出 $\widehat H_z$。定义 $N_z$ 为其目标，等于 $L(B_z,\widehat H_z(\vec v))$。

## 2　复合恒等式

对任意 $u\in N$，有

$$
            \widehat I_0(\widehat I_0(u))
                        =q_{0,\omega}(\widehat I_0(u)).
$$

这是把第一次内部扩展迭代的定义取 $\widehat I_0$ 像。另一方面 $\Pi_A$ 逐点固定 $\mathscr R_0=\widehat I_0[N]$，因为有限跳号都逐点固定它，在 $G$ 上再取逐点最终值，见 [24 式 (9)](24-finite-factorization.md) 及 [迭代 05](../iterations/05-sparse-iteration.md)。故 $H_z\Pi_A$ 和 $I_0$ 在 $\mathscr R_0$ 上相同。两者又都把 $\vec x$ 送到 $\vec t$。由 71 式 (2) 得二者在 $G$ 上相同，进而用 $G$ 中的名字及实际泛型列，得二者在整个 $M$ 上相同。

对每个 $\gamma<\Theta$，$J|L_\gamma(X)\in M$，故两张扩张图在此参数上一致。取并得到 $\widehat H_z\widehat\Pi_A(J)=\widehat I_0(J)$，因为两张图把 $\Theta$ 送到自身且序数像共尾。由 $N=L(X,J|\Theta)$ 的生成式，扩张部分在所有对象上一致。目标为 $G$，由稀疏模型的定义生成式或 $X_*,k|\Theta$ 的像直接可知。这就证明了 (1)。

## 3　新旧模型

在 $N_z$ 中，位置集 $A$ 给出的稀疏纯模型是 $P$，稀疏扩张是 $G$，由 (1)。余集的稀疏纯模型为 $R_y$。因此将 [迭代 07](../iterations/07-elementary-subsequences.md)、[05](../iterations/05-sparse-iteration.md)、[04](../iterations/04-intermediate-models.md)、[16](../iterations/16-quotient-genericity.md) 的结论沿 $\widehat H_z$ 搬运，分别得两个底集的初等性及严格包含，并有

$$
                          R_z\cap G=P,\qquad R_y\cap P=G_\omega .
$$

后一式来自两组下标不交及其共同地面模型 $G_\omega$。又 $R_y\subseteq R_z$，故 $R_y\cap G=G_\omega$。这些都是具名参数所定义的相对可构造模型，交等式在 $N_z$ 内外相同。这里把 $R_z$ 写成 $P[\vec y]$ 是使用 $P=G_\omega[\vec t]$ 及合列的定义。

最后，$P$ 含有整列低阶映射 $q_{d,\omega}|X_*$（$d<\omega$）。这正是 [主 22 §2](../main/22-intersection.md) 关于 $\langle I_d|X:d<\omega\rangle\in M$ 经 $\widehat I_0$ 搬运。故在 $P$ 上从 $\vec p$ 可求 $\vec y$，从 $\vec y$ 也能按这些图唯一反读 $\vec p$。这给出剩余的两条等式。
