# 145　无须首跳集被测度接受的平稳高一层规则

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在[144](144-a-short-outer-map-repairs-an-arbitrary-family.zh-CN.md) 的短外图 p 以外，只要求 d 满足原[07](../stronger-ranks/07-stationary-equations.md)。即对每个 $A\subseteq V_d$，有保持 A 的共同临界点低于 d、首跳平稳、满足 07 两式的 $V_d$ 自图族。下列推导没有要求 $U=U_p$ 包含任一响应的首跳集，也不要求某首跳集在自己的成员处平稳反射。

令 $X=V_{d+1}$，在 $V_L$ 中计算

$$
 \mathscr W_d=\{B:B\text{ 是 d 上的超滤，且 }
                                ({}^dd/B,<_{B})\text{ 良序}\}.
$$

给定有限多个 $B_1,\ldots,B_m\in\mathscr W_d$，记

$$
            W=(\operatorname{HOD}_{X;\,B_1,\ldots,B_m})^{V_L}.
$$

下标允许有限个 X 中的元素、序数及所列 B 整体作为参数并取遗传闭包。可取空表，或只列 U。也可另取允许任意有限个 $\mathscr W_d$ 元素的较大模型 $W_*=(\operatorname{HOD}_{X\cup\mathscr W_d})^{V_L}$，见[133 第一节](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md)。

## 一　定理

任一上述 W 及 $W_*$ 均为高度 L、具有真实 X 的传递 ZF 模型。其中对每个 $D\subseteq X$ 及 $\xi<d$，存在一族 R 满足

* R 是 $V_d$ 上的平稳两式族，共同临界点 a 满足 $\xi<a<d$。
* 每个 $r\in R$ 都有 $r^+:(X,\in,D)\prec(X,\in,D)$。
* 可以使每个 r 在 d 以下的不动点集同时大于所列超滤的零集，即 $F_r\in B_i$ 对每个 i 成立。对 $W_*$ 允许每次另给任意有限张 $\mathscr W_d$ 的超滤。若列入 U，则特别有 $F_r\in U$。

首跳集可再要求包含在任意给定 club 中。没有证明它能落在任意指定的 $Y\in U$ 中，更未证明该首跳集本身属于 U。

## 二　证明

任取 D 的一套定义，在 $V_L$ 中只用有限个 X 参数、有限个超滤参数及有限个序数。用有限标签把 X 参数作为 $V_d$ 上的若干谓词合并，另加入 $\xi$ 的标记及给定 club C。对合并输入取一次 07 响应 K。设 c 为其共同临界点，S 为平稳首跳集。每个 $t\in K$ 固定 $\xi$。若 $c\le\xi$，取首跳超过 $\xi$ 的 t 就不可能固定它，故 $c>\xi$。因为每张图保持 C，c 与各首跳在 C 中的归属一致，由平稳性知 $\{c\}\cup S\subseteq C$。

对 K 使用 144，同时固定所有定义所需的序数及超滤，另加入指定检验的超滤。得到 w 并记

$$
                          R=\{w\cdot t:t\in K\}.
$$

各 $r=w\cdot t$ 仍保持原输入，$p(r)$ 固定 d 并在 X 上等于 $r^+$，故固定原定义用到的每个 X 参数。因为 $p(r)$ 在整个 $V_L$ 上初等，必固定 D。于是限制到 X 得到带 D 的初等性。

输出族的共同临界点是 $w(c)$，首跳集为 $w[S]$。w 是 K 中有限个字母的普通复合，每个字母都固定比自己首跳更晚的所有原首跳。因此 $w[S]$ 包含 S 的尾部，仍平稳。第一式在有界图上沿 w 搬运，第二式用左自分配。所有 r 仍保持 $\xi,C$，于是如上一段有共同临界点超过 $\xi$、全部首跳在 C 中。

对于指定 $B_i$，$p(r)$ 固定它，故 $F_r\in B_i$，由[原稿 63 第五节](../../2026-12-25/main/63-countable-test.zh-CN.md) 的对角递归即知。若 $B_i=U$，144 已直接给出。最后由[09 的外码](../stronger-ranks/09-external-coding.md) 把整个 R 编成 X 的单个元素。因而 R 在所选内模型中。全部 $V_d$ 的子集以及 d 的子集真实保留，使图、带谓词的初等性、平稳性和两个方程的判断都绝对。定理得证。

## 三　后果及量词范围

任一上述模型都不含以 d 为临界点的短外图，这是[142 第二节](142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md) 的检验列阻塞。原外部确有 p，不能直接据此宣称 $V_L$ 本身也含这张指向 $V_{L+1}$ 的图。

对于只允许指定有限超滤的 W，以[136 第三节](136-theta-bounds-all-parameter-families-in-the-hod-model.zh-CN.md) 的固定参数版本取 $K=\Theta^{W}(X)$，则[138](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md) 表内的三条精确下标界仍分别为 $d,K,K$。这里保留的是共同临界点任意高、首跳平稳及指定有限超滤的不动点检验版本。正向分别用本篇、[128](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md) 和[134](134-arbitrary-ordinal-sorts-through-theta-of-the-successor-rank.zh-CN.md)，反向用 128 和[137](137-a-stationary-obstruction-exactly-at-theta.zh-CN.md)。137 所需平稳分割在允许指定超滤整体的遗传序数可定义模型中取得。

同一理由，[139 第一节](139-one-size-dichotomy-for-all-sets-in-the-model.zh-CN.md)、[140](140-all-transitive-sets-and-all-finite-expansions.zh-CN.md)、[141](141-first-pure-transitive-obstruction-at-rank-d-plus-two.zh-CN.md) 的任意集合二分、任意有限扩张判据和首次纯反例秩 $d+2$ 都适用于 W。这里未从一张短外图推出 $K$ 与外部全部超滤秩的数值相等，也没有把需要固定参数良序的论证直接用于 $W_*$。
