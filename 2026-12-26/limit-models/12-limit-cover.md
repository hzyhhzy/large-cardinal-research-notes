# 首次极限扩张的统一覆盖及非平稳商

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿使用 [Schlutzenberg，Theorem 4.2、Lemma 6.4](https://arxiv.org/pdf/2006.01077#page=20) 的 proper 迭代及稳定性结论。动机来自 [主稿 22 §3](../main/22-intersection.md) 的同时搬运。对于基模内的函数，可以只搬运一个定义的序数参数，得到**定义域不受限制**的覆盖。

## 1　统一记号

先按 [主稿 22](../main/22-intersection.md) 取 $M=L(X)$，$X=V_{\lambda+1}$，$J$ 为 proper I0 嵌入，临界列上确界为 $\lambda$。以下同样适用于 [主稿 12](../main/12-determinacy-with-i0.md) 的 relevant triple，即把 $M,X$ 换为 $K_0,B$，把 $J$ 换为该稿所取 proper 部分，另一种可用底集见 [确定性 09](../determinacy/09-i0-low-ranks.md)。不在 $M$ 内假定 $X$ 可良序。记

$$
  P=M_\omega=L(X_*),\quad X_*=I_0(X),\quad
  G=P[J_\omega],\quad
  I_n=I_{n,\omega}:M\to P,\quad
  s=\widehat I_{\omega,\omega+\omega}:G\to G'.
$$

有 $P\subseteq G\subseteq M$。以下两点是 [Schlutzenberg §6，特别是 Lemma 6.4](https://arxiv.org/pdf/2006.01077#page=32) 的用法。

1. $s$ 是在 $G$ 中由集合参数可定义的初等映射。尤其其在每个 $G$ 集合上的图及其逆向读值可在 $G$ 中使用。
2. 对每一个 $x\in G$，有

$$
                     I_n(x)=s(x)\qquad\text{对充分大的 }n .
                     \tag{1}
$$

   界可以依赖于 $x$。所有序数属于 $G$。

$\langle I_n|X:n<\omega\rangle\in M$。对原始 $X$ 可看 [主稿 06](../main/06-stationary-at-the-limit.md)。对两种底集也有共同证明。有限移位 $J_n|V_\lambda^M$ 的图由第一个图按有界限制取并，逐次作低秩应用而在 $M$ 中形成全列。具体是 $a_{n+1}=a_n^+(a_n)$，其中 $a_n=J_n|V_\lambda^M$，$a_n^+(u)=\bigcup_{\xi<\lambda}a_n(u\cap V_\xi^M)$ 用于 $u\in X$，图用有限标记编码。参见 [主稿 19 §2](../main/19-i0-nonreflection.md)。在 $M$ 中坍缩低秩集合 $V_\lambda^M$ 沿这些有限移位形成的直接极限。它在外部就是 $V_{\lambda_*}^{P}$，其中 $\lambda_*=I_0(\lambda)$，因为每个目标元素都有有限阶段代表。故该关系良基、外延，坍缩和各低秩图在 $M$ 中。最后用 $\operatorname{cf}^M\lambda=\omega$ 得 $I_n[\lambda]$ 在 $\lambda_*$ 共尾，再逐项取并，给出所需序列。这个证明不需要 $I_n|\Theta\in M$。

立即有

$$
                 X_*=\bigcup_{n<\omega}I_n[X],\qquad
                 M\models X\twoheadrightarrow X_* .
                 \tag{2}
$$

第一式同样由直接极限的有限阶段表示给出。第二式用 $X$ 上的有限标记。因此

$$
            \theta:=\Theta_X^M=\Theta_{X_*}^P=\Theta_{X_*}^G .
            \tag{3}
$$

确实，$G$ 与 $P$ 的 $X_*$ 的幂集相同，预良序编码给后一个等号。中项等于 $I_0(\Theta_X^M)$ 因而不小于首项，而 $P$ 里有的每个 $X_*$ 满射都能在 $M$ 内用 (2) 接在 $X$ 之后。这里 $\Theta$ 总指不能由所示底集满射的最小非零序数。它在三个模型中都正则，且各自的底集都不共尾映到它。可用 [10 §3](10-top-coloring.md) 的定义码表证明，其中 $G$ 允许整个移位谓词作附加参数。

## 2　将单个对象的像放进一个小族

**引理。** 对每个 $f\in M$，有 $P$ 中由 $X_*$ 满射的集合 $\mathcal H$ 包含一切充分晚的 $I_n(f)$，并且

$$
                         (I_n(f):n<\omega)\in M .
$$

在 $M$ 中取 $f$ 的一个定义，使用序数元组 $\vec\rho$ 和 $b\in X$ 及底集 $X$。可固定构造阶段和定义码，用相应集合结构的满足关系。充分晚时 $I_n(\vec\rho)=s(\vec\rho)$，故在 $P$ 中固定这些序数及底集 $X_*$，把最后的 $X_*$ 参数遍历，取所有成功输出，无解时置空。由初等性，该族包含所有这些 $I_n(f)$。回到 $M$，用已知的 $(I_n(b))$ 通过同一解码算出整个尾列。把有限个例外作为参数补上即得全列。由 $P\subseteq M$，这里所有有限个例外都在 $M$。

## 3　任意大定义域的一致覆盖

**定理。** 任取 $C,Z\in G$。

* 若 $f:C\to Z$ 属于 $M$，有 $G$ 中一个由 $X_*$ 满射的部分函数族 $\mathcal K$，各成员从 $C$ 的子集到 $Z$，以及 $M$ 中的序列 $(h_n:n<\omega)$，各项属于 $\mathcal K$，满足

$$
       u\in G,\quad u\subseteq f
       \quad\Longrightarrow\quad
       \forall^\infty n\ (u\subseteq h_n).                           \tag{4}
$$

  因而它们不仅逐点最终相等，对 $G$ 中包含于 $f$ 的任意子图也最终一致。若 $Z\ne\varnothing$，可补默认值成为全函数。
* 若 $f:C\times X\to Z$ 属于 $M$，也有 $G$ 中一个由 $X_*$ 满射的部分函数族 $\mathcal K$，使

$$
             \forall c\in C\ \forall x\in X\
             \exists h\in\mathcal K\quad h(c)=f(c,x).                \tag{5}
$$

**证明。** 用第 2 节取 $\mathcal H$，把有限个早期 $I_n(f)$ 也加入。对 $g\in\mathcal H$ 在 $G$ 内定义部分函数

$$
            h_g(c)=z\iff g(s(c))=s(z),\qquad c\in C,\ z\in Z ,
$$

不合函数类型的 $g$ 给空图，参数不在定义域时保留未定义。$s$ 为单射，故无歧义。取 $h_n=h_{I_n(f)}$。这些图在 $G$ 中形成一个由 $X_*$ 满射的族。所用的 $s|C,s|Z$ 都是 $G$ 集合，所以由第 2 节给 $M$ 中的整列。对任一 $u\in G,\ u\subseteq f$，由 (1) 有

$$
                         s(u)=I_n(u)\subseteq I_n(f)
$$

对充分大的 $n$ 成立，这直接给 (4)。允许 $u$ 是任意大子图的关键是只对 $u$ **作为一个对象**使用稳定性。

第二种情形，取 $(g,v)\in\mathcal H\times X_*$ 并用

$$
                   h_{g,v}(c)=z\iff g(s(c),v)=s(z).
$$

给定 $c,x$，令 $z=f(c,x)$。取 $n$ 充分大使 $I_n(c)=s(c)$，$I_n(z)=s(z)$。则 $(g,v)=(I_n(f),I_n(x))$ 符合要求。这里不要求 $I_n(x)$ 最终稳定。有限次乘积仍由 $X_*$ 满射，故得 (5)。证毕。

**推论。** 对非空 $C,Z\in G$，有

$$
          M\models C\times X\twoheadrightarrow Z
             \quad\Longleftrightarrow\quad
          G\models C\times X_*\twoheadrightarrow Z.                  \tag{6}
$$

正向用 (5) 的全部输出，负向用 (2)。因此对任意 $G$ 中的集合，其可由序数乘底集满射的最小序数在两边完全相同。定义域 $C$ 不限于序数，$Z$ 的秩也不受限。

更一般地，若 $R\subseteq C\times Z$ 属于 $M$，每个非空截面 $R_c$ 在 $M$ 中被 $X$ 满射，则有 $G$ 内的关系 $R'\supseteq R$ 满足其全部非空截面可统一由 $X_*$ 满射。事实上在 $M$ 内对每个 $c$ 取允许一个底集参数的最小成功满射定义码，保留该码一切成功参数和全部输入。用 $X\times X$ 的编码便得到一个 $C\times X$ 上的函数，非空截面处恰给出该截面，空截面补默认值。再用 (5) 即得。$Z=\varnothing$ 时直接取空关系。

## 4　大基数处的共尾度和全部平稳集

这里“大”只指至少为 $\theta$，不另加大基数假设。$G$ 中每个基数 $\xi\ge\theta$ 在 $M$ 仍是基数。对 $\theta$ 已由 (3) 得到。若 $\xi>\theta$，且 $M$ 中有 $\alpha\twoheadrightarrow\xi$，其中 $\alpha<\xi$，则 (6) 在 $G$ 给出 $\alpha\times X_*\twoheadrightarrow\xi$。每个固定第一坐标的像按自然序的序型小于 $\theta$。在 $G$ 中按此序逐行展开即有 $\alpha\times\theta\twoheadrightarrow\xi$，矛盾。这里仅对两个可良序集合用基数乘法。

若 $\operatorname{cf}^G\eta\ge\theta$，则

$$
                 \operatorname{cf}^M\eta=\operatorname{cf}^G\eta .
$$

事实上每个 $f:C\to\eta$ 属于 $M$、$C\in G$ 时都受某个 $G$ 中同域函数逐点严格控制。用第 3 节的族，对每个 $c$ 取全部定义值加一后的上确界。由于 $X_*$ 的任何序数值域序型小于 $\theta$，该界严格低于 $\eta$。特别地 $M$ 若有更短共尾列就给出 $G$ 中同样短的共尾列。

对这样的 $\eta$，$M$ 中每个 club 都包含一个 $G$ 中的 club。这里要对**奇异** $\eta$ 注意闭点集的论证。取 $G$ 中从 $\chi=\operatorname{cf}^G\eta$ 到 $\eta$ 的严格递增连续共尾函数 $d$。给定 $M$ 中 $\eta$ 上的 club $C$，在 $M$ 内 $d^{-1}[C]$ 是 $\chi$ 上的 club。用上一段在正则 $\chi$ 上控制下一点函数，得 $G$ 中落在这个逆像内的极限闭点 club，取其 $d$ 像即得。因此 $G$ 中的任一 $\eta$ 的子集在 $G$ 和 $M$ 中的平稳性相同。所有中间的 ZF 内模型也有相同的判定。

这与 [iterations 14 §6](../iterations/14-shifted-nonreflection.md) 兼容。该稿对 HOD 共尾度分层还给出了像集的精确判据。本节只说 $G$ 和 $M$ 对 $G$ 中的所有集合判定相同，不断言 $P$ 到 $G$ 或 $M$ 到 $M[J]$ 保持平稳性。只看 $\eta=\theta$ 时，由 [主稿 19 §1](../main/19-i0-nonreflection.md) 的 HOD 子 club 和 $\mathrm{HOD}^M\subseteq G$ 也能得到这个平稳性结论。

## 5　任意新集合的最终判据

固定 $\operatorname{cf}^G\eta\ge\theta$。若 $A\in M,\ A\subseteq\eta$，在 $M$ 里有序列

$$
                 A_n=\{\alpha<\eta:s(\alpha)\in I_n(A)\},\qquad A_n\in G.
$$

逐点最终与 $A$ 相同。对每个 $C\in G$，若 $C\subseteq A$，则 $C\subseteq A_n$ 最终成立。若 $C\subseteq\eta\setminus A$，则 $C\cap A_n=\varnothing$ 最终成立。证明同 (4)，对 $C$ 整体用 (1)。

有精确等价

$$
 \begin{split}
  A\text{ 在 }M\text{ 平稳}
    &\iff \text{充分晚的每个 } A_n\text{ 在 }G\text{ 平稳}\\
    &\iff \text{无穷多个 } A_n\text{ 在 }G\text{ 平稳}.
 \end{split}                                                        \tag{7}
$$

若 $A$ 非平稳，第 4 节给 $G$ 中的 club 避开 $A$，因而避开充分晚的 $A_n$。若 $A$ 平稳，写

$$
                  A=\bigcup_{m<\omega}\ \bigcap_{n\ge m}A_n .
$$

由 $M$ 中的 DC 和共尾度不可数，右边某个交在 $M$ 平稳。后续每一项在 $M$ 都平稳，故在 $G$ 也平稳。这里使用的 DC 对原 $M$ 可由外部可数 $X$ 列编码证明，$K_0$ 版见主稿 10。

对两集合的差套用 (7)，可得 $A\subseteq_{\rm NS}B$ 当且仅当 $A_n\subseteq_{\rm NS}B_n$ 对充分大的 $n$ 成立。由于 $I_n(\eta)=s(\eta)$ 最终成立，这一逐集合的序列表示在有限布尔运算下相容。它对 $G$ 中的旧集最终就是常值列。

## 6　模有限后是 $M$ 中的一张表

不要求 $M$ 内同时取得每个 $I_n(A)$ 的准确值。我们证明在 $M$ 中有两个布尔单射

$$
 \begin{split}
 \mathcal P^M(\eta)&\longrightarrow
                (\mathcal P^G(\eta))^\omega/\mathrm{Fin},\\
 \mathcal P^M(\eta)/\mathrm{NS}_\eta^M&\longrightarrow
                (\mathcal P^G(\eta)/\mathrm{NS}_\eta^G)^\omega/\mathrm{Fin},
 \end{split}
$$

在 $G$ 的旧集和旧类上均为对角嵌入。第一个映射对任意 $Y\in G$ 代替 $\eta$ 也成立。第二个仍用 $\operatorname{cf}^G\eta\ge\theta$。右侧的序列空间和模有限均在 $M$ 计算。

在 $M$ 中用统一构造码解码 $A=\pi^M(\rho,b)$，$b\in X$。按第 2 节，列

$$
                T_n=\pi^P(s(\rho),I_n(b))
$$

与 $(I_n(A))$ 最终一致，错误码输出空集。$P=L(X_*)$ 及整列 $I_n|X$ 都可在 $M$ 中使用。所有序数上的 $s$ 值在 $M$ 中可由 [Schlutzenberg Lemma 6.2](https://arxiv.org/pdf/2006.01077#page=32) 的最终值公式统一读出。若只要上述集合上的映射，也可先为全部输入用最小代码取统一序数界，再用 $G$ 中这一段的 $s$ 图。

用 $s|Y$ 对 $T_n$ 取逆像并保留所得列的模有限类。不论用哪个正确代码，结果相同，所以全表由唯一性在 $M$ 中形成。逐点最终相等给第一个单射，(7) 给第二个，有限布尔运算由 $I_n$ 的初等性及 $I_n(Y)=s(Y)$ 最终成立而保持。这里不声称任取一列等价类的任意代表逐项作可数并都相容。也没有得到 $I_n|\theta\in M$。
