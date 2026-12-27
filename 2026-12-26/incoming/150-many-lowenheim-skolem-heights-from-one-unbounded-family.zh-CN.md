# 150　一个无界首跳族已在短外图目标中给出无界多低秩收集高度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

以下三篇只假设

$$
 p:V_{d+1}\prec V_{L+1},\qquad\operatorname{crit}(p)=d,
\tag{P}
$$

以及一族 $V_d$ 初等自图 $\mathcal F$，具有共同临界点 c、无界首跳集 S，满足[07](../stronger-ranks/07-stationary-equations.md) 的第一式

$$
       i(c)<j(c)\quad\Longrightarrow\quad
       (\forall x\in V_{c+1})\ i(j(x))=j(x).
\tag{F}
$$

不要求 S 平稳，不要求第二式，不要求对任意谓词有族，不要求 p 在 $V_{d+2}$ 上有定义。事实上本篇只用第一式中 $i(j(c))=j(c)$ 这一项。d 和 L 均封闭，且 $V_d\prec V_L$ 为普通包含，因 p 在 $V_d$ 上逐点恒等。

## 一　所需的局部 Löwenheim–Skolem 条件

在一个完整的 ZF 秩段内，对高度 b 使用下述条件。对每个 $\gamma<b$、每个封闭高度 $\Gamma>b$ 及每个 $x\in V_\Gamma$，存在

$$
      M\prec V_\Gamma,\qquad V_\gamma\subseteq M,\qquad x\in M,
      \qquad {}^{V_\gamma}M\subseteq M,\qquad
          \exists\nu<b\quad V_\nu\twoheadrightarrow^*M .
\tag{1}
$$

这里对封闭高度用原工程的约定，任何从更低秩段的子集到该高度的函数都有界。星号表示可从相应集合的某个子集满射。条件 (1) 是一阶的，因其只问集合结构的满足关系，并没有量化所在秩段自身的真值。后面的证明只用这个局部条件，不需要把它同文献中其他版本的 Löwenheim–Skolem 基数逐个等同。

**定理。** 每个 $b\in S$ 都在 $V_d$ 中满足 (1)，也都在 $V_L$ 中满足 (1)。这两个模型都认为封闭高度无界。特别是在 $V_L$ 中，(1) 的目标 $\Gamma$ 可远高于 d，而这样的 b 在 d 以下无界。

**证明。** 先在 $V_d$ 验证。各首跳为封闭高度，这是由临界点的封闭性和初等性得到的，也可在下述转移图上直接用临界点性质。给 $b=i(c)$，取 $j(c)>\Gamma$。由 (F)，

$$
                      h=i\cdot j,\qquad
       \operatorname{crit}(h)=b,\qquad h(b)=i(j(c))=j(c)>\Gamma .
$$

在 $V_d$ 中，用 $N=h[V_\Gamma]$ 作为关于 $h(b),h(\Gamma),h(x)$ 的目标见证。它是 $V_{h(\Gamma)}$ 的初等子结构，包含 $h(x)$ 及整个 $V_\gamma$，且由 $V_\Gamma$ 编号。h 本身可以在 $V_d$ 外部，但这个有界限制及其像都在 $V_d$ 中。

若 $f:V_\gamma\to N$，沿 h 的单射限制得到唯一 $g:V_\gamma\to V_\Gamma$，使 $h(g(z))=f(z)$。$\Gamma$ 封闭，故 g 的值秩共同有界于 $\Gamma$，从而 $g\in V_\Gamma$。h 逐点固定 $V_\gamma$ 且固定它本身，所以 $f=h(g)\in N$。这得到完整的函数闭包。沿 h 反射即得 (1)。

首跳给出 $V_d$ 中无界多封闭高度。由 $V_d\prec V_L$，无界性与 (1) 对每个指定 b 都传入 $V_L$，证毕。

## 二　逐点固定一族对象的代价

下面用 [Goldberg, *Even ordinals and the Kunen inconsistency*, Lemma 5.15](https://arxiv.org/pdf/2006.01084#page=39) 的思路。这里要求更强的逐点固定，故可以直接用部分满射的最低层，毋须处理一张双射的外部像。具体证明如下。

设 $q:V_L\prec V_L$，临界点 a，且

$$
                  a<b<q(a),\qquad V_L\models (1)\text{ 对 b 成立}.
$$

若 $Y\in V_L$ 满足 $q(Y)=Y$ 且每个 $y\in Y$ 均固定，则

$$
                   \boxed{\exists\alpha<a\quad V_\alpha
                                                \twoheadrightarrow^*Y .}
\tag{2}
$$

取足够高的封闭 $\Gamma<L$，在 (1) 里用 $\gamma=a,\ x=Y$，置 $Z=M\cap Y$。如果 Z 已是某个 $V_\alpha$，$\alpha<a$，的部分满射像，那么 $Z\in M$。确实，若 Z 非空，将这张部分满射在域外填入任一实际值，扩成 $V_a\to M$ 的函数。它属于 M，且值域恰为 Z。空集情形显然。由 $Y,Z\in M$ 及初等性，若 $Y\setminus Z$ 非空，就会有属于 M 的这样的元素，与 Z 的定义相反。故 $Z=Y$，(2) 已证。

否则令 $\xi$ 为可部分满射到 Z 的首个秩层号。由 $Z\subseteq M$ 及 (1)，

$$
                            a\le\xi\le\nu<b<q(a).
$$

但是 $q(Z)=Z$，因为 Z 是 Y 的子集，q 固定 Y 也逐点固定 Y 的全部元素。因此 $q(\xi)=\xi$，与 $q(\xi)\ge q(a)>\xi$ 冲突。

## 三　额外的小收集

在 $V_L$ 中，若 $I\in V_d$ 且 $(A_i:i\in I)$ 是任意非空集合表，则有 $\nu<d$ 和部分函数 $v:V_\nu\rightharpoonup\bigcup_i A_i$，其值域同时命中每个 $A_i$。

取 $\gamma<d$ 使 $I\subseteq V_\gamma$，取 $b\in S$ 超过 $\gamma$。对足够高的封闭高度用 (1)，使 M 含整张表且包含 $V_\gamma$。现在每个 $i\in I$ 均在 M 内，故由初等性有 $M\cap A_i\ne\varnothing$。将 M 的低秩部分满射限制到命中元素即可。这里不需要逐个选择这些元素。表的秩可以高于 d，不用先假定表在 p 的定义域中。
