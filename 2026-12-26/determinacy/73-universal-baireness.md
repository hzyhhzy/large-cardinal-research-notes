# 在原无选择模型内，普遍 Baire 实数集恰为 Suslin 且余 Suslin 的实数集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

假设 ZF、DC 和普遍弱准确定性。以下的普遍 Baire 采用 [Larson–Sargsyan–Wilson，Definition 2.2](https://arxiv.org/pdf/2502.20510#page=4)，即对每个集合偏序均有一对**序数辅助字母**的树，地面中投为所给集合及其补，在相应强迫中仍投为互补。结论是

$$
                 \mathrm{uB}
                     =\{A\subseteq\mathbb R:
                         A,\ \mathbb R\setminus A\ \text{均为 Suslin}\}.
                                                                    \tag{1}
$$

特别地，再假设 $\mathrm{AD}_{\mathbb R}$，则原模型中**每个实数集都普遍 Baire**。不必先取 [70](70-hod-universal.md) 的有选择内模型，也不要求任意强迫保持 DC。

本稿的转换将 [65](65-generic-interpretation.md) 中任意高的辅助集合消去。第 2 节不使用为每个辅助项选一个序数码的函数。

## 1. 齐性只在地面使用

普遍弱准确定性给出 AD。在自然数棋盘上给定获胜弱准策略，用 DC 逐层对可数多个实际有限历史选相容记忆和答复，便有普通获胜策略。

使用 Martin 的齐性定理。在 AD 下，Suslin 且余 Suslin 的实数集具有齐次树表示。所用陈述和定义见 [Trang，Definition 3.1 与 Theorem 3.1(i)](https://sites.math.unt.edu/~ntrang/BorelCodes_10.pdf#page=8)，该处引 Martin–Steel《The tree of a Moschovakis scale is homogeneous》。这里只用可数完备的齐性系统。

具体给 $B\subseteq\omega^\omega$ 一个齐次表示，由 $\omega\times\kappa$ 上的树 $T$ 及各 $\mu_s$ 组成。对 $s\in\omega^n$，$\mu_s$ 是 $\kappa^n$ 上的可数完备超滤，集中在

$$
                  T_s=\{t\in\kappa^n:(s,t)\in T\}.
$$

延长 $s$ 后的超滤投影到原超滤。$p[T]=B$。若 $x\in B$，则沿 $x$ 的测度塔良基。特别地，不存在一列序数值函数 $f_i$，定义域为 $\kappa^i$，使

$$
      (\forall i)\quad
      \{t\in\kappa^{i+1}:f_{i+1}(t)<f_i(t\upharpoonright i)\}
                                      \in\mu_{x\upharpoonright(i+1)}.       \tag{2}
$$

这里仅用到序数值函数商没有下降列这一部分。若采用测度塔的可数完备定义，也可从各大集取同时命中的一条路径，直接排除 (2)。以下不在无选择环境中套用全宇宙超幂的 Łoś 定理。

## 2. 由一棵任意字母的树换出一棵序数树

给地面任一 $\omega\times Y$ 上的树 $P$，$Y$ 可为任意集合。假设 $p[P]\cap B=\varnothing$。则有一棵 $\omega\times\mathrm{Ord}$ 上的集合树 $R$ 满足

* 在地面，$p[R]\cap B=\varnothing$。
* 在任意集合强迫扩张中，对每个新旧实数 $x$，只要截面 $P_x$ 非良基，就有 $x\in p[R]$。

为证此事，在地面同步搜索 $P$ 和 $T$ 中第一坐标相同的分支。所得树没有无限分支，用地面 DC 可取其秩函数

$$
       \rho(s,z,t)\quad\bigl((s,z)\in P,\ (s,t)\in T\bigr).
$$

固定一个非零序数 $\beta$ 严格高于所有秩。对每个 $(s,z)\in P$，$|s|=n$，令

$$
              f_{s,z}(t)=
                 \begin{cases}
                     \rho(s,z,t)& t\in T_s,\\
                     0& t\notin T_s,
                 \end{cases}
                          \qquad t\in\kappa^n.
$$

对每个 $s$，把全部 $\kappa^n\to\beta$ 的函数按 $\mu_s$ 几乎处处相等取商并按几乎处处小于排序。这是一个良序，由 DC 和超滤的可数完备性即可证明。记序型为 $d_s$，把函数的商直接写成序数 $[f]_s<d_s$。若 $s'$ 是 $s$ 的一手延长，有保序映射

$$
       j_{s,s'}:d_s\longrightarrow d_{s'},\qquad
           j_{s,s'}([f]_s)=[t\mapsto f(t\upharpoonright n)]_{s'} .
$$

对于 $(s',z')$ 延长 $(s,z)$，有

$$
               [f_{s',z'}]_{s'}<j_{s,s'}([f_{s,z}]_s).             \tag{3}
$$

因为在 $\mu_{s'}$ 大集 $T_{s'}$ 上两边比较的都是秩函数的真延长和原节点。

定义 $R$ 的长度 $n$ 节点为 $(s,\vec a)$，其中

$$
 \begin{aligned}
     a_i&<d_{s\upharpoonright i} &&(i<n),\\
     a_{i+1}&<j_{s\upharpoonright i,s\upharpoonright(i+1)}(a_i)
                                                   &&(i+1<n).
 \end{aligned}
$$

辅助字母已由一个序数界住。地面若 $x\in B$ 而 $R_x$ 有一条分支，用可数选择取出各 $a_i$ 的函数代表就违反 (2)。故地面的第一项成立。

另一方面有一个**地面**的保长度、保前缀映射

$$
          (s,z)\longmapsto
          \left(s,\ \big\langle
                   [f_{s\upharpoonright i,z\upharpoonright i}]_
                              {s\upharpoonright i}:i<|s|
                               \big\rangle\right)                 \tag{4}
$$

从 $P$ 到 $R$，由 (3) 即知。若在任意扩张中 $P_x$ 非良基，则其中有非空无终点子树。其在 (4) 下的像仍无终点，因而 $R_x$ 中有一条真分支。最后一步只需在这棵像子树中每次取最小的可用序数字母。无需在新模型中继续把地面 $\mu_s$ 看作超滤，更不需要对新函数重算这些商。

## 3. 应用于给定的强迫

给 $A$ 和其补均 Suslin，$\mathbb P$ 为任意集合偏序。按 65 在地面取两棵辅助字母不限的树 $P^+,P^-$。二者地面投影分别为 $A$ 及其补，且在每个 $\mathbb P$ 扩张的每个实数处，至少有一个截面非良基。

对 $P^+$ 用 $B=\mathbb R\setminus A$ 的齐次树作第 2 节的转换，得到 $R^+$。对 $P^-$ 用 $B=A$ 的齐次树得到 $R^-$。于是地面中 $p[R^+]=A$，$p[R^-]=\mathbb R\setminus A$。在每个 $\mathbb P$ 扩张中，转换的第二项保证两棵序数树的投影覆盖全部实数。它们的共同分支搜索树在地面良基，故扩张中仍不相交。这就得到 [Larson–Sargsyan–Wilson 的定义](https://arxiv.org/pdf/2502.20510#page=4) 所要求的树。

反向只需取平凡强迫。若另有 $\mathrm{AD}_{\mathbb R}$，由 Woodin 定理每个实数集均 Suslin，见 [Larson，Theorem 6.8](https://paulblarson.github.io/Cabal_Determinacy.pdf#page=40)，故 (1) 给出全体实数集的普遍 Baire 性。

## 4. 对解释的兼容性及一个更一般的版本

上面的正树产生的解释恰为 65 中正截面非良基的实数集。一个方向由 (4)，反向由对负树使用 (4) 和互斥性。因此 [66](66-forced-preimages.md) 和 [67](67-coded-uniform.md) 关于实数谓词的结论，凡用到 (1) 右边的实数集，都可直接理解为通常普遍 Baire 树给出的解释。

第 2 节其实对任意集合 $X$ 的字母完全相同。若 $A\subseteq X^\omega$ 两边都已有齐次树，仍有每个强迫所需的一对序数辅助树。对实数集使用 AD 下的齐性定理才把这个条件进一步化成了 Suslin 且余 Suslin。这里没有证明普遍弱准确定性本身蕴含所有实数集都有尺度。
