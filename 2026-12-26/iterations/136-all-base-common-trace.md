# 所有可用二阶底集上的同一正规迹

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [104](104-common-constructible-actions.md)、[134](134-pulled-normal-pair.md)、[135](135-common-normal-trace.md)。取 $M$ 中任一 $T\subseteq X$ 满足

$$
                    I_0(T)=B(T),\qquad\text{等价于 }J(T)=U(T).
$$

写 $K_T=L(V_\lambda,T)$，把整个传递底集放入。$\gamma=\sup_{i<\kappa}e_i$，$\mu=\sup_{i<\lambda}e_i$，$a=U\gamma$，$\eta=e_\kappa$。下文三个测度都在 $M$，由 $J$ 在 $b=\beta,a,\eta$ 的种子导出，定义域为 $\gamma$。

**定理。** 对每一个这样的 $T$，

$$
                       D_a\cap K_T=D_\eta\cap K_T=D_\beta\cap K_T .
                                                                    \tag{1}
$$

这是对 $K_T$ 中回落函数正规的共同迹。尤其

$$
           \{\xi<\gamma:\operatorname{cf}^M\xi\le\lambda\}
                         \notin K_T .                              \tag{2}
$$

这只用了一个 $\gamma$ 以下的二值关系。任意单个 $z\in X$ 均可作 $T=\{z\}$。

## 1. 两条列在同一相对构造模型上正规

在首次极限层取 $L_*=L(Y,I_0(T))$。因 $I_0(T)\subseteq R_\omega$，有 $L_*\subseteq\mathcal L_0\cap P$。每个 $E_j$ 固定 $Y$ 与所有成员，也逐点固定 $I_0(T)$ 中的成员，由 [102 式 (2)](102-high-factor-prefix.md) 和两个相邻 $q$ 逐点固定 $R_\omega$。作为集合也有

$$
                    E_j(I_0(T))=I_0(T).
$$

确实 $U_j B=B$，而 $J_j$ 固定 $I_0[M]$ 各成员。故 $E_j$ 限制为 $L_*$ 的初等自映射。$L_*$ 中任何一个对象都被全部充分晚的 $E_j$ 固定，由底集参数和各序数的最终固定性。这里完全不需要 $T$ 可良序。

对 $f:\mu\to\mu$ 属 $L_*$，若 $f(\eta_m)<\eta_m$ 对充分大 $m$ 成立，取一个这样的 $m$ 使 $E_m(f)=f$。由 $E_m(\beta_m)=\eta_m$ 反读，得 $f(\beta_m)<\beta_m$。该值被 $E_m$ 固定，故所有 $f(\eta_{m+i})$ 都是同一个值。对 $A\subseteq\mu$ 属 $L_*$，同理有 $\beta_m\in A\iff\eta_m\in A$ 对所有充分大的 $m$ 成立。由 134 式 (3)，$I_0(D_\eta)$ 与 $I_0(D_\beta)$ 在 $L_*$ 上的限制相同且正规。沿 $I_0$ 反映，

$$
              D_\eta\cap K_T=D_\beta\cap K_T
                     \quad\text{并对 }K_T\text{ 正规}.            \tag{3}
$$

## 2. 在第二条临界列上应用唯一性

由 104，$d_T=B^{-1}I_0:K_T\to K_T$ 初等，逐点固定所用传递底集。由 [120](120-first-high-disagreement.md)、[121](121-fixed-regular-table.md)，其临界点为 $\gamma$，且 $d_T(\gamma)=\mu$。对 $A\in\mathcal P^{K_T}(\gamma)$，有

$$
 \begin{aligned}
       A\in D_a    &\iff \zeta_0\in I_0(A)\iff \gamma\in d_T(A),\\
       A\in D_\eta &\iff \eta_0\in I_0(A)\iff \eta\in d_T(A).
 \end{aligned}                                                     \tag{4}
$$

这里用 134 式 (2) 及 $B(\gamma)=\zeta_0,\ B(\eta)=\eta$。因此两个迹都是同一个底集固定的自嵌入所导出的测度。第一条迹正规，因为种子就是临界点，第二条迹正规由 (3)。

在外层 ZFC 中，从每个测度任取可数个成员，均有非空交。事实上 $M$ 中有从 $X$ 到 $\mathcal P^M(\gamma)$ 的满射，由 $\gamma<\Theta$ 及编码引理。故外层给定的任一这样的可数列可先在外层选取可数个 $X$ 成员，再扁平编码为一个 $X$ 成员，整个列就在 $M$。而 $D_a,D_\eta$ 在 $M$ 都可数完备。现在 [135](135-common-normal-trace.md) 的全部前提已满足，得到 (1)。

## 3. 整体的低共尾度判据不能进任一模型

令 $A=S\cap\gamma$，$S$ 如 [127](127-cofinality-test.md)。$\beta$ 的 $M$ 共尾度大于 $\lambda$，$\eta$ 在 $M$ 正则，故 $A\notin D_\beta,D_\eta$。但 $a=U\gamma$ 在 $\mathcal A$ 的共尾度为 $U\kappa=\kappa_1<\lambda$，故在 $M$ 也有共尾度至多 $\lambda$。于是 $A\in D_a$。得到 (2)。

这个论证对每个与 104 相容的参数同时成立。若令 $\mathscr H$ 是所有 $K_T$ 的并，则任意 $A\in\mathscr H\cap\mathcal P(\gamma)$ 都满足

$$
              a\in J(A)\iff \eta\in J(A)\iff \beta\in J(A).
$$

参数的有限并与有限标记编码保持可用性，由 104 式 (1)。尚没有由此得到整个 $\mathscr H$ 是 ZF 模型，或 $M$ 中任一数组若逐项在 $\mathscr H$ 就整体属于 $\mathscr H$ 的结论。
