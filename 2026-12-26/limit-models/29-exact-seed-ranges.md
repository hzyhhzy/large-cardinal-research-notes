# 第二套泛型的每个种子究竟漏掉什么

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [26](26-different-grounds.md)、[27](27-incomparable-grounds.md)、[28](28-subbase-antichain.md) 的
$p=(J_1\cdot J)\circ J,\ p_n=p^{\circ n}\cdot p,\ t_n=p^{\circ n}\cdot J$，以及
$a_n=p^{\circ n}\cdot (J_1\cdot J)$，所以 $p_n=a_n\circ t_n$。
设

$$
 b_n=F(e_{n+1}(p_n|V_\lambda)),\qquad
 b_n^A=\Pi_A(b_n),\qquad A=\{a(0)<a(1)<\cdots\}\subseteq\omega.
$$

这里 $a(j)$ 是下标，和纯项 $a_n$ 分开。$b_n$ 属于 $B_p$ 且 $F$ 在这个底集上恒等。它是从 $p$ 迭代得到的第 $n$ 个低种子。以下所有自然延拓的定义域均取完整的旧底集 $X_*$。

**逐项结论。** 对任意 $i,n<\omega$ 有

$$
\begin{aligned}
 d_i\notin\operatorname{ran}((b_n^A)^+)
     &\iff i\in\{a(0),a(1),\ldots,a(2n+2)\},\\
 x_i\in\operatorname{ran}((b_n^A)^+)
     &\iff i<a(0)\ \text{或}\ i=a(2h)\quad(1\le h\le n).
\end{aligned}                                                     \tag{1}
$$

特别 $b_n$ 无一在
$\{b:x_0\in\operatorname{ran}(b^+)\}$ 中。这是在 $G$ 侧由 $\ell=\widehat I_0(p)$ 的细性给出的大集。相同结论对 $b_n^A$ 及 $d_{a(0)}$ 成立。各个 $d_i$ 对值域的检验还可从一个种子和 $\vec x$ 恢复所用的全部 $2n+3$ 个下标。

## 1　一个右因子分解

置 $s=2n+3$，$t=t_{n+1}$，$r=t\cdot p_n$，$R=J^{\circ s}\cdot p$。
由 [25 式 (3)](25-iterated-comparison.md) 和 $t\cdot t=J_s$，

$$
                   b_n=I_s(r|V_\lambda),\qquad
                    \ell|W=I_s(R|V_\lambda).
$$

第一式用 $U^{\circ(n+1)}(\widehat I_0)$ 从 $t$ 出发的第一步为 $t$，余下迭代为 $I_s$。第二式用 $I_0=I_s\circ J^{\circ s}$。

用 $p^{\circ(n+1)}\circ J=J^{\circ s}$，有

$$
 \begin{aligned}
      J^{\circ s}
         &=t\circ p^{\circ(n+1)}
           =t\circ p_n\circ p^{\circ n}
           =r\circ t\circ p^{\circ n},\\
      r\circ J^{\circ s}
         &=t\circ p_n\circ p^{\circ(n+1)}
           =J^{\circ s}\circ p=R\circ J^{\circ s},\\
      r\cdot r&=t\cdot p_{n+1}=R .
 \end{aligned}                                                     \tag{2}
$$

故 $g_{[0,s)}=I_s(J^{\circ s}|V_\lambda)$ 在 $W$ 上以 $b_n$ 为最外因子。前者的公式由 $E_0^s\circ\cdots\circ E_{s-1}^s=J^{\circ s}$ 对 $s$ 归纳得到。

按 28 §2 取

$$
      l=a(2n+2)+1,\qquad
      D=[0,l)\setminus\{a(0),\ldots,a(2n+2)\},
$$

用降序普通复合 $J_D$ 依次跳项。令 $r'=J_D\cdot r,\ R'=J_D\cdot R$，空复合时忽略应用。则

$$
 b_n^A=I_l(r'|V_\lambda),\qquad R'=J^{\circ l}\cdot p,\qquad
                     J_D\circ J^{\circ s}=J^{\circ l}.             \tag{3}
$$

最后一式由第 $j$ 个遗漏下标从零起算不超过 $s+j$ 得到。第一式的理由是 $I_s(E_j^s)=x_j$，这里省去低图限制。给出 $E_0^s,\ldots,E_{s-1}^s$，可从最后一项 $J_{s-1}$ 起，依次解
$E_j^s=(J_{s-1}\circ\cdots\circ J_{j+1})\cdot J_j$。
因自然延拓单射，解唯一。故 $I_s(r)$ 只依赖 $\langle x_j:j<s\rangle$，而稀疏映射与有限跳项在这段上相同，证明 (3)。

由 (2)、(3)，$J^{\circ l}=r'\circ J_D\circ t\circ p^{\circ n}$。于是

$$
  \bigcap_{j<l}\operatorname{ran}(x_j^+)
       =\operatorname{ran}(g_{[0,l)}^+)
       \subseteq\operatorname{ran}((b_n^A)^+).                    \tag{4}
$$

故 $d_i$ 在右侧对所有 $i\ge l$ 成立。另有 $K_n^A\subseteq\operatorname{ran}((b_n^A)^+)$，因为 [25](25-iterated-comparison.md) 的相邻极限图满足 $B_n=b_n^+\circ B_{n+1}$ 于 $X$ 上，再作稀疏提升。故 $d_i$ 在右侧对 $i\notin A$ 成立，且 (1) 第二行右推左由 28 证明中给出的 $K_h^A$ 归属成立。

## 2　分离全部遗漏的 $d_i$

沿用 [27 §4](27-incomparable-grounds.md) 的线性模型及基向量，本节将第 $j$ 个基向量改记为 $e_j$。纯项 $q$ 的坐标泛函记 $n_q$，$Q_i=e_i-\sum_{h<i}e_h$。令
$v=t\cdot a_n$，这是 $r$ 的最外纯因子。由 $t=a_n\cdot J_{2n+1}$ 及 [26 式 (5)](26-different-grounds.md)，

$$
    n_v=n_{a_n}B_t=\tfrac12(n_{a_n}+n_t),\qquad
    n_{a_n}=n_{J_1\cdot J}B_p^n,\qquad n_t=n_J B_p^{n+1}.          \tag{5}
$$

特别 $n_v$ 在各基向量上非负，在 $e_0$ 及所有 $e_{2h+1}$（$0\le h\le n$）上严格正，在 $e_j$（$j\ge s-1$）上为零。这里用 $n_{J_1\cdot J}(e_0)=n_{J_1\cdot J}(e_1)=1/2$，其余为零。

还对每个 $j<s$ 有 $n_v(Q_j)\ne0$。事实上 $n_t(Q_j)$ 在 $j=0$ 或奇数时正，在正偶数时负，见 27 式 (8)。$n_{a_n}(Q_j)$ 也有相同弱符号，因为 $B_p Q_1=e_0/2,\ B_p Q_2=-e_0,\ B_pQ_j=Q_{j-2}$ 对 $j\ge3$ 成立，且 $n_{J_1\cdot J}(Q_1)=0,\ n_{J_1\cdot J}(Q_j)=-1$ 对 $j\ge2$ 成立。

令 $v'=J_D\cdot v$。按 28 式 (7) 的同一计算，

$$
    n_{v'}(Q_{a(j)})\ne0 \quad(j<s),\qquad
    n_{v'}(e_h)=0\quad(h\ge l).                                   \tag{6}
$$

又 $n_{v'}(e_i)>0$ 对 $i=a(0)$、$i=a(2h+1)$（$0\le h\le n$）以及 $a(0)<i<l,\ i\notin A$ 成立。最后一类用 28 式 (8) 的非负性计算。

记复合项 $w$ 对纯项向量的仿射作用为 $\Phi_w$，线性部分为 $L_w$。由于 $v'$ 是 $r'$ 的最外因子，$n_{v'}L_{r'}=0$。而 $R'=J^{\circ l}\cdot p$ 的两个纯因子在前 $l$ 个坐标的线性部分都等于两倍恒等，并保留由 $e_h,\ h\ge l$ 张成的尾空间。故

$$
       n_{v'}L_{R'}=4n_{v'}.
$$

由 $r'\circ J^{\circ l}=R'\circ J^{\circ l}$，
$\Phi_{r'}(Q_l)=\Phi_{R'}(Q_l)$，这里应用于 $J$ 即得。

若 $d_i\in\operatorname{ran}((b_n^A)^+)$，因 $r'\cdot r'=R'$，两个图在 $d_i$ 上相同。在 $i<l$ 时拉回得到 $r'\cdot C_i^l=R'\cdot C_i^l$。由 [Laver 的自由性](https://arxiv.org/pdf/math/9204204#page=1)，有 $\Phi_{r'}(P_{C_i^l})=\Phi_{R'}(P_{C_i^l})$。减去 $Q_l$ 处的等式并取 $n_{v'}$，得

$$
       0=4 n_{v'}(P_{C_i^l}-Q_l)=2^{l+2}n_{v'}(Q_i).
$$

结合 (6)，排除每个 $i=a(j)$，$j<s$。这就证明 (1) 第一行。

## 3　其余 $x_i$

若 $i<l$ 且 $x_i$ 在值域，用 $E_i^l$ 替换上面的 $C_i^l$ 同样得到 $n_{v'}(e_i)=0$。由 (6) 后列出的正值，未处理的排除情形只剩 $i\ge a(2n+2)$。

注意 $b_n$ 的临界点为 $p^{\circ n}(\kappa_0)$，其像为 $\lambda$。这是由 $p$ 迭代的种子定义及 $F$ 固定相关序数，也可由 $t_{n+1}(p^{\circ(n+1)}(\kappa_0))=\kappa_s$ 直接计算。又 $p^{\circ n}(\kappa_0)<p^{\circ n}(\kappa_1)=\kappa_{2n+1}$。因此 $b_n^A$ 的临界点小于 $\kappa_{a(2n+1)}$，其像为 $\lambda$。所有 $i\ge a(2n+1)$ 都有 $\kappa_i$ 不在其值域。若 $x_i$ 在自然延拓的值域，则其可定义临界点 $\kappa_i$ 也在值域，矛盾。这里自然延拓的初等性可用有限项经 $I_l$ 的表示。故得 (1) 第二行。
