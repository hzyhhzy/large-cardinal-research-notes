# 两张局部图和第一次分叉

> [!CAUTION]
> **Withdrawn.** The use of left distributivity is invalid. [Counterexample and affected notes](README.md).

> **已发现错误，停用本稿。** 第 2 节 (2) 的等式没有得到证明，而且一般是错的。因而第 3 节无法证明存在满足 (3) 的候选。第 4 节只给出条件结论。没有反证 rank Berkeley。 令 $R=a\cdot a$、$T=R\cdot a$，左分配只给 $T\cdot T=R\cdot R$。八元 Laver 表取 $a=1$，则 $T\cdot R=3\mathbin{*}2=8$，而 $R\cdot R=2\mathbin{*}2=4$。

独立待核草稿。以下在 ZF 中，不使用选择公理，也不使用任意模型上的 Berkeley 原理。

**假设。** $\delta$ 是不可数极限基数。任意高的极限基数 $\Lambda>\delta$ 上存在一个初等自嵌入 $j:V_\Lambda\to V_\Lambda$，固定 $\delta$，临界点低于 $\delta$。

**目标结论。** 上述假设矛盾。特别地，rank Berkeley 不存在。

## 1. 候选图与分叉

称 $u:V_\lambda\to V_\lambda$ 合格，若 $\lambda>\delta$ 是极限基数，$u(\delta)=\delta$，有临界点低于 $\delta$，且对每个 $\xi<\lambda$，

$$
u\restriction V_\xi:V_\xi\longrightarrow V_{u(\xi)}
$$

初等。直接要求 $u$ 为全初等图也可，本文只用逐段初等。若 $u$ 固定域内某个极限基数 $\xi>\delta$，就可限制到该高度。

存在极限基数 $h>\delta$，使得合格图 $j$ 的 $j(h)$ 无界。否则从任意大于 $\delta$ 的极限基数 $H_0$ 起，作长 $\delta+1$ 的严格递增极限基数列，每次在所有 $j(H_i)$ 及 $H_i$ 之上取最小极限基数，极限步取上确界。起点取最小可能值。所有序数像集合有界，取每个已实现值的最小见证域高，由替代取共同界。于是任意充分高的 $V_\lambda$ 对所用递归的全部步骤计算正确。这里对集合结构的初等性可以逐个公式编码，正见证有共同秩余量，负见证向下绝对。在这样的高度取假设给出的全初等 $j$。它固定整列 $H$，而在临界点 $c$ 处有 $j(H_c)=H_{j(c)}\ge H_{c+1}$，矛盾。

因为 $j(\delta)=\delta$，全部 $j\restriction V_\delta$ 的取值构成集合。因此有两张合格图 $d,e$ 在 $V_\delta$ 上相同，且

$$
h\le k=d(h)<L=e(h).
$$

现从所有这样的分叉中取 **$L$ 最小** 的一组。$d,e$ 的域可不同，只要求各自域内有 $h$，不要求 $L$ 在 $d$ 的域内。$h,k,L$ 都是极限基数。

最小性意味着，对于任何两张合格图 $v,w$，若 $v\restriction V_\delta=w\restriction V_\delta$，则对两个域内的任何极限基数 $x>\delta$，

$$
\max(v(x),w(x))<L\quad\Longrightarrow\quad v(x)=w(x).
\tag{1}
$$

## 2. 应用以及单图尾项

对同一极限基数域上的逐段初等图 $a,b$ 写

$$
a\cdot b=\bigcup_{\xi<\lambda}a(b\restriction V_\xi).
$$

取像后的限制相容。每一段在 $V_{a(\xi)}$ 与 $V_{a(b(\xi))}$ 间初等，必要时再向下限制一次，故应用项逐段初等。它的临界点为 $a(\operatorname{crit}b)$。对序数集 $S\subseteq\lambda$ 记

$$
a^+(S)=\bigcup_{\xi<\lambda}a(S\cap\xi),\qquad
S_a=\{\xi<\lambda:a(\xi)=\xi\}.
$$

有 $(a\cdot b)\circ a=a\circ b$，$S_{a\cdot b}=a^+(S_b)$，以及左分配律 $a\cdot(b\cdot c)=(a\cdot b)\cdot(a\cdot c)$。均在任意有界截段取像验证。

写 $Q_0=a$，$Q_{n+1}=a\cdot Q_n$。由左分配有 $Q_{n+1}=Q_n\cdot Q_n$。给定任何单个序数 $x<\lambda$，所有充分晚的 $Q_n$ 都固定 $x$。否则取无穷多次被移动的最小 $x$，考察 $Q_n$ 的移动点集在 $x+1$ 以下的截段列。沿 $a$ 搬运后，所得正是尾列在 $a(x)+1$ 以下的截段列。两列各自无穷多次移动的最小点都是 $x$，从而 $a(x)=x$。再迭代取像得所有项固定 $x$，矛盾。所有截段列只用序数子集，秩有界。

还用到

$$
(a\cdot a)^+(S_a)=S_a\subseteq S_{a\cdot a}.
\tag{2}
$$

令 $R=a\cdot a$，$T=R\cdot a$。则 $T\cdot R=R\cdot R$。对 $R$ 的应用尾项 $R_0=R,\ R_{i+1}=R_i\cdot R_i$，归纳有 $T\cdot R_i=R_{i+1}$。若 $T$ 固定 $x$ 而 $R$ 移动 $x$，则 $R_{i+1}(x)=T(R_i(x))>x$ 对所有 $i$ 成立，违反最终不动。故 $T$ 的不动点都是 $R$ 的不动点。由 $T\circ R=R\circ a$ 得它们都是 $a$ 的不动点。反过来 $a$ 的不动点依次被 $R,T$ 固定。这证明了 (2)。

## 3. 一份超滤和两张候选图

在 $h$ 上取超滤

$$
D=\{X\subseteq h:k\in e(X)\}.
$$

超滤性质由初等性对布尔运算的保持得到。$D$ 集中于 $\delta$ 以上的极限基数，因为 $k$ 是 $L$ 以下的这种基数。对 $h$ 上的任意超滤 $U$，取所有域为 $V_h$ 的合格图对 $(r,t)$，满足

$$
S_r\in U,\qquad S_t\in U,\qquad
t^+(S_r)\subseteq S_t.
\tag{3}
$$

若有这样的对，记 $m_h(U)$ 为其中 $t$ 的最小可能临界点。$\delta$ 是隐含的公共参数。

$m_h(D)$ 存在。为证此事，在 $e$ 的整个域上取第 2 节的 $Q_n$，令 $a=e$。所有这些项固定 $\delta$，临界点都低于 $\delta$。取 $n$ 充分大，使 $Q_n,Q_{n+1},Q_{n+2}$ 都固定 $h,k$。取

$$
r=Q_n\restriction V_h,\qquad t=Q_{n+1}\restriction V_h.
$$

两者都是 $V_h$ 的自图，且 $t=r\cdot r$，所以由 (2) 得到 (3) 的末项。由应用定义

$$
e(r)=Q_{n+1}\restriction V_L,\qquad
e(t)=Q_{n+2}\restriction V_L.
$$

这两张图都固定 $k$，所以 $S_r,S_t\in D$。注意全程没有要求 $e$ 固定 $h$。

## 4. 最小值矛盾

令 $c=m_h(D)$，取达到它的任一对 $(r,t)$。在 $V_L$ 上令

$$
v=e(r),\qquad p=e(t),
$$

在 $V_k$ 上令 $w=d(r)$。这些都是合格图。$v,p$ 固定 $k$，因为 $S_r,S_t\in D$。

$w,v$ 在 $V_\delta$ 上相同。对 $\xi<\delta$，$r\restriction V_\xi$ 有秩低于 $\delta$，因为 $r(\xi)<\delta$ 且 $\delta$ 是极限基数。因此

$$
w\restriction V_{d(\xi)}=d(r\restriction V_\xi)
=e(r\restriction V_\xi)=v\restriction V_{e(\xi)}.
$$

$e(\xi)=d(\xi)$ 的这些值在 $\delta$ 中共尾。对任意极限基数 $\delta<x<k$，有 $w(x)<k$，且 $v(x)<v(k)=k$。故由 (1) 得 $w(x)=v(x)$。

令 $E=d(D)$。它是 $k$ 上的超滤，集中于 $\delta$ 以上极限基数。因为 $d(S_r)=S_w\in E$，上面的相等给出

$$
S_v\cap k\in E.
$$

因 $p(k)=k$ 且 $p[k]$ 在 $k$ 中共尾，沿 $e$ 搬运 (3) 得

$$
p(S_v\cap k)=p^+(S_v)\cap k\subseteq S_p\cap k.
$$

所以 $S_p\cap k\in p(E)$。对每个 $X\subseteq k$，$p(X)$ 与 $X$ 在 $S_p\cap k$ 上一致。因此

$$
X\in E\iff p(X)\in p(E)\iff X\in p(E).
$$

这证明 $p(E)=E$。

按定义，$d(c)=m_k(E)$。此值只由 $\delta,k,E$ 决定，相关图、超滤、满足关系与最小值检验的秩都严格低于 $L$，因为 $k<L$ 为极限基数。故 $p$ 固定 $d(c)$。另一方面

$$
d(c)=e(c)=\operatorname{crit}(p)
$$

因为 $c<\delta$，矛盾。

## 5. 从 rank Berkeley 得出开头假设

若 $\delta$ 是 rank Berkeley，则 $\delta$ 是不可数极限基数。给定任意极限基数 $\Lambda>\delta$，可以在更高的秩段上先取得固定 $\Lambda,\delta$ 且临界点低于 $\delta$ 的初等自图，再限制到 $V_\Lambda$。一种直接办法见[有限标记](../obstructions/27-rank-berkeley-finite-obstructions.zh-CN.md)第一节。也可取一个充分大的初始序数 $\chi>\Lambda$，在 $\chi$ 内用按最大坐标、再按字典序的配对序号编码 $(\Lambda,\delta)$ 为 $\zeta$。在 $V_{\beta+1}$ 用 rank Berkeley，其中 $\beta=\chi+\omega\cdot(\zeta+1)$。其最大序数 $\beta$ 不动，$\beta$ 以下的最大无限初始序数是 $\chi$，最大极限序数是 $\chi+\omega\cdot\zeta$，两者之间的区间序型唯一确定 $\zeta$。由此两枚标记都固定。
