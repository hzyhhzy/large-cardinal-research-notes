# 15　直极限能判定哪些测度检验

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

背景为 ZF。给定 $V_\Theta$ 上有共同临界点 $a$ 的族 $K$，跳点集 $S$ 无界，满足 [07](07-stationary-equations.md) 的两条方程。取

$$
                  d=j(a)\in S\cap\operatorname{Lim}(S),\qquad j\in K .
$$

只用这一个自聚点。记 $P=j\restriction V_{a+1}$，$U$ 为 $K$ 的共同测度，$D=j(U)$。本篇结论不需要 [10](10-outer-measure.md) 的外测度。

## 一　支撑与尾段的等价式

对 $i<l$ 写 $E_{il}=(i\cdot l)\restriction V_{i(a)+1}$，采用 [08](08-direct-limit.md) 的三角等式。规定

$$
 M_d=\bigcup_{i<j} E_{ij}[V_{i(a)+1}] .
$$

它就是所有早于 $j$ 的成员在 $V_d$ 上给出的直极限。事实上每个 $E_{ij}(Y)$ 在 $V_{l(a)}$ 的截断为 $E_{il}(Y)$，其中 $i<l<j$。取并得到等式。该论证不需 $S\cap d$ 平稳。

若 $X=E_{ij}(Y)\in M_d$，称 $i$ 是一个支撑。对 $i<l<m<j$ 有

$$
                       (l\cdot m)(X)=X .
$$

确实 $l\cdot m$ 保持 $i$ 作谓词，并且固定 $j(Z)$ 对所有 $Z\subseteq V_a$ 成立。对 $i\cdot j$ 的有界段应用分配律即得，亦见 08 第三节。反之，若 $X\subseteq V_d$ 从某处起在全部这样的 $l\cdot m$ 下固定，则取该处以后一个 $l$，有

$$
                 E_{lm}(X\cap V_{l(a)})=X\cap V_{m(a)}
                 \qquad(l<m<j).
$$

故 $X=E_{lj}(X\cap V_{l(a)})\in M_d$。

**定理。** 对 $X\in M_d\cap\mathcal P(d)$ 有

$$
 X\in D
 \quad\Longleftrightarrow\quad
 X\text{ 包含 } S\cap d\text{ 的一段尾巴}
 \quad\Longleftrightarrow\quad
 X\cap S\text{ 在 }d\text{ 无界}.
$$

先由 $l\cdot m$ 固定 $X$ 并将 $l(a)$ 送至 $m(a)$，得 $X$ 在严格晚于其支撑的所有跳点上取值相同。再取 $k>j$。若 $X=E_{ij}(Y)$，则

$$
                       E_{jk}(X)=E_{ik}(Y).
$$

高一段的这个集合仍以 $i$ 为支撑，故在 $i(a)$ 以上、$k(a)$ 以下的跳点上取值相同，特别包括 $d$。又 $D$ 正是 $E_{jk}$ 在 $d$ 导出的测度，得证。

所以任何含 $S\cap d$ 和所有尾段的超滤 $B$ 都有 $B\cap M_d=D\cap M_d$。特别适用于 [11](11-normal-measure-on-families.md) 第三节的 $B$。不能据此推断 $D=B$。

## 二　可使用的定义参数

对任意集合 $X\subseteq V_d$，若它在 $V_\Theta$ 中由下列有限多个参数唯一定义，便有 $X\in M_d$。

* $d,P$ 和 $V_d$ 中任意参数。
* 早于 $j$ 的各图在 $V_d$ 上的限制。
* 任意已知属于 $M_d$ 的类。

因为足够晚的每个 $l\cdot m$ 都固定 $d$，逐点固定用到的低秩参数，还固定 $P$ 及早图的限制。这里 $l\cdot m$ 的临界点高于 $a+1$，而每个 $j(Z)$ 固定，故作为集合的 $P$ 也固定。使用第一节支撑判据即可。

因此 [06](06-factorization.md) 所定义的 $S_n(d,P)$ 以及其可数交集均属于 $D$。每个这样的集合在 $V_\Theta$ 中由允许参数定义，且包含 $S\cap d$。更强地，以下单个集合属于 $D$。取所有 $b<d$ 使得在无界多个 $\eta<\Theta$ 处有

$$
 u:V_\eta\prec V_\eta,\qquad
 \operatorname{crit}(u)=a,\quad u(a)=b,\quad u(d)=d,\quad
 (\forall X\subseteq V_a)\ u(P(X))=P(X).
$$

可取 $\eta>d+\omega$。每个 $b\in S\cap d$ 都有早图 $i$ 作证，把它限制到任意更高跳点的秩段即可。这个单个检验中“无界”的含义是相对于 $V_\Theta$ 的。

也可在第二节的参数范围内使用整族的存在性。若 $S\cap d$ 平稳，则所有在 $V_d$ 上具有共同临界点 $a$、满足两条方程、跳点集平稳、同时保持每个 $P(X)$ 作谓词的族，其跳点集的**并集**属于 $D$。早期成员组成的族是候选者之一。仅仅知道并集大，不能推出有一个候选者的跳点集大。

以上和 06 的有限层障碍相容。06 禁止用固定的有限额外秩和所列参数唯一定义一个同时含全部 $S_n$ 的可数完备真滤子。此处给出了 $D$ 的许多取值，却并未给出这样的滤子定义。

## 三　多次使用测度

对 $R\subseteq V_d\times d$ 的通常配对码，设 $R\in M_d$。令

$$
                       A_R=\{x\in V_d:R_x\in D\}.
$$

则 $A_R\in M_d$。每个截面 $R_x$ 都在 $M_d$，故第一节把 $R_x\in D$ 化为尾段真值。若 $e=l\cdot m$ 足够晚，则 $e(R)=R$。对 $x\in V_d$ 和足够高的 $b\in S\cap d$，有

$$
                      R(x,b)\ \longleftrightarrow\ R(e(x),b)
$$

因为 $e$ 固定每个在 $m(a)$ 之上的跳点。故 $x\in A_R\iff e(x)\in A_R$。这最后一句首先给出 $e(A_R)$ 和 $A_R$ 在逐点像上的相等。要得到所需的**整段相等**，另作如下核对。

给定一个支撑 $i$，对 $i<l<m<n<j$ 及 $x\in V_{m(a)}$，截面 $R_x$ 有支撑 $m$ 或更早的支撑。因而

$$
          A_R\cap V_{m(a)}
          =\{x\in V_{m(a)}:R(x,n(a))\}.
$$

对 $l$ 处的同样等式使用同一 $n$。映射 $e=l\cdot m$ 固定 $R,n(a)$ 并将 $l(a)$ 送到 $m(a)$，故

$$
                 E_{lm}(A_R\cap V_{l(a)})=A_R\cap V_{m(a)}.
$$

这已足够恢复一个支撑。截面的支撑断言可直接从 $R=E_{mj}(R\cap V_{m(a)})$ 及 $E_{mj}$ 固定 $x$ 得出。

由此对 $M_d$ 中编码的有限元关系，任意有限次从内到外按 $D$ 量化的中间关系都留在 $M_d$。每一步都可独立换成第一节的 $B$，所有真值不变。这一结论没有声称整个测度是该模型中的对象。

## 四　界线在哪里

$M_d$ 中不存在 $S\cap d$ 的无界子集 $Y$。否则第一节使 $Y$ 包含其一段尾巴。取两个足够晚的相邻跳点 $b<c$ 属于 $Y$，且前一个跳点 $b_0<b$ 也足够晚。令 $l(a)=b,m(a)=c$。映射 $l\cdot m$ 固定 $Y,b_0$，于是固定 $Y$ 在 $b_0$ 以上的最小成员 $b$，和它将 $b$ 送至 $c$ 矛盾。这里可取 $b,b_0$ 为一个晚期跳点之后的连续后继跳点。

特别地，把 $D$ 在 $M_d$ 上的取值全部算完，也没有直接给出 [12](12-return-of-the-jump-set.md) 的检验 $S\cap d\in D$。从 07、10 到该检验的推导仍然未决。
