# 134　分层的可构造参数与一次严格商长增长

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

在 $T_{\rm ord}$ 内，假设 $X=\mathcal P(\delta)$ 有 $\Theta(X)$。本篇给[第 103 篇](../main/103-inner-powers.zh-CN.md)的内模型用法加上**局部截段**。即使对每个 $\alpha$ 给定的所有序数子集没有共同的 $\Theta$ 界，也可以把[第 93 篇](../main/93-product-rank.zh-CN.md)的每一步改成两个可构造参数间严格增长。比较所需的所有附加数据只是一组序数子集。最后指出向固定参数推广的精确障碍。

## 一　有共同界的局部乘积

对于 $\xi$，记 $H(\xi)$ 为 $\xi\times\Theta(X)$ 的 Hartogs 数。由第 103 篇，凡能由 $\xi\times X$ 的子集满射的集合，所有预良序长度严格小于 $H(\xi)$。

递归选严格递增的宽度 $\theta_i$。当已有 $j<i$ 的宽度时，称参数 $B$ 适用于 $i$，若

$$
B=\langle B_j:j<i\rangle,\qquad B_j\subseteq\omega\times\theta_j .
$$

所有这种 $B$ 都可编码进同一个序数的子集，故构成集合。记

$$
N_i(B)=L\big(\operatorname{tc}(\{X,i,\theta\restriction i,B\})\big).
$$

其底集由某个 $\sigma_i\times X$ 覆盖，$\sigma_i$ 可由 $i,\delta,\theta\restriction i$ 统一给出，和具体 $B$ 无关。只需用序数元组及 $X$ 中的一个参数记录底集和各成员。由第 103 篇，这个内类满足完整 ZF。

记 $Q_i(B)$ 为 $N_i(B)$ 内的乘积 $\prod_{j<i}\theta_j$。由第 103 篇的统一凝聚界，有只依赖 $i,\delta,\theta\restriction i$ 的 $\tau_i$，使每个 $Q_i(B)$ 均由 $\tau_i\times X$ 的子集满射。具体地，将 $i\times\sup_{j<i}\theta_j$ 置于底集上方一个固定的构造层，所有属于 $N_i(B)$ 的子集都在统一有界的一层出现。该层自身有上述覆盖。取 $\theta_i$ 严格超过 $H(\tau_i)$、$\delta$、$i$ 及此前各项的上确界。这里每一步可指定取满足所列覆盖条件的最小 $\tau_i$，再取最小可行宽度，故全表可统一递归。

定义

$$
P_i(B)=\{f\in Q_i(B):\forall j<i\quad
f\restriction j\in Q_j(B\restriction j)\}.
$$

于是 $f\in P_i(B)$ 自动给出 $f\restriction j\in P_j(B\restriction j)$。定义用的是外部的分离。该集合仍有相同形式的覆盖。对任意 $i$ 上超滤 $D$，若此乘积模 $D$ 为良序，记

$$
R_B(D)=\operatorname{otp}(P_i(B)/D)<H(\tau_i)<\theta_i .
$$

此处 $D$ 未必属于任何给定的内模型。

## 二　一次严格增加

设 $a$ 为给定序数。取能正确作用于全部相关集合及运算的初等自图 $v$，固定 $a,\delta$ 和 $\theta\restriction(a+1)$，保持适用参数、乘积、截段、比较集和求值关系的表。设 $D$ 是 $a$ 上超滤，

$$
E=v(D)\ne D.
$$

设全乘积 $\prod_{j<a}\theta_j$ 在两者下的比较都是良序。只要求所使用的局部乘积均良序也够。以下对每个适用于 $a$ 的 $B$，构造适用于 $a$ 的 $B'$，使

$$
R_B(D)<R_{B'}(E).
\tag{1}
$$

令 $S=\{i<a:v(i)>i\}$。因 $D\ne E$，有 $S\in E$。对 $i\in S$ 取

$$
C_i=\{v(g)(i):g\in P_i(B\restriction i)\},\qquad
\ell(i)=\operatorname{otp}(C_i).
$$

由各乘积的共同覆盖界，$C_i\subseteq\theta_i$ 且 $\ell(i)<H(\tau_i)<\theta_i$。对 $i\notin S$ 置 $C_i=\varnothing,\ell(i)=0$。把 $B'_i$ 的第零行置为 $C_i$，其余各行复制 $v(B)_i$ 的全部行。也可以用更多行同时装入 $B_i$，以保证旧参数也在新参数中。

给定 $f\in P_a(B)$，令

$$
F_f(i)=\operatorname{otp}(C_i\cap v(f)(i)).
$$

当 $i\in S$，

$$
v(f)(i)=v(f\restriction i)(i)\in C_i,
$$

故 $F_f(i)<\ell(i)$。在其他点上 $F_f(i)=0$。对任意 $j\le a$，$N_j(B'\restriction j)$ 包含 $v(B)\restriction j$ 及所有 $C_i$ 的前 $j$ 项这一整列，因而包含 $N_j(v(B)\restriction j)$ 的所有成员。特别有

$$
v(f)\restriction j\in N_j(B'\restriction j).
$$

该内模型可据此前 $j$ 项计算 $\ell\restriction j,F_f\restriction j$，序型在传递内模型和外面一致。所以 $F_f,\ell\in P_a(B')$。这正是必须限制所有前缀的原因。若只要求 $f$ 自身属于 $N_a(B)$，较低的 $C_i$ 就未必收进了 $v(f)(i)$。

和第 93 篇一样，在 $S$ 上，

$$
 F_f(i)<F_g(i)\iff i\in v(\{j<a:f(j)<g(j)\}).
$$

等号同理。因此 $[f]_D\mapsto[F_f]_E$ 严格保序，且像严格低于 $[\ell]_E$。得 (1)。

## 三　精确的缺口

记

$$
s_a(D)=\sup_B R_B(D).
$$

本篇证明 $s_a(D)\le H(\tau_a)<\theta_a$，还证明 $E=v(D)\ne D$ 时 $s_a(D)\le s_a(E)$。若 $D$ 处的上确界能由某个单一的参数达到，就有严格不等式。可以让新的参数同时装入任意有限多个旧参数，甚至预先给出的一列可数多个旧参数。这里不需要选择公理，但必须已经有那一列参数。

即使对每个参数都得到严格增长，取全体参数的上确界仍可能丢失严格性。并且，扩大到包括 $v(B)$ 和全部 $C_i$ 的新参数后，新的乘积会有别的函数，新的比较集再次依赖它们。若把整个 $a$ 段任意附加参数都放进每一处的小内模型，则覆盖界会依赖 $\theta$ 的整个 $a$ 段，无法在计算 $\theta_i$ 时使用。因而本篇尚未得到[第 94 篇](../main/94-ordinal-tests.zh-CN.md)所需的全局严格统计量。

一个具体的充分条件是可以为每个参与测试的 $D$ 选定一个参数 $B_D$，在 $E=v(D)\ne D$ 时，对每个 $j\le a$ 都有

$$
v(B_D)\restriction j,\quad\langle C_i(B_D,v):i<j\rangle
\quad\text{属于 } N_j(B_E\restriction j),
$$

并且 $D\mapsto R_{B_D}(D)$ 这一数值受到 $v$ 正确保留。此时第二节可直接令目标参数为 $B_E$。只需要数值的传递，实际参数未必要满足 $v(B_D)=B_E$。这个充分条件也未获证明。
