# 126　每个相邻切点之间恰是一次超幂，整批模型沿同一条闭无界链连续迭代

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[124](124-one-internal-ultrafilter-reflects-the-whole-model-diagram.md) 的压缩可以同时对一条闭无界链进行。关键是选定见证规则，使得 [125](125-the-common-ultrafilter-is-missing-and-computes-the-next-cut.md) 中的 $\theta$ 恰为下一个切点，而非仅在两个切点之间。于是所有相邻转移都恰好是一次用该层内部函数作的超幂。以下在最大模型 $W$ 内计算，保留 124 的 $R=V_\eta^W,\mathcal A,H,K,E$ 及有限组参数。

## 一　采用结构内部的见证规则

在 $R$ 中用 $X,\mathscr U_d,R_d,F$ 四个初始参数，按 122 第三节取**类**定义的部分满射

$$
                            \mathrm{Ord}\times X\rightharpoonup R .
$$

这里在 $R$ 里按统一公式定义，在 $W$ 中用 $R$ 的满足关系读成集合 $g$。可这样做因为 $R\prec W$。这符合 124 的全部要求，并且有如下优点。对任意 $N\prec R$，若它包含上述四个参数和 $X$ 的每个成员，则它对 124 第二节的见证步骤封闭。最小可行序数标签在 $N$ 中，对于这个标签的每个合法 $X$ 输入，求值结果也在 $N$ 中。

选定如 124 的参数组 $p$，包括各初始参数、$\mathcal A,\chi,K,H,E,\lambda,D,d,\tau$ 及所需附加标记。还包括空表模型中 [32](32-uniform-coding.md) 的满射表 $\Pi$。对 $d<a<K$ 取

$$
              M_a=\operatorname{Hull}_{R,g}
                         (H_a\cup X\cup a\cup\{\text{所列参数}\}).
$$

$H_a=E[a\times X]$。这里把 $H_a,X,a$ 的所有成员放入，而 $H,X$ 本身由标记放入。每个 $M_a\prec R$ 且是小集。这些集合递增、在极限处连续，因为每步只用有限个已有参数。

令

$$
               C=\{a\in(d,K):M_a\cap K=a\}.
$$

逐个 $a$，$M_a\cap K$ 总是严格小于 $K$ 的初段。若 $\beta\in M_a\cap K$，用 $R$ 中 $X$ 的子集到 $\beta$ 的满射即可。将 $a$ 的全部成员纳入起始集合没有改变 124 的分歧点上的闭包，因为那些点已有 $a\subset H_a$。由连续性及 $K$ 正则，$C$ 闭无界。

若 $a\in C$，则 $M_a\cap H=H_a$，用 $E$ 的最小标签即可。同 124，此集传递，$H_a\cap\mathrm{Ord}=a$。记

$$
       r_a:\bar R_a\prec R,\quad\operatorname{ran}(r_a)=M_a,\qquad
       \bar{\mathcal A}_a=r_a^{-1}(\mathcal A),\qquad
       U_a^0=\{B\in\mathcal P(a)^{\bar R_a}:a\in r_a(B)\}.
$$

$r_a$ 是反向传递坍缩。它在 $H_a$ 恒等，临界点 $a$ 被送到 $K$。每个 $U_a^0$ 都在 $H$ 内，因为它在 $W$ 中是小传递集合 $\bar R_a$ 的一个子集。125 关于 $U^0$ 的论证只需这一定义、传递坍缩及初等性，不需要外部两图，也不需要全幂集上的超滤 $U$。故在 $C$ 的每一点均成立。124 的额外结论仍在平稳多点成立，此时 $U_a^0$ 可由属于 $H$ 的一张 $\mathcal P(a)^W$ 上的超滤延长。没有假定在所有点都有这种延长。

## 二　取一次种子就到下一个切点

取 $a\in C$。在 125 第三节取

$$
                  T_a=\{r_a(f)(a):f\in\bar R_a,\
                                            \operatorname{dom}(f)=a\}.
$$

则 $T_a\prec R$。令 $b=T_a\cap K$。按 125 有 $a<b<K,\ T_a\cap H=H_b$。

**定理。**

$$
                      T_a=M_b,\qquad b=\min(C\setminus(a+1)).          \tag{1}
$$

$T_a$ 含 $M_a$、全部 $b$、全部 $H_b$，并按第一节对见证步骤封闭。故 $M_b\subseteq T_a$。反向，$M_b$ 含 $M_a$ 与 $a$，故含所有求值 $r_a(f)(a)$。于是相等，特别 $b\in C$。若 $c\in C$ 且 $c>a$，同理 $M_c$ 也含 $M_a$ 与 $a$，故 $T_a\subseteq M_c$，即 $b\le c$。

对 $a<c$ 在 $C$ 中取

$$
                       l_{ac}=r_c^{-1}r_a:\bar R_a\prec\bar R_c .
$$

它在 $H_a$ 上恒等，临界点 $a$ 被送到 $c$，三角形交换，且

$$
                    B\in U_a^0\iff a\in l_{ac}(B)
                                  \quad(B\in\mathcal P(a)^{\bar R_a}).
$$

特别，当 $c=b$ 为相邻点时，

$$
             \bar R_b=\{l_{ab}(f)(a): f\in\bar R_a,\
                                     \operatorname{dom}(f)=a\}.
$$

由 (1) 和 125 的真值计算，$l_{ab}$ 恰是以 $U_a^0$ 为种子测度的良基超幂图，且有完整逐公式真值定理。不存在额外未被代表的部分。

## 三　连续性、共同转移和缺失的精确位置

若 $c$ 是 $C$ 的极限点，$M_c=\bigcup_{a\in C\cap c}M_a$。于是沿所有 $l_{ab}$ 的直极限传递坍缩恰是 $\bar R_c$。全链的直极限则为

$$
                  \operatorname{Coll}\left(\bigcup_{a\in C}M_a,\in\right).
$$

该并是 $R$ 的初等子结构，故全链良基且极限满足 ZF。这里给出了整个序数长度 $K$ 的连续迭代，测度在每一相邻步由外面指定，没有声称在初始小模型内有一张能递归生成这些测度的表。

所有转移同时搬运 $\bar{\mathcal A}_a$ 到 $\bar{\mathcal A}_b$，保持每个下标 $J$ 和每一条包含。对固定 $J$，把 $l_{ab}$ 限制到第 $J$ 座模型即为它的初等转移。若 $c$ 是极限切点，该座模型也正好是先前诸座的直极限传递坍缩。因为在 $R$ 内观察时，相关值域是 $A_J\cap M_a$，与递增并交换。不同 $J$ 的这些直极限自动在共同的大直极限中实现。

令 $b$ 是 $a$ 的相邻后继。由 125 可再加强为

$$
             U_a^0\notin\bar R_a,\qquad U_a^0\notin\bar R_b,\qquad
             (\forall\text{ 足够大的 }c\in C)\quad U_a^0\in H_c .
                                                                    \tag{2}
$$

第二项的理由是，若 $U_a^0\in\bar R_b$，则它在该模型中是 $\mathcal P(a)$ 的子集。由 $\Pi$ 表及 $a<b$，这个幂集在该模型中已有 $X$ 编号，故 $U_a^0\in H_b$。这违反 125 式 (4)，其中 $\theta=b$。最后一项则由 $U_a^0\in H$ 和 $E$ 的满射性。相同论证表明，任何在 $\mathcal P(a)^{\bar R_a}$ 上与 $U_a^0$ 一致，且仅含 $a$ 的子集的延长也不在 $\bar R_b$。

此处还能精确计算相邻两层的低谓词。对 $Y=X$ 或 $Y=\mathcal P(d)$，有

$$
 \mathcal P(Y)^{\bar R_b}=
       \{\{y\in Y:G(y)\in U_a^0\}:G\in\bar R_a,\
                                           G:Y\to\mathcal P(a)\}
                \supsetneqq\mathcal P(Y)^{\bar R_a}.
$$

这是 125 第四节，使用 $\theta=b$ 和各层内部遗传小结构的计算。特别，不能把这里的迭代当成每步在小模型内保留全部 $Y$ 上谓词的迭代。

任意有界一段的切点、传递模型、共同转移图和测度合成一张表，均在 $H$ 中。每个表项都遗传小，下标是小于 $K$ 的序数或其有界子集，故由 30 的小并封闭性。这些有界段因而全部属于空表模型。全链的表在 $W$ 中，未断言它也属于空表模型。
