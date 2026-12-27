# 两个塌缩规模给出的局部自嵌入

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿讨论手稿 *A canonical model of set theory* 的原始 $N$。输入为 ZFC 加真类多个超紧。还用 [04](04-real-sets.md) 的实数集识别和 [05 第 2、3 节](05-canonical-image-tables.md) 中关于高塔计算的比较。结论与 [Blue–Sargsyan 讨论的 $\Theta$-Berkeley 和 HOD-Berkeley 性质](https://doi.org/10.1017/fms.2025.10082) 有关。这里初等映射首先在外层或可数限制上出现，未在 $N$ 内建立通常意义的 HOD-Berkeley。

## 1. 命题

在手稿的带指定谓词结构 $N$ 中，令 $A$ 为任意实数集。令 $\mathfrak A$ 为底集是序数 $\eta\ge\omega_1$ 的关系结构，语言包含通常的序数顺序，其余符号取固定可数个有限元关系。假设结构码可从 $A$ 与序数参数定义。记 $\mu_\eta$ 为手稿 Theorem 2.8 给出的外层 club 测度。

则有一个 $N$ 中的 club $C\subseteq\omega_1$，对每个 $\delta\in C$ 同时成立以下三点。

1. 在 $N$ 中，$\mu_\eta$-几乎每个可数 $s\subseteq\eta$ 都满足 $\delta+1\subseteq s$，$\mathfrak A|s\prec\mathfrak A$，且存在初等

$$
                 e_s:\mathfrak A|s\longrightarrow\mathfrak A|s
$$

   使 $e_s\upharpoonright\delta=\mathrm{id}$，$e_s(\delta)>\delta$。
2. 在 $N$ 中有非空族 $P$，其元素是 $\mathfrak A$ 的可数部分初等自映射，每个的定义域都含 $\delta+1$，逐点固定 $\delta$ 并上移 $\delta$ 本身。任意 $p\in P$ 及任意可数 $a\subseteq\eta$，有 $q\in P$ 延伸 $p$ 且 $a\subseteq\operatorname{dom}(q)$。
3. 在 $N$ 中，$\operatorname{Col}(\omega,\eta)$ 迫使有 $\mathfrak A$ 的初等自嵌入，临界点为 $\delta$。甚至在任何使 $\eta$ 可数的外层，都能找到这样的自嵌入。

特别可取任意 $N$ 的 $\mathrm{HOD}_A$ 中含 $\omega_1$ 为元素的传递集 $X$，先用其中的良序把 $(X,\in)$ 重新编号。把最前面的 $\omega_1$ 个位置依次留给小于 $\omega_1$ 的序数，不足的额外元素另接在后面。要使移到的新位置也对应小于 $\omega_1$ 的序数，在结构中再加一个一元谓词标记这个首段。于是得到 $X$ 上有相应临界点的虚自嵌入及可数片段的局部自嵌入。这里 $\mathrm{HOD}_A$ 用单个 $A$ 作附加参数，若另需有限个实数参数可一并编码进实数集。对通常的 HOD 取空参数即可。

## 2. 低塔保持高塔的关系像

先设 $\mathfrak A$ 由 $N$ 上的一条固定公式从 $A$ 单独定义，不另带序数参数。把 $\eta$ 和各个有限元关系看作可定义的序数集，所用有限元组编码也固定。取超紧 $\kappa<\lambda$，可令 $\lambda$ 大于全部起始结构的秩。在外层 $V$ 记两塔嵌入为 $h=j_\kappa,\ g=j_\lambda$。它们各在自己的泛型扩张中计算。记

$$
                   \eta^*=g(\eta),\qquad \mathfrak A^*=g(\mathfrak A)
$$

为由手稿 Theorem 2.3 给出的固定地面对象，按关系分别取像。断言

$$
                       h(\eta^*)=\eta^*,\qquad
                       h(\mathfrak A^*)=\mathfrak A^*.               \tag{1}
$$

取 $\kappa$ 塔泛型 $G$，令 $h:V\to P\subseteq E=V[G]$。由初等性，$h(\mathfrak A^*)$ 是 $P$ 中对 $h(\mathfrak A)$ 取高度 $h(\lambda)=\lambda$ 的高塔像。$h(\mathfrak A)$ 的各关系都是 $N^P=N^E$ 中的序数集。由 05 式 (1)，这个高塔像与在 $E$ 中计算的一致，此步对任意序数值域使用 05 的比较。对 $\eta^*$ 同理。

现从 $E$ 再作 $\operatorname{Col}(\omega,{<}\lambda)$ 塌缩。该扩张也是 $V$ 的同规模塌缩扩张。确切地说，由塌缩吸收，先用大小 $\kappa<\lambda$ 的强迫再塌缩到 $\lambda$，与从 $V$ 直接塌缩到 $\lambda$ 强迫等价。在这个共同外层计算 $N$ 和指定谓词。由手稿 Theorem 2.3 (3)、(4) 及塌缩齐次性，从 $E$ 出发的高塔像正由同一条定义公式给出，参数是 $h(A)$ 的泛型解释。由 04，这就是原先 $A$ 在该共同外层的普遍 Baire 解释。于是从 $V$ 直接出发所得的高塔像也由完全相同的公式和参数给出。由此得 (1)。

若起初有额外的任意序数参数 $\alpha$，上述最后一步还需比较 $h(g(\alpha))$ 与 $g(\alpha)$。这里没有假定二者总相等。第 4 节才说明如何处理一般的结构。

## 3. 从外层真嵌入到内层可数片段

在 $V$ 中，由手稿 Theorem 2.3 (1) 可经强迫关系一次收集

$$
                    u=h\upharpoonright\eta^* .
$$

由 (1) 和低塔初等性，$u:\mathfrak A^*\to\mathfrak A^*$ 初等，临界点为 $\delta_*=\omega_1^V$，$u(\delta_*)=\kappa$。这里用到 $\eta^*\ge g(\omega_1)=\lambda$。

取 $\lambda$ 塔泛型 $K$，令 $E_*=V[K]$，$D=N^{E_*}$。则 $\omega_1^D=\lambda$，$\mathfrak A^*$ 在 $D$ 中，$\delta_*$ 已经可数。$u$ 在 $E_*$ 中仍为上述初等映射。由手稿 Proposition 2.4，$D$ 对 $E_*$ 中的可数列闭。

在 $E_*$ 中，club 多个可数 $s\subseteq\eta^*$ 包含 $\delta_*+1$，对 $u$ 封闭，且 $\mathfrak A^*|s\prec\mathfrak A^*$。每个 $u\upharpoonright s$ 属于 $D$，为所需的局部初等自映射。所以在 $D$ 中第 1 节第一条对 $\delta_*$ 成立。

再在 $D$ 中令 $P_0$ 为所有满足第 1 节第二条中临界点要求的可数部分初等自映射。反复删除不能对每个可数 $a$ 延伸的成员。具体地，$p\in P_{\xi+1}$ 当且仅当 $p\in P_\xi$ 且

$$
        \forall a\in[\eta^*]^{\le\omega}\ \exists q\in P_\xi\
                       (p\subseteq q\ \land\ a\subseteq\operatorname{dom}(q)).
$$

极限取交。此下降序列在某个序数处稳定，否则由各层的不同给出所有序数到一个幂集的单射。到稳定时仍非空。在 $E_*$ 中归纳可见，$u$ 在每个含 $\delta_*+1$ 的可数定义域上的限制都在各层中，延伸时只需再加入 $a$。各个限制都属于 $D$，故这确实检验的是 $D$ 中进行的递归。这证明第二条。

为得到最后一条，可在 $\eta^*$ 变成可数的任意外层搜索一个初等自映射。用原模型给出的有限元组真值表逐项检验部分初等性。若外层有 DC，可从第二条逐步加入每个元素。即使没有 DC，也可以用有限元组的搜索树，每次取可以延伸到某个 $P$ 成员的最小序数值。这里仅需第二条对单点挑战成立，按任一给定的可数枚举递归即可。

## 4. 反射临界点及消去额外序数参数

令 $S\subseteq\omega_1$ 是 $N$ 中使前两条成立的 $\delta$ 的集合。$g$ 对 $N$ 与指定谓词初等，且手稿 Theorem 2.3 (3) 包括该谓词的一致性。$\mu_\eta$ 可用指定谓词计算。例如把 $\eta$ 以单点编码嵌入 $C_\eta$，将可数样本事件按相交再解码作提升，外层用通常的 club 投影性质即可。于是第 3 节给出

$$
                 \delta_*\in g(S)
$$

对每个 $\lambda$ 塔泛型都成立。

这使 $S$ 在 $V$ 含有 club。否则 $\omega_1\setminus S$ 在 $V$ 平稳，可把满足 $\sup(s\cap\omega_1)\notin S$ 的可数样本作为高塔条件。它将迫使 $\sup g[\omega_1]=\delta_*$ 不在 $g(S)$，矛盾。最后在 $N$ 中由 AD，$\omega_1$ 上的 club 滤子是超滤子，见 [Goldberg–Sargsyan–Siskind 导言所回顾的 Solovay 结论](https://math.berkeley.edu/~goldberg/Papers/UltrapowersAsIterations.pdf#page=1)。$N$ 的 club 在 $V$ 中仍为 club，所以 $S$ 在 $N$ 中也含 club。

最后固定 $A$，若命题对某个从 $A$ 与序数参数可定义的结构失败，按定义码的标准良序取第一个失败的结构。可使用某个集合秩段中的定义、公式编号与有限序数参数，按秩段再按有限码良序排列。由反射这列定义包含每个相应的结构，且该关系是 $N$ 中可定义的。于是这个反例由固定公式仅从 $A$ 定义。前面三节与本节的临界点反射已排除它，证毕。

## 5. 结论的边界

低塔给出的 $u$ 在 $V$ 中存在，并且它在每个新的可数样本上的限制属于 $D$。尚未证明整张图属于 $D=N^{V[K]}$。上面得到的非空族 $P$ 可以处理任意一次可数挑战，但没有证明它对可数递增并封闭。因此也没有由此证明可用可数闭强迫加入整个嵌入。这两个区别对把虚结论提升到通常的 HOD-Berkeley 性质都很重要。
