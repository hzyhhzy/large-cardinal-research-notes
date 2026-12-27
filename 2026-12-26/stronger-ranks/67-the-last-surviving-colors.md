# 67　最迟失去资格的颜色给出一个共尾度恰为 $d$ 的障碍

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里换用一张递减的表。可证明在真模型中有始终不失去资格的颜色。但在见证其中最小颜色的局部模型内，**每个**颜色必须在某一阶段失去资格，并且首次全部消失处的共尾度恰为 $d$。以下都用 [65](65-synchronized-critical-point-tables.md) 的整模型与图族约定。

## 一　递归与一个始终为真的滤条件

在每个环境 $M$ 内取 $K^M=\Theta^M(X)$。只使用 $K^M>d$ 是正则基数的环境。在 65 第一节第 1、2 项再要求 $C$ 正规，$N=N_C$ 中的 $\Theta^N(X)$ 正则。可同时要求 63 第一节的商在 $M$ 中满足完整超积真值定理。真 $D$ 满足所有要求。

先说明一张任意表 $w:K^M\to\mathcal P(d)$ 的记号。定义

$$
         P_w(\eta)=\bigcap_{\xi<\eta}w(\xi)
                      \quad(0\le\eta\le K^M),\qquad
         P_w(0)=d,\qquad P_w^*=P_w(K^M).
$$

把 $P_w(\eta)$ 中全部非空的项当作基，生成 $d$ 上的真滤 $\mathcal F_w$。这是递减的一族，因而若 $A\in\mathcal F_w$ 就有一项非空的 $P_w(\eta)\subseteq A$。即使 $P_w^*=\varnothing$，所定义的滤也是真滤。

现在按 65 第一节的两层递归取 $w^M$。令 $c\in w^M(\eta)$ 当且仅当在平稳多的 $\alpha\in(\eta,K^M)$ 上有上述 $N,q$ 图族，临界点为 $c$，且

$$
          w^N\restriction\eta=w^M\restriction\eta,
                    \qquad P_{w^M}(\eta)\in\mathcal F_{w^N}.
                                                               \tag{1}
$$

滤的归属就在 $M$ 中检验，这里涉及的 $d$ 的子集在 $N$ 和 $M$ 中相同。事实上 (1) 的第二项等价于 $P_{w^M}(\eta)\ne\varnothing$，因为第一项把两张表的这个交认成同一项。下文保留滤的记号以记录极限处的信息。

## 二　在 $W'$ 中永远有合格颜色

写 $w=w^{W'}$，$P=P_w,\ P^*=P_w^*$。则 $P^*$ 包含所有用 10 保持 $Z$ 和任意额外输入所得的共同临界点，故在 $d$ 中平稳。

取任一这样的 $c$，若 $c\notin P^*$，取首个 $\eta<K$ 使 $c\notin w(\eta)$。这个下标由 $d,Z,c$ 在 $W'$ 中唯一定义，故小于 $\sigma=R(D)$。真模型 $N_D$ 通过 $\iota_0$ 计算 $w^{N_D}=w\restriction\sigma$，故在 $\alpha=\sigma$ 时 (1) 第一项成立，而 $c\in P(\eta)$ 保证第二项成立。所需图族见 65 第二节。判定可用 $\alpha$ 的集合在 $W'\cap T_d$，由 61 第二节平稳。这就给出 $c\in w(\eta)$，矛盾。

由于可用见证随 $\eta$ 增大只会减少，$w(\eta)$ 本身递减。所有被删去的颜色的首次删除下标有一个小于 $K$ 的共同界，由正则性和 $d<K$。故 $P$ 和 $w$ 都在达到某个 $\eta_0<K$ 后恒定为 $P^*$。

## 三　见证最小颜色的模型中必有全部消失点

记

$$
                            m=\min P^* .
$$

任取 $\eta\ge\eta_0$ 且 $\eta<K$，取在 $\alpha>\eta$ 处见证 $m\in w(\eta)$ 的 $N$ 与图族，写 $P_N=P_{w^N}$。由 (1)，

$$
                           P_N(\eta)=P^*,\qquad
                            \min P_N(\eta)=m .
$$

若 $P_N(\alpha)\ne\varnothing$，则其最小元在 $[m,d)$，且在 $N$ 内由 $d,Z$ 定义，故被整族固定，与首跳无界矛盾。因此存在最小

$$
                        \tau\le\alpha,\qquad P_N(\tau)=\varnothing.
$$

必有 $\eta<\tau<\alpha$，严格上界由 $N$ 内 $\alpha>d$ 正则及只有 $d$ 个颜色得到。若 $\tau=\delta+1$，则 $\min P_N(\delta)\in[m,d)$ 又是 $N$ 内的同类可定义序数，矛盾。故 $\tau$ 是极限，图族逐一固定它。

## 四　全部非空前段同属见证测度

令 $S=\{q(m):q\text{ 为该族成员}\}\in C$。对任意 $\delta<\tau$，取 $a_\delta=\min P_N(\delta)$。因 $q$ 固定 $d,Z$，它保持 $N$ 计算的整张表。故

$$
                        q(m)=\min P_N(q(\eta)).
$$

若 $q(m)>a_\delta$，由递减性必有 $q(\eta)>\delta$，于是 $q(m)\in P_N(\delta)$。得

$$
                 S\setminus(a_\delta+1)\subseteq P_N(\delta),
                    \qquad \mathcal F_{w^N}\subseteq C .
                                                               \tag{2}
$$

因此在 $W'$ 中 $\operatorname{cf}(\tau)\ge d$，否则用 $C$ 的完备性对一条较短共尾列取交即得矛盾。另一方面，$N$ 中把每个颜色送到首次删除它的阶段，就有到 $\tau$ 的共尾函数。因此

$$
               \boxed{\quad\operatorname{cf}^{W'}(\tau)
                          =\operatorname{cf}^{N}(\tau)=d.\quad}
$$

还可见同一族的 $\{q(\eta)\}$ 在 $\tau$ 中共尾。这说明 $P_N$ 虽然与全局表在任给的先前区间一致，却必须在更高处逐步清空。若想用最小颜色直接逼出矛盾，这个共尾度为 $d$ 的首个消失点是需要排除的情况。

## 五　第一次只剩不低于 $m$ 的颜色

对 $\gamma<m$ 令

$$
                  a(\gamma)=\min\{\delta:P(\delta)\cap(\gamma+1)
                                                   =\varnothing\}.
$$

在第三节的见证模型中这些值均相同，且都被整族逐点固定，因为它们由 $d,Z,\gamma$ 定义。首个 $\min P(\delta)=m$ 的下标为

$$
                             \delta_*=\sup_{\gamma<m}a(\gamma).
$$

这个上确界不能取到，否则 $\delta_*$ 被固定，由 $m=\min P_N(\delta_*)$ 得 $m$ 也固定。故 $\operatorname{cf}(\delta_*)=m$，因为这列非递减，$m$ 是正则基数。这里 $N$ 由其自图得到 $m$ 正则的结论，$m<d$，两模型共有 $V_{d+1}$，所以在 $W'$ 也正则。

此外 $\{q(\delta_*):q\text{ 为该族成员}\}$ 也在 $\tau$ 共尾，证明照 (2) 把 $\eta$ 换成 $\delta_*$。由于任给充分大的 $\eta<K$ 都有这样的模型，局部图族在**同一固定输入** $\delta_*$ 上可达到的像总计共尾于 $K$。本篇没有由这种逐层的共尾性推出一张全域图。
