# I0 高度的博弈、外部连续前像与 Wadge 次序

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿以手稿 *A canonical model of set theory* 的结论为条件。另用 [02](02-external-games.md) 的树生产论证与 [主稿 10](../main/10-canonical-transfer.md) 的定位和反射。单独核对了 [Neeman, Corollaries 6.7, 6.10](https://www.math.ucla.edu/~ineeman/detLR.pdf#page=54) 的适用范围，两个推论允许字母表是任一属于 $V_\delta$ 的集合，其中 $\delta$ 为 Woodin。其后 Definition 6.13 附近关于普遍 Baire 集的约定不必搬到这里。

## 1. 陈述

如主稿，外层 $V$ 满足 ZFC 和高度为 $\lambda$ 的 I0，$\lambda$ 是临界列的上确界。记

$$
 L=V_\lambda,\quad X=V_{\lambda+1},\quad M=L(X),\quad
 W=N^{V_\lambda},\quad
 B=\{b\subseteq W:\ \forall\xi<\lambda\ (b\cap V_\xi\in W)\}.
$$

使用主稿的 $K_0=L(B)$ 和带 $[W]^{\leq\omega}$ 上外部 club 谓词的 $K$。若使用 [主稿 12](../main/12-determinacy-with-i0.md) 的附加输入，也考虑 $D$。所有字母表取离散拓扑，序列空间取乘积拓扑。

**定理。** 给定 $E\subseteq B^\omega$ 属于 $K_0,K,D$ 中任一个，给定任意非空外部字母表 $Y$，$|Y|\leq\lambda$，再给任意外部连续

$$
 f:Y^\omega\longrightarrow B^\omega.
$$

则以 $f^{-1}E$ 为 I 的获胜集的普通长度 $\omega$ 博弈在 $V$ 有获胜策略。特别地，对所有非空 $Y\subseteq B$ 且外部大小至多 $\lambda$，$E\cap Y^\omega$ 在板 $Y$ 上确定。对于 $Y\subseteq L$，博弈、连续函数和策略都有 $M$ 中的代码，两个外层对胜方一致。对 $Y\subseteq B$ 也可先在 $M$ 中用 $L$ 的一个子集重标号。

三种内模型的地位可以统一。$K$ 包含 $K_0$，而 $B^\omega$ 与 $B$ 之间有显式单射编码

$$
 (b_n)_n\longmapsto \{\langle n,z\rangle:z\in b_n\}.
$$

有界截段属于 $W$ 用 $V_\lambda$ 中的可数闭性。解码只需分离与替换，故所有外部的序列都在 $K_0$。$D$ 中的编码获胜集是 $B$ 的子集，由 $V_{\lambda+2}$ 保持性属于 $K_0$。以下只证 $K$。

## 2. 底层补充

在 [02](02-external-games.md) 的背景中，任给非空 $Z,T\in V$，$T\in N$，$A\in N$ 为 $T^\omega$ 的子集，任意外连续 $\phi:Z^\omega\to T^\omega$ 的逆像也在 $V$ 确定。字母表 $Z$ 不要求属于 $N$。

取 Woodin $\delta$ 高于两个字母表的秩，令 $P,Q$ 为 [02] 产生的投影互补树，保持到 $\mathrm{Col}(\omega,\delta)$。以保序的有限近似表

$$
 u:Z^{<\omega}\to T^{<\omega},\quad
 |u(s)|\le |s|,\quad
 \phi(x)=\bigcup_n u(x\upharpoonright n)
$$

记录连续函数。可取所有延拓像的最长公共前缀，再按输入长度截短。对于每个 $k$，由 $|u(s)|<k$ 组成的树良基，故到强迫扩张仍总定义。在输入的第 $n$ 层用 $u(s)$ 和辅助坐标的前 $|u(s)|$ 项测试原树节点，所得两树正是所求逆像树，扩张中仍互补。应用上述 Neeman 两条推论即可。此处全称量化的连续函数包括外部任取的重标号或截取。

## 3. 反射

在 $V$ 里 $|L|=\lambda$。重标号后可用 $Y\subseteq L$。$Y$、$Y$ 上的普通策略、序列和 $u$ 的表都能编码进 $X$。最后一项是平编码，把 $s$、第几项以及该项作为 $W$ 的子集所含的元素一起记下。空项和长度另附标记。任意至多 $\lambda$ 多个 $B$ 的元素亦可这样编码，所以上述 $Y\subseteq B$ 的重标号在 $M$ 中存在。每个码的检查只用 $X$ 的元素、低秩运算和已给出的 $B$。

反设有反例。由主稿 10 的 Skolem 包定位，在 $M$ 中包含 $X$ 及其全部元素、编码的 $E$ 和生成它的 $K$ 构造记录。坍缩固定 $E$ 的码，因为 $E$ 的码是 $B\subseteq X$ 的子集。整个记录可在某个 $\alpha<\Theta^M$ 的充分高好层 $J_\alpha(X)$ 见证。失败句明确包括构造的真值记录、$u$ 逐支总定义、对每一策略有反例对局，遍历策略和对局时都用基底常元 $X$ 取码。这样无需在好层内先计算一个幂集。

按 [Cramer, Theorem 3.7](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=20) 把该句反射到 $J_{\bar\alpha}(V_{\bar\lambda+1})$，其中 $\bar\alpha,\bar\lambda<\lambda$。主稿 10 的小端分析给出

$$
 \bar W=W\cap V_{\bar\lambda},\qquad
 \bar B=\mathcal P^W(\bar W)\in W,\qquad \bar E\in W.
$$

小端 $K$ 的构造在 $W$ 中重建只用手稿 Theorem 2.8 在 $\bar W$ 上的谓词。注意这里虽然研究 $\bar B$ 上的获胜集，却从未把 $\bar B$ 的 club 谓词加入构造。

现在在 $V_\lambda$ 内用第 2 节，取 $N=W,T=\bar B,A=\bar E,Z=\bar Y$。小端的连续函数只需属于 $V_\lambda$，无需属于 $W$。所得普通策略有码在 $V_{\bar\lambda+1}$，违反反射下来的失败句。这证明定理。

## 4. 可检验的后果

**所有小板上的 club 二分。** 若 $S\subseteq[B]^{\leq\omega}$ 属于上述任一内模型，任给非空 $Y\subseteq B$ 且 $|Y|\leq\lambda$，则在 $V$ 里 $S\cap[Y]^{\leq\omega}$ 包含或避开一个 club。测试获胜集 $\{x\in B^\omega:\operatorname{ran}(x)\in S\}$。取胜方策略，任取对该策略封闭的非空可数 $a\subseteq Y$，让对手逐次枚举 $a$。整局值域即为 $a$。所有这种 $a$ 形成包含 club 的族。空板的结论按单点空间解释。

**Baire 性质。** 在 $V$ 中记 $\Gamma_Y$ 为第 1 节中一切 $f^{-1}E$ 的集合。它对更小或同规模字母表上的连续前像封闭，也对补和有限布尔运算封闭。后者把有限多个 $B$ 输出做标记并合并，用 $K$ 中的一个测试。对每个 $C\in\Gamma_Y$ 和每个基本开集都可玩 Banach–Mazur 游戏，每次补一段非空有限串，目标为最终序列在 $C$，相应拼接连续，故此游戏确定。

若 I 在某基本开集内赢，则在开局后某个子基本开集上 $C$ 余瘦。若 II 赢，则 $C$ 在原基本开集上瘦。理由是对赢方的给定策略，在每步的对手可选延拓和相应回答中取极大两两不相交的基本邻域族，覆盖一稠密开集。逐层交出每一点均符合该策略的余瘦集。最后以同样方式取极大不交的基本开集族，使得各片上 $C$ 瘦或余瘦。这些片的并稠密，片内的可数个无处稠密误差按序号横向合并仍是无处稠密的，故 $C$ 有 Baire 性质。这里没有可分性要求。若 $Y\subseteq L$，开集码和可数个误差码均在 $X$ 中，$M$ 也有相同见证。

**外部 Wadge 次序。** 对固定 $Y$，把 $C\in\Gamma_Y$ 与其补视为一个对。用通常的连续归约比较，允许右端改取补。所得预序的商在 $V$ 中是良序。给出一个直接证明以明确没有使用整个外层的 AD。

给 $C,D\in\Gamma_Y$，I 与 II 各出一列 $x,y$，一轮各一项，II 胜当且仅当 $x\in C\leftrightarrow y\in D$。这也是 $\Gamma_Y$ 博弈。若 II 赢，则 $C$ 连续归约到 $D$。若 I 赢，则 $Y^\omega\setminus D$ 由严格压缩映射归约到 $C$，其前 $n+1$ 项输出只依赖前 $n$ 项输入。因此上述预序为全预序。

若存在严格下降序列 $C_0,C_1,\ldots$，则分别比较 $C_n$ 与 $C_{n+1}$ 及其补，II 两次均不能赢。因此有两列严格压缩映射 $v_n^0,v_n^1$，使得

$$
 \mathbf 1_{C_n}(v_n^i(x))=\mathbf 1_{C_{n+1}}(x)\ \mathbin{\mathrm{xor}}\ i.
$$

对每个 $a\in 2^\omega$ 由任意尾端向前复合，逐项稳定给出连续依赖于 $a$ 的唯一序列 $x_n(a)$ 满足

$$
 x_n(a)=v_n^{a(n)}(x_{n+1}(a)).
$$

于是集合 $H=\{a:x_0(a)\in C_0\}$ 翻动任一孤立比特即变成其补。然而 $H\in\Gamma_2$ 有 Baire 性质，故在某一基本开集上瘦或余瘦，翻动在该开集固定前缀之后的比特即得矛盾。对于 $Y\subseteq L$，所有归约和整个 $\Gamma_Y$ 在 $M$ 中相同，良序与秩也相同。

## 5. 边界

在外部 $|B|=2^\lambda$，因为 $\lambda^\omega$ 注入 $B$，而 $\lambda$ 是可数共尾的强极限，把 $\lambda$ 的子集分成可数个有界片即可编码进 $\lambda^\omega$。从而 $B^{<\omega}\to B$ 的任意表并无统一的 $X$ 编码。小板二分本身没有提供全板二分，需要附加的同时平稳反射或拼合论证。以上的策略可以在 $M$，没有证明它们在 $D$。一般的内层普通策略已被 [02](02-external-games.md) 末尾的可数序数编码游戏排除。此处也未得到内层的普遍弱准确定性。
