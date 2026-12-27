# 序数多个小集合不能穷尽 $B$

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

记号如 [08](08-successor-measure.md)。本稿的主要输入是 $M=L(X)$ 中的 Woodin 编码引理，$X=V_{\lambda+1}$。具体版本参见 [Goldberg，Definition 4.6 和 Theorem 4.18](https://arxiv.org/pdf/2006.01084#page=27)、[Cramer 对 Woodin 定理的叙述，Theorem 20](https://sites.math.rutgers.edu/~ssc127/papers/i0history.pdf#page=14)。最后一个推广另用 [Cramer 的 Theorem 35](https://sites.math.rutgers.edu/~ssc127/papers/i0history.pdf#page=17)。

**命题。** 设 $Y\subseteq X,\ Y\in M$。若 $M$ 内有序数指标的集合族 $(Y_i:i<\eta)$ 覆盖 $Y$，且对每个 $i$ 有 $|Y_i\cap Y|^V\le\lambda$，则 $M$ 内有从 $X$ 到 $\mathcal P^M(Y)$ 的满射。因此 $M$ 内没有 $X\hookrightarrow Y$。

可设 $Y\ne\varnothing$。把每个元素指派给第一个含它的集合。只保留被取到的指标并按原序重排，得 $M$ 内的满射 $h:Y\to\gamma$，各纤维外部大小至多 $\lambda$。又 $X$ 满射到 $Y$，故有 $M$ 中的满射 $\phi:X\to\gamma$。

每个外部大小至多 $\lambda$ 的 $X$ 的子集都可由单个 $v\in X$ 编码。只须在 $V$ 中以 $\lambda$ 的子集为域作枚举，把序号和对应集合的成员成对标记，并另记定义域。所有有序对的秩都低于 $\lambda$。解码 $d(v)$ 是 $M$ 中的一致操作。空集同样可编。对每个 $A\subseteq Y$ 属 $M$，在 $M$ 定义

$$
                 R_A(u,v)\iff d(v)=A\cap h^{-1}\{\phi(u)\}.
$$

逐个纤维用上面的编码知 $\operatorname{dom}(R_A)=X$，不需统一选出编码。

由编码引理，固定一个由 $X$ 满射的关系族 $\Gamma$，使每个这样的 $R_A$ 含一个 $S\in\Gamma$ 满足 $\phi[\operatorname{dom}(S)]=\gamma$。则

$$
                         A=\bigcup_{v\in\operatorname{ran}(S)} d(v).
$$

于是 $\mathcal P^M(Y)$ 由 $X$ 满射。若 $X\hookrightarrow Y$，沿该单射取逆像即违反 Cantor 定理。

**应用一。** $M$ 内不可能用序数多个外部大小至多 $\lambda$ 的集合覆盖 $B$，甚至不能覆盖 $T={}^\omega\lambda$。事实上 $T\subseteq B$ 可按图编码，因为每个有界限制都是 $V_\lambda$ 中的可数个 $W$ 元素的集合，属于 $W$。在外部取 $c:\lambda\cong V_\lambda$，其图属于 $X$，再取共尾列 $\lambda_n\uparrow\lambda$。在 $M$ 中

$$
          A\longmapsto\langle c^{-1}(A\cap V_{\lambda_n}):n<\omega\rangle
$$

给 $X\hookrightarrow T$。同样的论证适用于 [确定性 09](../determinacy/09-i0-low-ranks.md) 的 $B^*$。这个应用只用编码引理。

[08](08-successor-measure.md) 的连续上升构造每级由 $W$ 满射，因而每一级的外部大小至多 $\lambda$。它即使允许任意序数长且不要求单调，也不能在 $K_0$ 或 $K$ 中到达 $B$ 或 $T$。对于 [主稿 12](../main/12-determinacy-with-i0.md) 的 $D$，若被覆盖的集合为 $Y\subseteq B$，只要有一个此类覆盖，即可以「首次出现」定义 $Y$ 上的预良序，其每个等价类的外部大小至多 $\lambda$。这个预良序可编码为 $B$ 的子集，故已在 $K_0\subseteq M$ 中。它的良基性和纤维不变，于是同样被排除。这里不需要原覆盖属于 $M$。

**应用二。** 事实上命题假设推出 $|Y|^V\le\lambda$。否则 Cramer 的 $\lambda$-分裂完全集定理给 $Y$ 中的 $\lambda$-分裂完全集。取外部严格递增共尾列 $(\chi_n:n<\omega)$ 的无限基数项。在完全集的树上递归，对每个选定的第 $n$ 层结点留下 $\chi_n$ 个互不相容、长度至少 $\chi_n$ 的延长。每层安排可用 $V$ 的选择，所有有限标记序列和结点都在 $V_\lambda$ 内，故整个安排的图是 $X$ 的元素。各无穷路径的并仍属 $Y$。这给 $M$ 中的单射 $\prod_n\chi_n\to Y$。可在一开始就把 $\chi_n$ 选得足够大，使 $|V_{\lambda_n+1}|<\chi_n$，并把每个 $\mathcal P(V_{\lambda_n})$ 的相应单射也编码在 $X$ 中。逐段限制得到 $X\hookrightarrow\prod_n\chi_n$，矛盾。

**范围。** 这条限制只针对 $M$ 中的覆盖或能从内部低秩关系恢复的覆盖。没有排除 $V$ 内其他覆盖，也没有把 $M$ 中的 $X\hookrightarrow Y$ 当成 $K_0$ 内的 $B\hookrightarrow Y$。特别地 $T$ 与 $B$ 在 $M$ 中等势，此处未证明它们在 $K_0$ 中等势。
