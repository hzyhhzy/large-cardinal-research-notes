# 105　所有末模型的并有与起始图无关的表达式

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

固定封闭 a、d，$a<d$。设有一批 $q:V_d\prec V_d$ 固定 a，临界点小于 a 且在 a 中无界。用[104](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md) 的记号。这个条件只需要许多低临界点图，不要求分歧对。在[79](79-the-whole-family-as-an-incoming-seed.zh-CN.md) 的入射配置中可按[80 第一节](80-commuting-internal-families-for-the-same-incoming-map.zh-CN.md) 取 $q=p(t)$，让 t 的临界点超过任意给定的 a 以下序数。

定义

$$
   \theta_\beta=(a^+)^{L(V_\beta)}\quad(\beta<a),\qquad
   \Omega=\sup_{\beta<a}\theta_\beta,\qquad
   \mathcal H=V_\Omega\cap\bigcup_{\beta<a}L(V_\beta).
$$

## 一　精确上界与并

**定理。**

$$
 \boxed{\quad
       \Omega=\sup_q\bar a(q),\qquad
       \mathcal H=\bigcup_q V_{\bar a(q)}^{N(q)},\qquad
       a<\Omega<(a^+)^V,\quad\operatorname{cf}^V\Omega=a .
       \quad}
\tag{1}
$$

先取任意 $\beta<a$，再取 $\operatorname{crit}(q)>\beta$。由 104 式 (2)、(3)，

$$
                    \theta_\beta
              \le (a^+)^{N(q)}<\bar a(q).
\tag{2}
$$

第二个不等式用 $\bar a(q)$ 在 $N(q)$ 中封闭。这一比较可以在 $V_d$ 内作，因为 $a^+<d$，所有有关两个序数间的函数都具有小于 d 的秩。反过来，104 第二节表明对任意 $\alpha<\bar a(q)$，有 $\beta<a$ 使 $\alpha<\theta_\beta$。这证明上界的等式。

对并的等式，一个方向为 104 第一节。反向若 $x\in\mathcal H$，可取同一个 $\beta<a$ 满足 $x\in L(V_\beta)$ 且 $\operatorname{rank}(x)<\theta_\beta$。再取临界点大于 $\beta$ 的 q，便由 (2) 和 104 的包含得到 $x\in V_{\bar a(q)}^{N(q)}$。

## 二　上界的外部大小

$\theta_\beta$ 不降。由 (2) 及第一节的反向，每个 $\theta_\beta$ 都有严格更大的后项，所以 $\operatorname{cf}\Omega=a$。这里用 a 正则，若较短的序数列共尾，按各项取首个超过它的下标就会在 a 中有界。

为证明 $\Omega<a^+$，需统一给出对各 $\theta_\beta$ 的编号，不能只给出逐个存在性。对每个 $\beta<a$，令 $\gamma$ 为使 $\theta_\gamma>\theta_\beta$ 的最小下标。在 $L(V_\gamma)$ 中有从 a 到 $\theta_\beta$ 的部分满射。按 104 第三节的有限定义码，在所有这种部分满射的码中先取序数和公式部分的最小值，保留这一码下全部给出部分满射的低参数。于是得一个非空的候选族，可用某个 $V_\zeta$ 子集编号，$\zeta<a$。

对每个 $\nu<a$ 取这一族所有函数在 $\nu$ 处已定义的取值集。其序型小于 a，否则可从低秩下标部分满射到 a。用 $\nu<a$ 和该取值集中的位置 $i<a$ 即可编号 $\theta_\beta$。整个过程由 $\beta$ 和 a 统一给出。因此 $a\times a\times a$ 可部分满射到 $\Omega$，得严格上界。这里甚至没有为不同的 $\beta$ 各选一张满射。

## 三　低秩下标的共同容纳

若 $I\in V_a$，且外部有一个族 $(x_i:i\in I)$，每个 $x_i\in\mathcal H$，则整族也属于 $\mathcal H$。先对每个 i 取满足 $x_i\in L(V_\beta)$ 且 $\operatorname{rank}(x_i)<\theta_\beta$ 的最小 $\beta$。a 封闭，故这些下标有共同严格上界 $\gamma<a$。

要容纳整族，还需收集定义所用的参数及序数。这里可以直接用 104 第一节的有限表示。对每个 $x_i$，考虑所有足以复原它的低码，包括有限转移表、所用低秩标签、下标元组，以及确定坍缩中所取对象的标记。这些码都属于 $V_a$，码的有效性只要求按第一节的集合操作在实际长度 a 得到 $x_i$。对每个 i 取出现码的最小秩，再取所有这些秩的一个共同严格上界 $\zeta<a$。保留每个 i 的全部秩低于 $\zeta$ 的有效码。所得关系本身属于 $V_a$。

再取临界点足够高的一张 q，使 $N(q)$ 含这张关系、下标集以及所用全部码，且 $\bar a(q)>\theta_\gamma$。由绝对坍缩，每个位置的结果在 $N(q)$ 内唯一，替换得整族在该模型中。它的秩也小于 $\bar a(q)$，故属于 $\mathcal H$。这里用的是外部已经给定的函数族，没有从任意的非空集族取选择函数。

特别地 $\mathcal H$ 含 $V_a$ 的全部元素，且 $\mathcal H\cap\mathcal P(a)$ 在任意低秩下标的并、交下封闭。不过 $V_a$ 本身并非 $\mathcal H$ 的一个元素。对每个 q，$\delta(q)<a$ 在 $N(q)$ 中正则，在外部却可数共尾，故至少漏掉一个外部的 $V_a$ 元素。若整个 $V_a$ 在 $\mathcal H$ 内，第一节就会使某个 $N(q)$ 同时包含全部这些元素，矛盾。不能把这个并处理成另一座传递 ZF 模型。
