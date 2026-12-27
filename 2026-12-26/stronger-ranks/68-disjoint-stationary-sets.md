# 68　同一低迹给出 $K$ 个不交平稳集，每个都在平稳多的正则点含有相对闭无界集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里全部平稳性都在 $W'$ 内计算。用 [67](67-the-last-surviving-colors.md) 的递归加上统一幂集编号，得到一种对闭无界滤的分割。它同时给出一类像不能在同一正则点出现的限制。

## 一　可以加入的参数

取 [32](32-uniform-coding.md) 的 $\Pi=\langle\pi_\zeta:\zeta<K\rangle$，其中 $\pi_\zeta:X\twoheadrightarrow\mathcal P(\zeta)$。如 54 将整表取在 $T_d$。在 67 的递归中将 $\Pi$ 作为附加参数。对每个候选 $N=N_C$ 和 $\alpha=\Theta^N(X)$，另要求

* $\alpha>d$ 在当前环境中也是正则基数；
* $\Pi\restriction\alpha\in N$，在 $N$ 内作相应计算时使用它，且每张见证自图固定它。

仍可进行 67 的证明。确实，真模型 $N_D$ 中 $\Pi$ 的原像为 $\Pi\restriction\sigma$，因为对 $\zeta<\sigma$ 其所有输入和输出都在被 $\iota_0$ 固定的 $H_\sigma$ 中。用 10 时再要求低族固定种子 $d$ 处代表整张表的函数码，即可使诱导图固定该原像。正则性由旧稿 24 的定理。参数都在 $T_d$，仍能应用 61 的平稳性判据。

于是仍有 $m,\delta_*,\eta_0$。对每个 $\eta_0\le\eta<K$ 都有平稳多的正则 $\alpha>\eta$，其上一族模型和图满足 67 的结论，特别是在同一个模型上有

$$
                      \sup_q q(\delta_*)=\tau>\eta ,
                      \qquad \operatorname{crit}(q)=m<d .
$$

这里 $\tau$ 和模型随见证而变。

## 二　先取一张固定低迹

对 $a:V_d\prec V_d$，令 $T(a,\gamma)$ 为如下正则基数 $\alpha<K$ 所成集合。在 $\alpha$ 处存在第一节的一份见证，其某张图 $q$ 满足

$$
                     q\restriction V_d=a,\qquad q(\delta_*)=\gamma .
$$

见证所对应的 $\eta$ 可以变化。于是存在一张固定的 $a$ 使

$$
                   Z_a=\{\gamma<K:T(a,\gamma)\text{ 平稳}\}
$$

在 $K$ 中无界。

证明对任意大的 $\eta<K$ 用第一节。对平稳多的 $\alpha$ 存在一份见证使 $q(\delta_*)>\eta$。低迹由 $X$ 编码，因此按 [51 第三节](51-stationary-complete-levels.md) 的小交和统一取避开闭无界集的论证，某一个 $a$ 在平稳多的 $\alpha$ 上可用。固定这个 $a$，在每个这样的 $\alpha$ 取可用的最小 $q(\delta_*)>\eta$。它小于 $\alpha$，按压即有一份公共的 $\gamma>\eta$ 使 $T(a,\gamma)$ 平稳。这证明 $\bigcup_a Z_a$ 无界。若每个 $Z_a$ 各自有界，用 $X$ 编号的最小界就会共尾于 $K$，矛盾。

以后固定上述一个 $a$，写 $a^+$ 为其在 $X$ 上按有界截段取并的延伸。每张有关的 $q$ 在 $X$ 上都等于 $a^+$。

## 三　不交集和反射点

对每个 $\gamma\in Z_a$，定义 $F_\gamma$ 为满足以下条件的 $\zeta\in(\delta_*,K)$ 所成之集。

$$
       \operatorname{cf}\zeta=\omega,\qquad
       \forall x\in X\quad
            \pi_\zeta(x)=\delta_*
                 \ \Longrightarrow\ \pi_\zeta(a^+(x))=\gamma .
                                                               \tag{1}
$$

每个 $\pi_\zeta$ 覆盖作为子集的序数 $\delta_*$，故这些 $F_\gamma$ 两两不交。

对任意 $\alpha\in T(a,\gamma)$，$F_\gamma\cap\alpha$ 包含某个 $\alpha$ 上闭无界集的全部可数共尾度点。取见证图 $q$。$\alpha$ 正则，所以

$$
          C_q=\{\zeta\in(\delta_*,\alpha):q[\zeta]\subseteq\zeta\}
$$

含一个闭无界集。对其中可数共尾度的点 $\zeta$，在 $N$ 中也有一条可数共尾列。因为 $\Pi\restriction\alpha\in N$ 且 $X$ 全部保留，故对每个 $\beta<\alpha$，$\mathcal P(\beta)^{W'}\subseteq N$。用小于 $\alpha$ 的序数编码共尾列的图即可。于是 $q(\zeta)=\zeta$，沿 $q$ 搬运 $\pi_\zeta(x)=\delta_*$ 得 (1)。

因此 $F_\gamma$ 在 $K$ 内平稳。给定闭无界集，取 $\alpha\in T(a,\gamma)$ 是它的聚点，再在 $\alpha$ 处与上述闭无界集相交，取一个共尾度 $\omega$ 的点即可。因 $Z_a$ 无界且 $K$ 正则，按其递增枚举就有 $K$ 个两两不交且有上述反射性质的平稳集。

## 四　两种不能共存的现象

若 $\gamma\ne\gamma'$ 且 $\alpha\in T(a,\gamma)$，则 $T(a,\gamma')\cap\alpha$ 在 $\alpha$ 中非平稳。因为第三节所用闭无界集的聚点中，任一正则不可数的 $\beta$ 都仍让 $F_\gamma\cap\beta$ 包含某个闭无界集的全部可数共尾度点，不可能再有同样性质的 $F_{\gamma'}\cap\beta$。特别地，两个不同的 $T(a,\gamma)$ 不相交。

其次，若有另一张初等图作用在同一正则段，固定 $a,\delta_*,\Pi\restriction\alpha,d$，且其低于 $\alpha$ 的限制属于 $W'$、所有相应的低序数幂集都可用，则它必须固定 $\gamma$。取该图和见证图共同的一个大于 $\delta_*$ 的可数共尾度固定点 $\zeta<\alpha$，由 (1) 及所保留参数，$\gamma$ 可由 $\zeta$ 和这些参数唯一读出。这里要求两张图在共同的正则段上确有可用的闭无界固定点检验。不能单由 $K$ 在 $W'$ 中正则，把 $V_L$ 中的外部自图也这样处理，因为 $K$ 在后者的共尾度是 $\omega$。
