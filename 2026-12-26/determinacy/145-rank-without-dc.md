# 不加 DC 的秩界、全序数编号及两种选取要求

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

只假设 ZF 和 $\mathrm{AD}_{\mathbb R}$。沿用 [141](141-real-rank-game.md)、[142](142-regular-fubini.md) 的 $S,m$ 和记号。先把两个问题分开。一个是某个具体的商关系是否良基，另一个是按截面取商能否把目标每一个点取到。后者本来就是两个线序之间的问题，不用先假定它们都是良序。

## 1. 原始文献给出的界线

[Wilson 的博士论文 Corollary 1.2.8](https://www.math.uci.edu/~twilson/thesis.pdf#page=15) 证明 $j_m(\omega_1)=\Theta$，所在背景含 $\Theta$ 正则和 $V=L(\mathcal P(\mathbb R))$。其证明用泛型超幂，并明引正则性。[Adolf、Sargsyan、Trang、Wilson、Zeman，§2.3，式 (2.1)](https://arxiv.org/pdf/2111.06220#page=12) 将此等式列为基础事实，所引证明仍是 Wilson 上述 §1.2，且该节[前一页开头列出的假设](https://arxiv.org/pdf/2111.06220#page=11) 也包括这两项。故不把等式本身作为首创主张。以下直接论证说明它连同联合表界在没有这两项和全 DC 时仍成立。

单独假定 $\mathrm{AD}_{\mathbb R}$ 已有 $\mathrm{DC}_{\mathbb R}$，由实数上的全关系统一化立即推出。全 DC 则不可这样取得。关于 Solovay 的 $\operatorname{cf}\Theta=\omega$ 相对一致性结果，见 [Trang–Wilson，Theorem 1.6 附近的正向证明](https://sites.cos.unt.edu/~ntrang/SpctPR.pdf#page=6)。在有关段落中也明确区分了两种 DC。

## 2. 低商已经是良序

这里给出使用选择的逐项核对。把闭无界基取成至多可数多项实数有限元操作的闭包集合，包括常元。单个基集总非空，从任一点出发反复生成即可。有限交仍有这类基集。对 $A\subseteq S$，两人轮流报实数，以最终值域是否属于 $A$ 作胜负。胜策对应的全部有限历史应答操作给出一份闭包基集。任一对这些操作封闭的非空可数 $s$ 都可由无策略的一方枚举，最终值域恰为 $s$。确定性于是给出超滤性。

若一列 $A_x\in m$ 已给，$x\in\mathbb R$，每个单独的 $A_x$ 都可由 II 保证，只要用一份闭包规则不断处理新出现的有限元组。现在让 I 先报 $x$，随后要求 II 保证总值域属于 $A_x$，把参数本身也计入值域。I 不可能有胜策，故 II 有统一胜策。取该胜策在参数及有限实数历史上的应答操作为闭包规则，便得一份共同基集，使其中每个 $s$ 都对所有 $x\in s$ 满足 $s\in A_x$。这是正规性，未同时选取各个 $A_x$ 的闭包见证。令 $x$ 取各个固定的自然数标签，再要求这些标签全在 $s$ 内，就得到可数完备性。任一固定实数作常元得到细性。

现在用 141 对 $\omega_1$ 值函数先取线序商。其式 (2) 仍有效。对固定 $p:\mathbb R\to\lambda$ 满射，$\lambda<\Theta$，每个低于 $r_\xi$ 的点都由某个 $r_\eta,\ \eta<\xi$ 给出。这证明了到 $[r_\lambda]_m$ 为止已经是良序。141 第 3 节树的全部节点有实数码，故 $\mathrm{DC}_{\mathbb R}$ 足以把非良基转为一条分支。可数个可数序数的上界仍可数，因为可以对其良序码用实数上的可数选择。其余构造只在单次检验时为单个可数样本取枚举。因此该节证明每个商点都低于某个已经处理的 $[r_\lambda]_m$。全商是这些良序初段的并，遂有

$$
                       {}^S\omega_1/m\ \simeq\ \Theta .            \tag{1}
$$

这里不先假设任意超幂良基。

## 3. 外面再套任意序数编号，界仍不变

**引理。** 对任意序数 $\tau$ 及其与 $\mathbb R$ 的乘积的非空满射像 $Y$，每个函数

$$
                         h:Y\to\mathcal P(\mathbb R)
$$

的值域是实数的满射像。

理由如下。没有一份序数编号的实数集列 $\vec B$ 在 Wadge 等级上共尾。否则每个实数集都是某个 $B_\xi$ 的连续逆像，由 $\vec B$、序数及一个实数可定义。考虑关系

$$
                   R(x,y)\ \Longleftrightarrow\
                         y\notin\mathrm{OD}(\vec B,x).
$$

对每个 $x$ 存在这样的 $y$，因为从固定参数序数可定义的实数可以良序，而 AD 排除全体实数的良序。取一份统一化 $u$。若其图由 $\vec B$、序数和一个实数 $z$ 定义，则 $u(z)$ 从同样参数可定义，矛盾。该经典论证见 [Caicedo 等，Remark 2.5](https://paulblarson.github.io/AIM-Pmax-revised.pdf#page=8)。

现在对 $h$ 先拉回到 $\tau\times\mathbb R$，将每一行 $\mathbb R\to\mathcal P(\mathbb R)$ 编成一个实数集。由刚证的事实，整列行码都严格 Wadge 低于同一个实数集 $B$。取一份连续规约的实数码，再取一个实数指定截面，便能得到任意一项。若所解出的集不在值域，补一个固定成员。全程无需同时给序数多行选择连续规约。

**推论。** 对上述任一 $Y$，表 $f:Y\times S\to\omega_1$ 满足

$$
                    \sup_{y\in Y}[f(y,\cdot)]_m<\Theta .            \tag{2}
$$

反过来，任一有界于 $\Theta$ 的商点列均有单一的表。证明只须用实数到 $S,\omega_1$ 的固定满射将图拉回，借引理把实际出现的函数改用实数编号，再用 141。反向仍用 141 的标准代表。特别地，没有同时实现 $\Theta$ 个不同商点的序数编号表。这里允许 $\Theta$ 正则，也允许任意奇异共尾度。

## 4. 二重商和逐项同时选取的精确分岔

对任一超滤 $U$，用 $T_U(\xi)$ 记 $\xi$ 值函数模 $U$ 的**线序**。设 $U$ 的底集 $Y$ 如第 3 节。由 (1)、(2)，自然截面映射

$$
       \Phi_{U,m}:T_{U*m}(\omega_1)\longrightarrow T_U(\Theta)
$$

的值域按通常的初段认同恰为

$$
                        \bigcup_{\eta<\Theta}T_U(\eta).             \tag{3}
$$

正向由 (2)，反向对每份有界的代表取标准表即可。对模 $U$ 有界的代表先把例外点改零。这些陈述都只涉及已存在的某一条函数。

**定理。** 以下两种要求的准确条件分别如下。

* $\Phi_{m,m}$ 满射，当且仅当 $\operatorname{cf}\Theta=\omega$ 或 $\Theta$ 正则。这还等价于对每个底集为实数非空满射像的可数完备 $U$，$\Phi_{U,m}$ 满射。
* 每个 $g:\mathbb R\to\Theta$ 都能由一份表 $f:\mathbb R\times S\to\omega_1$ 逐点实现，即 $g(x)=[f(x,\cdot)]_m$ 对全部 $x$ 成立，当且仅当 $\Theta$ 正则。

证明第一项。若 $\operatorname{cf}\Theta=\omega$，则对每个可数完备 $U$，任一到 $\Theta$ 的函数在某一共尾序列的某一项以下取值于大集，从 (3) 得满射。若 $\Theta$ 正则，任一实数满射像到 $\Theta$ 的函数本身有界。反过来，若 $\omega<\rho=\operatorname{cf}\Theta<\Theta$，取满射 $p:\mathbb R\to\rho$ 及严格递增共尾 $q:\rho\to\Theta$。则 $s\mapsto q(\sup p[s])$ 给出一个在 $m$ 下无界的代表。此处 $\rho$ 正则不可数，故 $\sup p[s]<\rho$，并且对每个给定常值界，细性使该代表几乎处处超过此界。于是 (3) 缺点。

证明第二项。正则时用 141 标准表。当 $\Theta$ 奇异时，对 $\rho=\operatorname{cf}\Theta$ 取 $p,q$ 如上，函数 $q\circ p$ 无界，违反 (2)。这里 $\rho=\omega$ 也同样。

所以在 $\operatorname{cf}\Theta=\omega$ 的情形，取二重商后的满射要求与实数逐点同时选取确实不同。若补回全 DC，$\operatorname{cf}\Theta=\omega$ 被排除，恢复 142 的结论。

## 5. 良基性另行核对

(1) 的良基性是上述直接证明的一部分。(3) 的一般结论以线序表述。若再假定 $\mathrm{AD}^+$，可由 [Chan、Jackson、Trang，Fact 2.4](https://williamchan-math.github.io/papers/infty_borel_codes_natural_models.pdf#page=7) 知道 $T_m(\eta)$ 对 $\eta<\Theta$ 良基。实际在 $N=L(\mathcal P(\mathbb R))$ 中使用该事实。$N$ 有相同实数、实数集、$\Theta$，故 $\mathrm{AD}_{\mathbb R}$ 向下成立。关于 $\mathrm{AD}^+$ 可直接假定它在 $N$ 中成立，或用其对包含全部实数集的该内模型的标准传递。实数到 $\eta,S$ 的满射使每个 $S\to\eta$ 的函数图都可用一个实数集编码，因而已在 $N$ 中。$m$ 由实数集编码的闭包规则定义且绝对。故每个这样的商关系在两侧完全相同，在 $N$ 中的一份良序秩函数已足够。

于是有此附加假设时，$T_{m*m}(\omega_1)$ 是良序，它的序型仍为 $\sup_{\eta<\Theta}J_m(\eta)$。在第 4 节两个满射情形，$T_m(\Theta)$ 也是良序。**不**从上述文献中删去 $\mathrm{AD}^+$ 的使用。关于没有全 DC 时不能直接调用 $\mathrm{AD}_{\mathbb R}+\mathrm{DC}$ 下的相关推论，参见 [Chan 等，Theorem 6.8 前的讨论](https://sites.math.unt.edu/~ntrang/almost_disjoint_families_82022.pdf#page=19)。后续只需要 (1) 时，本节的额外假设无关。
