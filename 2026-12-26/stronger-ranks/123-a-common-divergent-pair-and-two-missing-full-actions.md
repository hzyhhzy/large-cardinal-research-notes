# 123　让同一对嵌入在所有模型上共用低迹、逐点分歧，并使两张整图都离开正则档

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[120](120-common-initial-segments-and-a-switch-for-outer-maps.md) 中两批模型可以共同观察一对实际的自图。两图在低处完全一样，过了某一点后在一整段上处处不同。两张序数图在第一批模型内都有全部有界限制，却都不能由第一批模型的函数最终界住。在第二批模型内，两张序数图和它们在同一低结构上的整张作用都真实存在。

## 一　带任意高固定参数的同迹分歧

在 [114](114-regularity-with-additional-fixed-sequences.md) 中，去掉表的形式限制，用 $A\in V_L$ 表示任意固定参数。假定保留那里的外图 $e$ 及 $P(d,D)$，并对 $A$ 满足

$$
 \begin{gathered}
  \forall x\in X=V_{d+1},\quad \forall\xi<d,\quad
                    \forall \vec\alpha\in L^{<\omega},\\
  \exists Q:V_L\prec V_L,\qquad
    \xi<\operatorname{crit}(Q)<d,\qquad
    Q(A)=A,\ Q(d)=d,\ Q(x)=x,\ Q(\vec\alpha)=\vec\alpha .             \tag{1}
 \end{gathered}
$$

如 [119](119-the-model-pattern-from-one-stationary-family.md)，对 $P$ 实际只需给出 114 第二节所用的低临界点自图。记 $K=K_d$。

**命题。** 给定上述 $x,\xi,\vec\alpha$ 及任意 $K<T<L,\ \zeta<K$，若 $T$ 高于 $A$ 的秩和所需序数，则有两张图 $u,v:V_T\prec V_T$ 同时具有 (1) 的固定性质，并满足

$$
 \begin{gathered}
             u\restriction X=v\restriction X,\qquad
             \xi<\operatorname{crit}(u)=\operatorname{crit}(v)<d,\\
             \zeta<k=u(k)<v(k)=\ell<K,\\
             u(\beta)=v(\beta)\quad(\beta<k),\qquad
             u(\beta)\ne v(\beta)\quad(k\le\beta<K),                    \tag{2}
 \end{gathered}
$$

其中 $k,\ell$ 在 $V_L$ 中都是正则基数。

这是 [31 第二节](31-two-external-actions.md) 的带参版本，下面核对新增参数的位置。把 $A,x$ 及低处下界同时列作固定标记，允许用 $A$ 作定义参数。设 $\theta$ 为 $V_L$ 中没有用 $A$ 和有限个序数参数定义的部分满射 $X\rightharpoonup\theta$ 的最小序数。则

$$
                                \theta=K .
$$

确实，$K$ 以下用秩层隔离、$d$ 完备超滤及函数商编号，同 31 第二节。反向若有这样的部分满射到 $K$，就有共尾函数 $G$。114 第三节只用一张图能同时固定 $G$ 和小表的所有项。(1) 已保证此事，因为保持定义参数就保持 $G$。增加固定的 $x$ 不会改变 $\theta$，它可以并入 $X$ 输入。

在 $V_L$ 内使用[低标签树定理](../../2026-12-25/programs/low-tag-tree.zh-CN.md)时，从一开始就把合格图限于固定 $A,x,d$、临界点在 $(\xi,d)$，并且固定一个大于 $\operatorname{rank}(A)+\omega$ 的序数 $b$。在任意充分高的域上这些图都存在，由 (1) 固定域高后限制即可。高度递归给出的首个无界外移点 $h$ 大于 $b$，因为 $b$ 被固定，且递归只增加这批共同固定的参数。因此 $A\in V_h$。取 $\nu=d$。普通复合与应用均保持这些条件。低标签树第五节中两张同迹外图都固定 $A$，它们的应用尾项也固定 $A$，所以作最小临界点比较及搬运时额外参数没有改变。

再按[旧稿 105](../../2026-12-25/main/105-exact-od-cut.zh-CN.md) 的四节作降目标、树秩与序型计算。所有比较的图域高都在 $h$ 之上，最小临界点的定义多用共同固定的 $A,x,b,\xi$。第二节由低标签重建的树只增加这些定义参数，其根秩仍严格小于上述 $\theta$。第四节的部分满射也容许用 $A$，两图都固定它。故精确分歧范围仍为 $\theta=K$。在两张高图的额外序数标记中加入 $T$，使二者定义域均高于 $T$，最后限制到 $V_T$，得到 (2)。可一并把 $K$ 列入标记，下文总作此要求。

## 二　同时离开内部函数的最终上界

设 $W$ 是 $V_L$ 中的一座传递内模型，其中 $K$ 正则。对任意满足 (2) 的两图，至少一张在 $K$ 上没有 $W$ 中的函数最终界住。否则在 $W$ 内取两个界的最大值 $g$。从足够高的点 $\beta_0>k$ 起，递归令

$$
                  \beta_{n+1}=\max\{g(\beta_n),\beta_n\}+1 .
$$

上确界 $\lambda<K$ 在两图下固定，因为它们都在可数共尾点连续，并把每个 $\beta_n$ 映到 $\beta_{n+1}$ 以下。这违反逐点分歧。取 $T>K+\omega$ 即可作这里的序列运算。

现在先保留第一节的一对 $u,v$。再次使用第一节，把 $k,\ell$ 也作为所指定的标记。从第二对中取一张 $w$，其序数图没有上述最终上界。改用

$$
                              w\circ u,\qquad w\circ v .
$$

新图仍有 (2) 的全部性质，且最初的 $k,\ell$ 不变。临界点取复合两因子的较小者，故两张新图仍有共同临界点且满足所需下界。它们在 $K$ 上都逐点大于等于 $w$，因此**两张**都没有 $W$ 中的最终上界。以下仍称新图为 $u,v$。

## 三　两批模型与同一批作用

使用 120 的构造，在 $W=L(X,\mathscr U_d,R_d,F)$ 及各 $B_i$ 中按 [122](122-high-cofinal-sequences-add-no-hereditarily-small-sets.md) 加入相应秩函数。令 $W_J$ 也如 122，$Y=V_\delta^W$，保留

$$
                    M_{0,J}=L(Y,F_J),\qquad
                    M_{1,J}=L(V_{\delta+1},F_J).
$$

可以把 $\delta$ 取得足够高，使空表模型 $W_\varnothing$ 的遗传小结构 $H$ 及其所需编号都在 $V_\delta$ 内，$K+\omega<\delta$。为避免先后顺序问题，先确定 $d,W_\varnothing,H,\delta$，然后再取全部区间和表。由 122，$H=H^W$。又因 $X,\mathscr U_d,R_d\in Y$，有

$$
                W_\varnothing\subseteq W_J\subseteq M_{0,J}\subseteq W .
$$

所以这些模型也都有同一个 $H$。对 $H$ 中的元素，见证遗传小的满射在 $W_\varnothing$ 已有。反向可在 $W$ 检验。

在 (1) 的 $A$ 中放入 $F,\delta,\langle\gamma_i:i<\tau\rangle,\tau,d,D$，并令临界点下界高于 $\tau$ 和整张表的下标秩。还可放入 $W$ 中任意指定的有限组元素。由 116 第四节及 114 第二节，(1) 成立。取足够高的共同首跳 $T$，再作第一、二节。两图固定每个 $J\subseteq\tau$ 和 $F_J$，固定 $Y$，并保持各模型截到 $V_T$ 后的定义。故同一对图在所有这些高度 $T$ 的传递集合模型上同时初等，其限制对每一条实际包含关系都相容。在共同的 $H$ 上得到同一对作用，且有

$$
 \begin{array}{ll}
    u\restriction a,\ v\restriction a\in H
                                    & (a\in H),\\
    u\restriction K,\ v\restriction K\notin W, &\\
    u\restriction H,\ v\restriction H\in M_{1,J}\cap V_T
                                    & (J\subseteq\tau).
 \end{array}
$$

第一行按 [30 第三节](30-hereditary-small-model.md) 由 $X$ 编号和低迹恢复。第二行已有更强的无最终上界结论。最后一行因 $H\in V_\delta$，两张限制图都已在实际的 $V_{\delta+1}$ 内。尤其两张在 $H$ 上的图都不在任何 $M_{0,J}$ 中，而各个有界部分都在其公共核心中。

这样第一位的改变还控制同一对图的整图是否出现。高档所含的是在 $H$ 上的图，不是整张 $V_T$ 自图。对第二档的 $K$ 已经可数共尾，故第二节在此不会排除这些图。各 $\chi_j$ 的共尾性变化仍彼此独立，见 120 及 [121](121-an-external-countable-test-for-internal-clubs.md)。
