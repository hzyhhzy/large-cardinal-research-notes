# 122　两种颜色有冲突，长度 $\omega+1$ 就不行

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这里给[121](121-ordinal-semigroup.zh-CN.md)划出一条界线。单色的加法规则还待审查。若试图用[115](115-arbitrary-colours.zh-CN.md)的两种自然颜色来替换序数，加到 $\omega+1$ 已经矛盾。只用四个复合式，不需要整张表。

## 1　一般的两个分支

在封闭高度 $V=V_\Lambda$ 上取两张初等自图 $p,p'$，共同临界点 $h$，首像可以不同。另假设有一张临界点低于 $h$ 的高处自图固定 $h$，使两者均适用[标准测试列](../obstructions/25-canonical-regular-ladder.zh-CN.md)。具体记

$$
D^p_\alpha=\{A\subseteq h:\alpha\in p(A)\},
\quad s_0=h,\quad s_{m+1}=\rho_h(D^p_{s_m}).
$$

加撇记号用于 $p'$。这两列都严格递增且在同一 $K=K_h$ 中共尾。每个 $m$ 满足

$$
\{p(f)(s_m): f:h\to h\}\cap K=s_{m+1}.
\tag{1}
$$

即函数取值中的小序数恰好填满 $s_{m+1}$ 这个初段。每个低于 $s_{m+1}$ 的值都等于相应函数在 $D^p_{s_m}$ 商中的位置，因为取像评价是保序单射且没有遗漏更低的序数。

另给初等自图 $j,t$，即使 $j$ 是恒等也允许。假设

$$
\operatorname{crit}(t)<j(h),\qquad
t(j(p(A)))=j(p(A)),\qquad t(j(p'(A)))=j(p'(A))
\qquad(A\subseteq V_h).
\tag{2}
$$

后两个等式只须用于 $h$ 的子集和 $h$ 值函数的图。定义

$$
B=\{\alpha<K:t(j(\alpha))=j(\alpha)\}.
$$

由 (1) 与 (2) 得

$$
s_m\in B\quad\Longrightarrow\quad [0,s_{m+1})\subseteq B .
\tag{3}
$$

加撇的一列也同样。这里对每个 $\alpha$ 分别取一份见证函数就够，不需把它们选成一列。

不可能有 $B=K$。否则 $t$ 固定 $j(h)$ 和每个 $j(s_{m+1})$，由[第 63 篇第三节](../main/63-countable-test.zh-CN.md)固定每个 $j(D^p_{s_m})$，也固定整列。将 $t$ 限制至 $V_{j(h)+\omega}$，沿 $j$ 拉回存在性，就得到一张初等自图，临界点小于 $h$ 且保持 $h$ 和全部测试超滤，违反该篇第五节。

因此 $\beta=\min(K\setminus B)$ 存在。对任一列，取最小的 $m$ 使 $s_m\ge\beta$。若 $m>0$，由 (3) 有 $s_m\le\beta$。即使 $m=0$，只要 $h\in B$ 便不会遇到这个情况。故当已知 $h\in B$ 时，

$$
\boxed{\quad\beta\in\{s_m:m<\omega\}\cap\{s'_m:m<\omega\}.\quad}
\tag{4}
$$

## 2　第一次测度分歧必能越过

假设已有最小 $n$ 使 $D^p_{s_n}\ne D^{p'}_{s'_n}$。其前各测度相同，故 $s_i=s'_i$ 对 $i\le n$ 成立。写 $\eta=s_n$。那么对任意 $A\subseteq h$，

$$
p(A)\cap\eta=p'(A)\cap\eta .
$$

在 $n=0$ 时两者均为 $A$。在 $n>0$ 时，对 $\alpha<\eta$ 取 $f:h\to h$ 使 $p(f)(s_{n-1})=\alpha$。由于前一枚测度相同且两侧在 $\eta$ 以下都用 (1) 填满，有 $p'(f)(s_{n-1})=\alpha$。于是两侧的成员判断都等价于 $f^{-1}(A)\in D^p_{s_{n-1}}$。

现在取一个区分第 $n$ 枚测度的 $A$，可见

$$
\eta=\min\bigl(p(A)\mathbin{\triangle}p'(A)\bigr).
$$

由 (2)，$t$ 固定 $j(\eta)$。再用 (3)，

$$
[0,\max(s_{n+1},s'_{n+1}))\subseteq B .
$$

尤其 $h\in B$。所以 (4) 的共同点必须**在分歧之后重新出现**。若两列以后再不相交，(2) 已经矛盾。这里没有声称已经排除两列以后会重合的情形。早先的分歧可能会挡住用首个分歧定义更大序数的做法。

## 3　自然的第二种颜色必被排除

现在取 $p$ 保持另一张初等自图 $q$ 作为谓词，令 $h$ 高于 $q$ 的临界列上确界，并有 $q(h)=h$。取

$$
p'=q\cdot p.
$$

作用于各低截段的集合图便知，对所有 $m$，

$$
s'_m=q(s_m),\qquad D^{p'}_{s'_m}=q(D^p_{s_m}).
$$

按[第 75 篇第一节](../main/75-shift.zh-CN.md)的纯双图计算，总有首个 $n$ 使

$$
q(s_n)=s_n,\qquad q(s_{n+1})>s_{n+1}.
$$

此处第 $n$ 枚测度必变，之前各枚由移动引理均不变。并且对所有 $m>n$，

$$
s_m<s'_m<s_{m+1}.
$$

故两列分歧后再不相交。这与第 2 节及 (4) 矛盾。这个证明只用到保图关系与 $q(h)=h$ 等双图条件，不需要第 75 篇当时用于产生双图的 Berkeley 假设。

## 4　对有色加法的后果

假设有词 $w$ 对应的自图 $u_w$，其中 $u_0=p$，$u_1=q\cdot p$，所有非空词都以 $h$ 为临界点。下标 $0,1$ 在这里表示单字母词。只要求对允许的两个词有

$$
u_v(u_w(A))=u_{v^\frown w}(A)\qquad (A\subseteq V_h).
$$

写 $z=0^\omega$，即全零的可数无限词。因

$$
0^\frown(z^\frown a)=z^\frown a\qquad(a=0,1),
$$

用两次方程便有

$$
p\bigl(u_z(u_a(A))\bigr)=u_z(u_a(A))\qquad(a=0,1).
$$

取 $t=p,\ j=u_z$ 就是刚排除的 (2)。

因此不能把 115 的真实颜色配上 121 的任意分段相加。甚至不需要取到第二个可数块。若只允许长度至多 $\omega$，没有 $z^\frown a$ 这种词，则这个反证暂不适用。对只有一个字母的 121，本篇也没有取得第二个不同的分支。
