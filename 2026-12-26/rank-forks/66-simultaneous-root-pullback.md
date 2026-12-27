# 66　同时指定任意着色的平方根拉回

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这条引理不依赖 58 的表。给出直接的原像论证，特别说明为什么把相关图族的秩再计一遍不会自动获得额外结论。

## 1　取原像并约束全部值

设 $p$ 是一张充分高的秩段初等自图，临界点 $u$。设 $p$ 固定 $\rho,\sigma,X$，其中 $u<\rho<\sigma$，$X\in V_\sigma$。在 $\rho$ 与 $\sigma$ 之间以及在 $p$ 的域上端均留足满足关系和图编码余量。给定任意

$$
                  F:X\longrightarrow V_\sigma,\qquad
                  p(F(x))=F(x)\quad(x\in X),
$$

要求 $F\in V_\sigma$，不要求 $p(F)=F$。还可以给定一个任意参数 $A\in V_\sigma$，一个被 $p$ 固定的 $P\in V_\sigma$，及任意 $\eta<u$。

存在一张初等自图 $q:V_\sigma\to V_\sigma$，满足

$$
\begin{gathered}
      \eta<v=\operatorname{crit}q<u,\qquad q(v)=u,\qquad
        q(\rho,X,P)=(\rho,X,P),\\
      q(q|V_\rho)=p|V_\rho,\qquad A\in\operatorname{ran}q,\\
      q(H)=F,\qquad H(x)=F(q(x)),\qquad
                 q(H(x))=H(x)\quad(x\in X)
\end{gathered}                                                       \tag{1}
$$

其中 $H:X\to V_\sigma$。

证明是把右上目标换成 $p(u),p(p|V_\rho),p(A),p(F)$，此时 $p|V_\sigma$ 本身及 $H=F$ 就是见证。平方关系用 $\rho$ 固定。沿 $p$ 拉回即得 (1)。可以同时携带有限多张表和参数。

若 $F:X\to u$，就有

$$
                            F[q[X]]\subseteq v.                   \tag{2}
$$

这里 $q$ 不能固定 $[v,u)$ 中的序数，因 $q(v)=u$。给定任意映射 $f:X\to V_u$，同理可得 $f[q[X]]\subseteq V_v$，只需对秩应用同一理由。

## 2　与饱和性的关系

设 $\rho$ 是固定的正则不可数基数且高于 $u$，取 $X=\rho$。$q[\rho]$ 包含某个 club 与 $\operatorname{Cof}(\omega)$ 的交。用 $\rho$ 中对 $q$ 闭合的极限点，在可数共尾处 $q$ 连续，便有这些点被固定。因此对每个 $F:\rho\to u$，存在 $v<u$ 使 $F$ 在某个 club 与 $\operatorname{Cof}(\omega)$ 的交上值均低于 $v$。将 $\omega$ 换成给定的任意小于 $u$ 的不可数正则共尾数也成立，在 (1) 中预先让 $v$ 大于该共尾数即可。

特别，相应的 club 滤子不能有 $u$ 个互不相交的正集。也可以直接用 $p$ 在 $\mathcal P(\rho)$ 上以 $p[\rho]$ 为种子导出的正规细超滤来理解这个限制，参见 [Goldberg, *Measurable cardinals and choiceless axioms*, Corollary 3.9](https://arxiv.org/pdf/2106.05916#page=15)。本篇额外保留了平方根及参数在值域内的要求。没有从这个限制推出全体正则共尾数上的统一界。

## 3　一项图秩的核对

固定低部参数 $\rho,\sigma,X$ 等，取 $a<\rho$ 及 $G\in V_\sigma$ 为域 $X$ 的函数作点。若某个 $q$ 如第 1 节，使 $q(G)=F$ 且逐点固定 $G$ 的值，取有向边

$$
                (a,G)\longrightarrow(q(a),F),\qquad a=\operatorname{crit}q.
$$

附加 $q$ 固定 $\rho,X$ 等常元。沿第一坐标递归取通常的前驱秩 $R$，有 $R(a,G)\le a$。若 $p$ 的域足够高且固定全部定义参数，第 1 节的 $F$ 总有 $R(u,F)=u$。否则 $p$ 固定这个较低的秩，却把它送到严格后继点 $(p(u),p(F))$ 的秩。这里需要 $p(u)<\rho$，由 $p(\rho)=\rho$ 保证。

这也给出共尾多 $v<u$ 可作前驱，但与第 1 节相同。尤其不能要求每一条边的见证 $q$ 都保持整张 $R$。若在原图中另给 $R$ 留出秩空间，并把它作为一个 $P$ 让某次 $q$ 固定，确实能使所取原图前驱也有满秩。改用只保留这些边的新图后，其秩已经换了。没有同时得到无穷下降。
