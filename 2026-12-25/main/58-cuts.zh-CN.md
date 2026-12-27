# 58　只用平稳反射，搬运所有递增改写

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本篇去掉[第 56 篇](56-many-dictionaries.zh-CN.md)的额外不动性要求，换成一个只检查平稳集的条件。它允许每一行同时使用**所有**严格递增改写，跨块、共尾地改也行。关键是给下标插入空位，留下一些原高度供证明使用。

## 一　加强的是反射条件

用第 56 篇前两条，有 $L$ 行 $\operatorname{Inc}(L)$ 作用，各行保留先前行的联合记录。第 $\xi$ 行的严格递增高度列为 $r^\xi$，首项大于 $\xi$。以下只涉及不动下标集

$$
D^0_\xi=\{\alpha<L:r^\xi_\alpha=\alpha\}.
$$

反复进行下列筛选，每次同时对所有行筛一遍。

$$
D^{n+1}_\xi=
\left\{\alpha\in D^n_\xi:
\forall\eta<\alpha\quad D^n_\eta\cap\alpha\text{ 在 }\alpha\text{ 平稳}\right\}.
$$

**条件。** 存在 $\lambda\in D^0_0$，使每个 $\xi<\lambda$、每个自然数 $n$ 都有 $D^n_\xi\cap\lambda$ 在 $\lambda$ 平稳。固定满足条件的**最小** $\lambda$。

同一高度不必在两行中都是不动下标。相反，第 47 篇排除了那一情形。这里每个筛选只看更低处，允许不同的行使用互不相交的平稳集。

**定理。** 令 $h=r^0_0$。若有上述一张表，则

$$
\boxed{V_L\models Z_{\operatorname{Inc}}(h).}
$$

也就是说，对任意高目标，都有一张外图和一整张作用表。每行保留此前记录，每行不动下标平稳，每一行的全部严格递增改写都逐点固定这张外图的整段像。因 $V_h\prec V_L$，$V_h$ 里也有这样的高度。

## 二　插入空位

先单独考虑封闭高度 $\lambda$ 和由较小封闭高度组成的 $T\subseteq\lambda$。定义

$$
b(i)=
\begin{cases}
i & (i\in T),\\
i+1 & (i\notin T).
\end{cases}
$$

这是严格递增的。其值域漏掉的恰为 $0$ 以及不在 $T$ 中的非零极限序数。

对每个 $f\in\operatorname{Inc}(\lambda)$，定义 $F_f$ 如下。

$$
F_f(b(i))=b(f(i)),\qquad
F_f(0)=0,\qquad
F_f(\alpha)=\sup_{i<\alpha} f(i)
\quad(\alpha\ne0\text{ 为漏掉的极限序数}).
$$

若 $\beta=\sup_{i<\alpha}f(i)$，则 $\beta$ 仍是漏掉的极限序数。确实，$\beta\ge\alpha$。等号时这是已知的。严格大于时 $\operatorname{cf}\beta\le\alpha<\beta$，所以 $\beta$ 不可能是 $T$ 中的正则基数。由此，漏掉的空位严格位于两侧已指定的像之间。即使 $f(\alpha)=\beta$，也有 $b(f(\alpha))=\beta+1$。因而 $F_f$ 严格递增。

对漏掉的极限点 $\alpha$，用 $g[\alpha]$ 在其上确界内共尾，可得

$$
F_f(F_g(\alpha))=\sup_{i<\alpha}f(g(i)).
$$

在 $b$ 的值域中复合显然成立。故 $F_fF_g=F_{fg}$，$F_{\rm id}={\rm id}$。若 $i$ 为 $f$ 的首动点，则 $b(i)$ 恰为 $F_f$ 的首动点。特别重要的是

$$
C_f=\{\alpha<\lambda:\alpha\text{ 是非零极限且 }f[\alpha]\subseteq\alpha\}
$$

闭无界，而 $F_f$ 逐点固定 $C_f\setminus T$。

## 三　为什么每个新改写都固定 $\lambda$

固定一个 $0<\xi<\lambda$。令

$$
T_\xi=\{\alpha\in D^0_\xi\cap\lambda:
D^0_\xi\cap\alpha\text{ 在 }\alpha\text{ 不平稳}\}.
$$

$T_\xi$ 平稳。若某个闭无界集 $C$ 避开它，取 $D^0_\xi$ 中首个 $C$ 的极限点 $\alpha<\lambda$，就在 $\alpha$ 以下再有一个，矛盾。又因 $D^0_\xi$ 的元素都大于 $\xi$，$T_\xi$ 与 $D^1_\xi$ 不交。

第二节取 $T=T_\xi$。对任意 $s<\lambda$，把 $F_f$ 搬到 $[s,\lambda)$，即送 $s+i$ 到 $s+F_f(i)$，区间外恒等。记第 $\xi$ 行这个改写对应的图为 $u$。**断言 $u(\lambda)=\lambda$。**

把 $\mathcal D=(D^0_\eta\cap\lambda:\eta<\lambda)$ 作为 $V_L$ 的一个集合。在它的全域 $\lambda$ 上作第一节的筛选，结果正是各个 $D^n_\eta\cap\lambda$，因为每一步只问严格下方的截断。关于 $\mathcal D$ 有一个一阶真句：

> 没有 $\delta\in\mathcal D_0$ 使得筛选各行各次的结果在 $\delta$ 以下、对全部 $\eta<\delta$ 都平稳。

这正是所取 $\lambda$ 的最小性。假设 $u(\lambda)>\lambda$，则同一句在 $u(\mathcal D)$ 上成立。由于第 $\xi$ 行保持第零行记录，$u(\mathcal D)_0=D^0_0\cap u(\lambda)$，所以 $\lambda$ 本身成为该句必须排除的候选点。

现在固定 $n$。对每个足够大的

$$
\alpha\in C_f\cap D^{n+1}_\xi\cap\lambda
$$

有 $\alpha\notin T_\xi$，并且 $s+\alpha=\alpha$。故下标改写固定 $\alpha$。又因 $r^\xi_\alpha=\alpha$，有 $u(\alpha)=\alpha$。这样的 $\alpha$ 仍然平稳多，且每个都属于 $u(\mathcal D)$ 的第 $\xi$ 行第 $n+1$ 次筛选结果。这里 $u(\xi)=\xi$，因临界点大于行号。

任给 $\eta<\lambda$ 和闭无界集 $B\subseteq\lambda$。取上述 $\alpha>\eta$ 又是 $B$ 的极限点。按第 $n+1$ 次筛选的定义，**目标记录中**第 $\eta$ 行第 $n$ 次结果在 $\alpha$ 以下平稳，因而与 $B\cap\alpha$ 相交。注意这里根本不需要 $\eta$ 在 $u$ 的值域里。

这就说明 $u(\mathcal D)$ 中所有 $\eta<\lambda$、所有 $n$ 的结果在 $\lambda$ 以下平稳。与目标中最小性真句冲突，证毕。

## 四　完成搬运

按第 56 篇第四节，若有失败目标则取 $h+\omega<\theta<\lambda$，$a=J^0_t$，$t(i)=\lambda+i$，$e=a\restriction V_{\theta+\omega}$。第零行照旧。对 $0<\xi<\lambda$，递归取最小的 $s_\xi<\lambda$ 严格大于 $\xi$、$\theta+\omega$ 及全部先前的 $s_\eta$。用第三节的改写并把作用限制到 $V_{a(\theta)}$。新高度列为

$$
i\longmapsto r^\xi_{s_\xi+b(i)} .
$$

它在 $\lambda$ 内，因为 $D^0_\xi\cap\lambda$ 无界。由第二节，首动临界点和复合规律均正确。新列的第一项大于 $\xi$。每个大于 $s_\xi$ 的 $T_\xi$ 成员仍为不动下标，故不动下标集平稳。

所有新图固定 $\lambda$，同时保持第零行记录，临界点大于 $\theta+\omega$，故逐点固定 $a[V_\theta]$。每个新增的 $T_\eta$ 由单行旧记录和 $\lambda$ 定义，所以后行也保持各个先前的新记录。其余细节与第 56 篇相同。整表属于 $V_L$，与失败矛盾。

这消去的是一个额外的**作用图不动性假设**。付出的条件是同时反射反复通过有限次筛选的平稳集。尚未证明第 56 篇原来只反射一次的条件就足够。
