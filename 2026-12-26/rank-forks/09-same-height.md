# 09　相同域和相同目标的精确比较，平稳集保持的界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [08](08-tail-model.md) 的 $S=\mathrm{HOD}_x\subseteq S^+=\mathrm{HOD}_a$，$T(\gamma)=V_\gamma^S$，$P\subseteq T(\theta)$，$I:T(\theta)\to P$。$x$ 是低迹的尾等价类，$a$ 是首项。下文等式中的 $I$ 也用于 [07](07-wellfounded-limit.md) 的序数取像。

## 1　更精确的界

对 $\gamma<Z$，$I(\gamma)$ 是 $\omega\times\gamma$ 的部分满射像。事实上 $q_n$ 最终固定 $\gamma$，后续各层的 $\gamma$ 以下位置就表示了直接极限中 $I(\gamma)$ 以下的全部序数。因此对任意外界不可数基数 $\lambda<Z$，

$$
 I[\lambda]\subseteq\lambda,\qquad \sup I[\lambda]=\lambda.
$$

只用良序集合的无限基数乘法。若再有 $\operatorname{cf}^V(\lambda)>\omega$，则

$$
 I(\lambda)=\lambda . \tag{1}
$$

因为 $\beta<I(\lambda)$ 可在充分晚的每一层用低于 $\lambda$ 的序数代表，整条可数轨道由某个 $\gamma<\lambda$ 严格界住。再在固定 $\gamma$ 的晚层看，$\beta<I(\gamma)<\lambda$。不适用于 $\delta,\theta$ 的正是这一步。

特别在 [08 (4)](08-tail-model.md) 中

$$
 \sigma_n=\kappa_n=I(\kappa_n).
$$

令 $P_n=P\cap V_{\kappa_n}$。对任意 $m\ge n$ 都有

$$
 i_n=I\restriction T(\kappa_n):T(\kappa_n)\longrightarrow P_n,\qquad
 h_{m,n}=J_m\restriction T(\kappa_n):T(\kappa_n)\longrightarrow P_n .
 \tag{2}
$$

两者是初等嵌入。第一张直接来自 $I(T(\kappa_n))=P_n$。对 $m>n$，$q_k$ 在 $k\ge m$ 时全固定 $\kappa_n$，故 $J_m(T(\kappa_n))=P_n$。对 $m=n$，$J_n(T(\kappa_n))=P$，但 $J_n$ 逐点像落在 $P_n$，这可由 [08 (3)](08-tail-model.md) 的不动点或各后续层的秩界得到。又 $T(\kappa_n)\prec T(\theta)$，沿 $I$ 得 $P_n\prec P$。故 $m=n$ 时也成立。

$i_n\in S$，而 $h_{m,n}\in S^+\setminus S$。前一项由 08 §2，后一项的正部分由 08 §4。若 $h_{m,n}\in S$，其在序数上的值域 $C_m\cap\kappa_n$ 也在 $S$，故充分晚的 $q_k$ 将该集送到自身。但这些 $q_k$ 已逐点固定该集，于是逐点固定其序型 $\kappa_n$，矛盾。两张图分别以 $\delta,c_m$ 为临界点，且

$$
 h_{m,n}\circ h_{m,n}=i_n\circ h_{m,n}.
 \tag{3}
$$

因为 $h_{m,n}$ 的全部输出都由自第 $m$ 层起的每张 $q_k$ 固定，故在这些输出上 $J_m$ 和 $I$ 同值。还对任意 $\alpha<\kappa_n$ 有 $i_n(\alpha)\le h_{m,n}(\alpha)$。

这样 [08 §4](08-tail-model.md) 的域高差别可以完全消去，仍有图所属模型的差别。不可从 $h_{m,n}$ 属于 $S^+$ 直接推出它是 $T(\kappa_n)$ 在 $S$ 中的一个类。特别不能直接套用 [Goldberg 的同目标唯一性定理](https://arxiv.org/pdf/2103.13961#page=5)。

## 2　在 $\theta$ 处保持平稳性

对 $S^+$ 中任意 $f:\theta\to\theta$，有 $S$ 中的 $g:\theta\to\theta$ 逐点严格超过它。给出 $f$ 的一份以 $a$ 和序数为参数的定义，允许该参数在 $X$ 里任意变化，只保留产生从 $\theta$ 到 $\theta$ 的函数的输入。对每个 $\xi$，所得全部函数在 $\xi$ 的值在 $\theta$ 内有界，因为从 $X$ 不能 OD 地共尾映入 $\theta$，见 [02 §2](02-separated-pair.md)。取各值加一的上确界就给出 OD 函数 $g$。

因此 $S$ 认为在 $\theta$ 平稳的集合在 $S^+$ 中仍平稳。对任意 $S^+$ 的 club 取首个更高点函数，再取上述 $g$ 的极限封闭点，它们构成 $S$ 的 club，且在原 club 内。这项论证类似于[全局迭代稿的统一覆盖](../reinhardt/14-all-iterates-and-inaccessibility.md)。

## 3　在低于 $\theta$ 的大正则处必破坏平稳性

若 $\delta<\lambda<\theta$ 且 $\lambda$ 是 $S^+$ 中的正则基数，则存在一个 $S$ 中在 $\lambda$ 平稳的集合，在 $S^+$ 中不再平稳。$\lambda$ 可以取任何 $\kappa_n$。

取 $m$ 充分大使 $q_m(\lambda)=\lambda$。由 $\pi_\lambda[a_m^+[X]]$ 可在 $S^+$ 中恢复 $q_m\restriction\lambda$。$S$ 是 $S^+$ 的内模型，故 $\lambda$ 在 $S$ 也正则。又 $q_m$ 将 $T(\theta)$ 送到自身，它的限制是这个集合结构的初等嵌入。因此在 $T(\theta)$ 中取长度 $c_m$ 的平稳分割，分割的是 $\lambda$ 以下共尾性 $\omega$ 的序数。这里 $S$ 满足 ZFC，$c_m<\delta<\lambda$，可用 [Solovay 平稳分割定理](https://personal.science.psu.edu/txj1/preprints/stat.pdf#page=6)。此特例可直接对每个这样的 $\alpha$ 选一条共尾列 $b_n(\alpha)$。若每个 $n$ 的平稳纤维数都小于 $\lambda$，这些纤维的值合在一起有共同上界 $\beta<\lambda$。但有某个 $n$ 使 $b_n(\alpha)>\beta$ 的点平稳，在其中应用压低引理即矛盾。于是有 $\lambda$ 个不交平稳集，取前 $c_m$ 项并将余下全部点并入第一项即可。沿 $q_m$ 搬运，记新分割的第 $c_m$ 项为 $A$。这是 $S$ 的平稳集。

在 $S^+$ 中取 $q_m\restriction\lambda$ 的极限封闭点 club。若 $\alpha$ 同时在其中和 $A$ 中，因 $\alpha$ 在 $S$ 有可数共尾列，沿图搬运知 $q_m(\alpha)=\alpha$。取原分割中含 $\alpha$ 的一项，下标 $\xi<c_m$ 被固定。于是新分割的第 $\xi$ 项也含 $\alpha$，与分割不交矛盾。

这个论证只要得到 $S$ 中的一个 club 包含于该封闭点集就已矛盾。因此在 $S$ 中甚至没有一个 $\lambda\to\lambda$ 函数最终逐点界住 $q_m\restriction\lambda$。若有，取该函数的极限封闭点并去掉一个有界初段就够了，初段上遗漏的全部像也被某个 $\lambda$ 以下的序数界住。

## 4　排除低秩补码

本节令 $\delta<\lambda<\theta$ 为外界正则基数。若 $Y$ 是一个 OD 集合且 $\Theta(Y)\le\lambda$，对于 $z\in Y$，在 $\mathrm{HOD}_{x,z}$ 中的每个 $\lambda\to\lambda$ 函数都能被 $S$ 中的函数逐点严格界住。这里 $\Theta(Y)$ 是外界的最小非部分满射像。证明仿第 2 节，保持 $x$ 不变而让 $z$ 在 $Y$ 中变化即可。$\Theta(Y)\le\lambda$ 与外界正则性一起保证像集有界。

于是不存在这样的 $z$ 使 $q_m\restriction\lambda\in\mathrm{OD}_{x,z}$。尤其取 $\lambda=\kappa_n$，$Y=B$，$m>n$。即使已经给了整个低作用序列的尾等价类 $x$，再加任意一个 $V_b$ 中的参数仍不能恢复任何一个 $a_m$，因为恢复该参数就可以用 $\pi_{\kappa_n}$ 恢复 $q_m\restriction\kappa_n$。取 $n=0$ 时覆盖 $m\ge1$，$a_0$ 也不可能恢复，因为由它可恢复 $a_1$。
