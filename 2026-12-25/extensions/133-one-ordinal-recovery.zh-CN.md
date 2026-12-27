# 133　用一枚固定的序数复原一串最小临界点

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[第 132 篇](132-canonical-support.zh-CN.md)的局部改进。可省掉对整张不动点集的同迹要求，也不用同时挑选一族序数集合。得到的是一个严格的**反射障碍**，尚未排除分歧本身。

## 一　只记录最早的相等位置

以 $M_h(F)$ 表示 $W_h$ 中固定 $F\subseteq h$ 每个点的图的最小临界点。空候选时令 $M_h(F)=\delta$。对每个 $x<h$ 作如下规范计算，取长至 $\delta$ 即可。

$$
\begin{aligned}
E_\xi(x)&=\{a_\nu(x):\nu<\xi\},\\
p_\xi(x)&=M_h(E_\xi(x)\cup\{x\}),\\
a_\xi(x)&=\min\{y<h:\forall\nu\le \xi\
           M_h(E_\nu(x)\cup\{y\})=p_\nu(x)\}.
\end{aligned}
$$

总有 $x$ 自己可作最后一项的候选。令

$$
\phi_h(x)=\min(\{\xi<\delta:p_\xi(x)\le \xi\}\cup\{\delta\}).
$$

构造 $W_L$ 时可要求每一候选 $s$ 若固定先前的 $k<L$，则

* 对 $F\subseteq k$ 的每个点都固定，且 $\operatorname{otp}(F)<\operatorname{cp}(s)$ 时，固定 $M_k(F)$。
* 对 $x<k$，若固定 $x$，则固定 $\phi_k(x)$。

按层递归，没有要求同层的候选保留自己的最小值。实际高处图固定表、递增枚举函数和求值关系时，序数限制满足这些要求。所有表、短序列及轨迹构成集合只需要序数幂集。要求临界点为正规不可数基数，可把这项加入候选定义并预先放入真实共尾函数表和判定表。

## 二　高低三图

设 $r$ 的临界点为 $b<\delta$，它的序数限制属于 $W_L$，且 $r$ 固定 $h,k,L$，固定 $M_h,\phi_h$ 的求值结构及必要的递归运算。设 $d,e$ 为另外两张保留上述全表的实际图，满足

$$
\operatorname{cp}(d),\operatorname{cp}(e)>b,\qquad
d(h)=k<e(h)=L,\qquad
d\restriction h=e\restriction h .
$$

在后式中只比较序数。记 $A=\{\alpha<h:r(\alpha)=\alpha\}$。还要求

$$
k\in e(A),\qquad e[A]\subseteq\operatorname{Fix}(r).
\tag{1}
$$

例如 $e$ 保留 $r$ 的整张序数图时就得到 (1)。这里无需第 132 篇的 $e(A)\cap k=d(A)$。对上述实际图，约定把以下所用的序数序列、函数运算、最小化、求并及全部表项的真实值放入传递域中。只须对预定长度及秩作这些运算。

## 三　在 $b$ 以前必有一个相等位置

构造序数 $\alpha_\xi<h$，记 $F_\xi=\{\alpha_\nu:\nu<\xi\}$。在各步取

$$
c_\xi=M_L(e(F_\xi)\cup\{k\}).
$$

第一次出现 $c_\xi\le\xi$ 时停下，称其指标为 $\mu$。在停止以前取

$$
\alpha_\xi=\min\{y<h:\forall\nu\le \xi\
 M_h(F_\nu\cup\{y\})=c_\nu\}.
\tag{2}
$$

证明递归能进行，且 $\mu<b$。

假定 $\xi\le b$，此前 $\alpha_\nu$ 都属于 $A$。由于 $b$ 严格小于两张高图的临界点，

$$
e(F_\xi)=e[F_\xi]=d[F_\xi]=d(F_\xi).
$$

由 (1)，$r$ 使 $c_\xi\le b$。所有 $c_\nu$ 被 $e$ 固定，且当前记录的长度至多 $b+1$，故

$$
\exists y\in A\quad\forall\nu\le\xi\
M_h(F_\nu\cup\{y\})=c_\nu.
\tag{3}
$$

把这句话沿 $e$ 送过去后，$k$ 就是见证。这里未从许多非空集合中选取同时的代表。

若 $c_\xi>\xi$，必有 $\xi<b$。若此时 $c_\xi=b$，用 (3) 任取一个 $y\in A$，令 $G=F_\xi\cup\{y\}$。由于 $r$ 固定每个 $e[G]=d[G]$ 的成员，而且 $r$ 固定 $k$，它固定

$$
M_k(d(G))=d(M_h(G))=d(c_\xi)=b .
$$

这里 $\operatorname{otp}(d(G))<b$，因为 $b$ 是初始序数而 $|G|<b$。矛盾。因此停止以前始终 $c_\xi<b$。于是 (2) 用的所有短记录、全部 $c_\nu$ 及 $M_h$ 都被 $r$ 固定，所得最小的 $\alpha_\xi$ 也被固定，即属于 $A$。

还可得，若 $\xi<\mu$ 则 $c_{\xi+1}>c_\xi$。若等号成立，取 $W_L$ 中给出 $c_{\xi+1}$ 的候选 $p$。它固定 $k$ 及 $d(F_{\xi+1})$ 的所有成员。由于 $\xi<c_\xi$，后者序型小于 $c_\xi$，故 $p$ 固定 $M_k(d(F_{\xi+1}))=c_\xi$，矛盾。各极限位置的 $c$ 至少为此前的上确界，故首个停止位置满足

$$
\mu\le b,\qquad c_\mu=\mu .
$$

在 $\mu$ 处用 (3) 只取一个 $y\in A$。以该 $y$ 作第一节的输入，逐步由 (2) 得到 $E_\nu(y)=F_\nu$ 及 $p_\nu(y)=c_\nu$，直到并包括 $\nu=\mu$。因此

$$
\phi_h(y)=\mu .
$$

而 $r$ 固定 $y,h$ 及 $\phi_h$，必固定 $\mu$。这给出严格不等式 $\mu<b$。

## 四　停下后还能再越过一次

对最后这个 $y$，令 $G=F_\mu\cup\{y\}$。已有

$$
 M_L(e(G)\cup\{k\})>\mu.
$$

若左侧仍为 $\mu$，给出该值的 $p$ 固定 $k,d(y)$，因而固定

$$
\phi_k(d(y))=d(\phi_h(y))=\mu=\operatorname{cp}(p),
$$

矛盾。这一步没有要求 $p$ 把长度恰为 $\mu$ 的支撑当作对象固定。

## 五　为何加上确界没有自动消除所有相等位置

若每次取 $\alpha_\xi$ 时要求严格递增，且 $\operatorname{cf}(h)>b$，则在非零极限 $\xi<b$ 可额外把 $\sup F_\xi$ 放入支撑。严格递增所需的任意下界低于 $h$，在 (3) 的像里仍低于 $k$。新的单点被 $r$ 固定，若 $\xi$ 正规，其真实共尾性是 $\xi$。要求候选保留真实共尾性后，新的读数一定不等于 $\xi$。

但在 $\xi=b$，$\sup F_b$ 的真实共尾性恰是 $b$，$r$ 不能固定这个上确界。因此加过上确界的读数失去 $\le b$ 的保证。若此处改用原读数，则原读数在较早的正规极限上也可能等于该指标，第一次相等的位置已不再标出 $b$。这正是不能把上述局部结论直接升为反证之处。
