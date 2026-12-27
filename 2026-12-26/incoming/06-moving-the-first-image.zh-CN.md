# 06　第一层像里就必须出现无界多被移动的点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇严格加强 [05](05-fixed-cut-game.zh-CN.md) 的不相容结论。第 1 级逐点固定已不可能。只需任意高处各有一张图，无需前后图相容。直接证明的关键观察由研究 [固定方程](../stronger-ranks/07-stationary-equations.md) 的同事给出。第 2、3 节另给选择内模型中的平稳性加强。结论不排除第 0 级，也不直接排除 [Q](../cross-checks/incoming/02-club-cuts.zh-CN.md)。

## 1　命题

在 ZF 中设 $\Lambda$ 为闭高度，从任一低处 $V_\eta$ 的子集到 $\Lambda$ 的函数都有界。设 $D\subseteq\Lambda$ 是无界的无限极限序数集，$\theta<\min D$。假定存在任意高的 $\beta<\Lambda$ 和初等图

$$
 t:V_\beta\longrightarrow V_\beta,\qquad
 \operatorname{crit}(t)<\theta,\qquad
 D\cap\beta\subseteq\operatorname{Fix}(t).
 \tag{1}
$$

不要求 $\beta\in D$，也不要求全部图有相同临界点。以下可取 $\beta$ 为极限，若未作此约定，只需在足够高的 D 点截断。

**结论。** 有一组共尾于 $\Lambda$ 的 $\gamma$，使得对每个这样的 $\gamma$ 和所有充分高的 (1) 中的 $t$，均有

$$
      t(\gamma)=\gamma,\qquad
      \{\xi\in t(D\cap\gamma):t(\xi)>\xi\}
                         \text{ 在 }\gamma\text{ 中无界}.
 \tag{2}
$$

**直接证明。** 在 D 的任意指定尾段取最先的 $\theta\cdot\omega$ 项，上确界记为 $\gamma$。闭性保证 $\gamma<\Lambda$。每个高度超过 $\gamma+\omega$ 的 (1) 中的图都固定 $\gamma$，因为有一列从上述各项中取得的可数共尾序列。记 $c=\operatorname{crit}(t)$。在上述各项的任意更晚尾段取最先的 c 项，上确界记为 $\alpha<\gamma$。临界点 c 正则，否则一条长度小于 c 的共尾序列逐点固定，不可能移动 c。于是 $\operatorname{cf}\alpha=c$，故 $t(\alpha)>\alpha$，因为固定 $\alpha$ 会固定它的共尾度。

$D\cap\alpha$ 在 $\alpha$ 中共尾，因此 $t(D\cap\alpha)$ 在 $t(\alpha)$ 中共尾。它在 $(\alpha,t(\alpha))$ 中的点 $\xi$ 都属于 $t(D\cap\gamma)$，并且 $t(\xi)\ge t(\alpha)>\xi$。甚至存在 $\eta<\xi$ 使 $t(\eta)>\xi$，取 $\eta=\alpha$ 即可。由 $\alpha$ 可任意接近 $\gamma$ 得 (2)。

以上只用了 D 中能取出这段序列及一张足够高的图。下两节用不同的 $\gamma$，进一步说明在一个包含 $t(D\cap\gamma)$ 的选择内模型中有一组该模型认为平稳的 $\xi<\gamma$，每个 $\xi$ 都有 $\zeta<\xi$ 使 $t(\zeta)>\xi$。

因此在 (1) 中再要求 $t^+(D\cap\beta)$ 逐点固定就立即矛盾。对足够高图用 (2) 的任一见证 $\gamma$，这批点已出现在 $\gamma$ 截段中。[05](05-fixed-cut-game.zh-CN.md) 的 $G_1$ 乃至它的无相容性版本均被排除。05 的有限逐层推论在 $m\ge 1$ 时因而没有可用的前提，那里保留下来的独立工具是分层树失败秩的有界性。

## 2　找到正则的固定指标

先在 $V_\Lambda$ 内取得无界多个正则基数。以下的初等截段论证是 [Goldberg，Proposition 2.1](https://arxiv.org/pdf/2106.05916#page=5) 最小反例方法的局部形式。

$V_\Lambda$ 满足 ZF，且有 club 多 $\xi<\Lambda$ 满足 $V_\xi\prec V_\Lambda$。对每个公式及每个已定参数组，取一旦存在就有见证的最小秩界。对同一低秩中所有参数组和公式同时取上界，闭高度假设保证仍小于 $\Lambda$。取对这个函数封闭的极限点即可。从任意给定下界开始，让 D 的成员和这个 club 的成员严格递增交错，取长度 $\omega$ 的上确界 $\xi$。于是 $V_\xi\prec V_\Lambda$，且每个 (1) 中高度足够的 $t$ 都固定 $\xi$，因为它固定其中给定的共尾 D 列的每一项。

记 $\mu=\min D$。在充分高的图中
$\lambda_t=\sup_{n<\omega}t^n(\operatorname{crit}(t))\le\mu$，且 $t(\lambda_t)=\lambda_t$。故有一个固定的 $\lambda\le\mu$ 是任意高图的 $\lambda_t$。否则把各 $\lambda$ 对应的最小高度界取上确界，得到 (1) 的统一上界。

对每个 $\alpha>\lambda$，在 $V_\Lambda$ 内考虑这样的证书。它是一张初等自图 $v:V_\eta\to V_\eta$，其中 $\eta$ 为极限，$\alpha+\omega<\eta$，$v(\alpha)=\alpha$，临界序列上确界为 $\lambda$，并且在 $\alpha$ 与 $\eta$ 之间有任意多的 $v$ 固定极限高度。更精确地说，对每个 $n<\omega$，都有 $n$ 个固定高度 $\alpha+\omega<\eta_1<\cdots<\eta_n<\eta$，相邻间隔大于 $\omega$。

若有 $\alpha$ 无此证书，取最小者。取 $\xi>\alpha+\omega$ 由前述交错给出，使 $\alpha$ 与 $\xi$ 之间有任意多的适当 D 切点。再取 $\lambda_t=\lambda$ 且高度足够的 $t$。因为 $\alpha$ 在 $V_\xi$ 中同样由 $\lambda$ 唯一定义，$t|V_\xi$ 固定它。于是 $t|V_\xi$ 本身就在 $V_\Lambda$ 中见证所否认的性质。

现在给定 $\zeta<\lambda<\alpha$，选一张这样的 $v$。由其临界序列取 $n$，使第 $n$ 次像已超过 $\zeta$。从这一张图的固定点中选取上述有限组 $\eta_1,\ldots,\eta_n$。把 $v|V_{\eta_n}$ 作为集合沿 $v$ 搬运，得 $V_{\eta_n}$ 上的一张初等自图。它仍固定 $\alpha$ 和其余预留高度，临界序列移去首项，因为原临界序列的每项都由图和有限下标给定。对所得图重复这一步，共作 $n$ 次，最后限制到 $V_\alpha$。这样获得临界点在 $(\zeta,\lambda)$ 的初等自图，证明在 $V_\Lambda$ 中 $\lambda$ 是 rank Berkeley 基数。

由 [Goldberg，Theorem 2.20](https://arxiv.org/pdf/2106.05916#page=11)，在 $V_\Lambda$ 内有无界多个正则基数。以下只用这条结论，可以直接把它作为前提而省去以上段落。取任意 $\nu\in D$，令 $\delta$ 为 $V_\Lambda$ 中大于 $\nu$ 的最小正则基数。取足够高的 $\xi$ 后，$\delta$ 在 $V_\xi$ 中由 $\nu$ 唯一定义，故所有充分高的 $t$ 都固定 $\delta$。

## 3　奇异高度上的分拆

令 $B$ 为 D 的前 $\delta$ 项的集合，$\gamma=\sup B$，于是 $B=D\cap\gamma$，$\operatorname{cf}\gamma=\delta$。上界 $\gamma<\Lambda$ 由闭性。对 (1) 中充分高的 $t$，令 $b:\delta\to B$ 为递增枚举。因为 $t(\delta)=\delta$，且 $t(b)(t(i))=b(i)$ 对每个 $i<\delta$ 成立，故 $t(\gamma)=\gamma$ 且 $A=t(B)$ 在 $\gamma$ 共尾。

再取充分大的 $\xi$ 如第 2 节，在 $V_\xi$ 内考虑 $L[B]$ 和 $L[A]$。两者都满足 ZFC，因参数是序数集合。$t|V_\xi$ 在这两个内模型间给出初等映射，原因是把任何固定公式相对化到由相应参数定义的内模型。两模型都认为 $\gamma$ 有正则共尾度 $\delta$，由其各自的枚举及外界的正则性可知。

在 $L[B]$ 中将 $S^\gamma_\omega$ 分成 $\delta$ 个平稳集，记为 $(S_i:i<\delta)$。这只需内部选择。具体地，首先对正则 $\delta$ 的每个可数共尾极限序数选一条递增共尾 $\omega$ 列。存在某个坐标，在无界多个不同值上其纤维平稳。否则对每个坐标，这些值共同有界，压低引理给出在某个 club 上该坐标于可数共尾点有界。可数个界和 club 可合并，违反共尾性。把这些平稳纤维补成 $\delta$ 份分拆。再用从 $\delta$ 到 $\gamma$ 的递增连续共尾函数推送各份，所得集合在 $\gamma$ 仍平稳且只含可数共尾点。把其余可数共尾点归入其中一份即可。

设 $(S'_i:i<\delta)=t((S_i:i<\delta))$，令 $c=\operatorname{crit}(t)$。在 $L[A]$ 内 $S'_c$ 平稳。它的每一个成员 $\xi_0$ 都被 $t$ 移动。若 $t(\xi_0)=\xi_0$，由内模型之间的初等性，$L[B]$ 也认为 $\xi_0$ 的共尾度是 $\omega$，故它在某个 $S_i$ 中。于是 $\xi_0\in S'_{t(i)}$，与 $c$ 不在 $t$ 的值域矛盾。

每个这样的 $\xi_0$ 在外部同样有可数共尾度。因此 $t(\xi_0)=\sup t[\xi_0]>\xi_0$，有 $\zeta<\xi_0$ 使 $t(\zeta)>\xi_0$。取 $S'_c$ 中任意高的 A 的极限点 $\xi_0$，则 $A\cap[\zeta,\xi_0)$ 的所有成员都被移过 $\xi_0$。这就证明 (2)。还可将 A 换成 $L[A]$ 内任意共尾于 $\gamma$ 的序数集合。

该分拆论证与 [已有笔记 13 的支配障碍](../reinhardt/13-ordinal-parameters-and-fibres.md) 使用相同的基本思想。本篇在奇异高度 $\gamma$ 上做分拆，所需正则点仅作为给定切点集的枚举长度。没有把选择内模型中的平稳性提升成外界平稳性。
