# 65　以临界列的极限为种子，得到集中在可数共尾点的正规测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [64](64-first-new-seed-breaks-extensionality.zh-CN.md) 的两张图 $j,h$ 和首式，取 d 与 b 封闭。这里无需 $R(d)$。记

$$
  U=\{X\subseteq d:d\in h(X)\},\qquad
  D=\{X\subseteq d:\delta\in h(X)\},\qquad \delta=\sup_{n<\omega}j^n(d).
$$

两张测度的种子不同，二者都在 d 上正规，但其大集可完全分离。

## 一　正规性和可数共尾度

D 是非主 d 完备超滤，因为 $\operatorname{crit}(h)=d$ 且 $d<\delta<h(d)$。设 $f:d\to d$ 在 D 大集上退缩。函数图是 $V_d$ 的子集，故 $j(h(f))=h(f)$。又 $j(\delta)=\delta$，于是

$$
                h(f)(\delta)<\delta,\qquad j(h(f)(\delta))=h(f)(\delta).
$$

$\delta$ 是 j 首个大于 d 的固定点，而 j 移动 d，故 $h(f)(\delta)<d$。此值被 h 固定，给出 D 大的常值纤维，D 正规。

另一方面 $\operatorname{cf}\delta=\omega$，故

$$
                        S^d_\omega\in D,\qquad S^d_\omega\notin U.
\tag{1}
$$

特别地 D 不能由任何 $p:V_{d+1}\prec V_{L+1}$、临界点 d 的图以 d 自身为种子导出。沿 p 搬运 $S^d_\omega$ 的定义时，d 在目标内仍为正则，不落在像中。这里与 [55](55-a-nonreal-normal-limit-with-all-local-tests.zh-CN.md) 的逼近现象不同。当前 D 有一个邻域直接排除了所有上述首个种子测度。

## 二　多值正规性的层数

设对 D 几乎所有 $\alpha<d$，给定非空 $A_\alpha\subseteq V_\alpha$。则有同一个 $x\in V_d$ 满足

$$
                      \{\alpha:x\in A_\alpha\}\in D.
\tag{2}
$$

关系 $\{(\alpha,x):x\in A_\alpha\}$ 可编码为 $V_d$ 的子集。到种子处读得一个非空、被 j 固定的 $B\subseteq V_\delta$。B 中元素的最小秩被 j 固定，故小于 d。取一项这样的 x 即可。这里不需要 j 固定 B 的每个元素。

若把 $V_\alpha$ 提到 $V_{\alpha+1}$，甚至不存在一般的逐点选择。记

$$
               Z_\alpha=\{x:\omega\to\alpha:\sup\operatorname{ran}x=\alpha\}.
$$

在 (1) 的大集上 $Z_\alpha$ 非空，其成员的秩为 $\alpha$。若有函数在 D 大集上逐点取 $x_\alpha\in Z_\alpha$，把各个函数值的成员关系集中编码成 $V_d$ 的子集即可，或者直接用 $\alpha+\omega<d$ 将函数图编码在 $V_d$。在 $\delta$ 处将得到 j 固定的共尾序列，矛盾。

更强地，不存在一族非空 $B_\alpha\subseteq Z_\alpha$，在 D 大集上每个 $B_\alpha$ 都是某个 $V_{\eta_\alpha}$ 的子集的满射像，其中 $\eta_\alpha<\alpha$。若有，令 $B=h(\vec B)(\delta)$，它被 j 及所有应用尾图 $j_n$ 固定。取 $\eta<\delta$ 和一个从 $I\subseteq V_\eta$ 到 B 的满射 g。取 $n$ 使 $d_n>\eta+1$。于是 $j_n(g)$ 也是从 I 到 B 的满射，且其像正是 $j_n[B]$。所以 $j_n$ 将 B 满射到自身。任取 $x\in B$ 且 $x(k)>d_n$。因 $x(k)<\delta$，它被 $j_n$ 严格上移。取全体被严格上移的这类第 k 个值中的最小值，用满射性找其原像，原像的第 k 个值更小且同样被严格上移，矛盾。

本段没有同时选择各 $\eta_\alpha$ 或满射，只在种子处使用一个存在断言。

## 三　一条临界列可同时服务每个更高秩段

给定任意 $A\subseteq V_d$。对 D 几乎所有 $\alpha$，有一列 $c_0<c_1<\cdots$，上确界为 $\alpha$，有如下性质。对每个 $\Gamma\in(\alpha,\Lambda)$，存在自然数 m，使对每个 $n\ge m$ 都有初等自图 $q_n:V_\Gamma\to V_\Gamma$，满足

$$
     \operatorname{crit}(q_n)=c_n,\qquad
     q_n(c_k)=c_{k+1}\quad(k\ge n).
\tag{3}
$$

当 $\Gamma>d+1$ 时，可同时要求 $q_n(d)=d$ 且 $q_n(A)=A$。甚至对每个 $\Gamma$，整条所需尾图列可以作为一条序列存在，不必各次另选。

这是 $V_\Lambda$ 中用 $\alpha,d,A$ 表述的一阶要求。沿 h 搬运，取 $\alpha=\delta$，列为 $(d_n:n<\omega)$，参数为 $b,h(A)$。由 [64 第二节](64-first-new-seed-breaks-extensionality.zh-CN.md) 的最终不动性，每个 $\Gamma<\Lambda$ 最终都被各 $j_n$ 固定。取它们在 $V_\Gamma$ 上的限制。由 $j_n=j^n(j)$ 在有界段上的定义，$j_n(d_k)=d_{k+1}$ 对 $k\ge n$ 成立。各图均固定 $b,h(A)$。这给出所需搬运。若干个 $\Gamma$ 同时给定时，也可取同一条足够晚的尾列，在重叠段上一致。

特别地，$V_\Lambda$ 认为 D 几乎每个 $\alpha$ 都是 rank Berkeley 基数。同一条列还能让所有 $V_\Gamma$ 上的图在其临界点上相容。这里 $\Gamma$ 变化时所需的 m 可变化。没有说在全部高度上已选到一条全高图列。

若给定一张以 $x\in V_d$ 为下标的表 $A_x\subseteq V_d$，把整张表编码为 A。则上述 $q_n$ 在高于 d 的所需段上可以同时固定每个 $A_x$，其中 $x\in V_{c_n}$。这是固定了表以后逐点固定小标签的直接结果。

## 四　同一大集上可要求的展开反射

对任一给定的有限组 $A_i\subseteq V_d$，

$$
 \{\alpha<d:
   (V_\alpha,\in,(A_i\cap V_\alpha)_i)\prec(V_d,\in,(A_i)_i)\}\in D .
$$

在 h 的目标中，$(V_d,\in,(A_i)_i)$ 初等包含于 $(V_b,\in,(h(A_i))_i)$。沿 $j^n$ 搬运这个有界满足关系，因 $h(A_i)$ 被 j 固定，各 $d_n$ 截段同样初等包含于目标，故对 $\delta$ 也成立。沿 h 在种子处读回即得。

(1) 至 (3) 同时说明，即使每一处都有高度任意大的自图和可作为所有高度共同临界点指标的共尾列，也没有一张表能在 D 大集上把各处这些共尾列选出来。
