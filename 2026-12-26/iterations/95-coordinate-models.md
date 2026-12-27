# 两个不同低秩底集联合生成与单模型的分离

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [89](89-sparse-bounded-bases.md) 至 [94](94-paired-bounded-supports.md)。写 $\mathcal P_A=L(K[A])$，$\mathcal D_A=L(R_\omega,\vec x_A)$。当 $A$ 无限，$\mathcal D_A=L(S_A)$，而 $K[A]=b_{t_A}(X_*)$。这些模型均以具名的集合参数构造，模型相交在共同外层中取。

**定理。** 对任意不同的 $A,E\subseteq\omega$，

$$
                    L(K[A],K[E])=\mathcal D_{A\cup E}.            \tag{1}
$$

对任意 $A,E$，

$$
 \begin{aligned}
          \mathcal P_A\subseteq\mathcal D_E
                 &\iff A\subseteq E,\\
          \mathcal P_A\subseteq\mathcal P_E
                 &\iff A=E\ \text{或}\ (E\text{ 有限且 } A\subseteq E).
 \end{aligned}                                                      \tag{2}
$$

若 $A\ne E$ 且至少一者无限，则 $\mathcal P_A\cap\mathcal P_E$ 在 $Y$ 处失幂集。

## 1. 可用的参数和自身的低部

对任意 $A$，

$$
          V_{\lambda_*+1}^{\mathcal P_A}=K[A],\qquad
                   \mathcal P_A\subseteq\mathcal D_A.
$$

有限 $A$ 时由 90 式 (5)、(6) 且二者相同。无限时将 $P=L(X_*)$ 自身的计算沿 $b_{t_A}:M\to\mathcal D_A$ 取像，用 $b_{t_A}(X_*)=K[A]$。相对构造模型及其秩段的计算绝对。$\mathcal D_A$ 有 $\vec x_A$ 的整列，故 $A$ 无限时由 90 §1，$\mathcal P_A\subsetneq\mathcal D_A$。

若 $A\subseteq E$，则 $\mathcal D_A\subseteq\mathcal D_E$。反向若 $\mathcal P_A\subseteq\mathcal D_E$，交 $X_*$ 得 $K[A]\subseteq K[E]$，由 90 得 $A\subseteq E$。这证明 (2) 第一式。

## 2. 先取一个真子集

设 $D\subsetneq A$。若 $A$ 有限，则 $K[A]$ 已生成 $\mathcal D_A$，$K[D]$ 是其中的集合。若 $A$ 无限，取其递增枚举 $f$，$C=f^{-1}[D]$，于是 $C\ne\omega$。在 $M$ 里有

$$
                             M=L(X_*,K[C])
$$

由 [93 式 (1)](93-first-missing-coordinate.md)。施 $b_{t_A}$ 并用 90 式 (6)，即得

$$
                       L(K[A],K[D])=\mathcal D_A.                 \tag{3}
$$

这是对模型内“整个宇宙由这两个参数相对构造而得”的陈述取像。

对任意 $A\ne E$，在两个参数的共同构造中有 $K[A]\cap K[E]=K[A\cap E]$。若两集合可比，直接用 (3)。若不可比，分别用 (3) 得 $\mathcal D_A,\mathcal D_E$。用自然数下标数据合并两条子列，便有 $\vec x_{A\cup E}$，也有 $R_\omega$。由定义得 (1) 的一向，反向由 (2) 第一式。

若 $A\subsetneq E$ 且 $E$ 无限，$\mathcal P_E$ 不可能含 $K[A]$，否则由 (3) 已含 $\mathcal D_E$，与 §1 矛盾。这给 (2) 第二式。

## 3. 交的幂集

两个 $\mathcal P$ 模型的共同 $Y$ 子集恰为 $K[A\cap E]$ 的成员。若 $A\ne E$ 且有一个无限，则其中必有一个无限集严格包含 $A\cap E$。对应的 $\mathcal P$ 模型由 (2) 不能含 $K[A\cap E]$ 本身，所以它们的交中缺少所需幂集。

这并不说明两个 $\mathcal D$ 模型的交失幂集。事实上这两边都含 $\mathcal D_{A\cap E}$，其 $X_*$ 部分已经是 $K[A\cap E]$。
