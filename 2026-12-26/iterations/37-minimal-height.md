# 原始见证在首次极限高度最小时不能有有限支撑

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [极限模型 30](../limit-models/30-stationary-generation.md)、[36](36-stationary-indices.md)。对原始见证 $w$ 写

$$
           e_w=I^{w}_{0,\omega}|\Theta,\qquad
           \delta_w=e_w(\lambda),\qquad
           N(w)=M[w].
$$

下面一切见证作用在同一个 $H=L_\Theta(X)$ 上，按需作 proper 延拓。此处都不要求 $w(X_*)=X_*$ 或 $w(k)=k$。

## 1. 任意中间模型的序数上界

若 $M\subseteq R\subseteq N=M[J]$ 为 ZF 内模型，令 $q_R$ 为 $C_R$ 的递增枚举。由 ad 30，$C_R$ 包含 $I_0[\Theta]$，因而序型为 $\Theta$。有

$$
 \begin{aligned}
       q_{N(w)}&=e_w,\\
       w\in R&\ \Longrightarrow\
             e_w\le q_R\le I_0|\Theta
             \quad\text{逐点成立}.
 \end{aligned}                                                   \tag{1}
$$

第一式因为 $C_{N(w)}=\operatorname{Fix}w\cap\Theta=e_w[\Theta]$。第二式因为 $N(w)\subseteq R\subseteq N$ 使对应的平稳块指标集合反向包含。这里不同见证的首次极限底集完全可以不同。

写 $\kappa_i=J^{\circ i}(\kappa_0)$，$\lambda_n=k^{\circ n}(\lambda)=I_0(\kappa_n)$，$\lambda_*=\delta_J$。对有限 $F\subset\omega$，由 36 和 [主 30 §1](../main/30-ordinal-support.md) 有

$$
              q_{D_F}=g_F|\Theta,\qquad
              q_{D_F}(\lambda)=\lambda_{|F|}<\lambda_* .          \tag{2}
$$

最后因为每个 $v_i$ 的临界列以 $\kappa_i,\lambda,\lambda_1,\ldots$ 开始。空集情形取恒等。因此任何原始见证

$$
                  w\in D_F\quad\Longrightarrow\quad
                      \delta_w\le\lambda_{|F|}<\delta_J .         \tag{3}
$$

特别地，若迭代地进入由上一层有限支撑给出的原始见证模型，每一次都严格降低该序数，因此这种步骤不能无限继续。

## 2. 最小化

从任何给定的 $N(J')$ 出发，只在其中所有原始见证里取 $\delta_J$ 最小的一个 $J$。这些见证的有界图为一个非空集合，内部迭代计算的值正确。也可只在外部对这些图的实际首次极限高度取最小值。由于 $J\in N(J')$，有 $N(J)\subseteq N(J')$。由 (1) 对 $N(J)$ 中每个原始见证 $w$ 均有

$$
                           \delta_w=\delta_J.                    \tag{4}
$$

反过来，若固定底集 $X$ 后直接在外部对全部原始见证选最小高度，当然也满足这点。不必先证明所有 I0 见证的首次极限高度相等。

**结论。** 可在原来同一 $M$ 上选取 $J$，使得 $N=N(J)$ 及其每一个原始见证生成的模型 $N(w)$ 都满足 (4)。以其中任何一张见证为起点，任意有限支撑的 $D_F$ 中都没有原始见证。即使把 $M$ 和该首次极限的任意有限多张真提升一同使用，仍然不能得到原始见证。后一句由 [主 28](../main/28-finite-support.md) 的有限支撑定理直接得出。对低码全在某个固定 $I_r[X]$ 中的真提升族，若低码列表在 $M$，同一结论仍成立，因为这列提升可由唯一性同时在 $D_{[0,r)}$ 中读出。

相比 [33](33-preserving-the-base.md)，以上去掉了保参数条件，但此处只排除有限支撑，且对选定的最小高度模型断言。两结论使用的假设不同。

## 3. 与无限子列的数值比较

令 $A=\{a_0<a_1<\dots\}$ 无限。按主 30，$q_{D_A}=I_0^A|\Theta$ 为稀疏模型内部的首次极限序数图。由 [主 27](../main/27-expanded-sparse.md)，

$$
              q_{D_A}(\lambda)=\lambda_*,\qquad
              q_{D_A}(\kappa_{a_n})=\lambda_n .
$$

所以 (3) 在此处没有直接的严格下降。若 (4) 成立且 $w\in D_A$，则对每个 $n$ 有

$$
     b_n=e_w^{-1}(\lambda_n)<\lambda,\qquad
     b_n\ge\kappa_{a_n},\qquad b_0=\operatorname{crit}(w).
                                                                    \tag{5}
$$

这些原像存在，因为 $\lambda_n\in I_0[\Theta]\subseteq e_w[\Theta]$。不等式用 $e_w\le q_{D_A}$。各 $b_n$ 严格递增并共尾于 $\lambda$。特别地，如果 $w$ 同时落在任意一族这样的 $D_A$ 中，则对每个 $n$，各组 $a_n$ 有共同的有限上界。若该族对有限交封闭，就已有无限的共同下标集合。最后一条只用有限集有穷交性质，分别对每个 $n$ 在共同上界以下取交，不需要选择公理。

对任意给定正整数 $m$，还可在起始选择中同时最小化前 $m$ 个高度

$$
          \delta^i_w=e_w^{\circ i}(\lambda)\quad(1\le i\le m).
$$

事实上只要最小化 $\delta^m_w$ 即可。由 (1) 有 $\delta^i_w\le\delta^i_J$ 对 $w\in N(J)$ 逐项成立，任何较早的一次严格不等式都会由两映射的严格递增性传递至第 $m$ 项。这里仅作有限次选择，没有断言一个 $J$ 同时最小化全部可数多个高度。
