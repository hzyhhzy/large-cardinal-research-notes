# 32　共尾数任意大时的局部检验和前一段正则基数的上确界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [28](28-all-parameters.md) 的 $D_L$、$\tau^L_\alpha$、$m$ 与 $C=m(L)$。称 $\alpha$ 处出现的输入为 $\tau^L_\alpha$ 处见证的输入。也可改用临界点作为颜色。两种情形统一记颜色界为 $\Lambda=L$ 或 $\Lambda=C$，$P_v$ 记出现颜色 $v<\Lambda$ 的序号类。充分高的 $\alpha$ 处每一张实现颜色 $v$ 的上图 $e$ 均满足

$$
          \alpha,\Lambda,p,L,C,G(L)\in\operatorname{ran}e,\qquad
          \operatorname{ran}e\cap\Lambda\subseteq v.
          \tag{1}
$$

尤其 $v$ 本身不在值域中。

## 1　允许任意集合参数

以下不需要 [31](31-local-classes.md) 中的固定 $K,B$。局部测试是由任意公式号和任意有限元组 $q$ 所编码的类

$$
             E=\{\beta\text{ 极限、充分高}:
                           V_\beta\models\varphi(q,p,L,C,G(L))\}.
$$

这里充分高只要求 $\beta>G(L)+\omega^2$ 且全部参数在 $V_\beta$ 中。可把另外所需的任意尾界收入 $q$。测试是否闭无界是对集合代码的一阶性质，检查成员资格统一使用各集合结构的满足关系。

把任意**一集合**闭无界测试相交再截去足够长的初段，所得类仍含一个闭无界测试。设 $Z$ 是给定测试的代码集，可在 $V_\alpha$ 中检查对每个 $z\in Z$，测试 $E_z$ 在 $\alpha$ 以下共尾。这里只查询 $V_\beta$ 的真值，$\beta<\alpha$。这个新测试给出共同聚点的一个尾段。它闭无界，因为对每个测试取给定起点以上的下一点，再取这些点的上确界，严格递增地迭代可数次即可得到一个共同聚点。无需同时选择任意公式在本身的 $V_\alpha$ 中的真值。

称 $P$ 为正，如果对每个闭无界测试 $E$，在 $P\cap E$ 上的共尾数无界。对任意给定的正则无穷基数 $\nu$，闭无界类中都有任意高的共尾数为 $\nu$ 的点，取连续递增的 $\nu$ 长序列的上确界即可。由 [106](../../2026-12-25/Rank-Berkeley-Mahlo.md) 有任意大的正则基数，故全体序数为正。一致可定义的一集合不正类的并仍不正。对每个类收集全部最小秩的失败证据 $(z,\mu)$，即 $E_z$ 为闭无界测试而交中共尾数不超过 $\mu$，然后把涉及的界取上确界，测试取共同聚点即可。由此至少有一个 $P_v$ 为正。

令 $a$ 为最小的这样的颜色。按上段，对低于 $a$ 的所有颜色同时取失败证据。存在闭无界测试 $E$ 及序数 $\mu$，满足

$$
          \beta\in E,\quad\operatorname{cf}\beta>\mu
                 \ \Longrightarrow\
                        \forall v<a\quad\beta\notin P_v.          \tag{2}
$$

把 $E$ 换为它的聚点类仍可作测试。把 $\mu$ 取得大于 $\Lambda$，且足够大，使任何共尾数大于 $\mu$ 的序数上的 club 滤子对 $\Lambda$ 长交封闭。这里使用 [Goldberg，定理 2.9、引理 2.6、定理 3.3](https://arxiv.org/pdf/2106.05916#page=12) 中的任意高 almost supercompact 基数及其 club 完备性。

## 2　共尾数下面必须出现特定奇异基数

任选 $\alpha\in P_a$ 为 $E$ 的聚点，令 $\lambda=\operatorname{cf}\alpha$。要求 $\lambda$ 足够大，在 $(\mu,\lambda)$ 至少有一个正则基数。用 $P_a$ 的正性可做到，并可附加任意一集合闭无界测试。令

$$
      R=\{\nu<\lambda:\nu\text{ 为无穷正则基数}\},
      \qquad \sigma=\sup R.
$$

则

$$
       \boxed{\ \sigma<\lambda,\quad \sigma\text{ 为奇异基数},
                         \quad\operatorname{cf}\sigma=\Lambda.\ }       \tag{3}
$$

$\lambda$ 是 $\sigma$ 以上的第一个正则基数。这里没有断言 $\lambda=\sigma^+$。

对 $\nu\in R$ 定义

$$
      h(\nu)=\min\{v<\Lambda:
                P_v\cap\{\beta<\alpha:\operatorname{cf}\beta=\nu\}
                      \text{ 在 }\alpha\text{ 中平稳}\}.
$$

该共尾数类在 $\alpha$ 中平稳，证明仍是从任意 club 递归取长 $\nu$ 的列。若所有交都不平稳，由 club 滤子的完备性，可从相应补集的交中取得一个 club，矛盾。对任一实现颜色 $a$ 的上图 $e$，整个 $h$ 在值域中，因为在 $V_{\tau^L_\alpha}$ 由 (1) 的参数可正确算出它。[28 §1](28-all-parameters.md) 保证了全部较低序号的见证计算，$\alpha$ 的子集、平稳性、共尾数和表只需有限打包。由 $E\cap\alpha$ 是 club 和 (2)，

$$
                   \nu\in R\setminus(\mu+1)\Longrightarrow h(\nu)\ge a.
                   \tag{4}
$$

因此 $R$ 不能有最大元，否则它属于值域，沿 $h$ 取值得到违反 (1) 的序数。

若有 $w<\Lambda$ 使 $h(\nu)<w$ 的 $\nu$ 在 $\sigma$ 中共尾，取最小这样的 $w$。它由 $h$、$\Lambda$ 定义，故在值域中。由 (1) 它小于 $a$，违反 (4)。所以

$$
            \forall w<\Lambda\quad \exists \eta<\sigma\quad
                          \forall\nu\in R\setminus\eta\quad h(\nu)\ge w.
                          \tag{5}
$$

若 $\operatorname{cf}\sigma<\Lambda$，在 $R$ 中取一条长 $\operatorname{cf}\sigma$ 的共尾列，其 $h$ 值有严格上界 $w<\Lambda$。若 $\operatorname{cf}\sigma>\Lambda$，对 (5) 每个 $w$ 取最小的 $\eta$ 再取上界也立刻矛盾。故 $\operatorname{cf}\sigma=\Lambda$。而 $\sigma>\mu>\Lambda$ 且 $\sigma$ 为正则基数的真极限，得 (3)。

还有一个更精确的区别。若把两种颜色同时看，按输入最小的正类得到的高共尾数满足 $\operatorname{cf}\sigma=L$，按临界点最小的正类则得到 $\operatorname{cf}\sigma=C$。这两类在所有共同检验成功处不能重叠。不过单独知道两类为正并不保证它们的交为正。

## 3　同一最小颜色不能长期固定在某个高共尾数上

沿用第 1 节，取 $r$ 足够大，使每个 $v<a$ 都有一个失败测试代码属于 $V_r$ 且失败的共尾数界低于 $r$。对任意给定的 $\eta\ge r$，存在闭无界测试 $F_\eta$，使所有充分高的 $\alpha\in F_\eta\cap P_a$ 处每一张实现 $a$ 的上图满足

$$
                       \operatorname{ran}e\cap [r,\eta]=\varnothing.
                       \tag{6}
$$

与 (3) 不同，(6) 不需要另假设 $\operatorname{cf}\alpha$ 充分大。

取 $T_\eta$ 为 $V_\eta$ 中所有真正闭无界测试代码组成的集合。它可直接作为新测试的参数。按 [31 §2](31-local-classes.md) 的 $E_*$ 要求 $V_\alpha$ 正确计算所有 $\beta<\alpha$ 处的 $P_v$，再要求对每个 $z\in T_\eta$，

$$
              P_a\cap E_z\cap\{\beta:\operatorname{cf}\beta>\eta\}
$$

在 $\alpha$ 中共尾。这些交本身无界，由取共同聚点得到所求闭无界测试 $F_\eta$。对充分高的 $\alpha\in F_\eta$，每个 $z\in V_\eta$ 满足 $E_z\cap\alpha$ 是 club 当且仅当 $z\in T_\eta$。对非闭或有界者，把反例或上界在这些代码上统一取界即可。

若有 $u\in\operatorname{ran}e\cap[r,\eta]$，在 $V_{\tau^L_\alpha}$ 中由 (1) 的参数和 $u$ 求最小颜色 $v$，满足对每个 $z\in V_u$，

$$
         E_z\cap\alpha\text{ 是 club}\
             \Longrightarrow\
         \{\beta<\alpha:\beta\in P_v\cap E_z,\ \operatorname{cf}\beta>u\}
                         \text{ 在 }\alpha\text{ 中共尾}.
$$

所得正是 $a$，违反 (1)。这证明 (6)。因此对任意固定的正则 $\lambda\ge r$，取 $\eta=\lambda$，则 $F_\eta$ 的某个尾部不含 $P_a$ 中共尾数为 $\lambda$ 的点，因 $\operatorname{cf}\alpha\in\operatorname{ran}e$。

若希望在 (6) 中同时令 $\eta$ 取遍 $\alpha$ 以前的全部序数，必须控制真值表 $T_\eta$ 的对角使用。集合多个测试可以同时放入一个新测试的参数。对真类多个这样的表，尚不能这样做。故以上结论仍允许 $P_a$ 在每个测试上有任意大的共尾数，而对每个单独的高共尾数都有相应的失败测试。
