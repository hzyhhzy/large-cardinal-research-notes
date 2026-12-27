# 对角子模型交的三类实例

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [74](74-arbitrary-intersections.md)。以下的 $\omega^\omega$、$\mathcal P(\omega)$ 以及它们的子族均属于原系统的共同 $V_\lambda$。写 $d\le^* e$ 表示最终逐点不超过，$A\subseteq^*B$ 表示模有限包含。对 $A\subseteq\omega$，$\mathbf1_A$ 是特征函数。每个实例中，交模型和全部中间模型都保留整个 $V_\lambda$。

## 1. 选择在可数长度已经失败

取 $\omega$ 的一个分划 $\langle C_i:i<\omega\rangle$，每一项无限。置

$$
        A_j=\bigcup_{i<j}C_i,\qquad
        \mathcal F=\{\mathbf1_B:(\forall i)\ C_i\subseteq^* B\}.
$$

则

$$
    \mathcal I=\{h:(\exists j)\ h\le^*\mathbf1_{A_j}\}.
$$

因为任一下界最终至多为 $1$。若其非零支撑遇到无穷多个 $C_i$，在每个相遇的块中删去一个相遇点，所剩集合对应 $\mathcal F$ 中一个成员，却不再最终支配该下界。反向显然。

由此 $\mu=\omega$。模型 $W(\mathcal F)$ 满足 $\mathrm{ZF}+\neg\mathrm{AC}_\omega$，且每个旧域 $D\in B_\omega$ 都有

$$
      \mathcal P^{W(\mathcal F)}(D)
                =\bigcup_{j<\omega}\mathcal P^{W_{\mathbf1_{A_j}}}(D).
$$

特别每个序数集都在这列递增模型中的某一层。普通的模型并小于 $W(\mathcal F)$，因为 74 的整张模有限选择问题属于交，而若它属于某个 $W_{\mathbf1_{A_j}}$，该模型的可数选择就会给交内的选择函数。

## 2. 任何不稳定的递减可数链都以 $\mathfrak b$ 为阈值

给定可数非空 $\mathcal F$，取按初段逐点求最小值得到的递减列 $d_n$，不改变交及下界族。若最终按模有限稳定，就得到某个单独的 $W_{d_n}$。否则取子列后可设

$$
            d_{n+1}\le d_n,\qquad
                 \{m:d_{n+1}(m)<d_n(m)\}\text{ 无限}
$$

对每个 $n$ 成立。

先给 $\theta<\mathfrak b$ 和 $h_\xi\in\mathcal I$，$\xi<\theta$。对每个 $\xi$ 取函数 $f_\xi(n)$ 使 $m\ge f_\xi(n)$ 蕴含 $h_\xi(m)\le d_n(m)$。取一个严格递增 $f$ 最终支配所有 $f_\xi$。在区间 $[f(n),f(n+1))$ 使用 $d_n$ 的值，初始缺项填零，所得 $h\in\mathcal I$ 而且最终支配每个 $h_\xi$。这给出下界。

取两两不交的无限集

$$
                  S_n\subseteq\{m:d_{n+1}(m)<d_n(m)\}.
$$

可逐步在每个无限集内避开有限多已取点。对 $f\in\omega^\omega$，令 $h_f$ 在 $S_n$ 的前 $f(n)$ 个点取 $d_n$ 的值，其余取零。逐个固定 $j$，只有 $n<j$ 的有限个点可能超过 $d_j$，故 $h_f\in\mathcal I$。对 $h\in\mathcal I$，置

$$
                   g_h(n)=|\{m\in S_n:h(m)>d_{n+1}(m)\}|.
$$

若 $h_f\le^*h$，则 $f\le^*g_h$，因为 $S_n$ 两两不交。

因此从无界实数族取相应的 $h_f$ 即得 $\mu\le\mathfrak b$，合并前段有 $\mu=\mathfrak b$。于是 74 给出可数依赖选择和恰在所有 $\theta<\mathfrak b$ 成立的 $\mathrm{AC}_\theta$。

## 3. 每个无限正则 $\tau<\mathfrak p$ 都能作为第一处选择失败

这里 $\mathfrak p$ 定义为这样一族无限自然数集的最小大小，要求每个有限交无限，却没有一个无限集模有限包含于族中的每个成员。以下直接用定义。

构造按 $\subseteq^*$ 严格递增的 $\langle A_\xi:\xi<\tau\rangle$，每一项补集无限。已有初段时，因长度小于 $\mathfrak p$，全体旧补集有共同无限伪交。把这个伪交分成两块无限集，将一块当作新补集即可严格延长。令

$$
          \mathcal F=\{\mathbf1_B:
                             (\forall\xi<\tau)\ A_\xi\subseteq^* B\}.
$$

则

$$
             \mathcal I=\{h:(\exists\xi<\tau)\
                                         h\le^*\mathbf1_{A_\xi}\}.
$$

事实上任一下界的非零支撑 $D$ 若模有限不包含于任何 $A_\xi$，则 $D\setminus A_\xi$ 全部无限且有限交无限。取它们的共同无限伪交 $E$，令 $B=\omega\setminus E$，得 $\mathbf1_B\in\mathcal F$，但相应下界在 $E$ 上有无穷多个正值，矛盾。

由严格递增和 $\tau$ 正则，$\mu=\tau$。故当 $\tau$ 不可数时，74 给出可数依赖选择，同时一般选择恰在长度 $\tau$ 首次失败。这里没有要求或断言 $\mathfrak p>\omega_1$。
