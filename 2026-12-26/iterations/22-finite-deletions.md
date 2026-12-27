# 任意有限删项复合的首次极限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [05](05-sparse-iteration.md)、[21](21-block-powers.md) 和 [27](../main/27-expanded-sparse.md)。对非空有限 $F=\{a_0<\dots<a_{m-1}\}\subseteq\omega$，记 $d=a_0$，$f$ 为 $\omega\setminus F$ 的递增枚举，置

$$
        K=J_{a_{m-1}}\circ\cdots\circ J_{a_0}.
$$

取在 $H$ 上不改变图的适当化。$K$ 在 $H$ 上是 $\Pi_f$。以下复合、应用、直极限比较均只需在 $H$ 或 $H_*$ 上。写 $J_{p,q}=J_{q-1}\circ\cdots\circ J_p$。若 $E$ 为任意有限集，令 $U_E$ 是与上式相同顺序删掉 $E$ 的复合。对于 $h\ge 0$，$E+h$ 表示逐项加 $h$。

**结论。** $N^K=N_d$，$P^K=P$，$I_0^K=I_d$，$G^K=G$，并且

$$
             k^K=k_{a_{m-1}-d}\circ\cdots\circ k_{a_0-d}.
             \tag{1}
$$

这里 $k_b$ 是从 $k$ 开始以应用平方所得的第 $b$ 项。再令 $L_n=f^{\circ n}[[d,\omega)]$，对任意足够大的 $R$ 有

$$
  N_n^K=D_{L_n},\qquad I_n^K=g_{L_n\cap R}\circ I_R .
  \tag{2}
$$

此处 $g_S$ 是按较小下标在左的顺序复合 $v_i$。故连续分块只是一个特殊情形。下文第 2 节的交错是关键，不能把各有限阶段比较映射的临界点直接当作极限比较的临界点。

## 1. 有限缺口的正规形

对 $i\ge d$，$f(i)>i$，且 $i$ 充分大时 $f(i)=i+m$。故

$$
     \ell(i)=\lim_{n\to\omega}(f^{\circ n}(i)-mn)
$$

为整数，$\ell$ 严格递增且最终为恒等。因 $f^{\circ n}(d)$ 最终越过 $F$，各 $i\ge d$ 的稳定可取统一的阶段。记 $q=\ell(d)$，$t_n=mn+q$，

$$
  T=\omega\setminus\{\ell(i)-q:i\ge d\},\qquad r=|T|=d-q.
$$

$T$ 有限且 $0\notin T$。此时对充分大的 $n$，

$$
         L_n=[t_n,\infty)\setminus(T+t_n),\quad
         A_n=U_{T+t_n},\quad
         K^{\circ n}=A_n\circ J_{d,t_n}.
         \tag{3}
$$

末式用递增枚举的复合律，先删连续初段 $[d,t_n)$，再在绝对位置 $T+t_n$ 删项。

写 $K^{[t]}=U_{(F-d)+t}$。因为 $J_{d,t}\cdot J_j=J_{t+j-d}$ 对 $j\ge d$ 成立，故

$$
    K_n=K^{\circ n}\cdot K=A_n\cdot K^{[t_n]} .
    \tag{4}
$$

这里 $K_n$ 是在第 $n$ 阶段作应用平方产生的单步映射。由 (3)、(4) 及递增枚举复合，

$$
              K_n\circ A_n=A_{n+1}\circ J_{t_n,t_{n+1}} .
$$

可直接看枚举，左边为 $A_n\circ K^{[t_n]}$，只在 $t_n$ 以上活动，接在 $J_{d,t_n}$ 之后给 (3) 的下一项，和右边一样。两张枚举都固定 $t_n$ 以下，故相同。

## 2. 交错

取固定的大整数 $p$，使 (3) 对 $n=p$ 成立且 $pm-r>\max(T\cup\{0\})$。对充分大 $n$，令

$$
   R=t_{n+p}=t_n+pm,\quad A'_n=U_{T+(R-r)},\quad
   C_n=A_n\cdot J_{t_n,R-r}.
$$

有两条因式分解

$$
   C_n\circ A_n=J_{t_n,R},\qquad
   K_n^{\circ p}= A_{n+p}\circ C_n .
   \tag{5}
$$

第一式左边是 $A_n\circ J_{t_n,R-r}$，先删 $pm-r$ 个连续位置，再删 $r$ 项。由于 $T$ 的位置全在 $pm-r$ 以下，合起来恰删 $[t_n,R)$。

第二式用 (3) 对 $p$ 的结论平移到 $t_n$，得 $(K^{[t_n]})^{\circ p}=A'_n\circ J_{t_n,R-r}$。再用 (4) 和应用保持复合。因为 $A_n$ 用的 $r$ 个下标都严格低于 $A'_n$ 的所有下标，逐次应用每步把高下标加一，故 $A_n\cdot A'_n=A_{n+p}$。这就给出第二式。

沿指标 $n,n+p,n+2p,\ldots$，第一套系统的相邻箭头为 $J_{t_n,t_{n+p}}$，第二套为 $K_n^{\circ p}$。将 $A_n$ 和 $C_n$ 交替排列，(5) 表明这两套系统都是同一个交错系统的共尾子系统。因此传递坍缩相同，并有

$$
                I_n^K\circ A_n=I_{t_n}.
$$

结合 (3) 得 $I_0^K=I_d$，故 $X_*^K=X_*$，$P^K=P$。从低图计算即得 (1)。$k^K$ 含 $k$ 因子，且全部因子在 $G$ 中，按 [15 §1](15-finite-lifts-and-forcing.md) 由共同固定点反读各因子，得 $G^K=G$。同理原始 $N^K=N_d$。

## 3. 每个阶段的比较

对每个 $n$，包括 (3) 尚未成立的早期阶段，取 [27](../main/27-expanded-sparse.md) 对应于 $f^{\circ n}$ 的扩展删项映射。它把 $J_d$ 及 $K$ 送到相应的应用像。后者为 $K_n$。前者连同序列表示表明 $N_d$ 的像模型为 $D_{L_n}$。因 $N_d=N^K$ 可由 $K$ 单独生成，就有 $N_n^K=D_{L_n}$。

将第 2 节的 $I_0^K=I_d$ 一起搬运得到 $I_n^K$ 的表达式。具体地先在原模型用 [26 §2](../main/26-independent-roots.md) 写

$$
                 I_d=g_{[d,b)}\circ I_b .
$$

取 $b$ 充分大，使 $f^{\circ n}$ 在 $b$ 以后仅作平移，并令 $R=f^{\circ n}(b)$。$J_b$ 的像是 $J_R$，因为每个有限删除位置均低于 $R$。像模型内部对这两种见证所作的第一段迭代在 $H$ 上都可用集合系统检查，故计算与外部一致。于是右侧变为 $g_{L_n\cap R}\circ I_R$，得到 (2)。

特别对 $F=\{0,2\}$ 有 $K=J_0\circ J_1$，$t_n=2n-1$，$T=\{1\}$。对 $n\ge 1$，

$$
       I_n^K=v_{2n-1}\circ I_{2n+1},\qquad
       L_n=\{2n-1\}\cup[2n+1,\infty).
$$

相应缺口 $\kappa_{2n}$ 的极限像为 $v_{2n-1}(\kappa_{2n})$。这些像严格递增到 $k(\lambda)$，见下一稿的字典序计算。它们形成的整条序列属于 $M$，在 $G$ 中则被 $k(\lambda)$ 的正则性排除。
