# 82　把可重启吸收压到较低的单个测度

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

假设[第 81 篇](81-returning-rows.zh-CN.md)的 $W(\Lambda)$。以下不假设这个条件相容。这里提取的推论与“把原封不动的重启族要求成一个正规超滤”有区别，降下来的行失去了吸收等式。

## 82.1　每行给出一个低处正规测度

取共同临界点 $\kappa$、目标 $T$、各图 $j_i$ 和并图 $J$。定义

$$
U=\{B\subseteq\kappa:\kappa\in J(B)\}.
$$

由 $J:V_{\kappa+1}\to V_{\Lambda+1}$ 初等可知，$U$ 是 $\kappa$ 上含所有闭无界集的正规超滤。这里的正规性包含对角交封闭。若 $B_\xi\in U$ 对所有 $\xi<\kappa$ 成立，把整列按 $\kappa$ 上二元关系编码，施加 $J$ 后在 $\kappa$ 处检查即可。不需选择任何一列图。

对任意 $B\subseteq\kappa$，有

$$
B\in U\Rightarrow T\subseteq J(B),\qquad B\notin U\Rightarrow T\cap J(B)=\varnothing.
\tag{1}
$$

事实上对 $i<m$ 在 $T$ 中，由 $j_i(j_m(B))=j_m(B)$ 及 $j_i(\kappa)=i$，有

$$
\kappa\in j_m(B)\iff i\in j_m(B).
$$

再用截段相容即得。

## 82.2　任意大集内必有相应的一条边

固定 $P\subseteq V_\kappa$。令

$$
E_\xi=\{m<\kappa:\ \exists t:(V_\kappa,\in,P)\to(V_\kappa,\in,P)
\text{ 初等},\quad\operatorname{crit}(t)=\xi,\quad t(\xi)=m\}.
$$

若 $B\in U$，则有 $\xi,m\in B$ 且 $m\in E_\xi$。由 (1) 在 $T$ 内以 $J(P)$ 作一次新挑战，即在 $J(B)$ 内得到所需一条边。这个存在性是一条 $V_{\Lambda+1}$ 公式，沿 $J$ 拉回即得。初等性可用作用在低一层集合结构上的满足关系表示。

于是

$$
G_P=\{\xi<\kappa:E_\xi\in U\}\in U.
$$

若否，取其补集 $D\in U$。令 $B$ 为 $D$ 与下列各集合的对角交之交，在 $\xi\in D$ 时取 $\kappa\setminus E_\xi$，其余取 $\kappa$。则 $B\in U$，却没有两点形成所需的边。

## 82.3　不必把局部见证同时选出来

对 $\xi\in G_P$，由 $\kappa\in J(E_\xi)$ 取一张图

$$
p:(V_\Lambda,\in,J(P))\to(V_\Lambda,\in,J(P)),
\qquad\operatorname{crit}(p)=\xi,\quad p(\xi)=\kappa.
$$

令 $F=p\restriction V_{\xi+1}$。于是

$$
F:V_{\xi+1}\to V_{\kappa+1}\text{ 初等},\qquad F(P\cap V_\xi)=P .
$$

最后一个等式用 $J(P)\cap V_\kappa=P$。把 $F$ 编成 $V_\kappa$ 上的谓词，记录 $X\in V_{\xi+1}$、$y\in V_\kappa$ 满足 $y\in F(X)$ 的所有对。令 $A_F$ 为所有 $m<\kappa$，使得有初等自图 $t$ 保持 $P$，且

$$
\operatorname{crit}(t)=\xi,\qquad t(\xi)=m,\qquad
\forall X\in V_{\xi+1}\quad t(X)=F(X)\cap V_m.
$$

则

$$
\boxed{A_F\in U.}
$$

证明只需检查 $\kappa\in J(A_F)$。升到顶端后，$J$ 固定每个 $X\in V_{\xi+1}$，且 $J(F)$ 的对应谓词按 $V_\kappa$ 截下恰好是 $F$ 的谓词。原有的 $p$ 正好作这一检查的见证。

综上，对于任何 $P$，有 $U$ 测度一的 $\xi$ 使得存在 $F$，且有 $U$ 测度一的 $m$ 分别存在实现其截段的自图。两个“测度一”的位置均有用。没有要求从跨越全部 $P$ 的见证族里选一个函数。甚至对固定的 $P,\xi$，不同 $m$ 处的局部全自图也不必预先选为序列。

## 82.4　缺失的等式

若 $m<n$ 均在 $A_F$ 内，相应的 $t_m,t_n$ 具有

$$
t_m(X)=t_n(X)\cap V_m,
$$

但这不保证 $t_m(t_n(X))=t_n(X)$，也不保证 $t_m(n)=n$。所以这里没有把 $W(\Lambda)$ 自动降成 $W(\kappa)$。尤其，对 $\xi\in F(B)$，这里没有得到 $F(B)\in U$。

后一项不从单纯截段关系形式地推出。设恰有两张同临界点 $\xi$ 的自图 $s,t$ 在 $\xi$ 上诱导不同正规测度。令 $m=s(\xi)$，则 $s\circ t$ 也以 $\xi$ 为临界点，把它送到大于 $m$ 处。对 $X\subseteq V_\xi$ 有

$$
(s\circ t)(X)\cap V_m=s(X),
$$

因为 $t(X)\cap V_\xi=X$。但对 $B\subseteq\xi$，$\xi\in(s\circ t)(B)$ 测到的是 $s$ 的正规测度，$m\in(s\circ t)(B)$ 测到的是 $t$ 的正规测度。两者不必相同。这个计算是条件例子，没有声称已构造出所假设的两张全自图。
