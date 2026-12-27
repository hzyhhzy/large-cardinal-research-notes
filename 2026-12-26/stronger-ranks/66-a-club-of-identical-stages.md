# 66　同步共尾判断后，同一个临界点可以在闭无界多阶段出现

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇改变 [65](65-synchronized-critical-point-tables.md) 的递归。表的第 $\eta$ 项允许在更高的平稳多层上取见证，并要求那些模型对前 $\eta$ 项计算正确。结果是在闭无界多的阶段整项值相同。标记是否无界和标记是否含闭无界集，仍有一层差异。

## 一　定义

在 65 的环境 $M$ 里，仍令 $K^M=\Theta^M(X)$。对一张取值为 $d$ 的子集、长度为非零极限 $\tau$ 的表 $u$，写

$$
              U(u)=\{c<d:\{\xi<\tau:c\in u(\xi)\}
                                  \text{ 在 }\tau\text{ 无界}\}.
$$

新表 $w^M$ 的长度是 $K^M$。在 $0$ 和后继下标取空值。在非零极限 $\eta<K^M$ 上，令 $c\in w^M(\eta)$ 当且仅当下述 $\alpha>\eta$ 的集合在 $K^M$ 平稳。

在 $\alpha$ 处有 65 第一节第 1、2 项的模型 $N=N_C$ 和共同临界点为 $c$ 的图族。另要求

$$
                    w^N\restriction\eta=w^M\restriction\eta,
                    \qquad U(w^N)=U(w^M\restriction\eta).
                                                               \tag{1}
$$

见证模型中的 $K^N=\alpha$ 取非零极限。以上递归合法，同 65 第一节先对各个子模型按成员关系递归，再在本层按 $\eta$ 递归。即使左侧 $U(w^N)$ 用了整张子模型表，对本层也只用到严格低于 $\eta$ 的资料。

## 二　一张最终只依赖低段无界颜色的表

在 $W'$ 记 $w=w^{W'}$，$U=U(w)$。存在函数

$$
                      f:\mathcal P(d)\longrightarrow\mathcal P(d)
$$

使得对充分大的每个极限 $\eta<K$，

$$
                        w(\eta)=f(U(w\restriction\eta)).
                                                               \tag{2}
$$

证明是在 (1) 中用一个自由输入 $V\subseteq d$ 代替 $U(w\restriction\eta)$，不改左半的前段同步。所得可用颜色集记为 $f_\eta(V)$。对固定 $V$，这些集合随 $\eta$ 增大递减。因此每对 $V,c$ 最多有一次失去资格。所有首次失去资格的下标有共同上界，因为 $\mathcal P(d)\times d$ 可在 $X$ 编码，而 $K$ 没有以 $X$ 的子集为域的共尾函数。取最后值为 $f(V)$ 即得。

同时，在 $K$ 的一个闭无界集上 $U(w\restriction\eta)=U$。对每个出现无界次的颜色取出现集的聚点，对其余颜色一次越过各自最后可能出现的共同界，再相交即可。故

$$
                    B=f(U)
$$

在一个闭无界集上等于 $w(\eta)$。特别地，对每个 $c<d$，集合 $\{\eta:c\in w(\eta)\}$ 要么含闭无界集，要么非平稳。

## 三　真模型给出的颜色都落入同一闭无界值

在外部看 [63](63-full-transitive-model-towers.md) 的 $N_D$。按 $\iota_0:N_D\prec W'$ 的初等性，

$$
              w^{N_D}=w\restriction\sigma,\qquad U(w^{N_D})=U .
$$

第二项因为无界颜色集是 $d$ 的子集。设 $c$ 为用 10 保持 $Z$ 及任意额外输入所取得的共同临界点。按 65 第二节，$N_D$ 在 $\sigma$ 处给出所需图族。对每个非零极限 $\eta<\sigma$ 在第二节的检验中取 $V=U$，见证秩集含 $\sigma$。参数 $\eta,U$ 都在 $T_d$，所以 [61 第二节](61-stationary-branching-and-avoidance.md) 证明该集平稳。故 $c\in f_\eta(U)$。

这些 $\eta$ 已足够，因第二节中全体首次失去资格的一个共同界可以在 $W'$ 内由 $d,Z$ 唯一定义，从而属于 $T_d\cap K=\sigma$。于是 $c\in B$。特别地 $B$ 在 $d$ 中平稳。

## 四　一个严格的差异

有

$$
                          \min U<\min B .
$$

由第二节 $B\subseteq U$，而 $B\ne\varnothing$。若 $c\in B$，取第二节稳定以后以 $V=U$ 作出的任一见证。它的模型 $N$ 里 $U=U(w^N)$ 由 $d,Z$ 定义，故见证图全都固定 $U$ 及其最小元。因首跳在 $d$ 无界，得 $\min U<c$。

还有 $U\in D$，因为在真模型上每个上述 $c$ 也属于 $U$，于是整个首跳集包含于 $U$。对任何在 $V=U$ 时支持 $c\in B$ 的见证测度 $C$，同理有 $U\in C$。

令 $b=\min U$。对所有充分大的 $\eta$ 若 $b\in w(\eta)$，就有 $U(w\restriction\eta)=\varnothing$。确实，一次越过所有 $c<b$ 的出现界，若该局部集合非空，其最小元至少是 $b$。但见证图族都固定该最小元，又以 $b$ 为共同临界点，矛盾。由 $K$ 的正则性，$b$ 无界多次出现，可是只在这个局部集合为空的地方出现。由 (2) 还得到 $b\in f(\varnothing)$。

尽管 (2) 把出现集简化为有闭无界集或非平稳两种情形，非平稳颜色仍可无界地出现。不能由 $N$ 中 $U(w^N)=U$ 推出其闭无界值也等于 $B$。若后一项在任取的稳定见证中都成立，就可让 $c=\min B$ 并以同样的固定点论证得矛盾。这里没有证明该项同步。
