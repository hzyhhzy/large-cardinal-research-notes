# 72　可数检验列无统一选择，且沿每条实际列都有任意晚的大分叉

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇只用 [65](65-a-normal-measure-at-the-critical-limit.zh-CN.md) 的两图首式。结论适用于任意一张按临界点排列的表，不要求它来自 [71](71-simultaneous-unbounded-families.zh-CN.md) 的交换族。用 V 表示外界，所有可定义性结论都明确限制到 $V_\Lambda$。

## 一　任何一张外图自带的可数检验

对 $c<L<d$，设 $e:V_{c+1}\to V_{L+1}$ 初等，临界点 c。按[早期稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 在 c 上定义

$$
 D_\xi^e=\{X\subseteq c:\xi\in e(X)\},\qquad
 s^e(0)=c,\qquad s^e(k+1)=\rho_c(D^e_{s^e(k)}) .
$$

这里 $\rho_c$ 是该稿第二节中，以值域为 c 的函数商良序为资格条件的超滤秩。于是 $s^e\in{}^\omega L$。令 $B_c$ 为所有这种 $s^e$ 组成的集合。每张 [68](68-stable-large-sets-of-actual-roots.zh-CN.md) 的实际局部图 t 在 $c=c_0^t$ 处都给出一个成员，取 $e=t|V_{c+1}$ 即可。

若 p 为 $V_\Lambda$ 上初等自图，$\operatorname{crit}(p)<c$ 且 $p(c)=c$，则

$$
                              p(s)\ne s\qquad(s\in B_c).
\tag{1}
$$

理由是，固定 s 就逐项固定每个所用超滤的秩，因而固定每个所用超滤。此处若 p 移动某超滤，则它严格提高相应的秩，见早期稿 63 第三节。这一比较只用 $p(c)=c$，可以直接在 $V_\Lambda$ 中作。现在早期稿 63 第五节排除同时固定全部这些超滤。特别地，(1) 不要求 p 固定原图 e 或 L。

以下在把定义沿 h 搬到 $b=h(d)$ 时，$B_c$ 也按 $L<b$ 重算。所有这些定义都是相对 $V_\Lambda$ 内的一阶定义。

## 二　低秩参数和任意序数都不能选出一列

固定 $A\subseteq V_d$。对 D 几乎所有 $\alpha<d$，对每个 $\alpha\le c<d$ 都有下列两条性质。

1. $B_c$ 中没有一列可在 $V_\Lambda$ 中由 A、有限多个序数和一个 $z\in V_\alpha$ 唯一定义。
2. 每个可由同样参数定义的非空 $P\subseteq B_c$ 都不是任何 $V_\mu$ 的子集的满射像，其中 $\mu<\alpha$。这里没有要求满射有可定义性。

可定义性可统一写成在某个 $V_\theta$ 中由某公式和这些参数唯一定义，其中 $\theta<\Lambda$。秩段的界 $\theta$ 也作为一个序数参数。此写法覆盖 $V_\Lambda$ 内所需的可定义性，由该模型内的反射即知。

**证明。** 在 h 的目标中取 $\alpha=\delta=\sup_n j^n(d)$。每个 $j_n$ 固定 $h(A)$，每个序数最终被全部 $j_n$ 固定，见 [64 第二节](64-first-new-seed-breaks-extensionality.zh-CN.md)。对 $c\ge\delta$、$z\in V_\delta$ 和任一给定的有限序数参数组，取足够晚的 n，使 $j_n$ 固定所有这些参数及所用的秩段界。因 $\operatorname{crit}(j_n)<\delta\le c$，(1) 立即给出第一项。

若 $P$ 是第二项的反例，取满射 $g:I\to P$，$I\subseteq V_\mu$，并要求 n 大到使 $\operatorname{crit}(j_n)>\mu+1$。因 $j_n(P)=P$，图 $j_n(g)$ 满射到 P，定义域 I 逐点固定，故 $j_n$ 把 P 满射到自身。对每个 k，它也把 $\{s(k):s\in P\}$ 保序满射到自身，因而逐点恒等。这又违背 (1)。把两项沿 h 在 $\delta$ 处读回即可。

**推论。** 不存在定义域在 d 中无界、在每个 c 选取一个 $s_c\in B_c$ 的函数。若有，把函数图作为 A。每个函数值都可以用 A 与 c 定义，和上面的第一项矛盾。尤其不能在 71 的整族中无界多处各选一张低图迹。相同证明也禁止在无界多处统一指定非空子集 $P_c\subseteq B_c$，使每个 $P_c$ 都是同一个 $V_\mu$ 的子集的满射像，其中固定 $\mu<d$。取上述好 $\alpha>\mu$ 即可。这不要求同时选择各个满射。

## 三　逐条分叉的定量结论

固定一张表 $T=(T_c:c<d)$，其中 $T_c\subseteq B_c$ 可以为空。把它与 A 编成 $V_d$ 的一个子集。对 $s\in T_c$ 定义

$$
 E_{c,s,k}=\{u(k):u\in T_c,\ u|k=s|k\}.
$$

则对 D 几乎所有 $\alpha$，对**每个** $\alpha\le c<d$、每个 $s\in T_c$、每个 $\mu<\alpha$，都有任意大的 $k<\omega$ 满足

$$
       \operatorname{otp}\big(E_{c,s,k}\cap s(k)\big)\ge\mu,\qquad
       E_{c,s,k}\setminus(s(k)+1)\ne\varnothing .
\tag{2}
$$

两侧均按真实实现的分支计数。

仍在 $\alpha=\delta$ 处证明。对给定的 s 和自然数 l，取 n 充分大，使 $p=j_n$ 固定 c、$s|l$ 且 $\operatorname{crit}(p)>\mu$。此处的 T 是高处已经固定的表。由 (1) 有首个 $k\ge l$ 满足 $p(s(k))>s(k)$。因 $p(T_c)=T_c$，$p(s)$ 给出第二个要求。p 固定 $E_{c,s,k}$，所以它移动 $s(k)$ 在该良序集中的序号。此序号至少为 $\operatorname{crit}(p)$，给出第一个要求。

取第二、三节共同的好点集 X，它属于 D。令 $C=\operatorname{Lim}(X)\cap d$，这是 d 上的 club。对每个 $c\in C$ 且 $B_c\ne\varnothing$，c 封闭，尤其有不可数正则共尾度。于是可把两节中的 $\mu<\alpha,z\in V_\alpha$ 换成 $\mu<c,z\in V_c$。在 (2) 中甚至可以直接令 $\mu=c$。否则某个尾段的所有满足第二个要求的位置，其左端序型都小于 c，按正则性在 c 以下统一有界，矛盾。故沿每条实际列，任意晚还可在某一位置向下分出至少 c 个不同的实际可取值，并且也可向上分叉。

当 $T_c$ 是给定的 $\mathcal W$ 大集 Y 中实际图在 c 处所给的列时，$T_c\ne\varnothing$ 在 U 大集上成立。C 也属于 U，故上述定量结论此时对 U 几乎所有 c 非空地成立。还可预先把 Y 限制到临界点在 C 中的图，再调用 71。这一步得到的是原表 T 的分叉，不能擅自换成事后才取出的那个交换族的表。

## 四　闭包中有分支，实际实现处却漏掉它

在第三节的 C 上，若 $T_c\ne\varnothing$，取所有实际列的有限前缀作为树。逐步取最小允许后继，得到该树的一条分支。它由表和 c 定义，故不属于 $B_c$。这一论证也适用于任一非空前缀锥，给定前缀只是添入有限多个序数参数。因而在每个这样的锥中，真实实现集在其闭包中稠密而且补集也稠密。

更一般地，若一棵在序数对上、由第二节允许的参数定义的高度 $\omega$ 树有分支，就有一条由相同参数定义的分支。先去掉没有实际无限延伸的结点，再按序数对的一个固定良序逐步取最小后继即可。故没有这样的树，能使其分支的第一投影是 $B_c$ 的非空子集。这只排除指定参数的树。对个别 c 没有排除另取任意高秩的外部编码。
