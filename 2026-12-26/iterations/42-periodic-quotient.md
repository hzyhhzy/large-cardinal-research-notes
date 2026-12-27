# 周期子列的补位商及序数图的单坐标归属

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [38](38-quotient-homogeneity.md)、[39](39-sparse-hypothetical-lift.md)、[主 28](../main/28-finite-support.md)。设 $A=\{a_0<a_1<\cdots\}$ 是无限且最终周期的下标集，即存在正整数 $d,e$ 和 $j_0$ 使

$$
                         a_{j+e}=a_j+d\qquad(j\ge j_0).
                         \tag{1}
$$

令 $F_i$ 表示 $Q_A$ 中的原始生成元 $J_0^A$ 及其第 $i$ 次自应用移位，$h_i^A$ 为在 $Q_A$ 的单位置删除。$F_i$ 作用在 $M_A$ 时取 proper 延拓，保持 $X_*,k|\Theta$，因此也保持原始强迫。记 $A_m=\{a_j:j\ge m\}$。

## 1. 补位商仍能取同一个扩张

对任意 $i\ge j_0$，在 $Q_A$ 的稀疏系统中一次删去 $[i,i+e)$，记相应的混合映射为 $H_i$。它在 $M_A$ 上按 $F_i^{\circ e}$ 作用。记 $A'=A\setminus\{a_j:i\le j<i+e\}$，则

$$
                    H_i:Q_A\to Q_{A'},\qquad M_A=M_{A'}.
$$

按 [16](16-quotient-genericity.md)，$H_i(\mathbb R_A)$ 的定义仍然在整列中读**相同的位置 $A$**，但要求相符的给定保留列已变成 $\vec x_{A'}$。位置参数 $A$ 是实数，故不动。相符条件包括全部布尔投影检验，因为 $G$、原强迫和从整列读出指定子列的定义在映射下保持。

令 $E=\omega\setminus[a_i,a_i+d)$。由 (1)，

$$
                        (\vec x_E)_A=\vec x_{A'} .
$$

$\vec x_E$ 本身来自一套合法的原始迭代，即主 27 的余有限删除 $E$。这套迭代仍从 $M$ 出发，首次极限扩张底是 $G$。以该迭代为起点、保留位置仍取 $A$，其低、高子列恰为 $\vec x_{A'},\vec v_{A'}$。因此应用 16、38，$H_i(\mathbb R_A)$ 给出两组扩张

$$
                   M_A\subseteq M,\qquad Q_{A'}\subseteq D_{A'},
                   \tag{2}
$$

且两组都满足 38 的决定性结论。

对任一固定公式 $\varphi$，取 $S=X_A^m\times\Theta^n$。由 38 有

$$
             T=\{z\in S:M\models\varphi(z)\}\in M_A .
$$

则对每个 $i\ge j_0$，

$$
                          F_i^{\circ e}(T)=T.
                          \tag{3}
$$

确实在 $M_A$ 中对 $T$ 用顶元强迫定义，取像后由 (2) 在同一个 $M$ 中读出相同的真值。允许附加被 $F_i^{\circ e}$ 固定的参数。特别当 $A$ 是从头开始的等差数列时，可取 $e=1,j_0=0$。

式 (3) 只涉及 $M$ 真值限制到共同参数的表。其量词仍量化于 $M$，并未说这是 $M_A$ 自己的真值表。

## 2. 假设的全域提升

以下附加 39 的假设，$u\in N$ 是 $M$ 上的真见证，低图为 $F_0|V_\lambda$。取它的首次极限

$$
          P'=L(W_A),\quad G'=P'[k'],\quad
          v'_j\text{ 的低图为 }x_{a_j}.
$$

按 39，$u_j\in D_{A_j}$。从 $u_j$ 开始的塔仍以 $W_A$ 为首次极限底，首根为 $v'_j$。在 $D_{A_j}$ 中有这张真图，在 $Q_{A_j}$ 中已有 $x_{a_j}$ 和低图 $F_j|V_\lambda$。$W_A$ 可在扩张中由这个低图计算。由真提升唯一性和 38 的决定性，

$$
                      v'_j|\Theta\in Q_{A_j}\subseteq Q_A .
                      \tag{4}
$$

同理 $k'|\Theta\in Q_A$。对固定 $j$ 和 $i>\max(j,j_0)$，

$$
       H_i(v'_j|\Theta)=v'_j|\Theta,\qquad
       H_i(k'|\Theta)=k'|\Theta.
       \tag{5}
$$

为证明此式，先在 $Q_A$ 中用原来的补位商计算这些序数图。取像后，在 (2) 的 $D_{A'}$ 中，用 $H_i(F_0|V_\lambda)$ 对应的首次极限底和 $H_i(x_{a_j})=x_{a_j}$ 的真根计算。该首次极限底仍为 $W_A$，因为所取低图正是从 $u$ 的塔删去 $[i,i+e)$ 后的起始低码。这个事实只用 $F_l$ 与 $u_l$ 在 $V_\lambda$ 上相同，再用主 27 的余有限删除作用于 $u$ 的塔。两处的 $\Theta$ 相同。故在 $D_{A'}\subseteq D_A$ 中算出的图和原来图的低码、所作用的 $L_\Theta(W_A)$ 相同，按唯一性得到 (5)。对 $k'$ 而言，其低码也是同一个 $k|Y$。

## 3. 同一张图可在旧首次极限上读回

对每个 $j$，令 $r=\max(j+1,j_0)$。记 $A[j,r)=\{a_l:j\le l<r\}$。则

$$
       v'_j|\Theta\in O_{A[j,r)},\qquad
       k'|\Theta\in O_{A[0,j_0)} .
       \tag{6}
$$

尤其当 $j\ge j_0$ 时只需 $O_{\{a_j\}}$；若 $j_0=0$，则 $k'|\Theta\in G$。

证明时 (5) 实际允许 $i\ge j_0$ 且 $i>j$，对 $k'$ 只需 $i\ge j_0$。令 $H_r^*$ 表示在 $Q_A$ 中作主 28 的第 $r$ 位开始的混合首次极限。只沿 $r,r+e,r+2e,\dots$ 各阶段取子系统，仍为同一极限。每段映射为 $H_i$ 在当前阶段的限制，故 $z=v'_j|\Theta$ 作为集合被每段固定。因此

$$
                 z(\xi)=\eta\iff H_r^*(z)(s(\xi))=s(\eta),
                 \qquad \xi,\eta<\Theta .
                 \tag{7}
$$

这里按主 28 §2，用 $I^A_l(\xi)=s(\xi)$ 及 $I^A_l(\eta)=s(\eta)$ 对充分晚 $l$ 成立，且 $s|\Theta\in G$。由 (4) 及 [18 式 (2)](18-reducing-intersections.md) 在 $Q_A$ 中使用，$H_r^*(z)\in O_{A[j,r)}$。故可由 (7) 恢复 $z$。对 $k'$ 以 $r=j_0$ 使用同一论证。

对 $j\ge j_0$，有

$$
               v'_j\in D_{\{a_j\}},\qquad
               v_{a_j}[\Theta]\subseteq v'_j[\Theta].
               \tag{8}
$$

第一式是因为 $W_A$ 和低码在 $M$ 中，配合 (6) 由序数图恢复真根。第二式在两套首次极限上分别用 [36](36-stationary-indices.md)，由 $M[v'_j]\subseteq M[v_{a_j}]$ 得到相应的平稳块包含。两图在 $\lambda_*$ 下已由低码一致，尚未由 (8) 证明整个 $\Theta$ 上的反向包含。

## 4. 共同参数上的更高真值

若 $j_0=0$，则对于每个固定公式及任意固定有限元组长度 $m,n$，

$$
   \{(x,\xi)\in X_*^m\times\Theta^n:
                       P'\models\varphi(x,\xi)\}\in G .
                       \tag{9}
$$

同样可把 $P'$ 换成 $G'$。在 $Q_A$ 内先用商强迫和 $F_0|V_\lambda$ 得到这张表。用 (5) 的证明，所有 $H_i$ 都固定整张表，因为 $W_A$ 不变且 $X_*,\Theta$ 作为参数保持。再用 (7) 对 $X_*$ 和 $\Theta$ 的元组读回，$s|X_*,s|\Theta$ 在 $G$。故 (9) 成立。若把 $\Theta$ 下的序数元组限制在某个固定 $\gamma<\Theta$ 以下，所得表可由 $X_*$ 的子集编码，故已在 $P$ 中。

这里没有比较两种真值表是否相同。特别 (6)、(8) 只说高图限制可以从原塔的单个坐标读回，未把 $W_A$ 误作 $X_*$，也未从这些归属推出两张根相等。
