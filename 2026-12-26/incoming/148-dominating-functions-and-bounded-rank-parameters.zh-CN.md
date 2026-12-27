# 148　允许全部超滤作低参数时仍有平稳分割和大小二分

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在[147](147-theta-regularity-and-domination-from-a-short-map.zh-CN.md) 的条件和模型 $W_*$ 中工作。记 $H=(\operatorname{HOD})^{V_L}$。对 $\theta<K$ 写

$$
                 J_\theta=\{B\in\mathscr W:\rho(B)<\theta\},
       \qquad Z_\theta=X\times J_\theta^{<\omega}.
$$

这里 $J_\theta^{<\omega}$ 包括空元组。下列结论不要求把整个 $\rho$ 层用 X 编号。

## 一　层参数可一起消去

若 $g:K\to K$ 属于 $W_*$，固定其定义所用的公式、层号和序数参数。对每个 X 参数和超滤参数，让前者在 X 内任意变化，后者在其**原来的秩层**内任意变化。给定 $\eta<K$，在相应资料恰好定义一张 $K\to K$ 函数时记录该函数在 $\eta$ 处的值。

这张部分取值表在 $W_*$ 中。它由序数参数定义，传递闭包只再涉及低参数及序数。有限多个 X 坐标压成一个，由 147 第二节知表的值域有界于 K。因此取这些可能值逐项加一后的上确界，得

$$
               g'\in H,\qquad (\forall\eta<K)\ g(\eta)<g'(\eta)<K.
\tag{1}
$$

H 的部分只用了序数参数，未加入某个特选超滤作为 H 的定义参数。

如[136 第二节](136-theta-bounds-all-parameter-families-in-the-hod-model.zh-CN.md)，$W_*$ 内每个 K 上 club 都包含 H 的一个 club。K 是 H 中的正则基数，故 H 中[137 第一节](137-a-stationary-obstruction-exactly-at-theta.zh-CN.md) 的 d 个不交平稳块及各自的可数共尾列在 $W_*$ 内保持有效。特别地，只要 $Q:V_L\prec V_L$ 固定 d、临界点低于 d，就有

$$
                 Q\restriction K\text{ 不被 }W_*\text{ 中任一函数最终支配}.
\tag{2}
$$

证明逐字用 137 的闭点与平稳块矛盾，K 与指定的 H 标记从 d 唯一定义。

## 二　任意低于 K 的层界

在 $W_*$ 内，任何 $Z_\theta$ 的子集上的 K 值函数都有界。固定每一项超滤的秩以后，147 第二节给出有界性。再按秩的有限元组取这些上确界，因为 $\theta<K$ 且有限元组可由 X 编号，147 第一节仍然给出有界性。每个子表的界取实际值的上确界，无须选择一个见证界。

对任意 $Y\in W_*$，以下两项恰有一项成立，所有函数均在同一模型中。

$$
 \boxed{\quad
       \exists\theta<K\quad Z_\theta\twoheadrightarrow^*Y
                   \qquad\text{或}\qquad Y\twoheadrightarrow^*K .
             \quad}
\tag{3}
$$

星号表示从相应集合的某个子集满射。刚才的有界性证明互斥。证明穷尽性时，按[139 第一节](139-one-size-dichotomy-for-all-sets-in-the-model.zh-CN.md) 对 $y\in Y$ 取给出 y 的最小公式、层号及有限序数资料，这次把每个超滤参数的秩也列入序数资料。只按资料良序取最小，保留所有可用的 X 参数和相应层的超滤参数。与 139 相同，最小资料表在 $W_*$ 中。

若全部不同资料的序型至少 K，即由这些资料给出第二项。否则序型小于 K，能由 X 编号。由于 K 在 $W_*$ 正则，所用秩的全部有限表有一个严格共同界 $\theta<K$。用 $Z_\theta$ 记录资料的序号、低参数和全部超滤参数即可，仍保留所有成立的定义，得到第一项。

## 三　对两式的精确下标界

若 d 满足 07，那么 $W_*$ 中[138](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md) 的表依然成立。正向用[145](145-stationary-high-predicates-with-no-assumption-on-the-jump-measure.zh-CN.md)，得到共同临界点任意高且首跳平稳的版本。低下标界 d 仍由[128](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md) 给出。高下标从 K 开始，用第一节保留下来的平稳块作[137 第三节](137-a-stationary-obstruction-exactly-at-theta.zh-CN.md) 的阻塞谓词。因此在这里也能确定相容补全和单一低图都恰在 $\eta<K$ 的范围内对每个谓词成立。

对任意传递 $M\ni d$，若 $M\twoheadrightarrow^*K$，同一分割还给出[140 第二节](140-all-transitive-sets-and-all-finite-expansions.zh-CN.md) 的有限关系反例。若 M 由 X 编号，则该篇正向证明可用。尚未由 (3) 单独排除介于这两个条件之间的 M。
