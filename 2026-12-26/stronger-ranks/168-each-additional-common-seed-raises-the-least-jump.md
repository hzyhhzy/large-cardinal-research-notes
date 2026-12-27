# 168　每多规定一张种子测度，最小首跳严格升高

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇给出 [12](12-return-of-the-jump-set.md) 的另一项必要条件。它解决 [167](167-a-long-sequence-avoiding-all-low-values-definable-from-its-past.md) 中有限高度检验的一类同步问题。用同一列实际首跳作为高度，但检验图并不预设属于原族。固定长度的共同种子记录可以很长，最小首跳处恰好不能再共同增加一项。

## 一　检验高度

取 12 的一次响应，记共同临界点 $d$，首跳集 $S$，测度 $D$。固定 $i<j$ 使

$$
       x_0=i(d),\qquad S\cap x_0\in i(D).
$$

取 $S$ 中严格大于 $j(d)$ 的前 $x_0+\omega$ 个点，记为 $(T_\alpha:\alpha<x_0+\omega)$。记 $T\restriction x=(T_\alpha:\alpha<x)$。不选这些点上的图。

给 $x\in S\cap(x_0+1)$，$n<\omega$，检验 $P_n(x)$ 的一张见证为

$$
 \begin{gathered}
       r:V_{T_{x+n}}\prec V_{T_{x+n}},\qquad
         \operatorname{crit}(r)=x,\qquad S\cap x\in U_r,\\
                    r(T_\alpha)=T_\alpha\quad(\alpha<x+n).
 \end{gathered}                                                       \tag{1}
$$

有时还要指定它的种子记录。注意 $T_{x+n}$ 是图的定义域高度，不当作图内的参数。由第一式，$i\cdot j$ 固定 $T_\alpha$ 的每一项。把同一张 $i\cdot j$ 限制到相应高度，给出 $x_0$ 的所有检验。

## 二　所用的记录

取一个长度规则 $F$。对这里可能出现的封闭 $x$，$F(x)$ 是小于每个更高封闭点的序数，并由一条固定公式从 $x$ 读出，在每个更高封闭秩段中计算正确。也允许公式使用 $V_d$ 中的固定参数。例子有固定自然数、$x$、$x+\omega$、[旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的 $K_x$ 以及这些规则再加上固定有限数。对 $K_x$ 可一律按该文比较关系定义秩上界，在不合格测度处只取属于所定义良基关系的成员。其计算只需 $x$ 以上有界秩段中的集合，较高封闭秩段中所有涉及的函数、关系和比较秩均算得正确。

对 (1) 中的 $r$，按递归取

$$
    w^r_\beta=\left\{Z\subseteq V_x:
                 (x,w^r\restriction\beta)\in r(Z)\right\}
                      \qquad (\beta<F(x)+1).                         \tag{2}
$$

每一项都是 $V_x$ 上的超滤。$r(x)$ 为更高封闭点，$w^r_\beta$ 的秩至多 $x+1$，故右侧的种子确实在 $V_{r(x)}$。第一项只是把临界点测度重编码。后续采用整个已经读出的前缀作种子。对同一张图限制到仍高于 $r(x)$ 的固定封闭高度，记录不变。

令 $Y_F$ 为所有 $x\in S\cap(x_0+1)$，使存在**一条** $w$ 长 $F(x)$，对每个 $n$ 都有一张 (1) 的图 $r$ 满足 $w^r\restriction F(x)=w$。图可以随 $n$ 变化。已有 $x_0\in Y_F$。记 $y_F=\min Y_F$。

## 三　一个有限末段可以移到全部早期参数以后

对 $z\in S\cap y$，$y\le x_0$，把 $P_k(z)$ 中的前 $z$ 个标记保持不变，把从 $z$ 开始的 $k+1$ 个标记以及高度换成

$$
                      T_y,T_{y+1},\ldots,T_{y+k}.
$$

最后一项仍作定义域高度，其余 $k$ 项要固定。则可实现的长 $F(z)$ 记录完全不变。

这是 [07](07-stationary-equations.md) 的有参数不可分。每个待测的记录 $w$ 以及 $S\cap z$、$z,d$ 和 $T\restriction z$ 都在 $V_{T_z}$。最后一项用到 $T_z$ 正则且 $z<T_z$。把有限元组从最后一项起向外移动，所用的每个转移的临界点至少为 $T_z$，固定上述全部参数。故连给定记录 $w$ 是不是可实现，也在两次检验中相同。以后的用法不需把长为 $z$ 的前缀一起当成不可分元组。

## 四　多一项给出严格降点

**定理。** 若 $y\in Y_{F+1}$，由共同记录给出的第一项测度记为 $W$，还原成 $y$ 上的测度，则

$$
                      Y_F\cap y\in W,\qquad y_F<y_{F+1}.             \tag{3}
$$

证明。对 $z\in S\cap y$ 及任意可能的长 $F(z)$ 记录 $v$，令

$$
       f(z,v)=\text{该记录不能通过的首个 }k<\omega,
$$

全部通过则取 $\omega$。其余输入统一置零。用通常的有序对编码，$f:V_y\longrightarrow\omega+1$ 是一个集合。这里用 $F(z)<y$，所有记录以及其与 $z$ 的配对均在 $V_y$。对于固定 $k$，关于 $f(z,v)>k$ 的判定恰为能通过 $P_k(z)$。这是因为较高检验的图固定所有较早的相应高度，限制后同一记录不变。

记给定的长 $F(y)+1$ 记录为 $w^*$，令 $w=w^*\restriction F(y)$。对任意 $n>0$，取实现它的 $P_n(y)$ 见证 $r$。我们有

$$
                        r(f)(y,w)\ge n .                              \tag{4}
$$

事实上固定 $k<n$，把上段 $f(z,v)>k$ 的判定按第三节改成末段 $T_y,\ldots,T_{y+k}$ 的检验。在 $V_{T_{y+n}}$ 内这个判定对所有 $z\in S\cap y$ 及所有相应的记录同时成立。早期前缀从统一参数 $T\restriction y$ 取前 $z$ 项。所用末段和全部图的检验都是该结构内的集合运算。沿 $r$ 在种子 $(y,w)$ 处求值，有

$$
 \begin{gathered}
    y\in r(S\cap y),\qquad r(S\cap y)\cap y=S\cap y,\\
    r(T\restriction y)\restriction y=T\restriction y,\qquad
                r(T_{y+\ell})=T_{y+\ell}\quad(\ell\le k).
 \end{gathered}
$$

于是目标正好用 $r\restriction V_{T_{y+k}}$ 见证，得到 $r(f)(y,w)>k$。注意没有要求 $r(T\restriction y)$ 在 $y$ 以后的新增项等于实际标记。后面的有限个标记在搬运前就已另作参数。这样得到 (4)。

因为对每个 $m\in\omega+1$ 都有

$$
         r(f)(y,w)=m\iff\{u\in V_y:f(u)=m\}\in w^*_{F(y)},
$$

这个值与 $n$ 无关。由 (4) 它只能为 $\omega$。因此在最后一张种子测度下，几乎所有 $(z,v)$ 都通过每一项检验。投影到 $z$ 正是 $W$，即得 (3)。投影取逆像时只用 $z\in S\cap y$，故不会因非配对输入而有例外。

## 五　对不同长度的结论

只需 $F(x)<G(x)$ 逐点成立，就有 $Y_G\subseteq Y_{F+1}$，从而 $y_F<y_G$。若取 $F(x)=x$，这里实际比较的是各自临界点长度的记录，在较高点 $y$ 处长 $y$，在更低点 $z$ 处长 $z$。并未对 $V_y$ 内的每张低图都要求记录长 $y$。

在 $y_F$ 处，每个通过所有有限检验的共同记录 $w$ 都有精确的分离。低表 $f$ 在所有合格输入上都小于 $\omega$，故在任一实现 $w$ 的 $P_n(y_F)$ 见证上，$r(f)(y_F,w)$ 仍小于 $\omega$，却不小于 $n$。于是下一张种子测度不能同时用于所有 $n$，而且任何同一张候选下一项都给出明确的有限上界。

这里没有得到与 $x_0$ 的矛盾。若给每个 $\alpha<x_0$ 使用常值 $F=\alpha$，未核对第三节与第四节所需的 $F(z)<y$ 以及沿 $r$ 在 $y$ 处保持该参数。尤其 $\alpha=y$ 时 $r(\alpha)\ne\alpha$。下一项检验的效力正来自保留前一条记录，任意多张只在较短前缀上一致的图不能替代它。
