# 保持两个首次极限参数并不保证包含旧基底

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取原始见证 $J$，点号为应用，令

$$
          z=J_1\cdot J,\qquad p=z\circ J ,
               \qquad p_n=p^{\circ n}\cdot p .                   \tag{1}
$$

在 $H=L_\theta(X)$ 上作这些计算，大模型上的见证按需要适当化。用 $G_p$ 表示从 $p$ 作首次极限所得扩张基底。

**定理。** $p$ 满足

$$
     p(X_*)=X_*,\qquad p(k|\theta)=k|\theta,\qquad
     \operatorname{crit}(p)=\kappa_0,\qquad M[p]=N ,
$$

但 $p_n(x_0)\ne x_0$ 对所有 $n<\omega$ 成立。因此

$$
                           x_0\in G\setminus G_p .
$$

这里甚至保留了起点扩张模型。该结论纠正了一个可能的包含猜想，[21](21-second-ground.md) 仅在已知包含时使用。它与 [主稿 35](../main/35-no-sparse-lifts.md) 兼容，因为 $p$ 生成 $N$。

## 1　将最终固定化为有限项等式

每个由 $J$ 的应用和普通复合得到的有限项 $w$ 都在 $N$ 中给出真见证。用 [主稿 32 §1](../main/32-linear-support.md) 的长度 $d(w)$，对足够大的 $s$ 有

$$
        w\circ J^{\circ s}=J^{\circ(s+d(w))},
                      \qquad w\cdot J_s=J_{s+d(w)}.              \tag{2}
$$

第一式在 $V_\lambda$ 上由项归纳得到，在 $H$ 上用低图唯一性。第二式来自对 $J$ 作应用。由 [主稿 25](../main/25-mixed-ultrapowers.md) 的混合提升，$N$ 内从 $J_s$ 得到的扩张首次极限参数被送到从 $J_{s+d(w)}$ 得到的同一组参数。故每个这样的 $w$ 保 $X_*,k|\theta$，且对 $b\in H$ 有

$$
                  w(I_s(b))=I_{s+d(w)}(w(b)).                   \tag{3}
$$

这里使用内部迭代在相应有限模型中的一致性。由 $I_0=I_s\circ J^{\circ s}$ 及 (2)、(3)，$w$ 逐点固定 $I_0[H]$，也可直接用 [24 式 (9)](24-finite-factorization.md)。

特别 $p$ 的临界点为 $\kappa_0$。$J$ 的不动点在 $\theta$ 以下恰是 $I_0[\theta]$，故全由 $p$ 固定。反之若 $p(\alpha)=\alpha$，由 $p=z\circ J$ 及序数不减性得 $J(\alpha)=\alpha$。于是两见证在 $\theta$ 下的序数不动点相同，在 $M[p]$ 中由此无界集和原 $J$ 的低码恢复 $J|H$，得 $M[p]=N$。

假设某个 $w$ 固定 $x_0=I_1(J|V_\lambda)$。则 $w$ 逐点固定 $I_1[V_\lambda]$。事实上给 $b\in V_\lambda$，用适当超幂取 $f:X\to V_\lambda$ 使 $b=J(f)(J|V_\lambda)$。代表函数可由 $X$ 子集编码，属于 $H$。故

$$
                     I_1(b)=I_0(f)(x_0)
$$

被固定。对足够大的 $s\ge1$，在 $V_\lambda$ 上 $I_1=I_s\circ J_1^{\circ(s-1)}$。应用 (3)，两边取 $I_{s+d(w)}$ 的唯一原像，得

$$
                     w\circ J_1^{\circ(s-1)}
                          =J_1^{\circ(s+d(w)-1)}
                            \quad\text{在 }V_\lambda .            \tag{4}
$$

## 2　线性模型的一个坐标

用 [主稿 32 §§3–4](../main/32-linear-support.md) 的有理向量空间，基为 $b_i$，每个纯应用项 $a$ 对应 $P_a,L_a,n_a$。记 $B_a$ 为 $L_a$ 在其值域上的逆，并令 $B_a P_a=0$。定义确定，因为

$$
             V=\mathbb Q P_a\oplus L_a[V],\qquad
             v=n_a(v)P_a+L_a B_a(v).
$$

普通复合 $a\circ b$ 的线性算子按 $L_a L_b$ 相乘，逆算子记作 $B_b B_a$。由该稿式 (5)、(6) 有

$$
 \begin{split}
   n_{a\cdot b}&=n_b B_a,\\
   B_{a\cdot b}(v)
       &=\tfrac12\bigl(n_a(v)+n_{a\cdot b}(v)\bigr)P_a
                                      +L_a B_b B_a(v).            \tag{5}
 \end{split}
$$

第二式可直接在 $P_{a\cdot b}=-P_a+L_aP_b$、$P_a$ 和 $L_aL_b[V]$ 上核对。

在此模型中 $J$ 为 $P_J=b_0$ 和单侧右移 $L_J$，$B_J$ 为相应左移。又 $J_1=J\cdot J$，故

$$
 \begin{gathered}
      P_{J_1}=b_1-b_0,\quad L_{J_1}b_0=2b_0,\quad
      n_{J_1}(b_0)=0,\quad B_{J_1}b_0=b_0/2,\\
      n_z(b_0)=1/2,\qquad B_z b_0=(b_1-b_0)/4,\qquad
                         B_p b_0=B_J B_z b_0=b_0/4.               \tag{6}
 \end{gathered}
$$

由 (1) 及应用对普通复合的作用，$p_n$ 的最外纯因子为

$$
                         a_n=p^{\circ n}\cdot z .
$$

反复用 (5)，得

$$
                         n_{a_n}(b_0)=n_z(B_p^n b_0)
                                            =1/(2\cdot4^n).      \tag{7}
$$

因此 $b_0\notin\operatorname{ran} L_{p_n}$，因为该值域包含于
$\operatorname{ran}L_{a_n}=\ker n_{a_n}$。

## 3　矛盾及位置

两个等长的普通复合在 $V_\lambda$ 上相同，必给出相同的线性算子。这里所需的只是 [主稿 32 §3](../main/32-linear-support.md) 由纯应用自由性得到的必要条件。具体地，将两边分别应用于 $J_m$，展开为纯项。由 [Laver 自由性](https://arxiv.org/pdf/math/9204204#page=1)，在该左分配模型中对每个 $m$ 得到相同的 $P$ 向量。两复合在向量上的仿射作用的线性部分各为相应 $L$ 的乘积。相邻 $m$ 作差给出两线性部分在 $2b_m-b_{m+1}$ 上一致。每个纯项的算子在充分晚的基向量上都等于一步右移，故由等长及逆向归纳得到线性部分处处一致。

若 $p_n(x_0)=x_0$，在 (4) 取 $w=p_n$，其长度为 $2$，得到

$$
                         L_{p_n}L_{J_1}^{s-1}=L_{J_1}^{s+1}.
$$

用于 $b_0$，由 (6) 右侧等于 $2^{s+1}b_0$，与 (7) 矛盾。因此没有任何 $p_n$ 固定 $x_0$。由 [Schlutzenberg 引理 6.4](https://arxiv.org/pdf/2006.01077#page=32) 得 $x_0\notin G_p$。

这还说明 $p_n\notin N_1$ 对每个 $n$ 成立。否则把 [24 式 (9)](24-finite-factorization.md) 用于以 $J_1$ 为原见证的 $N_1$，便会逐点固定 $I_1[X]$ 中的 $x_0$。另一路检验是 [iterations 30](../iterations/30-deleting-a-coordinate.md) 取 $r=1$，因为 $H_1(N_1)=G$，而 (7) 排除 $a_n=J\cdot t$。

按 [25](25-iterated-comparison.md)，两个首次极限在 $V_{\lambda+n}$ 对每个有限 $n$ 一致，且 $W\in G_p$。又 $p,J$ 的不动点集相同，故 $e|\theta=I_0|\theta$，特别 $\delta=\lambda_*$。差别确实发生在新的基底上，不能从起点或首次极限高度辨认。本稿未断言反向包含。
