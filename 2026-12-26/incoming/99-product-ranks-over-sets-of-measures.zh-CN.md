# 99　超滤本身进入样本后仍能用一个序数检验移动

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[89 第一节](89-internal-local-ultrafilters-and-simultaneous-reflection.zh-CN.md) 处理由有限个序数配成的样本。这里允许一个样本附带若干局部测度，且这些局部测度本身还可带前一层的测度。困难在于样本空间不必能良序。以下是[旧稿 93](../../2026-12-25/main/93-product-rank.zh-CN.md) 的推广。

## 一　用一个序数检测每个样本的移动

在封闭的 $V_d$ 中设 S 为集合，$\ell:S\to\lambda$ 为函数，$\lambda<d$。考虑固定 $S,\ell,\lambda$ 的初等自图 r。假定对这样的图有

$$
                 s\in S,\quad r(s)\ne s
                      \quad\Longrightarrow\quad r(\ell(s))>\ell(s).
\tag{1}
$$

也可只对所需的部分自图作这个假定。并不要求 $\ell$ 在 S 上单射。

令 $S_i=\{s\in S:\ell(s)<i\}$。递归定义

$$
    P_i=\{f:\operatorname{dom}f=S_i,\
                   f(s)<\theta_{\ell(s)}\text{ 为序数，对所有 }s\in S_i\},
       \qquad \theta_i=\Theta(P_i).
$$

取 $i\le\lambda$，其中 $\Theta$ 为不能成为给定集合之子集的满射像的最小序数。对 S 上的超滤 B，若 $P_\lambda/B$ 逐点比较所得商为良序，记序型为 $R_\ell(B)$。

**引理。** 对上述 r 有

$$
        r(B)\ne B\quad\Longrightarrow\quad
              R_\ell(B)<R_\ell(r(B))=r(R_\ell(B)).
\tag{2}
$$

若 r 移动 B，则 $T=\{s\in S:r(s)\ne s\}\in r(B)$。否则 $X$ 与 $r(X)$ 在 $r(B)$ 下对所有 $X\subseteq S$ 等值，便会有 $r(B)=B$。

对 $s\in T$ 令 $i=\ell(s)$。由 (1)，$s\in r(S_i)$，可取

$$
             A_s=\{r(g)(s):g\in P_i\},\qquad
             h(s)=\operatorname{otp}(A_s)<\theta_i.
$$

对任意 $f\in P_\lambda$，有 $r(f)(s)=r(f\restriction S_i)(s)\in A_s$。令

$$
                     f'(s)=\operatorname{otp}(A_s\cap r(f)(s)).
$$

在 T 外将 $h,f'$ 都填零。于是 $f',h\in P_\lambda$。逐点比较即知 $[f]_B\mapsto[f']_{r(B)}$ 为保序单射，且所有像严格低于 $[h]_{r(B)}$。这就证明 (2)。整个计算从不同时选择不同样本的编码。

若 B 由实际初等图 p 在 $s_*\in p(S)$ 处给出，所需良序性自动成立，因 $[f]_B\mapsto p(f)(s_*)$ 保序。这样构造的 B 不要求其所在的整个样本空间可良序。

## 二　递归的样本空间

对序数 $x,y<d$ 同时定义空间 $S_n(x,y)$、序数标签 $\ell_n$ 及其中允许的测度族 $\mathscr G_n(x,y)$。下标 x、y 在记号允许时省去。

* $S_0(x,y)=x\times y$。$\ell_0$ 用序数规范配对编号。
* $\mathscr G_n(x,y)$ 是 $S_n(x,y)$ 上使第一节的商为良序的全部超滤，记其秩为 $R_n$。
* $S_{n+1}(x,y)$ 由所有 $(z,w,B_0,\ldots,B_n)$ 组成，其中 $z<x,w<y$，且 $B_j\in\mathscr G_j(z,w)$。取 $\ell_{n+1}$ 为有限序数列

$$
                           (z,w,R_0(B_0),\ldots,R_n(B_n))
$$

的规范序数编号。每次可取上界为所有实际编号后继的上确界。有限序数列可按最大项、长度和字典序良序，取每项的前驱序型。

若 r 固定 x 和 y，必固定所有这些定义。对任意 $s\in S_n(x,y)$，若 r 移动前两个序数之一，则移动其标签。若二者都固定而 r 移动某一附带的测度，则由上一层的 (2) 仍移动其标签。归纳得各层均满足 (1)。所以对任何一张允许的测度，固定它的秩就足以固定整张测度。

特别地，在[98](98-every-internal-limit-also-has-the-two-club-filters.zh-CN.md) 的 q 下，对 $x=c,y=k$ 的任意固定 n 和任意 $H\in\mathscr G_n(c,k)$，每张充分晚的 $q_j$ 都固定 H。因为 c、k 及该秩最终都固定。这是逐张结果，尚未说对可数多个 n 存在共同的 j。
