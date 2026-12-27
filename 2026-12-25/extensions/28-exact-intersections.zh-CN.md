# 28　取序型为 ω 的独立下标，模型本身也精确相交

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 27 篇](27-many-limits.zh-CN.md)对任意多下标给出了序数列层面的精确交。现在取

$$
I=\{i_0<i_1<\cdots<i_n<\cdots\}
$$

为原下标集的任一递增 $\omega$ 列。保持第 26 篇假设，并使用第 44 篇中的单向保持。即若 $i<j$，在共同固定的高度 $\alpha$ 上有

$$
J_i(J_j\restriction V_\alpha)=J_j\restriction V_\alpha.
$$

在 $V_\theta$ 中对有界截段作这个计算。可任取足够高的共同固定高度 $\alpha<\theta$。给定起点 $a_0<\theta$，递归取 $a_{n+1}=\sup_{i\in I}J_i(a_n)+1$，由 $\theta$ 正则得 $\alpha=\sup_n a_n<\theta$，由各图保持可数上确界得所有 $J_i(\alpha)=\alpha$。可先取 $a_0>\sup I$。此处不需要 $\alpha$ 也封闭。

**定理。** 所有 $S,T\subseteq I$ 都有

$$
\boxed{M_S\cap M_T=M_{S\cup T}.}
$$

若 $S\cap T=\varnothing$，还成立

$$
g^S g^T=g^Tg^S=g^{S\cup T},\qquad
g^S(M_T\cap V_\alpha)=M_{S\cup T}\cap V_\alpha
$$

对每个上述共同固定的 $\alpha$。第二式左边是对集合取像，不能改成逐点像。

## 28.1　把两个极限换成一个极限

先设 $S,T$ 不交，固定 $\alpha$。记 $M_{A,\alpha}=M_A\cap V_\alpha$。对任何 $A\subseteq I$，有限阶段图 $g^A_F$ 固定 $\alpha$。因此在 $V_\alpha$ 上取同一有向极限所得的模型正是 $M_{A,\alpha}$。图及其计算记录都是 $V_\theta$ 中的集合。

把构造 $M_{T,\alpha}$ 的整个有向系统沿 $g^S$ 搬到 $M_S$。其每个阶段都是 $M_{S,\alpha}$。因为 $T$ 的序型至多为 $\omega$，且其中每个位置都被 $g^S$ 固定，故下标集 $T$ 及它的有限子集保持原样。内部系统的目标

$$
N=g^S(M_{T,\alpha})
$$

是传递集合。写 $q_G=g^S(g_G^T\restriction V_\alpha)$，它把阶段 $G$ 的 $M_{S,\alpha}$ 送到 $N$。这些图在外部的值域之并仍等于 $N$，因为这是关于具体集合的有界等式。

记 $F_n=S\cap i_n,\ G_n=T\cap i_n$，并设

$$
e_n=q_{G_n}\circ(g_{F_n}^S\restriction V_\alpha).
$$

从第 $n$ 阶段到下一阶段，若 $i_n$ 不在 $S\cup T$，这张图不变。若 $i_n\in S$，直接有 $e_{n+1}J_{i_n}=e_n$。若 $i_n\in T$，令 $j=J_{i_n}\restriction V_\alpha$。由于 $F_n$ 中每一项早于 $i_n$，单向保持给出 $J_{F_n}(j)=j$，故

$$
g^S(j)=g^S_{F_n}(j).
$$

由搬运后的过渡公式 $q_{G_n}=q_{G_{n+1}}\circ g^S(j)$，再次得 $e_{n+1}J_{i_n}=e_n$。

还须验证这些对角阶段覆盖 $N$。任取 $y\in N$，选 $m$ 及 $x\in M_{S,\alpha}$ 使 $y=q_{G_m}(x)$。再取 $n\ge m$ 使 $x=g^S_{F_n}(z)$。记 $v=J_{G_n\setminus G_m}\restriction V_\alpha$。把 $x$ 搬到阶段 $G_n$ 时有

$$
g^S(v)(x)=g^S_{F_n}\big(J_{F_n}(v)(z)\big).
$$

所以 $y$ 已在 $e_n$ 的值域内。这里没有假定 $J_{F_n}$ 固定 $v$，因为后者可能包含更早的下标。

于是 $(e_n)$ 正是 $S\cup T$ 对应的共尾阶段系统的极限图，目标已传递，故由传递坍缩的唯一性

$$
N=M_{S\cup T,\alpha},\qquad
e_0=g^{S\cup T}\restriction V_\alpha.
$$

而 $e_0=g^S(g^T|V_\alpha)\circ(g^S|V_\alpha)$，逐点等于 $g^S\circ g^T$。交换 $S,T$ 同理。取无界多个 $\alpha$ 得所求复合等式。此结论也说明 $M_{S\cup T}\subseteq M_S\cap M_T$。

## 28.2　把两个来源的同一个集合拼回来

仍设 $S,T$ 不交。对 $n<\omega$ 记

$$
s_n=g^{S\setminus F_n},\qquad t_n=g^{T\setminus G_n},
\qquad u_n=g^{(S\setminus F_n)\cup(T\setminus G_n)} .
$$

删去有限项后目标模型不变，空阶段图就是原来对应有限阶段的图。上节给出 $s_nt_n=t_ns_n=u_n$。

按秩归纳证明若 $x\in M_S\cap M_T$，则 $x\in M_{S\cup T}$。取共同固定的 $\alpha$ 使 $x\in V_\alpha$。可取 $N<\omega$，对所有 $n\ge N$ 都有

$$
x=s_n(a_n)=t_n(b_n),\qquad a_n,b_n\in V_\alpha .
$$

这些原像唯一，故都可按定义取得。令

$$
c_n=\{z\in V_\alpha:u_n(z)\in x\}
=\{z\in V_\alpha:t_n(z)\in a_n\}
=\{z\in V_\alpha:s_n(z)\in b_n\}.
$$

若 $i_n\in S$，则 $a_{n+1}=J_{i_n}(a_n)$，而 $t_n=t_{n+1}$。此时 $t_n|V_\alpha$ 是从一列严格更晚的限制图作极限得到的。各张限制图及它们的下标均由 $J_{i_n}$ 固定，整列至多可数，亦被固定。因而 $J_{i_n}$ 固定 $t_n|V_\alpha$。由 $c_n$ 的第二个表示得

$$
c_{n+1}=J_{i_n}(c_n).
$$

若 $i_n\in T$，用第三个表示同理。其余位置 $c_n$ 不变。因此 $y=u_N(c_N)$ 对每个 $n\ge N$ 均等于 $u_n(c_n)$。

由定义 $y\subseteq V_\alpha$，且对每个 $z\in M_{S\cup T,\alpha}$，取足够晚的阶段表示 $z=u_n(w)$ 后，有 $z\in y\iff z\in x$。由于两个模型传递，$x$ 的所有元素均在它们的交内。由秩归纳假设，这些元素已经在 $M_{S\cup T,\alpha}$ 中。$y$ 的元素也都在其中。故 $x=y$。

## 28.3　一般情形

置 $B=S\cap T$。在第 2 节的不交情形取 $S\setminus B$ 和 $T\setminus B$，并截到 $V_\alpha$。把此集合交等式沿 $g^B$ 搬运，用第 1 节的集合像等式，得到

$$
M_{S,\alpha}\cap M_{T,\alpha}=M_{S\cup T,\alpha}.
$$

令 $\alpha$ 在 $\theta$ 下无界变化即可。

特别地，$M_T\subseteq M_S$ 当且仅当 $S\setminus T$ 有限。这些模型构成一份按有限差取商的反向偏序，并且每个二元并在模型侧都确实变成集合交。没有得出任意可数交的公式。也尚未把此定理扩到任意序型的下标集。上面用到每步以前只有有限项，以及固定每个位置能推出固定整列。
