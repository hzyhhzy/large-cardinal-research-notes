# 143　任意外部低秩索引族及首次缺失的序列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[138](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md)。称 $A$ 为低秩索引域，若 $A\subseteq V_\beta$，$\beta<d$。外部始终指 $V_\Lambda$。称 $Y\in W_0$ 可由 X 编号，若 W₀ 内存在部分满射 $X\rightharpoonup Y$。

## 一　不要求选择的提升

**引理。** 若 Y 可由 X 编号，$A$ 为低秩索引域，则每个外部函数 $f:A\to Y$ 都属于 W₀。

固定 W₀ 的部分满射 $p:X\rightharpoonup Y$。在外部令

$$
                       R_a=\{x\in X:p(x)=f(a)\}.
$$

这些非空集未必有一张可用的选择表。取原图族中的一个 h，$h(d)=b$。因 $h(A)=A$ 且逐点固定，在 $V_\Lambda$ 内，$h[X]$ 同时命中 $h(R)_a=h(R_a)$。这个命中集可由 $V_{d+1}$ 编号，且 $d+1<b$。沿 h 反射，存在 $\gamma<d$ 和部分函数 $v:V_\gamma\rightharpoonup X$，使每个 $R_a$ 都有 v 的值落入其中。这正是[原稿 24 第二节](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 的小收集论证。大图本身不在 $V_\Lambda$ 中无妨，其在 X 上的限制有界，因而属于 $V_\Lambda$。

v 可用一张 $V_d$ 的子集编码，记录其域以及 $(z,y)$ 满足 $y\in v(z)$ 的全部输入。故 $v\in W_0$。另把

$$
                        I=\{(a,z):z\in\operatorname{dom}(v),\
                                               v(z)\in R_a\}
$$

作为低秩集合保留，它在 $V_d$ 中。于是 $p,v,I$ 在 W₀ 中恢复 f，对每个 a 使用所有 $I(a,z)$ 对应的 $p(v(z))$，这些值一致且非空。没有从 $R_a$ 中逐点选一个 $x_a$。

更一般地，对任意外部低秩域函数 $f:A\to W_0$，

$$
 \boxed{\ f\in W_0\quad\Longleftrightarrow\quad
     \operatorname{ran}(f)\text{ 包含于某个 W₀ 内可由 X 编号的集合}.\ }
\tag{1}
$$

反向由引理，前向取值域本身。

## 二　可编号性恰好等于上述外部封闭性

**定理。** 对 $Y\in W_0$，下列条件等价。

1. Y 可由 X 编号。
2. 对每个 $\beta<d$ 和每个 $A\subseteq V_\beta$，每个外部 $f:A\to Y$ 都在 W₀ 中。

只需证第二项推出第一项。若 Y 不可编号，[139](139-one-size-dichotomy-for-all-sets-in-the-model.zh-CN.md) 给出 $p:Y\rightharpoonup K$ 满射且 $p\in W_0$。在外部取 K 的可数共尾列 $(s_n:n<\omega)$。对于每个 n，在所有能从 X 参数给出某个 $y\in Y$ 且 $p(y)=s_n$ 的定义资料中，取最小的层号、公式及有限序数资料。仍用 139 的确定良序。保留所有正确的 X 参数，组成非空集 $R_n$。这一步在外部作，没有要求序数资料的整列属于 W₀。

用第一节的命中集论证，得 $\gamma<d$ 和 $v:V_\gamma\rightharpoonup X$。取所有 $(n,z)$ 满足 $v(z)\in R_n$ 作域 A，按第 n 项已确定的定义用 $v(z)$ 给出 $f(n,z)$。这是一个低秩域上的外部 Y 值函数，并且 $p\circ f$ 共尾于 K。若 $f\in W_0$，就违反[136](136-theta-bounds-all-parameter-families-in-the-hod-model.zh-CN.md) 的无低参共尾性。故第二项失效。

这里不能直接把第二项改成只对自然数域量化。证明没有从每个 $p^{-1}(s_n)$ 选一个元素，而是找出一批低秩索引同时命中这些纤维。若 Y 在外部可良序，则反向可用自然数域，因为这时的确能在每个纤维中取最早者。

## 三　序数与 d 完备超滤

K 因而是首个有外部可数序数列未落在 W₀ 中的序数域。每个 $\alpha<K$ 都由 X 编号，所以全部低秩索引的 $\alpha$ 值函数均在 W₀ 中。到达 K 后，外部已有可数共尾列，而 W₀ 认为它正则。

更精确地，对任一外部低秩索引的 d 完备超滤族 $(B_a:a\in A)$，

$$
 \boxed{\quad (B_a:a\in A)\in W_0
         \quad\Longleftrightarrow\quad
                           \sup_{a\in A}(\rho_d(B_a)+1)<K .\quad}
\tag{2}
$$

其中 $\rho_d$ 为[原稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的外部关系秩。为避免两模型对整个比较关系的内部计算有差异，直接沿用外部秩函数在 d 完备超滤上的限制。它在 $V_\Lambda$ 中从 d 唯一定义，所有 d 完备超滤分别已在 W₀，故这个限制本身也属于 W₀。各秩小于 K，由[原稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 保证。

若超滤族在 W₀，正向由无低参共尾性成立。反向令 $\xi<K$ 为所有秩的严格共同上界。用 X 编号 $\xi$，再用一个 $Z\subseteq d$ 在相应秩层唯一隔离一个超滤。保留所有合法隔离集，就在 W₀ 内给出秩低于 $\xi$ 的全部 d 完备超滤的部分编号。因此第一节适用。

特别地，外部任意一列可数个 d 完备超滤若能像[142](142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md) 那样排除所有低图同时通过，则它的秩必共尾于 K。否则它属于 W₀，可把整列的成员检验打包为一个谓词。W₀ 中的高一层响应规则给出每张图都通过整列的一族图，且每张图在外部仍是一张图。这给出了对任意此类检验列的必要条件，不依赖其是不是由一张外图按指定递归构造的。

第一节的小收集及第三节界线在[固定方程路线 28](../stronger-ranks/28-bounded-sequences.md) 对其 $10$ 的首个目标及所列内模型已有证明。本篇将它们放在一次平稳两式的 W₀ 中。这里新增的反向判据在第二节，它对 W₀ 中任意 Y 适用，且不借助 Y 可良序。
