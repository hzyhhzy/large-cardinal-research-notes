# 一个遗漏位极限的序数图已经生成全部扩张

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取无限、余无限的 $A\subseteq\omega$，用 [55](55-common-bounded-ultrapower.md) 的第一种低图 $e=I_0^A|V_\lambda$。令 $t=\Pi_A|V_\lambda$，$D_0^A:X\to W_A$ 按 [迭代 09](../iterations/09-first-limit-enlargement.md) 解释在整个底集上。该稿给出

$$
 T=D_0^A(t),\qquad T=\lim_{n\to\infty}
      \mathop{\bigcirc}_{c<n,\ c\notin A}h_c,\qquad
 h_c=g_{A\cap c}(x_c).
$$

有限复合按较小下标为外因子，极限为 $W=V_{\lambda_*}^P$ 上的逐点最终值。

按 [迭代 55](../iterations/55-bounded-seed-factors.md)、[58](../iterations/58-exact-bounded-intersection.md) 记各 $R_B,L_B=L(R_B)$。用 $b^A:M\to\widetilde L_A$ 表示 55 的 $b_1$，用 $\widetilde R_A$ 表示其 $E_1$。故

$$
        \widetilde R_A=[D_0^A[X]]_W,\qquad
        \widetilde L_A=L(\widetilde R_A),\qquad
        b^A(X_A)=R_A,\qquad
        \widetilde R_A\cap X_*=R_A.                              \tag{1}
$$

方括号表示允许 $W$ 内有界参数求值的闭包。特别 $T\in\widetilde R_A$。这里的 $\widetilde L_A$ 只是有界种子超幂，未把它当成 $L(W_A)$。

**定理。** 有

$$
 \begin{aligned}
             \widetilde L_A
               &=L(R_A,T)=L(R_\omega,T)\\
               &=L(R_A,T|\lambda_*)=L(R_\omega,T|\lambda_*),      \qquad (2)\\
          R_A&=\{z\in X_*:T^+(z)\in X_*\},                        \qquad (3)\\
              M&=G[T]=G[T|\lambda_*]=G[T\,''\lambda_*].           \qquad (4)
 \end{aligned}
$$

(3) 中用自然延拓作用在 $W_A$，其对 $X_*$ 的限制可由同一个低图计算。结论不依赖任何全阶稀疏绝对性猜想。

## 1　有界种子超幂的两个生成公式

先有

$$
                         M=L(X_A,t|\lambda).
$$

在 $M_A$ 内取双射 $u:\lambda\to W$。$\Pi_A(u)$ 也属于 $M_A$，可在右边模型作为单独一个参数使用。对每个 $i$，因 $\Pi_A(x_i)=x_{a_i}$，可从已知的 $x_{a_i}$ 判定

$$
             u(\xi)\in x_i\iff \Pi_A(u)(t(\xi))\in x_{a_i}.
$$

故整列 $\vec x$ 在右边，且 $G\subseteq M_A$，得到等式。沿 $b^A$ 取像即有 $\widetilde L_A=L(R_A,T|\lambda_*)$，用 (1) 及 $b^A(t)=T$。特别也得 $L(R_A,T)$ 的等式。

由 iterate 09 的复合式

$$
                       T^+D_0^A(z)=I_0(z)\quad(z\in X).
$$

故

$$
                   T^+[\widetilde R_A]\subseteq R_\omega,\qquad
                  [T^+[\widetilde R_A]]_W=R_\omega .              \tag{5}
$$

确实在 (1) 的一次有界求值上，$D_0^A(f)(y)$ 的像是 $I_0(f)(T(y))$，属于 $R_\omega$。反过来 (5) 的左边包含 $I_0[X]$，再加 $W$ 参数即可生成。在 $\widetilde L_A$ 内，$T$ 是由 $b^A$ 搬来的 I1 低图，故 (5) 给出 $R_\omega\in\widetilde L_A$。从 $R_\omega,T$ 可取每个成员对 $T$ 的逐点逆像。凡属于 $T^+[\widetilde R_A]$ 的都恢复原值。对于其余成员，也要确保逆像仍在 $\widetilde R_A$。这因为在 $\widetilde L_A$ 内，$R_\omega\subseteq\widetilde R_A$，逐个反读的子集都是该模型的 $W$ 子集。于是 $\widetilde R_A$ 恰好是所得逆像的全体，得 $\widetilde L_A=L(R_\omega,T)$。

最后选 $L_\omega$ 中的双射 $w:\lambda_*\to W$，其平坦码属于 $R_\omega\subseteq\widetilde R_A$。$T^+(w)$ 的码由 (5) 也在 $R_\omega$。用这两张实际的双射，

$$
                      T=T^+(w)\circ(T|\lambda_*)\circ w^{-1}.
$$

这证明了 (2)，并说明 $G[T|\lambda_*]=G[T]$，因为这两张双射也在 $G$。

## 2　有限前缀的反读

由 (1)、(5) 已有 (3) 从左向右。以下证明另一方向。给定 $z,z'=T^+(z)\in X_*$，取 $r$ 使两者都在 $I_r[X]$。对每个充分大的 $c\notin A$，写

$$
       S=A\cap c,\quad g=g_S,\qquad
       T=H_{<c}\circ H_{\ge c},
$$

左右两项分别为 $h_d$ 在遗漏位置 $d<c$ 的有限复合及在 $d\ge c$ 的逐点极限复合。由 iterate 09，整列 $h_d$ 编码属于 $W_A$，这些低图及任一尾的复合也都可在 $W_A$ 计算。尾部存在逐点最终值，因为 $\operatorname{crit}h_d$ 共尾趋向 $\lambda_*$。

令

$$
                        z_c=H_{\ge c}^+(z).
$$

则

$$
              z_c\in I_c[X],\qquad z_c\in\operatorname{ran}h_c^+.
$$

第一式用的是 $H_{<c}^+(z_c)=z'$。$H_{<c}$ 的码由有限个 $x_i$，$i<c$，构成，故在 $I_c[X]$ 里。因 $I_c[X]\prec X_*\prec W_A$，可把求唯一原像的检验送回 $I_c[X]$。第二式是从第一个尾因子直接得到，有无原像在 $W_A,X_*$ 对共同参数相同。

于是 $z_c$ 在 $g(x_c)^+$ 的值域内。令 $d$ 从 $c$ 开始往后变化，$J_i$ 对 $i\ge c$ 固定 $z_c$ 和 $g|W$，只需把 $x_c$ 连续重编号成 $x_d$。故

$$
                    z_c\in\operatorname{ran}g(x_d)^+
                                      \qquad(d\ge c).
$$

由 [54 §2](54-small-complete-seeds.md)，

$$
                       z_c\in R_S=[g[X_*]]_W.                    \tag{6}
$$

此处固定 $c$ 和 $g$ 后才让 $d$ 变化。在不同 $c$ 处使用的 $g$ 可以不同。

## 3　把尾复合本身放在值域中

在 $W_A$ 上解释 $g^+$，这里 $g$ 也表示其在 $W$ 上的低图。对于 $d\ge c$ 的遗漏位置，

$$
           h_d=g^+\big(g_{A\cap[c,d)}(x_d)\big).
$$

其原像逐个存在于 $X_*$。这些原像的**整列**在 $W_A$，因为可由已知的 $h_d$ 整列和低图 $g$ 统一反读。具体地，第 $d$ 项是 $\{v\in W:g(v)\in h_d\}$，逐坐标给出一个平坦码。该码的存在是 $X_*$ 上成立并能由 $X_*\prec W_A$ 搬运的一般闭包性质。这里不要求所有遗漏根 $x_d$ 的整列在 $W_A$。

所以 $h_d$ 的整个尾列就在 $g^+$ 的值域内。逐点最终复合是由该列在 $W_A$ 唯一定义的低图，故

$$
                          H_{\ge c}\in g^+[W_A].                 \tag{7}
$$

考虑在 $W_A$ 计算的 $[g^+[W_A]]_W$。它初等于 $W_A$，且与 $X_*$ 的交恰为 $R_S$。这是 [迭代 54](../iterations/54-hull-and-local-roots.md) 的有界求值论证和 [迭代 57 式 (3)](../iterations/57-i1-bounded-ultrapower.md) 的相对版本。具体地，对于任一固定公式，参数写成 $g^+(f_i)(y_i)$。在底集 $X_*$ 中用 $\lambda_*$ 选择给各个 $W$ 输入取该公式的见证函数，其码仍在 $X_*$。这项一阶的见证选择性质由 $X_*\prec W_A$ 传到 $W_A$，即可作 Tarski–Vaught 检验。交的计算只需把有一个有界求值表示的断言反映到 $X_*$。

由 (6)、(7)，上述初等子结构含 $H_{\ge c}$ 和 $z_c$，因此含其唯一原像 $z$。因 $z\in X_*$，就有 $z\in R_S$。这对所有充分晚的遗漏 $c$ 都成立，而 $A\cap c$ 共尾穷尽 $A$。用 iterate 58 的交公式即得 $z\in R_A$，完成 (3)。

## 4　生成全部扩张

在 $G[T]$ 内，用 (3) 恢复 $R_A$。由 iterate 58 式 (6)，$G[R_A]=M_A$。故 $D_0^A|V_\lambda$ 已知，且 $t$ 可由

$$
                     t=\{v\in V_\lambda:e(v)\in T\}
$$

恢复，这里 $t,T$ 使用同一平坦图约定。第 1 节遂给 $M\subseteq G[T]$，反向显然。再用 (2) 中的双射论证以及 $T|\lambda_*$ 为其值域的严格递增枚举，即得 (4)。

由 (2)，$\widetilde L_A$ 含 $L_A,L_\omega$ 两个在余无限情形下互不包含的内模型。由 55 式 (5)，它同时是 $L_A$ 的一个强迫扩张。本文未断言 $\widetilde L_A=L(W_A)$，也没有把 $T|\lambda_*$ 当作单个坐标的逐项序数投影。
