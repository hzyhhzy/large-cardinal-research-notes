# 临界基数逐项增大时，可数有序积由直积盒生成

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是 [43](43-ordered-products.md) 在弱 Löwenheim–Skolem 基数处的加强。对一个 $\omega$ 长的任意着色，在合适的递增基数列上，可以让每个坐标各自保留一个测度一集合，并让它们的**整个直积**同色。对一列值域足够小的函数，还能同时使每一项的值只依赖一个指定的有限前缀。

## 1. 假设和结论

工作于 ZF + DC + 普遍弱准确定性。设 $\langle\kappa_n:n<\omega\rangle$ 为严格递增的无限基数列。称一个集合在 $\kappa$ 处小，如果它是空集或有从某个 $V_\xi$ 到它的满射，$\xi<\kappa$。用到如下条件。

* $\kappa_n$ 为弱 Löwenheim–Skolem 基数。具体使用如下形式。对充分高的 $\theta$ 和在 $\kappa_n$ 处小的 $B\subseteq V_\theta$，有 $M\prec V_\theta$，$B\subseteq M$，且 $M$ 在 $\kappa_n$ 处小。可参见 [Usuba, *A note on Löwenheim–Skolem cardinals*, §2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2164-13.pdf#page=2)。
* $Y_n$ 在 $\kappa_{n+1}$ 处小，$\mu_n$ 为 $Y_n$ 上真超滤。每个 $\mu_n$ 对以在 $\kappa_n$ 处小的集合作指标的交封闭，并且可数完备。

记 $P=\prod_{i<\omega}Y_i$，$P_{\ge n}=\prod_{i\ge n}Y_i$，$U_n=\bigotimes_{i\ge n}\mu_i$。令 $\mathcal A_n$ 为 $U_n$ 中任意一个在 $\kappa_n$ 处小的成员族，即 $\mathcal A_n\subseteq U_n$，小性指整个族。给定一列这样的 $\mathcal A_n$。

**定理。** 存在一列 $H_i\in\mu_i$ 使

$$
           \forall n<\omega\quad
               \prod_{i\ge n}H_i\subseteq\bigcap\mathcal A_n.        \tag{1}
$$

空族的交取相应整个底集。特别地，$A\in U_0$ 当且仅当它包含某个这样的全直积。此处各 $H_i$ 不依赖较早的实走结果。

## 2. 同时取小初等子结构

选充分高的极限秩 $V_\theta$，包含全部数据，且对每个 $A\in\mathcal A_n$，其中有第 43 稿的报价游戏中保证 $A$ 的 I 方弱准策略。这只要求对所需见证的最小秩取一个共同上界，不要求选出所有策略。可让 $\theta$ 对加 $\omega\cdot 2$ 封闭，使有关的所有可数记录和检验在这个秩中正确。

由 DC 逐次取 $M_n\prec V_\theta$ 使 $M_n$ 在 $\kappa_n$ 处小，且

$$
        M_{n-1}\cup\bigcup_{i<n}Y_i\cup\mathcal A_n\subseteq M_n
                       \qquad (M_{-1}=\varnothing).
$$

另要求所有结构性参数，如整个超滤序列、底集序列都作为元素在每个 $M_n$ 中。这里对 $M_{n-1}$、$Y_i$ 及 $\mathcal A_n$ 要求的是**逐元素包含**。这些要求的并在 $\kappa_n$ 处仍小，因为只涉及有限多个小集与有限多个参数。无需一次构造不可数长的子结构序列。

定义

$$
                            H_i=\bigcap(M_i\cap\mu_i).
$$

由小性和所假设的完备性，$H_i\in\mu_i$。固定 $n$、$A\in\mathcal A_n$ 和任一 $y\in\prod_{i\ge n}H_i$。初等性给出某个 $S\in M_n$ 保证 $A$。第 $i$ 轮开始时，设目前的整个有限相容历史和 $S$ 都在 $M_i$ 中。初等性给出在 $M_i$ 中的一组许可的裁判记录和报价 $C_i\in\mu_i$。于是 $y_i\in H_i\subseteq C_i$。在下一轮，$y_i$ 和上轮使用的全部数据都在 $M_{i+1}$ 中，故新的有限历史也在那里。沿这一条给定路径，用 DC 重复即可得到一份完整的相容记录，说明 $y\in A$。这就证明 (1)。

反过来，任取一列 $H_i\in\mu_i$，I 报这些集合即可保证 $\prod_iH_i$，故它属于 $U_0$。定理得证。这个证明没有先为 $\mathcal A_n$ 的各成员选择策略，也没有在 $M_n$ 中要求一个 Skolem 函数表。

## 3. 着色和有限前缀

由 (1)，$U_n$ 对所有在 $\kappa_n$ 处小的指标集的交封闭。若 $Z$ 在 $\kappa_0$ 处小，则每个着色 $c:P\to Z$ 在某个全直积上为常值。否则每个色类的补集都在 $U_0$ 中，取交即得矛盾。

更一般地，给一列函数 $F_n:P\to Z_n$，$Z_n$ 在 $\kappa_n$ 处小。存在一列 $H_i\in\mu_i$ 和函数 $f_n:\prod_{i<n}Y_i\to Z_n$，使

$$
    F_n(p^\frown y)=f_n(p)
    \qquad\left(p\in\prod_{i<n}Y_i,\quad y\in\prod_{i\ge n}H_i\right). \tag{2}
$$

前缀 $p$ 在这里无需落入所选的 $H_i$。确实，固定 $p$，按 $U_n$ 取唯一的大颜色作为 $f_n(p)$。所有这些大颜色的尾部原像组成在 $\kappa_n$ 处小的集合族，因为前缀空间是有限个小集合之积。直接套用 (1)。同理，对每个 $n$ 可同时处理在 $\kappa_n$ 处小的一族这样的函数。

## 4. 任意抽取一列坐标

设每个 $\kappa_n>\omega+\omega$。固定着色

$$
       c:\left(\bigcup_{i<\omega}Y_i\right)^\omega\longrightarrow Z
$$

及在 $\kappa_0$ 处小的 $Z$。可以取**同一列** $H_i\in\mu_i$，使对任意单射 $e:\omega\to\omega$ 都有

$$
             c\upharpoonright\prod_{j<\omega}H_{e(j)}
                               \text{ 为某个常值 }b(e).             \tag{3}
$$

先对每个严格递增指标列 $t$ 取相应积的唯一大颜色。不递增的 $e$ 可按值域的递增枚举 $t$ 和一个 $\omega$ 的置换编码，先把置换放入着色，再按 $t$ 取积。这样每个 $e$ 给出在递增顺序上应保证的一个事件。全部参数和事件组成在 $\kappa_0$ 处小的族，因为都由实数索引且由唯一大颜色确定。在第 2 节令 $M_0$ 含有所有这些任务作为元素。对任一任务，用 $M_0$ 内的一份相应策略，在 $M_{t(j)}$ 中执行第 $j$ 次报价，得到 (3)。

若颜色只有有限多种，同一结论可再加强为存在无穷 $J\subseteq\omega$，使所有值域包含于 $J$ 的**递增** $e$ 都有同一个 $b(e)$。这里使用附录中由普遍弱准确定性直接推出的实数 Ramsey 性。若底集是严格递增的 $\kappa_i$ 本身，并且 $\mu_i$ 为一致测度，可先限制 $H_i$ 到 $\kappa_i\setminus\kappa_{i-1}$，$\kappa_{-1}=0$。因而在 $\lambda=\sup_i\kappa_i$ 下，保留基数为 $\lambda$ 的分块集 $\bigcup_{i\in J}H_i$ 后，对其中每块至多取一个点的所有递增 $\omega$ 列均有同一颜色。没有断言允许从同一块中反复取点。

## 5. 实现假设

在 [39](39-single-limit.md) 的各个 $W^\rho$，外层不可达的 $\kappa>t$ 有所需小初等子结构性质，用 [36 第 2 节 (a)](36-cross-height.md) 的覆盖逼近闭包即可。给 $W^\rho$ 中在 $\kappa$ 处小的参数集，外部大小 $<\kappa$。在一个门槛 $t<d<\kappa$ 已有完整覆盖逼近的情形可直接套用。对于下文取作 $\kappa$ 的超紧基数，门槛总能如此选择。所得初等子结构及其小性见证在内层，适用于上述证明。

若 $\kappa$ 在内层为超紧，用其秩嵌入版见证取临界点处的正规测度

$$
                      \mu=\{A\subseteq\kappa:\kappa\in j(A)\}.
$$

只需嵌入的定义域秩高于 $\kappa+\omega$。以 $V_\xi$、$\xi<\kappa$ 为指标的任何测度一集合族的函数图都在定义域中，指标及全部指标元素都被固定，所以交仍为测度一。满射即给对上述小族的完备性。可以在这些截段中取任意严格递增的相应超紧基数列及其测度列，令 $Y_i=\kappa_i$。用 DC 可取到一整列。由 [38](38-supercompact-transfer.md) 和 [39](39-single-limit.md)，外部超紧的转入提供了所需实例。

这个证明也适用于其他满足第 1 节两条件的超滤，不必正规。诸 $\kappa_n$ 若改成一个重复的 $\kappa$，则 $Y_n=\kappa$ 已经不再符合后继小性条件。事实上对同一个一致超滤，即使只有两个坐标，按 $y_0<y_1$ 着色也不能保证一个同色的全直积。

## 附录。用弱准策略作一次 Ramsey 缩小

这里只要证明对每个 $A\subseteq[\omega]^\omega$ 有无限 $J\subseteq\omega$ 满足 $[J]^\omega\subseteq A$ 或 $[J]^\omega\cap A=\varnothing$。有限着色逐色应用即可。使用与 [Mathias, *Happy families*, §5](https://people.math.wisc.edu/~awmille1/old/m873-09/bib/mathias-happy.pdf#page=40) 相关的缩小游戏，下面给出需要的两种融合。

当前有无限余集 $D$，最初为 $\omega$。I 选无限 $E\subseteq D$，II 选 $m\in E$ 及无限 $D'\subseteq E\setminus(m+1)$，以后从 $D'$ 继续。若所得各 $m$ 组成的集合属于 $A$ 则 I 胜。固定一方的获胜弱准策略。

若 I 胜，保留一个共同无限尾集 $T$。对已选点的每个递增有限子列，保留相容的游戏记录，II 过去选的点恰为这个子列，且 I 已给出包含 $T$ 的下一次 $E$。这些记录按子列的前缀相容。从任一许可的首个 $E$ 起步。选 $m\in T$，将 $T$ 限到 $m$ 之后。逐个处理全部旧记录，让 II 回答 $m$ 和当前 $T$，再按策略取得新的 $E$ 并令 $T$ 缩到该 $E$。旧记录也保留，有限次缩小后仍有共同无限尾集。由 DC 继续，所有无限子列都形成 I 的相容完整对局。

若 II 胜，各记录留在 I 尚未行动处，当前余集都包含共同无限尾集 $T$。给有限多份这样的记录 $h$，可找到 $m\in T$ 和无限 $T'\subseteq T\setminus(m+1)$，使对每个 $h$ 和每个无限 $S\subseteq T'$，都有某个在 $h$ 后合法的 I 行动及 II 策略许可的回答，回答点为 $m$，回答余集包含于 $S$。这里不要求找到的 I 行动也包含于 $\{m\}\cup S$。

为证这一点，若做不到，就反复取当前尾集的最小点 $m_j$，找一个使其失败的记录 $h_j$ 和相应无限反例 $S_j$，缩尾集为 $S_j$。用 DC 得到无穷多次，其中同一记录 $h$ 被指定无穷多次。现在在 $h$ 后，I 一次选出这些次的 $m_j$ 所组成的无限集。II 策略的某一许可答复选了其中一个 $m_j$，其答复余集必含于 $S_j$，与当时选出的反例矛盾。

用所证结论得到 $m,T'$ 后，依次对所有旧记录让 II 按策略回答同一点 $m$，每次把新的共同无限尾集缩到该次答复余集。保留旧记录及全部新记录，前缀相容。无限重复，得 $J$ 的所有无限子列都符合 II 的胜利。整个证明只需在一条可数构造中选择裁判记录。
