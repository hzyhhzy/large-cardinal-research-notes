# 良序族中所有小 $X$ 子集的并，以及任意序数集的窄族

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [143](143-all-small-rank-parameters.md)。除提及外层外都在 $M$ 中，$\nu=\lambda^+$，$\gamma>\nu$。

## 1. 去掉良序下标的上界

设 $\langle A_i:i\in I\rangle$ 是可良序下标的一族 $X$ 子集，且每个 $A_i$ 大小至多 $\lambda$。则

$$
                         \left|\bigcup_{i\in I}A_i\right|
                                                          \le\lambda. \tag{1}
$$

先将下标集按一个指定良序改为序数。逐项删去在此前出现过的成员，丢掉空项。若仍有至少 $\nu$ 项，取最初 $\nu$ 项，用 143 式 (3) 得其并大小至多 $\lambda$。但它们两两不交且非空，该并可满射到 $\nu$，矛盾。故至多 $\lambda$ 项，再用 $\mathrm{AC}_\lambda$ 即可。

特别地，任意从 $X$ 到序数的函数一定有一个纤维含 $X$ 的一份连续单射像。否则由 [142](142-small-base-classification.md) 的完美集性质，每个纤维大小至多 $\lambda$，违背 (1)。不需要给每个纤维配一个统一的枚举函数。

## 2. 大小严格小于 $\lambda$ 的序数集族可同时良序

设 $\langle T_i:i\in I\rangle$ 是可良序下标的一族集合，每个 $T_i$ 的成员都是序数集，且 $|T_i|<\lambda$。则 $\bigcup_i T_i$ 可良序。

对每个 $i$ 取

$$
       F_i=\{\min(x\triangle y):x,y\in T_i,\ x\ne y\}.
$$

这是统一定义的，且 $|F_i|<\lambda$。其序型严格小于 $\lambda$。将 $x\in T_i$ 送到 $x\cap F_i$ 按 $F_i$ 递增枚举反读的码，是一致定义的单射到 $V_\lambda$。固定一个 $V_\lambda$ 的良序即可同时良序全部 $T_i$，再按最先出现的位置良序并集。

也可允许 $|T_i|\le\lambda$，只要 $\operatorname{otp}F_i$ 有共同的严格上界 $\rho<\nu$。此时预先取固定的单射 $\rho\to\lambda$，将全部标码看成 $X$ 成员。由 (1)，所有实际使用的码的并集（即所有下标的码集取并）大小至多 $\lambda$。这又足以给同时良序。若仅知每个 $|T_i|\le\lambda$，$F_i$ 的序型可能在 $\nu$ 共尾，上述固定注入的步骤没有根据。

## 3. 从初段良序到整族良序

设 $\xi<\Theta$ 共尾度大于 $\lambda$，$T\subseteq\mathcal P(\xi)$，对 $\alpha<\xi$ 记 $T_\alpha=\{t\cap\alpha:t\in T\}$。若一条共尾列上的各 $T_\alpha$ 可同时良序，则 $T$ 可良序。

取 $\tau=\operatorname{cf}\xi$ 和递增共尾列 $(\alpha_i:i<\tau)$ 满足上述条件，记 $<_i$ 为同时所给良序。由 [110](110-filter-extension.md) 所用 Goldberg 定理，将 $\tau$ 上的尾滤子延拓为 $\nu$ 完备超滤子 $D$。对 $x,y\in T$ 令

$$
        x<y\iff\{i<\tau:x\cap\alpha_i <_i y\cap\alpha_i\}\in D.
$$

两个不同集合在终段有不同截断，故这是严格线性序。若有可数严格降链，由 $D$ 可数完备在某个共同下标得到 $<_i$ 的降链，矛盾。由 DC 得良序。

特别取 $\xi=\nu$，若各层 $|T_\alpha|\le\lambda$ 且在一条共尾列上第 2 节的 $\operatorname{otp}F_\alpha$ 有共同的严格上界 $\rho<\nu$，便有上述良序。实际上这时各层可以同时单射到 $\lambda$，在 $D$ 下每个分支的码几乎处处为某个常值，由 $D$ 的 $\nu$ 完备性。所以 $|T|\le\lambda$。这里不能将“同时单射到 $\lambda$”换成“同时给出某种良序”，因为各良序的序型未必一致有界。
