# 139　同一个大小判据同时决定真外图的全部限制

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在[136](136-theta-bounds-all-parameter-families-in-the-hod-model.zh-CN.md) 的模型

$$
        X=V_{d+1},\qquad W_0=(\operatorname{HOD}_X)^{V_\Lambda},
                       \qquad K=\Theta^{W_0}(X)
$$

中工作。称 $Y\in W_0$ 可由 X 编号，若在 W₀ 内存在从 X 的子集满射到 Y 的函数。先不需要图族。

## 一　确切的二分

**引理。** 对每个 $Y\in W_0$，恰有下列之一成立。

* Y 可由 X 编号。
* W₀ 有从 Y 的子集到 K 的满射。

不相容性由满射复合与 K 的定义立即得到。证明穷尽性时对每个 $y\in Y$ 考虑在 $V_\Lambda$ 中给出 y 的定义。使用集合层上的定义码，保留最小的层号、公式和有限序数资料，允许所有 X 参数。这些有限资料有一个从序数定义的良序，任一给定码以下的部分为集合。可把所有低参数压成一个 $x\in X$。写 $a(y)$ 为最小资料。

由于 Y 本身属于 W₀，函数 $y\mapsto a(y)$ 以 Y 和 d 在 $V_\Lambda$ 中唯一定义，传递闭包也只涉及已经在 W₀ 的对象及序数资料，故函数图属于 W₀。把它的值域按上述良序坍缩为序数 $\delta$。若 $\delta\ge K$，限制到前 K 个值即得到第二项。

若 $\delta<K$，取 W₀ 中的部分满射 $X\rightharpoonup\delta$。从编号和另一个 X 参数出发，按对应的定义码检验实际值在 Y 中，保留全部有效输入，就得到 $X\times X$ 的一个子集到 Y 的满射。该图也在 W₀ 中，因为定义所用的码表、Y 和编号函数都已在 W₀ 中，每项及参数均遗传地合格。再用有限标签合并输入即得第一项。

取最小值的是给出 y 的序数资料，不是给出 y 的 X 参数。尤其当多个 y 的最小资料完全相同时，这个证明没有为它们选一张参数表。

## 二　全部有图的集合恰为第一类

**定理。** 对每一张实际的 $Q:V_\Lambda\prec V_\Lambda$，若 $Q(d)=d$ 且 $\operatorname{crit}(Q)<d$，则对所有 $Y\in W_0$，

$$
       \boxed{\quad Q\restriction Y\in W_0
                 \quad\Longleftrightarrow\quad Y\text{ 可由 X 编号}.\quad}
\tag{1}
$$

W₀ 在 $V_\Lambda$ 中由 d 定义，故 Q 将其中的对象仍送入 W₀。令 $t=Q\restriction V_d$，则 $t\in X$，$Q\restriction X=t^+$。因而 $Q\restriction X$ 的整张图在 W₀ 中可从 t 计算。若 $p:X\rightharpoonup Y$ 给出第一类编号，按

$$
                             Q(p(x))=Q(p)(t^+(x))
$$

即可在 W₀ 中恢复 $Q\restriction Y$。

反向，若有 $p:Y\rightharpoonup K$ 满射，且 $Q\restriction Y\in W_0$，同一公式换成 $Q(p)(Q(y))$，就在 W₀ 中给出 $Q\restriction K$，与[137 式 (1)](137-a-stationary-obstruction-exactly-at-theta.zh-CN.md) 矛盾。故得等价。

特别地，所有严格短于 K 的序数上的图都在 W₀，整个 K 上的图却连最终界也没有。对任意给定的一张外图，只要它符合所列条件，这条界线就已经精确，无需在多张外图之间作比较。
