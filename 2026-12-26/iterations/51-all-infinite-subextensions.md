# 任一无穷补位子列都检出同一批失完备种子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [40](40-incomparable-low-bases.md)、[50](50-complete-seeds.md) 和 [23](23-iterated-root-support.md)。取 $A=\{a_0<a_1<\cdots\}$ 无限且余无限，$F=J_0^A$，$n<\omega$ 固定。对 $b\in X_*$ 以 $U_b$ 表示 $F^{\circ n}$ 在 $X_*$ 上种子为 $b$ 导出的超滤子。

**定理。** 对任意 $D\supseteq A$ 且 $D\setminus A$ 无限，

$$
         U_b\text{ 对 } M_D\text{ 可数完备}
            \iff U_b\text{ 对 }M\text{ 可数完备}
            \iff b\in B_n.                                      \tag{1}
$$

对 $X_A$ 上的任一种子也有前两项等价。若 (1) 失败，则对每个充分晚的 $c\notin A$ 都有

$$
              b\notin\operatorname{ran}\big(F^{\circ n}(x_c)^+|X_*\big).
              \tag{2}
$$

不是仅有无穷多个这样的 $c$。

## 1. 首次成功后一直成功

取 $y\in I_r[X]$，$L\subseteq r$。对任意有限非空 $T\subseteq [r,\omega)$ 考察

$$
           y\in\operatorname{ran} z_{L\cup T},                    \tag{3}
$$

其中 $z_S=g_{S\setminus\{\max S\}}\cdot v_{\max S}$，这里只在 $X_*$ 上判值域。真值只依赖 $|T|$。事实上 $J_i(y)=y$ 对 $i\ge r$ 成立，且 $J_i$ 固定 $X_*$，把低图 $x_j$ 送往 $x_{\sigma_i(j)}$。因此从连续的 $T$ 出发逐次插空即可。

更强地，若 (3) 在长度 $m$ 首次成立，则在所有更长的长度也成立。取 $T_0$ 长 $m-1$，在其后选 $u$，再选 $c>u$。记

$$
         S=L\cup T_0,\quad p=g_S\cdot v_u,\quad w=g_S\cdot v_c,
                    \quad j=|S|.
$$

有 $p(y)=k_j(y)$，因为 $y\in\operatorname{ran}p$ 且 $p\cdot p=k_j$。还有 $y\in\operatorname{ran}w$，故

$$
             k_j(y)=p(y)\in\operatorname{ran}(p\cdot w),
                    \qquad p\cdot w=z_{S\cup\{u,c\}} .
$$

对任意 $z_R$ 和任意 $k_j$，有

$$
              k_j(y)\in\operatorname{ran} z_R
                           \iff y\in\operatorname{ran} z_R .
$$

这是因为 $z_R\cdot k=k_{|R|-1}\cdot k$，故对每个自应用移位也有 $z_R\cdot k_j=k_{|R|-1}\cdot k_j$。对 $k_j(y)$ 使用等化子，再消去共同的单射即可。因此长度 $m+1$ 也满足 (3)，归纳即得。

## 2. 在遗漏位应用长度检验

给 $b\in X_*$，先固定足够大的 $r$ 使 $b\in I_r[X]$，$m=|A\cap r|\ge n$。写

$$
       p=g_{\{a_j:n\le j<m\}},\qquad y=p(b).
$$

这里 $y\in I_r[X]$，因为所有 $x_i$，$i<r$，均在 $I_r[X]$ 中，该值域对这些低图的自然延拓封闭。对每个 $c\ge r,c\notin A$，令 $l=|A\cap c|$，

$$
       p_c=g_{\{a_j:n\le j<n+l\}},\qquad
               h_c=g_{A\cap c}(x_c).
$$

由 [40 §3](40-incomparable-low-bases.md)，$p_c(F^{\circ n}(x_c))=h_c$。因此由 $p_c$ 的初等性，

$$
    b\in\operatorname{ran}F^{\circ n}(x_c)^+
                      \iff p_c(b)\in\operatorname{ran}h_c^+ .
$$

$p_c$ 在 $p$ 右边比它多 $n+l-m$ 个下标至少为 $r$ 的因子。各因子在 $b$ 及其每个 $k$ 迭代像上都按 $k$ 作用，如 [44 §1](44-pointwise-limit.md)。于是

$$
   p_c(b)=p(k^{\circ(n+l-m)}(b))
          =k_{m-n}^{\circ(n+l-m)}(p(b)).
$$

按第 1 节的值域不变性，可把右侧的 $k_{m-n}$ 迭代全部消掉。故

$$
    b\in\operatorname{ran}F^{\circ n}(x_c)^+
          \iff y\in\operatorname{ran}h_c^+ .
                                                           \tag{4}
$$

右侧就是 (3)，取 $L=A\cap r$，$T=(A\cap [r,c))\cup\{c\}$。随遗漏位趋于无穷，$|T|$ 单调无界，故在此后所有遗漏位上，(4) 或始终失败，或一旦成功就始终成功。保留位的原判据自动最终成立，因为 $F^{\circ n}(x_{a_i})=x_{a_{i+n}}$。

## 3. 每个无限补位扩张

按 [50 式 (1)](50-complete-seeds.md)，若 $U_b$ 对 $M$ 不可数完备，则第 2 节给出 (2)，事实上所有 $c\ge r$ 的遗漏位都失败。给定 $D\supseteq A$ 且 $D\setminus A$ 无限，考虑

$$
       X_*\setminus\operatorname{ran}(x_c^+|X_*),
               \qquad c\in D\setminus A,\ c\ge r.
$$

这是一列属于 $M_D$ 的 $U_b$ 成员，交为空，由所有旧点最终都有原像。反方向由 $M_D\subseteq M$。这证明 (1)。对 $X_A$ 上的种子，用 [50 §5](50-complete-seeds.md) 的单射推前即可，该单射在 $M_A$ 中，空交可以在每个比较模型内双向转化。
