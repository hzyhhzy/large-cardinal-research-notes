# 26　把反馈从可定义函数扩到内模型的全部函数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[25](25-feedback-and-choice.md) 的选择限制可在一个保留所有低处图和完备超滤的内模型中同时实现。这个模型没有临界点为原高度的短外图。高处直接给出的见证在内模型中消失，而低处的响应可以接受任意指定在整个 $V_{d+1}$ 上的谓词。

## 一　一条不含可定义性限制的规则

背景为 ZF。对封闭高度 $d$，用 $\mathcal R_d$ 表示 [19](19-separating-the-support-from-the-outer-map.md) 的 $P(d,B)$ 所定义的超滤族。用 $Q(d,B)$ 表示该篇第三节的两种检验，即全二阶切点反射与非空关系表的多值正规性。

考虑规则 $T(d)$。存在 $d$ 上的非主正规 $d$ 完备超滤 $D$，以及一族同类超滤 $\mathcal A$，满足

1. $D\in\mathcal R_d$，$\mathcal A\cap\mathcal R_d=\varnothing$。对 $D$ 及每个 $B\in\mathcal A$ 都有 $Q$。
2. 对任意 $Y\in D$ 及**任意函数**

$$
                        F:\mathcal A\longrightarrow\mathcal P(V_{d+1}),
$$

   存在 $B\in\mathcal A$ 和 $V_d$ 上共同临界点小于 $d$、满足 [07](07-stationary-equations.md) 两条方程的族 $K$，使得 $S_K\subseteq Y,\ S_K\in B$，且对每个 $i\in K$ 有

$$
              i^+:(V_{d+1},\in,B,F(B))
                  \prec (V_{d+1},\in,B,F(B)).
$$

   两个附加谓词都是 $V_{d+1}$ 的子集，$i^+$ 由 $V_d$ 上有界截段取像后求并得到。

第二条蕴涵 $D\in\overline{\mathcal A}$。若想让响应保持某个 $X(B)\subseteq V_d$，可取 $F(B)=\{X(B)\}$。这里有逐个 $B$ 的失败输入，却没有函数可以同时选出这些失败输入。这两件事正是规则需要同时成立的内容。

## 二　10 给出这样的内模型

设 $10(d)$。在外部取其最小实现目标 $L$，相应图 $p$ 和 $D$。如下对象先按 $V_L$ 计算。

$$
 \mathscr U_d=\{B:B\text{ 是 }d\text{ 上的 }d\text{ 完备超滤}\},
 \qquad
 \mathcal A=\mathcal S_d,\qquad
 \vec Z=\text{[25 第二节]的序数指标反例族}.
$$

这里 $\mathcal S_d$ 是 [21](21-stationary-families-and-closure.md) 的无界高处平稳族测度。在 $V_L$ 中取

$$
                   W=L(V_{d+1},\mathscr U_d,\mathcal A,\vec Z).
$$

用 [25 第四节](25-feedback-and-choice.md) 的传递闭包和逐层定义构造。它是高度 $L$ 的 ZF 传递模型。

**保留的对象。** 每张 $B\in\mathscr U_d$ 都可由秩序数 $\rho_d(B)$ 与一项 $Y\subseteq d$ 在 $V_L$ 里定义。因为 [20 第三节](20-virtual-support-at-the-first-target.md) 给出同层隔离。故新添初始参数的整个传递闭包仍逐个具有 [25](25-feedback-and-choice.md) 允许的定义。逐层归纳得 $W$ 中每个函数都在 $V_L$ 中由 $d$、有限个 $V_{d+1}$ 参数及有限个序数定义。

两模型有相同的 $V_{d+1}$ 和全部 $d$ 完备超滤。后一断言的逆向也成立，因为长度小于 $d$ 的 $d$ 的子集列都能编码成 $V_d$ 的子集，正规性所需的函数也一样。$Q$ 所用的关系表和参数也都有这种编码，真值检验使用的集合结构相同。因此正规性及 $Q$ 绝对。

任一满足两条方程且首跳无界的低处族 $K$，由 [09](09-external-coding.md) 的外码可在 $W$ 中恢复。该码有每张图的编号、求值关系和有效编号集，都是 $V_d$ 的子集。所有可能的低图本身也都在 $W$ 内。因而对任何 $B\in\mathscr U_d$，两模型对 $B\in\mathcal R_d$ 的判断相同。这里没有假定它们有相同的高处平稳实现。

**验证规则。** 在 $V_L$ 中由 [25 第二节](25-feedback-and-choice.md) 有 $D\in\mathcal R_d$ 与 $\mathcal A\cap\mathcal R_d=\varnothing$。它们的 $Q$ 来自各自在外部或 $V_L$ 内的长图。这给出 $W$ 中的第一条。

取任意 $F,Y\in W$ 如第二条所述。由可定义性结论，在 $V_L$ 中可以对 $F,Y$ 用 25 第一节。由此得到 $B\in\mathcal A$ 和低族 $K$ 满足要求，且每张 $i\in K$ 在某个高处有固定 $d,B,F(B)$ 的初等延伸。将延伸限制到 $V_{d+1}$，即得指定的 $i^+$。这个限制的初等性是关于同一集合结构的绝对判断。$B,K$ 均在 $W$ 中，故

$$
                                W\models T(d).
$$

[25 第三节](25-feedback-and-choice.md) 的反例列在 $W$ 仍无选择函数。对这列的每个小于 $d$ 的下标族，其共同成员见证都在 $V_{d+1}$，所以交非空仍成立。

## 三　同一高度处没有短外图

仅从 $T(d)$ 就有

$$
        \neg\exists H\ \exists e:V_{d+1}\prec V_{H+1}
                                  \quad\operatorname{crit}(e)=d .
$$

否则由[旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 取禁止一切非平凡低图同时通过的测度列 $(D_n:n<\omega)$。以第二条中的常值函数给出谓词，编码所有 $(n,X)$ 满足 $X\in D_n$ 的关系。可用 $V_d$ 内的标签将一个序偶编码成 $V_d$ 的子集，编码与 $i^+$ 相容。于是对任何响应成员 $i$ 都有

$$
                        X\in D_n\iff i^+(X)\in D_n .
$$

按旧稿 63 最后一节递归取 $A\subseteq d$，满足
$\xi\in A\iff\xi\notin i(A\cap\xi)$。若移动点集在 $D_n$ 中大，$A$ 与 $i^+(A)$ 在该测度下的判断相反。因此 $F_i\in D_n$ 对每个 $n$ 都成立，矛盾。

所以第二节的 $\mathcal A$ 在 $W$ 中不再是“真实高处实现”的测度族。在 $V_L$ 中它的每个成员都由任意高处的整族实现。这种区别与两个模型拥有相同的 $d$ 完备超滤并不冲突。

## 四　同一个函数商上确界的共尾性发生变化

还是第二节的两个模型。令

$$
                           K_d=\sup_{B\in\mathscr U_d}
                              \operatorname{otp}({}^dd/B).
$$

各函数和各超滤完全相同。较大模型中的良序在较小模型中仍为良序，其序型不变，所以 $K_d$ 相同。对 $\Theta(X)$ 仍取从 $X$ 的子集满射可及的序数的上确界。

在 $V_L$ 中有 $\operatorname{cf}(K_d)=\omega$。这是[旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)的检验列论证。所用的 $\rho$ 层隔离、函数商及种子初段计算由 [20 第三节](20-virtual-support-at-the-first-target.md) 提供。取 $p(i)$ 作固定 $d$ 的低临界点自图，其中 $i$ 是原 10 的任一响应成员。应用尾图只需在 $d$ 上的超滤和秩结构以上、$L$ 以下取固定切点。若检验列的极限低于 $K_d$，该列可从一张 $d$ 完备超滤恢复，取上述尾图固定其秩便与旧稿 63 冲突。列本身由 $p$ 的有界资料在外部给出，作为 $K_d$ 以下的可数序数列确实属于 $V_L$。

相反，

$$
        W\models
             K_d=\Theta(V_{d+1}),\qquad \operatorname{cf}(K_d)=K_d .
$$

先从每个函数商的序号映射和 $V_d$ 内的函数图编码可知，$K_d$ 以下每个序数都可在 $W$ 中由 $V_{d+1}$ 的子集满射得到。若在 $W$ 中有 $V_{d+1}$ 的子集到 $K_d$ 的共尾函数，则在 $V_L$ 中有一个由允许参数定义的这种函数。依固定公式对可行的序数参数元组取最小者，只余 $d$ 和有限个 $V_{d+1}$ 参数。各输入均在

$$
                    T_p=\{p(f)(d): f:d\to V_d\}
$$

中，各输出也在其中，但 $T_p\cap K_d=\rho_d(D)<K_d$，矛盾。故不能有这样的共尾函数，既得 $\Theta$ 的等式，也排除了任何较短的共尾序列。

## 五　可在集合模型中看到这一分离

在 $V_L$ 中取充分高的封闭高度 $H<L$，使 $H>K_d+\omega$ 及上述各固定参数的秩。这样的高度无界，见 [24 第二节](24-finite-ordinal-parameters.md)。$V_H^W$ 是 ZF 传递集合模型，因为 $H$ 在 $W$ 中也封闭。规则 $T(d)$ 及第三、四节在 $W$ 一侧的结论仍成立。关于 $T(d)$ 的函数、图、超滤和相应集合结构均处于有界秩，关于没有短图的结论也可直接在该模型重作第三节。共尾性和满射界所需的函数及商也都在 $H$ 以下。较大模型中 $K_d$ 的可数共尾列与低处的短外图可另外选在 $V_L$ 内。

故 $V_L$ 有一个传递集合模型，和它共有 $V_{d+1}$ 及所有 $d$ 完备超滤，满足 $T(d)$，同时在短图的存在性和 $K_d$ 的共尾性上与它不同。因为 $V_d\prec V_L$，在 $V_d$ 内也有无界多个较低高度及相应的传递集合模型见证这种分离。这里是内模型推导，没有声称 $V_d$ 本身在这些较低高度直接满足 $T$。

反向的低处下界只用 $T$ 第一条。由 [19 第一节](19-separating-the-support-from-the-outer-map.md)，若 $T(d)$，则 $V_d$ 是 ZF 加无界多个 [11](11-normal-measure-on-families.md) 的 $N$ 见证的传递模型。
