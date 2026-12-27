# 22　逼近测度的平均与直极限看不到的分歧

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [21](21-stationary-families-and-closure.md) 的 $\mathcal S_d,\mathcal R_d$。本篇把闭包条件换成一张具体的超滤，并在 10 的最小高度上找出同一族的两种相反的支撑行为。

## 一　闭包恰好给出一个平均

设 $D\in\overline{\mathcal S_d}$。则存在 $\mathcal S_d$ 上的超滤 $W$，对任一 $I\in V_d$ 编号的既有大集族封闭取交，且

$$
              Y\in D\quad\Longleftrightarrow\quad
               \{B\in\mathcal S_d:Y\in B\}\in W
               \qquad(Y\subseteq d).
$$

若 $D\notin\mathcal S_d$，这样的 $W$ 必非主。反向由平均公式立即推出闭包条件。

事实上可预先固定任一 $B_0\in\mathcal S_d$。取其在充分高的 $V_H$ 上的一次平稳实现，再取其中任意一张图 $p$，写 $b=p(d)$。使 $V_H$ 足以包含 $\mathcal S_d,D$ 和全部有界秩的测度与闭包检验。这里只把已给定的 $\mathcal S_d$ 当作集合参数，不要求 $V_H$ 对其定义中的无界量词正确。

在 $V_H$ 中，

$$
                              Z=\bigcap_{Y\in D}p(Y)\in p(D).
$$

虽然 $D\in V_b$，不能只以此为由把按序数的完备性用于任意集合域。直接把 $b$ 中各点按它们在所有 $p(Y),Y\in D$ 上的真值分组。每一种模式是 $D$ 的子集，不同组由首个出现点排序。因 $b$ 封闭，组数小于 $b$。不满足全部真值的任一组都不属于 $p(D)$，故全真组属于 $p(D)$。

沿 $p$ 搬运闭包条件，得某个 $B_*\in p(\mathcal S_d)$ 满足 $Z\in B_*$。取

$$
                     W=\{T\subseteq\mathcal S_d:B_*\in p(T)\}.
$$

对每个 $Y\in D$ 都有 $p(Y)\in B_*$，对其余 $Y$ 用补集，得到平均公式。编号集在 $V_d$ 时 $p$ 逐点固定该集，其余完备性就随之成立。若 $W$ 为主，则平均恰是主点。

特别地，当 $D\notin\mathcal S_d$ 时，任何承载整个平均的子族都不能是某个 $V_d$ 中集合的像。否则对各单点补集取交即矛盾。按[旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)第一节的种子计数，$d$ 完备超滤的集合在此可良序，所以承载平均的子族的基数至少为 $d$。

## 二　逼近时可以同时提出许多测度要求

假设 $D\in\overline{\mathcal S_d}\cap\mathcal R_d$。对任何一次由 $D$ 支撑的响应 $K$，有 $W$ 几乎所有 $B$ 同时满足

$$
               S_K\in B,\qquad \forall i\in K\quad F_i\in B .
$$

因为每个 $F_i$ 包含同一个 $S_K$ 的一段尾巴。这里没有对 $K$ 编号的任意大集族取交。对任意预先给出的由 $V_d$ 中集合编号的多次响应可同时作此结论。

对每个如此得到的 $B$，可以在任意高的上方秩段取一族真实的外图，且该族的每个成员 $p$ 都使 $p(i)(d)=d$ 对全部这些 $i$ 成立。各 $p(i)$ 同时延伸原低图，一次应答所需的全部低图都可用同一外图搬运。若将 $W$ 的几乎处处量词移到全部 $A\subseteq V_d$ 之外，得到的将是一张真正同时属于 $\mathcal S_d$ 和 $\mathcal R_d$ 的测度。[21 第二节](21-stationary-families-and-closure.md) 的模型表明这个交换一般不能作。

## 三　同一个直极限上的相反扩张

取满足 10 的最小高度 $d$，取其最小实现目标 $L$ 及相应的 $p,D$。固定任一满足两条方程且 $S=S_K\in D$ 的族 $K$，共同临界点为 $a$。令 $N$ 是 [08](08-direct-limit.md) 的直极限，$V_d\subseteq N\prec V_{d+1}$，后一个初等性由 10 给出。以下两个测度都在 $V_L$ 中属于 $\mathcal S_d$，并且有

$$
                  B_+\cap N=B_-\cap N=D\cap N,\qquad
                  S\in B_+,\qquad S\notin B_- .
$$

由 21 第二节在 $V_L$ 中有 $D\in\overline{\mathcal S_d}$，取含 $S$ 的 $B_+$。对任一 $N$ 中的序数类，足够晚的跳点上取值常定，故 $B_+$ 与 $D$ 在 $N$ 上一致。

在 $p(K)$ 中取 $g(a)=d$，用 21 第二节的过渡族得到 $B_-=g(U_K)\in\mathcal S_d$。在高处的这族 $p(K)$ 中，$d$ 是跳点又是跳点的自聚点。它以下的所有跳点就是 $S$。因此 [15](15-supported-sets-and-the-measure.md) 第一节给出 $B_-$ 在相应直极限上的尾段判据。这个直极限包含 $N$。实际上对原来的任意 $i<j$，在 $p(K)$ 中 $p(i),p(j)$ 在 $V_d$ 上分别延伸 $i,j$。所有原跳点在 $d$ 中共尾。这些阶段的转移在相应有界秩段上的限制都与原来相同，故计算出的直极限相同。于是 $B_-$ 与 $D$ 在 $N$ 上也一致。

若 $S\in B_-$，则 $p(K)$ 在跳点 $g(a)=d$ 满足 [12](12-return-of-the-jump-set.md) 的一次返回检验。12 的证明只用一次这样的族就会在 $V_L$ 中给出 $10(a)$。这是外部真实见证，和 $a<d$ 及 $d$ 最小矛盾。故 $S\notin B_-$。

由 15 第三节，$B_+,B_-,D$ 对 $N$ 中每个有限元关系的任意有限次嵌套测度量化也都给出同一真值。特别是，所有早图的固定点集在 $B_-$ 中仍为大集，即使 $B_-$ 本身判断共同跳点集为零。若 $K$ 还保持某个 $Y\in D$，两张测度都含有 $Y$，因为该谓词也在 $N$ 中。
