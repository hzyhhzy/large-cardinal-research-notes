# 82　从首次移动起，标准测度、标准秩和取样测度全部离开值域

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[81](81-a-two-sided-orbit-and-an-unrealizable-limit.zh-CN.md) 证明了 $e(N)\ne M$。这里排除任何其他原像，且给出精确的秩分界。无需把内部图的临界点预先选得超过各层的厚度。

## 一　第一张被移动的标准测度不可能是任何像

沿用 p、q、$t=q|V_a$、$e=p\circ q$，其中 $q=p(t)$、$q(a)=a$。记

$$
                  s_n=s_n^R,\quad D_n=D_n^R,\qquad
                  k=\min\{n:q(s_n)>s_n\}.
$$

本篇的 $s_n,D_n$ 先取低处 a 的标准列。由 81 第四节，k 有限，$k\ge1$，并且恰好 k 以前的位置被固定。因 $s_n\in V_\sigma$，这些位置都在复合图的定义域内。

记 $D=D_{k-1}$。有

$$
       F_t\in D,\qquad X\in D\iff q(X)\in D\quad(X\subseteq a).
\tag{1}
$$

首式因为 $s_{k-1}$ 被 $q=p(t)$ 固定，第二式因为 X 与 $q(X)$ 在 $F_t$ 上一致。若 $D=q(E)$，则 E 由 (1) 必等于 D。可是 $q(D)\ne D$，因为 q 移动 $\rho_a(D)=s_k$。故

$$
                           D\notin\operatorname{ran}q.
\tag{2}
$$

对任一 $n\ge k-1$，由 a 和 $D_n$ 可读出此前每张标准测度，见 [早期稿 25 第三、四节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。具体说，从商中位置 $\beta<s_{n+1}$ 的代表函数可得种子 $\beta$ 的测度，与代表的选取无关。从 a 起反复取秩即可。若 $D_n\in\operatorname{ran}q$，由 a 固定及值域对唯一定义的封闭性，就有 $D\in\operatorname{ran}q$。因此

$$
                     D_n\in\operatorname{ran}q
                             \quad\Longleftrightarrow\quad n<k-1.
\tag{3}
$$

正向已证，反向由 q 固定全部相应秩和[早期稿 63 第三节](../../2026-12-25/main/63-countable-test.zh-CN.md) 得出。

## 二　任一薄层的像都藏不下这张测度

称 B 小，若有 $\xi<a$ 使 B 为 $V_\xi$ 的子集的满射像。设 $B$ 是 a 上超滤构成的小集，且 $D\notin B$。则存在 $X\in D$ 使

$$
                            (\forall E\in B)\quad X\notin E .
\tag{4}
$$

这里没有直接同时选取分离集。具体地，取小域 $I\subseteq V_\xi$ 及满射 $i\mapsto E_i$。对每个 i 有非空的 $C_i=D\setminus E_i$。把“存在能命中全部 $C_i$ 的小集合”沿 p 搬运。在目标处用 $\{p(Y):Y\in\bigcup_i C_i\}$，其下标秩小于 d，且 $p(I)=I$、各 i 固定。拉回即得一个小集 T，满足 $T\subseteq D$ 且对每个 i 有 $T\cap C_i\ne\varnothing$。因为 D 由 p 在 $s_{k-1}$ 处导出，它对这种小集取交封闭，故 $X=\bigcap T\in D$，得到 (4)。若 B 为空直接取 $X=a$。以上计算只需在 $V_{\sigma+\omega\cdot2}$ 中使用 a 上超滤、低处各表和 p 的相应有界输入。

由 (1)、(4) 得

$$
              B\text{ 小且 }D\notin B\quad\Longrightarrow\quad
                                    D\notin q(B).
\tag{5}
$$

否则沿 q 搬运 (4)，整个 $q(B)$ 的成员都不含 $q(X)$，却有 $q(X)\in D$。

## 三　整个移动尾段的秩均无原像

若 $q(\beta)=s_k$，必有 $\beta<s_k$。令 B 是 a 完备超滤中秩恰为 $\beta$ 的那一层。它小，见早期稿 25 第一节。显然 $D\notin B$，而 $D\in q(B)$，违背 (5)。

更一般地，设 $n>k$ 且 $q(\beta)=s_n$。仍取 $\beta$ 那一层 B。于是 $D_{n-1}\in q(B)$。定义一个函数 g，给定层中的超滤 E，按第一节的读取方法从 E 和 a 起，计算第 $k-1$ 处的测度。若某步失效或结果不是 a 上的超滤，则填一张指定的主超滤。这个函数在 a 上的定义只用 a 及两个自然数，故其在 q 后的读取规则相同。于是 $D\in q(g[B])$。

此时 $g[B]$ 可能本来就含 D。须先删去这个例外，不可立刻使用 (5)。令

$$
                 B'=\{E\in B:g(E)\ne D\}.
$$

因为 $D_{n-1}\in q(B)$，且它在同一规则下读出的是 $D\ne q(D)$，所以 $D_{n-1}\in q(B')$。于是 $D\in q(g[B'])$，但 $g[B']$ 小且不含 D，仍与 (5) 冲突。结论为

$$
                       s_n\in\operatorname{ran}q
                           \quad\Longleftrightarrow\quad n<k .
\tag{6}
$$

## 四　入射图的精确界线

沿 p 使用单射性。目标处的第 n 个标准测度和标准秩分别是 $p(D_n),p(s_n)$。因相应的固定原像都在 $V_{\sigma+\omega\cdot2}$ 内，(3)、(6) 给出

$$
 \begin{aligned}
   p(D_n)\in\operatorname{ran}e &\iff n<k-1,\\
   p(s_n)\in\operatorname{ran}e &\iff n<k.
 \end{aligned}
$$

N 和 a 按 81 第一节的平均式可读出全部 $D_n$。因此 $N\notin\operatorname{ran}q$，进而

$$
                            \boxed{\,M\notin\operatorname{ran}e\,}.
$$

同样排除从某个值域对象和其他已在值域中的参数唯一读出任一所漏测度。由 80 可以使 k 事先超过任意给定的自然数。于是每张入射图都在有限处失去整条标准列的后段，而任意预定的有限段又可由同一准备后的整族图同时命中。
