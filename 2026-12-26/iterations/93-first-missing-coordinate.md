# 一个缺位由相应低图和有界种子交识别

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [89](89-sparse-bounded-bases.md)、[90](90-coordinate-bases.md)、[92](92-bounded-seed-intersection.md)。这里 $B(x_j)=[x_j^+[X_*]]_Y$。

**定理。** 任意 $A\subseteq\omega$ 和 $j\notin A$，

$$
           K[A]\cap B(x_j)=K[A\cap j],\qquad
                     L(X_*,K[A])=M .                              \tag{1}
$$

所以 [91](91-stationary-recovery.md) 的生成结论可以去掉 $G$ 的高图。这不是对 $A=\omega$ 的生成断言，该情形 $K[\omega]=X_*$。证明不用稀疏模型的全阶绝对性。

## 1. 初始位置

先证

$$
                      K[[1,\infty)]\cap B(x_0)=R_\omega .          \tag{2}
$$

右向左由 90 的空集和 [58](58-exact-bounded-intersection.md)。为证左向右取 $z$ 在交内，选 $h$ 使 $z\in B_h(x_0)$，这里用 92 的截断记号。由 90 式 (1)、(5)，取有限 $F\subseteq[1,\infty)$ 使 $g_F(z)\in R_\omega$。因此有 $f:V_\lambda\to X$ 的平坦码及 $c\in Y_n$，使

$$
                            g_F(z)=I_0(f)(c).
$$

在 [极限模型 71 §1](../limit-models/71-shifted-measures.md) 的记号下，$I_0(f)$、$Y_n$、$X_*$、$Q$ 都在 $\mathscr R_0=\widehat I_0[N]\prec G$ 中。取 $m$ 使 $F\subseteq\{1,\dots,m\}$。令 $D(u_1,\ldots,u_m)$ 为全部这样的候选原像，即用 $u_i$ 替换 $x_i$，对每个 $d\in Y_n$ 解

$$
                  \left(\bigcirc_{i\in F}u_i\right)^+(w)=I_0(f)(d),
                  \qquad w\in X_* .
$$

复合按升序。只收集唯一解，无解或不唯一时不收。故每个 $D(\vec u)$ 有大小至多 $\lambda_n$，$D\in\mathscr R_0$ 且 $z\in D(x_1,\dots,x_m)$。这一步关键是 $F$ 不含下标零。

由 92 式 (1) 及 $\mathscr R_0\prec G$，可在 $\mathscr R_0$ 中取 $C\subseteq X_*$，大小 $<\lambda_*$，使

$$
                (Qu_0)(Q^m\vec u)\quad
                      D(\vec u)\cap B_h(u_0)\subseteq C .
$$

这里只需反映给定有序积中某个关系为大的存在断言，所有定义参数都在 $\mathscr R_0$，不要求把 92 的证明参数一并放入其中。由 ad 71 式 (1) 对实际首段的精确性，

$$
                     z\in D(x_1,\ldots,x_m)\cap B_h(x_0)\subseteq C.
$$

而 $C\subseteq R_\omega$。事实上在 $\mathscr R_0$ 中取从某个 $\lambda_*$ 以下序数到 $C$ 的枚举。其平坦码为 $X_*$ 的成员，故属于 $\mathscr R_0\cap X_*=I_0[X]$。各个枚举下标都在 $Y$ 里，故取值得到的元素均属于 $R_\omega$。这就证明 (2)。

## 2. 任意缺位和模型恢复

对 (2) 施有限次移位 $\Pi_{[j,\infty)}$，用 90 末节 $K[[1,\infty)]=K_1^\omega$ 与 [52 式 (1)](52-internal-seed-sets.md) 的自然性，得到

$$
           K[\omega\setminus\{j\}]\cap B(x_j)
                   =R_{[j,\infty)}=K[[0,j)] .                    \tag{3}
$$

这里 $\Pi_{[j,\infty)}$ 的目标仍为 $M$，它将 $x_0$ 送到 $x_j$，将 $R_\omega$ 送到以 $J_j$ 为起点的尾部底集。左边第一项是 90 中 $b_{i_j}(X_*)$，因 $J_j$ 的低图给出尾部系统第一张有界种子超幂。

与 $K[A]$ 作交，90 式 (1) 即给 (1) 首式。第二式可直接选 $j=\min(\omega\setminus A)$。此时 $K[A\cap j]=R_{[j,\infty)}$，左侧模型有 $x_j$ 这个 $X_*$ 的单个成员。在其中取交，得到整个 $R_{[j,\infty)}$，再由 [84 式 (1)](84-two-base-recovery.md) 用于尾集便得 $M$。此处只为证明模型包含，允许使用单个真实元素作参数，不需从无序集合里唯一识别它。也可用任意一个缺位和 91 §3 的有限情形。

## 3. 有限高度的两个值域改为有界种子

对 $j<r$，记 $e_j^r=E_j^r|V_\lambda$ 如 [极限模型 63](../limit-models/63-finite-range-division.md)。以下 $B$ 一律在 $X$ 计算。则

$$
          B(i_j)\cap B(e_j^r)=B(i_j^{\circ(r-j)}).                 \tag{4}
$$

这是 ad 63 式 (3) 的有界种子版本。

给 $y\in X$，有

$$
 \begin{aligned}
       y\in B(i_j)&\iff I_r(y)\in K[\omega\setminus\{j\}],\\
       y\in B(e_j^r)&\iff I_r(y)\in B(x_j).
 \end{aligned}
$$

第一行用 90 式 (3) 的共尾段原像检验，因为 $\omega\setminus\{j\}$ 包含 $[r,\infty)$，且 $S_{\omega\setminus\{j\}}=B(i_j)$。第二行右侧在 $X_*$ 计算，因 $I_r(e_j^r)=x_j$ 且有界种子判据是一阶的。故由 (3)，两者同时成立等价于 $I_r(y)\in R_{[j,\infty)}$。这最后一项按 [60 式 (2)](60-finite-powers.md) 作用于尾集，恰是 $y\in B(i_j^{\circ(r-j)})$。

另一个读法是 $I_r$ 把缺位的整个低阶检验拉回两种不同的含参底集。式 (4) 在这里没有假设 $B(u)$ 中的单个元素一定在 $u^+$ 的普通值域内。
