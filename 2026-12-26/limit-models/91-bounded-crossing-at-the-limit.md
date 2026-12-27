# 无界高度分组扩张还排斥有界种子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [90](90-crossing-at-the-limit.md) 的符号。本稿要求 $\delta_{\mathcal A}=\omega$。由 [89](89-approximating-the-limit.md)，$G[\vec p]$ 与 $R=P[\vec p]$ 都有

$$
           V_{\lambda_*}=W,\qquad V_{\lambda_*+1}=B .
$$

确实给定分组的高度 $d_i$ 非降无界，令 $c_i=d_i+i,\ A=\omega\setminus\{c_i:i<\omega\}$。这正是 89 的分组。$D_A$ 与 $M$ 在 $V_{\lambda+1}$ 一致，把这项陈述沿 89 的全扩张映射搬运即可。也可先用 [72 式 (2)](72-block-embeddings.md) 及 [74](74-intercalated-limit.md) 给出纯模型的计算。

对 $h<\omega,\ l\ge1$ 及 $u\in W$，在 $X_*$ 中记

$$
   u\in H_h^l\quad\Longleftrightarrow\quad
        \exists f:W\to W\ \exists d\in W_l\quad u=x_h^+(f)(d).
$$

函数用平坦码，按 [迭代 98](../iterations/98-bounded-crossing.md) 的记号书写。置

$$
     U_{\rm bd}(z)=\{h:\exists l\ge1\ \forall m\ge1\
                                          z\cap W_m\in H_h^l\}.
$$

种子高度界可以依赖 $h$，同一 $h$ 下各截段的表示函数和种子都允许不同。

**定理。** 对 $z\in B$，

$$
              z\in X_*\quad\Longleftrightarrow\quad
                             U_{\rm bd}(z)\ \text{无限}.          \tag{1}
$$

若 $z\in X_*$，则 $U_{\rm bd}(z)$ 余有限，实际可不用种子，因为 $z$ 属所有充分晚根的值域。下面证反向。

## 1　一次交错把所有截段送到同一个有界闭包

同 90，全部充分晚的检验

$$
                         E_i^s(z)=J_s(z)                          \tag{2}
$$

成立，其中取分组的每个因子位置 $i$ 和相应 $s=s_n$，以及每个未使用位置 $i$ 和 $s=i+1$。取充分晚的 $h\in U_{\rm bd}(z)$，再取覆盖它的一条 (2)，即 $i\le h<s$。固定相应的 $l$。

对每个 $u=z\cap W_m$，写 $u=I_r(b)$，其中 $r>s$，$b\in V_\lambda$。由 (2) 和 90 §1，有 $b\in E_i^s[V_\lambda]$。又

$$
              b\in B_{V_{\kappa_{r+l}}}(e_h^r),
                        \qquad e_h^r=E_h^r|V_\lambda,
$$

这是将 $u\in H_h^l$ 沿 $I_r$ 反射，用 $I_r(e_h^r)=x_h,\ I_r(\kappa_{r+l})=\lambda_l$。由 iterate 98 式 (4) 的截断交错结论，

$$
                  b\in B_{V_{\kappa_{r+l}}}(J_s^{\circ(r-s)}|V_\lambda).
$$

对非序数 $b$，用该稿 §3 的 $p_n$ 把它编成序数。取 $n$ 足够大，$p_n$ 在三图的值域内，则编码和解码均保持同一截断界。用 $I_s=I_r J_s^{\circ(r-s)}$ 送回去，得

$$
              u=I_s(F)(d),\qquad d\in W_l,\quad
                        F:V_\lambda\to V_\lambda,\ F\in M .       \tag{3}
$$

函数值若有越界可补空集。这里的 $s,l$ 对全部 $m$ 固定。不能直接将一列 $d\in W_l$ 当作 $W$ 的一个成员，因为 $M$ 可以添加这样的序列。

## 2　同一高度界迫使所有截段共用一个阶段

对每个 $u$ 单独选 (3) 的 $F$。用 $I_s$ 下一个双射 $\kappa_{s+l}\to V_{\kappa_{s+l}}$ 的像，把 $I_s(F)|W_l$ 改作定义域为 $\lambda_l$ 的函数 $f$。它在 $I_s$ 的值域内。故全部 $J_a,E_a^t$（$s\le a<t$）逐点固定这个参数 $f$。后者也可由 $E_a^t I_t=I_{t+1}E_a^t$ 及 $E_a^t J_s^{\circ(t-s)}=J_s^{\circ(t+1-s)}$ 得到。取

$$
                         \xi=\min\{\beta:f(\beta)=u\}<\lambda_l .
$$

对于上述下标的比较，$u$ 与 $\xi$ 对 $J_a,J_{a+1}$ 的相等检验以及 $E_a^t,J_t$ 的相等检验完全相同。因为可以由固定的 $f$ 从任一者唯一定义另一者。此处最小化只在给定的一个 $f$ 下进行，不要求各 $m$ 的 $F$ 一致。

现在取一个分组起点 $b_N>s$ 足够晚，使全部 (2) 的检验在它以后都成立，且此后每个输出以前都有本组内至少 $l+1$ 个因子位置。这由高度无界及非降得出，$b_N$ 与 $m$ 无关。若

$$
                  F(\xi)=\{a:J_a(\xi)\ne J_{a+1}(\xi)\}
$$

在 $b_N$ 以后非空，取其最大元 $j$。它不能是未使用位置。若在某组中，由 $j$ 是最大元，$J_{j+1}(\xi)=\xi$，故 $j$ 不能是因子位置，否则由相应 (2) 及 [65 式 (5)](65-noncrossing-partitions.md) 排除。于是 $j$ 为输出，且它之前同组的每个因子 $a$ 都属于 $j$ 所在分划块，亦由 65 式 (5)。这不可能，因为 [62](62-least-height.md) 或 [70 式 (2)](70-base-patterns.md) 对末块给出大小至多 $l+1$ 的上界，而这里加上 $j$ 本身已经有 $l+2$ 个位置。

所以各个 $u=z\cap W_m$ 的相邻移位支撑均包含于 $[0,b_N)$。由 [60 式 (1)](60-paired-supports.md)，全部 $u\in I_{b_N}[X]$。用 90 §1 的有界截段拼接，得到 $z\in I_{b_N}[X]\subseteq X_*$，证明 (1)。

## 3　两类交在新底集里都不增加元素

在 $R=P[\vec p]$ 中按 [迭代 57](../iterations/57-i1-bounded-ultrapower.md) 计算

$$
                    B_h^R=[x_h^+[B]]_W .
$$

这里 $x_h\in X_*\prec B$，所以每个 $x_h$ 在 $B$ 上仍按自然延拓给出 I1 低图。对任何无限 $S\subseteq\omega$，有

$$
  \bigcap_{h\in S}B_h^R
    =\bigcap_{h\in S}[x_h^+[X_*]]_W
    =R_S,\qquad
  \bigcap_{h\in S}x_h^+[B]
    =\bigcap_{h\in S}x_h^+[X_*]
    = I_0^S[X_S].
$$

这是外部逐个模型的交。若 $z=x_h^+(f)(d)$ 属于 $B_h^R$，取 $l\ge1$ 使 $d\in W_l$。取 $z\cap W_m$ 仍有一个用同一 $d$ 的表示，因为 $W_m=x_h(W_{m-1})$，只需先截断函数值。由 $X_*\prec B$，有这种截断表示的断言反映回 $X_*$，所以 $h\in U_{\rm bd}(z)$。故相交所得仅含 $X_*$ 的成员。在 $X_*$ 中可把两类原像检验都按初等性反映回去，剩下的等式即 [迭代 58](../iterations/58-exact-bounded-intersection.md) 以及原有的有限复合与共尾截断。后一式亦可对全部 $h\in S$ 从第零个位置起用 [迭代 46 §2](../iterations/46-pullback-bases.md)，沿 $I_0^S|V_\lambda$ 反读一个 $X_*$ 成员所得的原像就在 $M_S$ 里。

同理 (1) 给出 $X_*=\limsup_h B_h^R=\liminf_h B_h^R$，普通值域亦然。该稿中 $B_h^R$ 的每一项都在 $R$，没有假定这个序列在 $R$。
