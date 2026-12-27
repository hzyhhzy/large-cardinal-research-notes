# 92　用有限前缀得到超限长的传递模型下界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[91](91-dense-approximations-with-a-fixed-measure.md) 给出的不同表可在同一测度上任意逼近。反射这个性质时，每次只需要两个高处表的一个足够长的相同前缀。这可以把 [90](90-successive-reflection-with-one-extra-rank.md) 的有限层次延长到超限层次，仍以同一张 $10^+$ 外图为相对上界。

## 一　按序数反复逼近

固定 $c,D$，让表在所有 $F:\omega\to V_{c+\theta}$ 中取值，$\theta=\omega\cdot2$。写 $F'\sim_m F$ 表示前 $m$ 项相同。定义

$$
\begin{split}
   B_\alpha(c,D,F)\ \iff\
    \forall\beta<\alpha\ \forall m,k<\omega\
       \exists F'\sim_m F\quad
          \big[\mathsf C_k(c,D,F')\land B_\beta(c,D,F')\big].
\end{split}                                                     \tag{1}
$$

$B_0$ 无条件成立，极限处就是此前各级的交。给定 $c,D$ 后可逐层在同一集合里取子集。令

$$
          A_{\alpha,n}(c,D,F)
                   \iff B_\alpha(c,D,F)\land\mathsf C_n(c,D,F).
$$

例如 $A_{1,0}$ 要求 $F$ 本身给出 89 的覆盖，同时对任何长的有限前缀、任何高的有限级别，均有共享该前缀的表达到所需级别。见证表可随要求变化。

用 $\mathsf K(c,D)$ 表示存在 91 式 (1) 的非空表族。在这种表族内，每个成员都满足 $B_\alpha$ 对所有序数 $\alpha$ 成立。证明直接按 (1) 归纳，每次取族内更高复杂度的逼近表。对每一给定 $n$ 还可先在族内取一张满足 $\mathsf C_n$ 的表。因此 $\mathsf K$ 蕴含在同一测度上达到任意指定的 $A_{\alpha,n}$。91 证明了

$$
             \mathsf C_{<\omega}(L,U,E)
                  \quad\Longrightarrow\quad
                \{a<L:\exists D\ \mathsf K(a,D)\}\in U.
                                                               \tag{2}
$$

## 二　有限前缀的转移

固定 $L,U$，对两列可能不同的高处表 $E,E'$，取

$$
           t\in\mathcal T_E,\quad s\in\mathcal T_{E'},\quad t<s,
           \qquad a=\operatorname{crit}(t),\ b=\operatorname{crit}(s),
           \quad r=s^{-1}t .
$$

仍有 $r(U_t)=U_s$。若 $E'\sim_N E$，则 [89](89-shifting-over-all-high-parameters.md) 的论证给出

$$
 \begin{aligned}
      r(E^t_j)&=E^s_j\quad(j<N),\\
      r(Q\cap V_{a+\omega+j})&=Q\cap V_{b+\omega+j}
          \quad(j<N,\ Q\in\operatorname{ran}t,\ Q\subseteq V_L).
 \end{aligned}                                                   \tag{3}
$$

这里只用单独一项 $E_j$ 的相等。特别，若要检验一个元组属于 $Q$，且元组在 $V_{a+\omega+j}$ 内，取 $N>j$ 即可。后面每步都先固定这个元组，再取逼近表。

## 三　对序数码的同时转移

在 $M_c=V_{c+\theta}$ 内取一个带明定底集的预良序 $R$，用 $|R|$ 表示按等价类取商后的序型，空底集允许。这里 $M_c$ 含有该底集的全部子集，所以对预良序的判断绝对，序型本身则可在段外计算。

令 $Q\subseteq V_L$ 同时记录下列关系：

$$
   (R,k,b,D,p)\in Q\quad\iff\quad
   \begin{cases}
      b<L,\ R\in M_b\text{ 是预良序},\ k<\omega,\\
      p\text{ 是有限表前缀},\\
      \exists F\supseteq p\quad A_{|R|,k}(b,D,F).
   \end{cases}                                                   \tag{4}
$$

只考虑 $V_L$ 内的元组。由于 $L$ 封闭，低处每个序型、表和相应递归在 $V_L$ 中都计算正确。这个 $Q$ 与高处选择哪一列 $E$ 无关。

**转移定理**　设 $t\in\mathcal T_E$，$Q\in\operatorname{ran}t$，$a=\operatorname{crit}(t)$。对每个 $R_0\in M_a$ 的预良序，有

$$
             B_{|t(R_0)|}(L,U,E)
                       \quad\Longrightarrow\quad
             B_{|R_0|}(a,U_t,E^t).
                                                               \tag{5}
$$

此处高处和低处未必是同一序数。

证明。对高处序型作归纳，命题同时量化所有高处表与相应的入射图。要在源端验证 (1)，给定 $\beta<|R_0|$ 和 $m,k<\omega$。用一个底集元素截出 $R_0$ 的严格初段 $R_1$，使 $|R_1|=\beta$。则 $t(R_1)$ 是 $t(R_0)$ 的严格初段。取 $N>m$ 足够大，使

$$
           (R_1,k,a,U_t,E^t\restriction m)
                         \in V_{a+\omega+(N-1)} .
$$

由高处的 (1)，取 $E'\sim_N E$ 使

$$
                  A_{|t(R_1)|,\,k+1}(L,U,E')
$$

成立。可用这张新表的覆盖取 $s>t$ 满足 $\mathsf{El}_{k+1}(s)$，因为 $t$ 的整个像由 $V_{a+\theta}\in V_L$ 编号。同时 $Q\in\operatorname{ran}s$。

令 $r=s^{-1}t$。因 $s(r(R_1))=t(R_1)$，归纳假设给出 $B_{|r(R_1)|}(b,U_s,E^s)$。由 90 第三节，$\mathsf C_k(b,U_s,E^s)$ 也成立。因此

$$
                 (r(R_1),k,b,U_s,E^s\restriction m)\in Q .
$$

按 (3) 拉回，得到原元组属于 $Q$。由 (4)，正好提供源端 (1) 需要的表。空序型无事可证，归纳完成。

## 四　逐级模型下界

若 $\alpha<L$，则

$$
\begin{aligned}
  A_{\alpha,n+1}(L,U,E)&\Longrightarrow
          \{a:\alpha<a<L,\ \exists D,F\ A_{\alpha,n}(a,D,F)\}\in U,\\
  A_{\alpha,0}(L,U,E)&\Longrightarrow
          \{a:\alpha<a<L,\ \exists D,F\ A_{\beta,k}(a,D,F)\}\in U
                         \quad(\beta<\alpha,\ k<\omega).
\end{aligned}                                                    \tag{6}
$$

第一行对像含 $Q$ 且临界点大于 $\alpha$ 的第 $n+1$ 级入射图，取序数 $\alpha$ 自身的良序码用 (5)，再用 90 第三节。第二行先在高处由 (1) 得到一张 $A_{\beta,k+1}$ 的表，再用第一行，去掉有界部分。后一行的 $\beta,k$ 是分别指定的。

所以按先比 $\alpha$ 再比 $n$ 的次序，任意较高级别都给出 ZF 加无界多个较低级别高度的传递集合模型，取 $V_L$ 即可。涉及固定序数参数时，参数在所得模型中仍是同一个序数。由 (2)、(6) 和 90 第四节，整个构造仍有同一 $10^+$ 的上界。更明确地，若 $\mathsf K(L,U)$，则对任何 $\alpha<L$ 和 $n<\omega$ 都有 $U$ 测度一的较低高度达到 $A_{\alpha,n}$。

## 五　序数不限于临界点以下

定义

$$
       \Lambda(a)=\sup_{j<\omega}\Theta(V_{a+\omega+j}),
$$

其中 $\Theta(X)$ 取从 $X$ 的子集能满射到的序数的上确界。$M_a$ 中预良序的序型在 $\Lambda(a)$ 中共尾。确实，每个预良序的底集有界，反向可把任何此类满射给出的预良序放进再高有限层。

若 $\mathsf K(L,U)$，对任意 $n$，取族内一张满足 $\mathsf C_{n+1}$ 的 $E$。它对一切序数都满足 $B$。对入射图 $t$ 只须覆盖上述同一个 $Q$ 并满足 $\mathsf{El}_{n+1}$，(5) 就对**全部**低处预良序同时成立。由 (1) 和 90 第三节得

$$
       \boxed{\quad
         \{a<L:\exists D,F\ A_{\Lambda(a),n}(a,D,F)\}\in U .
             \quad}                                             \tag{7}
$$

在最小的 $\mathsf K$ 高度以下，任何固定 $a,D$ 上的 (1) 最终都要变成空集。否则稳定时，取稳定集内满足 $\mathsf C_0$ 的那些表，由 (1) 得到非空且满足 91 式 (1) 的表族，矛盾。因此 (7) 的非空阶段和稳定时非空确有区别。目前 (7) 只对有界秩底集的预良序取上确界，未对全体 $M_a$ 上的预良序建立 (5)。
