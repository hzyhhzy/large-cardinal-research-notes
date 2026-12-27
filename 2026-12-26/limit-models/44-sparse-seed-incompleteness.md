# 稀疏生成元的种子超滤子在大模型中必失可数完备性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [15](15-sparse-ultrafilters.md)、[43](43-sparse-approximation.md)、[迭代 40](../iterations/40-incomparable-low-bases.md) 及 [迭代 44](../iterations/44-pointwise-limit.md)。令 $A=\{a_0<a_1<\cdots\}$ 无限、余无限。$F=J_0^A$ 是 $Q_A=M_A[F]$ 中的稀疏生成元，$a=F|V_\lambda$，$X_A=V_{\lambda+1}^{M_A}$。考虑

$$
          \mu_F=\{D\in\mathcal P^{M_A}(X_A):a\in F(D)\}.
$$

对 $M_A$ 中的列它可数完备。以下**不假设** $F$ 的低图有全 $H$ 真提升。

## 1　空交

记 $D_m:X_A\to X_*$ 为 [迭代 09](../iterations/09-first-limit-enlargement.md) 的映射在 $X_A$ 上的限制。于是

$$
               F(D_0)=D_1,\qquad D_1(a)=x_{a_0}.
$$

对每个 $i<\omega$ 定义

$$
              E_i=\{b\in X_A:D_0(b)\notin
                             \operatorname{ran}(x_i^+|X_*)\}.
$$

每个 $E_i$ 在 $M_A$，因为每个 $x_i\in X_*$，$X_*,D_0\in M_A$。整列在 $M$。对充分晚的 $i\notin A$ 有

$$
                        E_i\in\mu_F.                             \tag{1}
$$

事实上 $F(X_*)=X_*$，故 (1) 等价于

$$
          x_{a_0}\notin\operatorname{ran}(F(x_i)^+|X_*).
$$

若在值域中，因 $F(x_i)$ 为低图平方根，就有

$$
                          F(x_i)^+(x_{a_0})=k(x_{a_0}).
$$

[迭代 40 §§3–4](../iterations/40-incomparable-low-bases.md) 的有限项检验对 $n=1$、被检验点 $x_{a_0}$ 恰排除此式。若只需无穷多个 $i$，也可用该稿的 $x_{a_0}\notin B_1$ 及 [迭代 44 式 (3)](../iterations/44-pointwise-limit.md) 的尾判据。后者所取的值域更大，故也可用于这里。

另一方面每个 $b\in X_A$ 的 $D_0(b)$ 都在 $X_*$，故在所有充分晚的 $x_i^+|X_*$ 的值域中。这是 [迭代 03](../iterations/03-prikry-presentation.md) 的阶段表示。因此

$$
              \bigcap_{i\notin A,\ i\ge n} E_i=\varnothing
                                  \qquad(n<\omega).               \tag{2}
$$

(1)–(2) 直接给出 $M$ 中的空交见证。特别在 [43 §4](43-sparse-approximation.md) 的延拓判据中，此处连必要条件也不满足。

## 2　所有低于 $\Theta$ 的序数投影都仍可数完备

给 $p:X_A\to\delta$ 属 $M_A$，$0<\delta<\Theta$。则

$$
                  p_*\mu_F\in M_A
$$

且该投影有唯一的 $M$ 内可数完备延拓。事实上它在 $Q_A$ 中是 $\mathcal P^{M_A}(\delta)$ 的子集，而这个幂集在 $M_A$ 中是 $X_A$ 的满射像。由 [主 27](../main/27-expanded-sparse.md) 搬运有界编码及 $M_A,Q_A$ 的低秩一致性，得上述归属。可数完备性在 $M_A$ 内成立，故用 15 即得。

因此任何单个这样的序数投影都不能见证 (2) 的失完备性。特别没有一个旧函数 $p$ 和 $M$ 内一列旧序数集 $C_i\in p_*\mu_F$，使 $p^{-1}(C_i)\subseteq E_i$ 对无穷多个遗漏位成立。

## 3　全域提升若存在时的种子位置

设 $u\in N$ 是原始 $H$ 上的真见证且 $u|V_\lambda=a$。在 $M$ 上采用 proper 延拓。则

$$
                         a\notin u(X_A).                         \tag{3}
$$

此处不从 (2) 直接推出 (3)，因为不能假定 $u$ 和 $F$ 对旧集合参数取同一集合值。

在 $M$ 中，$X_*$ 可由 $X_A,a$ 计算为从低图 $a$ 作自应用移位、底集限为 $X_A$ 的首次极限。$u(a)=F(a)$ 是下一移位的低图。若 $a\in u(X_A)$，则在取像后的首次极限中，第零阶段映射作用于 $a$ 会得到 $D_1(a)=x_{a_0}$。这是因为第零阶段在低秩上的映射只依赖新的起始低图，正扩张在共同参数上相同。于是 $x_{a_0}\in u(X_*)$。

但 $u(X_*)$ 正是 iterate 40 的 $B_1$。这是把 $X_*$ 用原始阶段映射和**完整** $X$ 在低图里解释后取像。由该稿式 (1)，$x_{a_0}\notin B_1$，矛盾。故 (3) 成立。实际上同样证明

$$
        u(X_A)=\{b\in X:D_1^{\rm full}(b)\in B_1\},
$$

其中 $D_1^{\rm full}$ 把同一阶段映射正扩张到全部 $X$。在原来的 $M$ 中，$b\in X_A$ 等价于 $D_0^{\rm full}(b)\in X_*$，见 iterate 09 §1。对此等价取 $u$ 像即得该公式。

所以即使 [40](40-lifting-from-absoluteness.md) 的条件满足，所得原始种子超滤子也集中在 $X\setminus X_A$，与第 1 节相容。本稿没有由失完备性排除全域提升。
