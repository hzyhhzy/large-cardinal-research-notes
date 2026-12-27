# 97　每个谓词之上都有新的序数子集

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

在 ZF 中令 $\lambda$ 封闭且满足低处谓词条件，亦即[第 87 篇分支稿](../extensions/87-club-and-predicate.zh-CN.md)所说的 totally Reinhardt。给定 $A\subseteq V_\lambda$ 和非平凡自图 $q:V_\lambda\to V_\lambda$，要求 $q^+(A)=A$。以[第 96 篇第五节](96-escaping-graphs.zh-CN.md)的配对，定义

$$
Y=Z(q)=\{\langle n,\alpha\rangle:\alpha<\lambda,\
                              Q_n(\alpha)=\alpha\}\subseteq\lambda,\qquad
Q_n=q^n\cdot q.
$$

以下用 $L(V_\lambda,A)$ 指从传递底集 $V_\lambda$ 开始并允许 $A$ 作谓词的可构造层次。可在底集上多加有限标签，包含作为单个参数的 $A,V_\lambda$。

**定理。**

$$
\boxed{Y\notin L(V_\lambda,A).}
$$

而且在平稳多个 $h<\lambda$ 处，$Y\cap h$ 甚至不能在 $V_\lambda$ 内用 $A\cap V_h$、任意有限多个 $V_h$ 中的参数和任意有限多个小于 $\lambda$ 的序数唯一定义。

关于自嵌入图本身，Schlutzenberg 在 [Extenders under ZF and constructibility of rank-to-rank embeddings](https://arxiv.org/abs/2006.10574) 给出了更少前提下在不可数共尾情形排除 $q\in L(V_\lambda)$ 的定理。这里的具体对象只记录各尾项在序数上的不动点集，另允许图所保持的任意一个谓词作为参数。

## 一　局部的非可定义性

取保持 $q$ 的高临界点自图 $p$，令 $h=\operatorname{crit}(p)$ 高于 $q$ 的临界列极限且 $q[h]\subseteq h$。可将 $h$ 取在任何指定的闭无界集内。若有上述定义，令 $m$ 充分大使 $Q_m$ 固定 $h$ 及全部定义用序数。因为 $Q_m$ 保持 $A$，也固定 $A\cap V_h$。把低参数合并成一个参数 $x\in V_h$，并在 $V_\lambda$ 内形成把每个可能的 $x$ 送到该定义给出的 $h$ 子集的函数表，无唯一值时置空。

表被 $Q_m$ 固定，从而 $Y\cap h\in B(Q_m,h)$。读出第 $m$ 行便有 $\operatorname{Fix}(Q_m)\cap h\in B(Q_m,h)$，违反[第 87 篇](87-separating-subsets.zh-CN.md)。

## 二　无选择的截断

若 $Y\in L(V_\lambda,A)$，固定一个极限层 $M=L_\rho(V_\lambda,A)$ 含有 $Y$。将它扩成集合结构，点名 $Y,\lambda,V_\lambda,A$，并附上各构造阶段的从属关系，即 $z\in L_\xi(V_\lambda,A)$，其中 $\xi<\rho$。把 $\rho$ 作为单独的序数类型也无妨。取 $\rho$ 充分高，并用统一的标签保留有限参数组、阶段和公式。这样的结构 $\mathcal M$ 的底集是某个 $\tau\times V_\lambda$ 子集的函数像。因为每次可定义性运算只需阶段、公式和有限个已经编码的参数，逐层展开是有限树，序数名字和 $V_\lambda$ 参数分别可合并。若附加排序码类型，也只增加同样的输入。固定一张这样的部分满射 $F$，无需它是结构的一部分。

以下直接证有闭无界多个 $h<\lambda$ 允许一个初等子结构 $\mathcal H_h\prec\mathcal M$，使

$$
\mathcal H_h\cap V_\lambda=V_h,\qquad
\mathcal H_h\text{ 可由 }V_h\text{ 的子集满射覆盖}.
$$

取定本结构中有限多个常量的编码。对每个存在公式和每一组可能的参数编码，若有见证，先取能产生见证的最小序数坐标，再在该坐标下取产生见证的 $V_\lambda$ 输入的最小秩。保留所有合适的这种输入，无须为它们择一。

从常量编码及给定初始输入 $V_\eta$ 出发，有限次允许下列操作。添加当前编码下的参数所求出的见证序数坐标。保留每个已出现坐标与 $V_\eta$ 中的所有输入配对。每一轮的所有可能序数坐标均由有限公式和有限多个 $V_\eta$ 输入编码。连同轮号，全部坐标都由某个秩小于 $\lambda$ 的集合满射覆盖。故借 $\lambda$ 的封闭性，可用一个 $\sigma(\eta)<\lambda$ 界住来自这些坐标和输入的所有所需见证输入秩、已经命中 $V_\lambda$ 的元素之秩、以及常量所需输入秩。

可把 $F(0,x)=x$ 这一路预留给 $V_\lambda$，并把 $0$ 加进初始坐标。令 $h$ 为充分高的极限序数且 $\sigma[\!h]\subseteq h$。将上述过程的输入换成 $V_h$，取一切产生的元素组成 $\mathcal H_h$。任何有限步用到的有限批输入已经出现在某个 $\eta<h$ 的过程里，故所需的见证秩小于 $h$，给出初等性。命中的 $V_\lambda$ 元素均在 $V_h$ 中，而通过第零路得到整个 $V_h$。再用有限项编码，整个结构可由 $V_h$ 的子集覆盖。这样的 $h$ 含有闭无界集。

## 三　塌缩

取兼得第一节和第二节的 $h$，并使 $h$ 高于 $Y$ 所在层的名字所需的有限多个低参数的秩。$\mathcal H_h$ 的序数部分塌缩后的序型小于 $\lambda$，因为 $V_h$ 子集不能满射到 $\lambda$。传递塌缩将 $V_\lambda$ 变为 $V_h$，$A$ 和 $Y$ 分别变为 $A\cap V_h$ 与 $Y\cap h$。

各个取进来的构造层塌缩为正确的 $L_{\bar\xi}(V_h,A\cap V_h)$。理由是在每个取进来的阶段，子结构在对应的层上初等，由将公式相对化到该层可见。初层由上段给出。后继层每个被取进的定义都有取进来的公式及有限参数见证，反过来每个如此定义的子集都由唯一性被取进。极限层中任何取进来的元素都有取进来的较早阶段作见证。因此按塌缩后的阶段归纳即得。这只使用集合结构的满足关系。

所以 $Y\cap h$ 属于一个高度严格小于 $\lambda$ 的上述构造层，整个计算均可在 $V_\lambda$ 完成。展开它的有限定义树，便能从 $A\cap V_h$、有限个 $V_h$ 的参数和有限多个小于 $\lambda$ 的序数在 $V_\lambda$ 里定义它，与第一节矛盾。

本证明对任何给定的构造层单独进行，因而在有实际 $V_\lambda$ 的无幂集版本也适用。特别地，若 $\lambda$ 是该理论中的正则 club Berkeley 且 $V_\lambda$ 存在，则对每个 $A\subseteq V_\lambda$ 都有一个不属于 $L(V_\lambda,A)$ 的 $\lambda$ 子集。
