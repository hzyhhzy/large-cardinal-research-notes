# 补位商中保持保留位的有限改动

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

固定无限 $A=\{a_0<a_1<\cdots\}$，沿用 [16](16-quotient-genericity.md)。这里加强商强迫的泛型结论。用到 [03](03-prikry-presentation.md)、[04](04-intermediate-models.md) 及 [主 27](../main/27-expanded-sparse.md)。原始 Prikry 强迫本身的类似性质可直接由 04 §1 得到。

**命题。** 对任意 $p\in\mathbb R_A$，有一条合法序列 $\vec y$ 通过 $p$，满足

$$
       y_i=x_i\quad(i\in A),\qquad
       y_j=x_j\quad(j\text{ 充分大}).
       \tag{1}
$$

它给出经过 $p$ 的同一个商泛型滤子 $H'$，使

$$
       M_A[H']=M,\qquad Q_A[H']=D_A .
       \tag{2}
$$

因而在 $M_A$ 或 $Q_A$ 中，顶元决定每个只含基模型参数的强迫语句。这里的结论只说决定性，无需构造偏序自同构。

## 1. 在指定下标处接回原序列

写 $p=(s,B)$。用 04 §4 统一作 $B_0=B,\ B_{i+1}=B_i',\ B_\infty=\bigcap_i B_i\in U$。取足够长的存活延长 $(t,B)$，使所有 $x_j$ 在 $j\ge |t|$ 时已在 $B_\infty$ 内。此处用 03 的尾判据和 16 §1 的任意长存活延长。延长条件若缩小尾集，可再把尾集换回 $B$。

取充分大的 $N>|t|$，使 $t,\langle B_j:j<\omega\rangle$ 及有关的整个有序结构 $(Z,\prec)$ 均在扩展迭代 $\widehat I_N:M[J_N]\to G$ 的值域 $W$ 内。注意

$$
   x_j\in W\quad(j<N),\qquad
   W\cap X_*=I_N[X],\qquad
   (\forall z\in Z\cap W)(\forall h\ge N)\quad z\prec x_h.
   \tag{3}
$$

第一条是有限迭代关系，第二条因 $\widehat I_N$ 把 $X$ 送到 $X_*$ 且在 $M$ 上等于 $I_N$。若 $z\in Z\cap W$，则 $\operatorname{crit}(z)\in W\cap\lambda=\kappa_N$，因为 $I_N(\kappa_N)=\lambda$。又 $I_N[X]\subseteq I_h[X]\subseteq\operatorname{ran}x_h^+$，故第三条成立。

从 $N-1$ 到 $|t|$ 逐一向左补位。保留位固定为 $x_j$。处理缺位 $j$ 时，已定后缀 $u$ 是 $B_{j+1}$ 内的合法有限序列，且 $t$ 中各点及左侧尚未处理的所有保留点都在 $L(u)$ 中。初始情形 $u$ 为空。由 04 §3 的 $\Phi_{B_j}(u)$，在 $B_j\cap L(u)$ 中有一点支配上述有限族。因参数均在 $W$ 内，由初等性可在 $W$ 内取这一点。这就维持了归纳条件。遇到保留位时，所需的先后关系由保留列的合法性、$t$ 的存活性及此前的支配条件保证。

如此得到长度为 $N$ 的 stem，所有项都在 $Z\cap W$。由 (3) 可在**下标恰为 $N$** 处接回未改动的整段原尾列。这一点在 $A$ 的间隔无界时同样成立。得到 (1)，并且 $\vec y$ 的 $|s|$ 之后的项全在 $B$ 中。不需要 $\prec$ 传递。

按 04 §1，$\vec y$ 在 $G$ 上泛型。因其 $A$ 子列完全相同，由 16 §1 它给出 $M_A$ 上的商泛型。16 §3–4 证明每个 $Q_A$ 中的商开稠密集包含 $M_A$ 中的稠密集，故它也在 $Q_A$ 上泛型。有限前缀均在 $G$ 中，两条整列互相可由对方和有限个旧参数恢复，得到 (2)。

## 2. 两个决定性结论

令 $(W_0,W_1)$ 为 $(M_A,M)$ 或 $(Q_A,D_A)$ 中任一对。若 $p$ 强迫一条参数都为旧对象的语句，则经 (2) 它在 $W_1$ 为真。于是没有别的条件强迫否定，顶元即决定之。特别对每个 $S\in W_0$ 及 $a\in W_0$，每个固定公式 $\varphi$ 给出

$$
         \{y\in S: W_1\models\varphi(y,a)\}\in W_0.
         \tag{4}
$$

这是逐公式的断言。若需要同时处理一列公式，可在公式里对**集合**结构的满足关系量化。

设 $w\in D_A$ 是原始 $H=L_\Theta(X)$ 上的真见证。则

$$
            w|V_\lambda\in X_A
          \ \Longrightarrow\
            w|\Theta\in Q_A.
            \tag{5}
$$

在 $D_A$ 中用当前的 $V_{\lambda+1}=X$ 和给定的低码，唯一确定 $H$ 上的见证，再用 (4) 定义其序数图。图作为子集以 $\Theta\times\Theta$ 为底集即可。此处并未证明 $w$ 在 $M_A$ 上给出内部见证，也未要求 $w$ 保持 $X_*$。同理，$w$ 对 $V_\lambda$ 中参数及低码可定义的任一序数列的作用都能如此下推。

## 3. 合格条件和 club

商强迫中相同 stem 的**合格**条件两两相容。按 16 §3，令 $m=\min\{j:a_j\ge |t|\}$，$R_m=\operatorname{ran}I_m^A$。若 $B,C\in R_m\cap U$，则 $(B\cap C)_\infty\in R_m\cap U$。这里先在扩展迭代 $\widehat I_m^A$ 的值域里用 $U$ 和给定参数取定义，再用所得对象是 $X_*$ 的子集，故落在 $R_m$。由 03 的准确尾判据搬到稀疏迭代，有

$$
                  x_{a_j}\in (B\cap C)_\infty\quad(j\ge m).
$$

故当 $(t,B)$ 和 $(t,C)$ 存活时，16 式 (5) 保证 $(t,B\cap C)$ 也存活。

因此 $D_A$ 中每个 $\Theta\to\Theta$ 的函数都有 $Q_A$ 中的逐点严格上界。事实上在强迫某名字是这样的函数的条件下，对每个坐标收集所有合格延长能决定的值。按上段，每个 stem 至多贡献一个值，合格条件稠密且 stem 可由 $X_A$ 编码，故 16 §3 的无共尾映射性质给出旧的严格上界。按坐标取最小严格上界即可。对 $M_A\subseteq M$ 也成立，因在 $Q_A$ 中可判定的合格性若未在 $M_A$，仍可对可能值直接按所有存活延长收集。其集合属于 $M_A$，在 $Q_A$ 中已证有界，故上界计算在 $M_A$ 中相同。

由通常的极限闭点构造，$W_1$ 中每个 $\Theta$ 的 club 包含 $W_0$ 中的一个 club。因而旧平稳集在两组扩张中均保持。此结论针对旧集合，不能由此推出 $W_0$ 和 $W_1$ 有相同的 $\Theta$ 子集。
