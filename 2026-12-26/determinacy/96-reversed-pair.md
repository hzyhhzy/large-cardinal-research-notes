# 两个不可数正则指标反向嵌套，一项开目标已能读出 Mitchell 序

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿在 ZFC 中工作。令 $\lambda$ 是有两个不同正规测度 $U,V$ 的可测基数，且 $2^\lambda=\lambda^+$。若 $U,V$ 在 Mitchell 序中不可比，就有一个**不确定**的二进制游戏，长度 $\lambda$，每个位置行棋人预定，I 的胜负条件仅为

$$
                     (\mathsf U_{\lambda^+}a)
                     (\mathsf U_{\lambda}b)\quad y\in O_{a,b}.       \tag{1}
$$

每个开集 $O_{a,b}$ 甚至只是一族**各检查两位相等**的柱集之并。对固定 $a$，随着 $b$ 上升，开集递减。这里 $(\mathsf U_\theta d)$ 的意思是有在 $\theta$ 中无界多个 $d$。

比较两正规测度的游戏本身是已有的 Lipschitz 游戏的一种写法。正规测度上超 Lipschitz 可归约性与 Mitchell 序相同，见 [Goldberg，第 3.3 节，Proposition 3.13](https://math.berkeley.edu/~goldberg/Papers/UAFromAD.pdf#page=12)。以下先给直接证明，再把判胜改写成 (1)。后一步用来检验 [95](95-ordered-cofinalities.md) 对指标次序的要求。

## 1. 比较游戏及其精确胜方

取分划 $S\sqcup T=\lambda$，满足 $S\in U$、$T\in V$。在 $\xi\in S$ 由 I 下位，在 $\xi\in T$ 由 II 下位，按 $\xi<\lambda$ 的自然次序行棋。记终局的两个子集为

$$
                       X=\{\xi\in S:y(\xi)=1\},\qquad
                       Y=\{\xi\in T:y(\xi)=1\}.
$$

I 胜当且仅当 $X\in U$ 与 $Y\in V$ 同真值。

令 $M_U$ 是关于 $U$ 的超积传递坍缩。则有

$$
    \text{I 有胜策}\ \Longleftrightarrow\ V\in M_U,\qquad
    \text{II 有胜策}\ \Longleftrightarrow\ U\in M_V.               \tag{2}
$$

证明第一式。I 的任一策略可在每个 $\xi\in S$ 化成一个函数 $F_\xi:\mathcal P(T\cap\xi)\to 2$，由对手的此前动作重建自己此前的动作，再算本步。对 $\xi\notin S$ 取常零。反之任一这样的函数列都给策略。用 $j_U$ 表示相应超积嵌入。由正规性 $[\mathrm{id}]_U=\lambda$，故

$$
      F^* = j_U(\langle F_\xi:\xi<\lambda\rangle)(\lambda)
                \ \in M_U,\qquad
      F^*(Y)=1\ \Longleftrightarrow\ X\in U
$$

对任一 $Y\subseteq T$ 都成立，其中 $X$ 是策略对 $Y$ 产生的集合。这用到 $[\xi\mapsto Y\cap\xi]_U=Y$。任一 $Z\subseteq\lambda$ 都在 $M_U$，因为 $Z=j_U(Z)\cap\lambda$。如策略取胜，则

$$
              V=\{Z\subseteq\lambda:F^*(Z\cap T)=1\}\in M_U.
$$

反之若 $V\in M_U$，取 $Y\mapsto\mathbf 1_{Y\in V}$ 在 $\mathcal P(T)$ 上的函数，以一列 $F_\xi$ 表示它，在局部型别不符处改用常零。上述计算说明这给 I 胜策。交换两边并在输出取反得第二式。分划的用处在于两方在自己的行棋位都只看到对手的严格前缀。

特别地，若 $\lambda$ 是最小可测基数，则其任意两个不同正规测度均不可比。因为 $M_U$ 内的最小可测是 $j_U(\lambda)>\lambda$，而若 $V\in M_U$，则 $M_U$ 也会认为 $V$ 是 $\lambda$ 上的正规测度。另一侧同理。

## 2. 使用一个反向双重量词

列举 $\langle A_\xi:\xi<\lambda^+\rangle$ 和 $\langle B_\xi:\xi<\lambda^+\rangle$，分别覆盖 $U,V$。对每个 $a<\lambda^+$ 取递增的 $\langle H_{a,b}:b<\lambda\rangle$，其中 $H_{a,b}\subseteq a$ 大小小于 $\lambda$，并为 $a$。这由 $|a|\le\lambda$ 得到。写

$$
       C_{a,b}=S\cap\bigcap_{\xi\in H_{a,b}} A_\xi,\qquad
       E_{a,b}=T\cap\bigcap_{\xi\in H_{a,b}} B_\xi .
$$

由 $\lambda$ 完备性，这些集合分别属于 $U,V$。定义

$$
      O_{a,b}=\{y:\exists s\in C_{a,b}\ \exists t\in E_{a,b}\
                                              y(s)=y(t)\}.
$$

若两个测度给终局相同的位，则该位在 $C_{a,b}$、$E_{a,b}$ 中各出现至少一次，对每个 $a,b$ 都有 $y\in O_{a,b}$。若两个测度给出相反的位，分别取其相应的位集在两列中的下标。对任何大于这两个下标的 $a$，当 $b$ 足够大时 $H_{a,b}$ 同时包含这两个下标，于是 $C_{a,b}$ 和 $E_{a,b}$ 上必为相反的常值。故 (1) 正好是第 1 节的判胜条件。

因此在 $2^\lambda=\lambda^+$ 下，所有这类测度表的 (1) 游戏确定，等价于该基数的正规测度按 Mitchell 序线性排列。若对任意开集表也要求 (1) 确定，就至少有这一后果。第 2 节实际上只需两个测度各有一族至多 $\lambda^+$ 个成员，使每个测度一集都包含该族中的一个成员。

## 3. 假设与边界

最小可测上存在两个正规测度有通常的相对一致性来源，见 [Friedman–Magidor，The number of normal measures，Theorem 1 及引言](https://www.logic.univie.ac.at/~dsyfriedman/papers/joint.magidor.pdf#page=1) 和 [Ben-Neria，Disassociated Indiscernibles](https://math.huji.ac.il/~omerbn/DI.pdf#page=1)。也可先取带两个不可比正规测度的模型，再以小于 $\lambda^+$ 闭的坍缩把原来的 $2^\lambda$ 压到 $\lambda^+$。它不加 $\lambda$ 序列，因而不加 $\lambda$ 的子集或 $\lambda$ 位的策略。后一项用 $\lambda^{<\lambda}=\lambda$，源于可测基数的强不可达性。两个旧测度仍正规，且原比较游戏仍不确定，足够在新模型中执行第 2 节。

这里只用 ZFC 反驳一个无条件的次序扩充。如果起始模型满足某一强确定性公理，又要求所有强迫扩张中任意新规则都确定，就还需证明该起始模型有相应的扩张，或另取该模型里能实现的反例。不能把任意一个 ZFC 相对一致性反例直接当成每个指定起始模型的扩张。
