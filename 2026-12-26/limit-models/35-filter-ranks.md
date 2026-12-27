# 否定步骤可用全部秩函数的商

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿及下一稿改进 [迭代 07](../iterations/07-elementary-subsequences.md)、[08](../iterations/08-infinitary-levels.md) 中的树表示。令 $X=V_{\lambda+1}$，$M=L(X)$，$\nu=(\lambda^+)^M$，$\theta=\Theta_X^M$，有限移位写作 $j_b$，临界点 $\kappa_b$。小集指 $M$ 中某个 $X$ 子集的满射像，允许空集。

使用以下事实。

* $M\models\lambda\text{-DC}$，$\theta$ 正则且为正则基数的极限，对每个 $\zeta<\theta$，$\mathcal P(\zeta)$ 是小集。见 [Goldberg，命题 4.7、定理 4.9、4.16](https://arxiv.org/pdf/2006.01084#page=26) 及 iterate 07 §1。
* $j_b|\zeta\in M$ 对每个 $\zeta<\theta$ 成立，但 $j_b|\theta\notin M$。前者由 $M,M[J]$ 的低秩一致及 $X$ 编码，后者由无界固定点恢复真图，见 [主稿 01](../main/01-escape-and-stationarity.md)。每个序数由全部充分晚的 $j_b$ 固定。
* 同样的事实用于任一无限稀疏子列模型 $M_A$ 及它的原始见证。使用 [主稿 27](../main/27-expanded-sparse.md) 的扩张稀疏提升或在该模型中重新应用上述事实。

## 1　小族并与小布尔商

小集编号的一个族，若每个成员都是小集，则其并是小集。在 $M=L(X)$ 中，按每个下标取最小的构造定义序数码，使某个辅助的 $X$ 参数连同此码给出到相应成员的部分满射。让辅助参数遍历所有成功者，并再代入满射输入。这样在每个下标上得到同一规则的覆盖，最后用 $X$ 对有限元组合并编码。无需选出每个下标处的一个辅助参数。

称滤子在此稿合格，若它是真滤子且对至多 $\lambda$ 项的良序交封闭。下文所有商和等价类都在 $M$ 内计算。设 $\mathcal F$ 是 $Y$ 上的合格滤子，某个 $b$ 满足

$$
       j_b(Y)=Y,\quad j_b(\mathcal F)=\mathcal F,\quad
       \exists D\in\mathcal F\ \ j_b|D=\mathrm{id}.               \tag{1}
$$

则布尔代数

$$
                          \mathcal P(Y)/\mathcal F
$$

是少于 $\kappa_b$ 个原子的全幂集代数，且该商本身的大小也小于 $\kappa_b$。

这是 [迭代 01 §2](../iterations/01-mixed-cofinalities.md) 的一般形式。每个类由 $j_b$ 固定，因 $A$ 和 $j_b(A)$ 在 $D$ 上一致。若 $f$ 是从 $\kappa_b$ 到该商的单射，$j_b(f)(\kappa_b)$ 也是一个固定的类。由初等性它在 $f$ 的值域中，设原像为 $\xi<\kappa_b$，则 $j_b(f)(\xi)=j_b(f)(\kappa_b)$，矛盾。用 $\lambda$-DC 逐次取未列出的元素即得商可良序且大小小于 $\kappa_b$。选择一个这样大小的全部代表表，按成员位串分区。不可达性使分区数小于 $\kappa_b$，零区的并仍零，正区的类就是全部原子。任意原子子族以其代表的并实现。

## 2　序数值商的高度

取 $0<\gamma<\theta$，$j_b(\gamma)=\gamma$。在 (1) 下有

$$
                     {}^Y\gamma/\mathcal F\quad\text{是小集}.    \tag{2}
$$

这里取**全部**函数，模 $\mathcal F$ 几乎处处相等。

对每个原子取相应的超滤子 $U$，即代表该原子的集合上对 $\mathcal F$ 作限制。$U$ 由原子类和 $\mathcal F$ 唯一确定，故 $j_b(U)=U$。商 ${}^Y\gamma/U$ 按模 $U$ 的比较是良序，利用 DC、可数完备性。记其序型为 $\rho$。则

$$
                               \rho<\theta .                     \tag{3}
$$

事实上在序型 $\rho$ 的位置上，$j_b$ 作用于 $[f]_U$ 给出

$$
             [j_b(f)]_U=[(j_b|\gamma)\circ f]_U ,
$$

因为两函数在 $D$ 上一致。由 $j_b|\gamma\in M$，右边在 $M$ 内定义整个位置映射 $j_b|\rho$。若 $\rho\ge\theta$，就得到 $j_b|\theta\in M$，矛盾。

每个模 $\mathcal F$ 的类由其在各个原子上的位置唯一决定。位置的共同界由 (3) 和 $\theta$ 正则性给出，原子数小于 $\kappa_b$。故位置向量可编码为某个固定 $\zeta<\theta$ 的子集，得到 (2)。

## 3　局部取否定

在树表示中，若原树各层的标签域 $Z_i$ 带合格滤子 $\mathcal F_i$，令

$$
   Y_n=\prod_{i\le n}Z_i,\qquad
   \mathcal E_n=\text{由各 }\mathcal F_i\text{ 的大矩形生成的滤子}.
$$

有限矩形积仍合格，取至多 $\lambda$ 项矩形细化时用 $\lambda$-选择。固定正则 $\gamma\in(\nu,\theta)$。第 $n$ 层新标签用

$$
              Z'_n={}^{Y_n}\gamma/\mathcal E_n .                  \tag{4}
$$

若已有标签域、滤子和 $\gamma$ 被某个共同的 $j_b$ 固定，各滤子也有逐点固定的大集，则 (4) 为小集。一般情形下可直接把 (4) 为小集加作该层的许可条件。

对任意 club $C\subseteq\gamma$，令

$$
 D_C=\{[r]:\{s:r(s)\in C,\ \operatorname{cf}r(s)=\omega\}
                                                     \in\mathcal E_n\}.
$$

新滤子由所有 $D_C$ 生成。它合格，因 club 在至多 $\lambda$ 项交下封闭，可取常值类。若上段的 $j_b$ 适用，取 $C$ 为 $j_b|\gamma$ 的极限闭点组成的 club，则 $D_C$ 的每个类都被 $j_b$ 固定。在旧标签的逐点固定大矩形上，只要 $r(s)\in C$ 且有可数共尾度，就有

$$
                        j_b(r)(s)=j_b(r(s))=r(s).
$$

所以得到一个明确的逐点固定大集。在同时使用许多这样的操作时，只要所涉 $\gamma$ 在 $\theta$ 中有共同界，全部这些大集均可用 $M$ 中一张有界的移位图递归计算。

用 (4) 时新树第 $n$ 层节点是 $\langle[r_i]:i\le n\rangle$，要求对 $i<n$ 有

$$
   \{s\in Y_{i+1}:s\notin T\ \text{或}\
                 r_{i+1}(s)<r_i(s|(i+1))\}\in\mathcal E_{i+1}.     \tag{5}
$$

若 $\gamma$ 严格大于原树良基时的秩，(5) 表示原树无分支，且保留 iterate 07 的性质，即任意逐层滤子大集都能保留一条原本存在的分支。证明同该稿 §3。原树良基时，将规范秩用同一严格递增函数拉到所有所给 club 的共同可数共尾度点上。若两树都有分支，选择新分支的代表及 (5) 中的见证矩形，按坐标取交，沿保留的旧分支得到严格递降序数列。

采用 (4) 的益处在于，新标签域及滤子只需先前各层的标签域、滤子和预先指定的 $\gamma$。不再需要知道哪些未来树会在这一层产生哪些规范秩。这允许在下一稿只从语法树的已给出部分作局部计算。
