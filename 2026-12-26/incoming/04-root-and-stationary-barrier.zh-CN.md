# 04　根、局部下降和一个精确的平稳障碍

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇是 ZF 下的条件分析。它没有排除 Reinhardt 基数或 [Q](../cross-checks/incoming/02-club-cuts.zh-CN.md)。主要结果在第 3 节，表明可数程序和低处参数的统一化可以做到哪一步。最后的无输出情形还在研究。

## 1　任意高图都给出小根

设 $y:V_H\to V_H$ 初等，$c=\operatorname{crit}(y)$。若 $\nu<H$ 是 $y$ 的固定极限点，$\nu>c$，$H$ 是极限，则存在 $z:V_\nu\to V_\nu$ 初等，$d=\operatorname{crit}(z)<c$，$z(d)=c$。任意预先给定的有限组 $a\in V_\nu$ 都可要求

$$
             a\in\operatorname{ran}(z),\qquad z(a)=y(a).
 \tag{1}
$$

还可对每个给定的 $y$ 固定的 $\Lambda<\nu$ 要求

$$
 z(\Lambda)=\Lambda,\qquad
 z(z\restriction V_\Lambda)=y\restriction V_\Lambda .
 \tag{2}
$$

这些要求都是 $V_H$ 中关于集合的断言，满足关系只用于其中有界的秩段。把整个存在断言沿 $y$ 搬运，其像由 $y\restriction V_\nu$ 自己见证。比如 (1) 的像要求 $y(a)$ 在值域且其值为 $y(y(a))$；(2) 的右端变为 $y(y\restriction V_\Lambda)$，刚好成立。初等性给出原断言。若把所有适用有界秩的方程一次编码，也得 $z\cdot z=y\restriction V_\nu$，但下文仅需 (1)–(2)。

一个可独立使用的变体如下。设 $x:V_K\to V_K$ 是另一张图，$K<\nu$，且 $\operatorname{crit}(x)=c$。不必假定两图有相同的低处限制。在 (1) 中加入 x 并取 $w=z^{-1}(x)$，则 $w$ 是高为 $K'=z^{-1}(K)$ 的自图，临界点为 $d$。对每个预先加到 (1) 的序数 $a$，若 $y(a)<K$ 则

$$
                 a<K',\qquad w(a)\le x(y(a)).
$$

因为 $z(w(a))=x(z(a))=x(y(a))$。单一参数可为一整列标记，长度小于 d 时对所有标记逐点有效。

## 2　统一的条件

固定以下数据。

1. 正则不可数 $\Omega$。存在 $\Lambda<\Omega$，任一以某个 $V_\xi$（$\xi<\Lambda$）的子集为定义域而值域在 Λ 的函数有界。Λ 为不可数极限。
2. $\theta<\Lambda$ 为不可数极限，$r=(r_i:i<\theta)\in V_\Lambda$ 为严格递增的不可数正则基数列。为最后一句方便，取 $r_1$ 为严格超过 $r_0$ 的最小正则基数。
3. Ω 上的 club 滤对由 $V_\Lambda$ 索引的交封闭。即若每个 $A_u\subseteq\Omega$ 都含一个 club，则 $\bigcap_{u\in V_\Lambda}A_u$ 含一个 club。此处不假设已给定选取各个 club 的函数。

第 3 条例如可由 [Goldberg，Theorem 3.3 和 Lemma 3.5](https://arxiv.org/pdf/2106.05916#page=12) 得到，条件是存在 almost supercompact η，不大于 Ω 且不小于 $\mathcal P(V_\Lambda)$ 的 Hartogs 数。其 Lemma 3.5 的核心是按某点落入哪些坏集来分类。每个出现的类别有最小点，故类别数可良序且严格少于 η。这一步避免选择任何一列坏 club。以下也可直接把第 3 条看作条件，不以外部文献为前提。

记 $\mathcal E_c(H)$ 为所有 $y:V_H\to V_H$ 初等、$c=\operatorname{crit}(y)<\theta$，并固定 $\Lambda,\theta,r$ 的图。这里 $H$ 是 $\Lambda+\omega<H<\Omega$ 的极限。对 $i<c$，$y$ 固定 $r_i$。

给 $q:V_\Lambda\to V_\Lambda$、$c<\theta$ 和 $a\in V_\Lambda$，定义可输出集合 $R(q,c,a)\subseteq c$，使用如下有限计算。

* 读到 $(0,i)$ 则可输出 $i$，只许 $i<c$。
* 读到 $(1,X)$ 则可任选 $u\in q(X)(c)$ 继续计算，把所得输出加一。函数值无定义时这一条无可用步。只保留仍小于 c 的输出。

只计有终点的有限计算。该关系可用有限链的存在表达，作为关于 $\Lambda,q,c,a$ 的集合定义。若 c 是初等图的临界点则为极限，故加一不越界。无输出本身是允许的。

定义 $G(c)$ 如下。对每个 $a\in V_\Lambda$，平稳多 H 有 $y\in\mathcal E_c(H)$，满足

$$
 \operatorname{cf} H>r_0,\qquad
 R(y|V_\Lambda,c,a)=\varnothing
 \quad\text{或有某输出 }i\text{ 使 }\operatorname{cf}H>r_i. \tag{3}
$$

首个共尾度条件总要成立。若有非平凡初等自图 $j:V_\Omega\to V_\Omega$ 固定 $\theta,\Lambda,r$，临界点 $c<\theta$，则 $G(c)$。事实上对给定 a 和有输出时的某个 i，取闭于 $j$ 的序数构成的 club，与任意要求的 club 相交，再取交中共尾度为 $r_{i+1}$ 的点 H；无输出取 $r_1$。共尾列可逐步取最小点。由于 $j$ 固定指定的共尾度，$j(H)=H$，从而 $j|V_H$ 可用。下文只以前述条件和某个 $G$ 成立为前提。

## 3　最小临界点必有一个无输出挑战

**定理。** 假定存在满足 G 的临界点，取最小的 c。则有 $a\in V_\Lambda$ 和一个 club $C\subseteq\Omega$，使 $H\in C$ 时，对 a 满足 (3) 的每个 $y\in\mathcal E_c(H)$ 都有

$$
             \operatorname{cf}H=r_1,\qquad R(y|V_\Lambda,c,a)=\varnothing .
 \tag{4}
$$

特别地，出现这样的高度的集合平稳。

**证明。** 对每个 $d<c$，取所有最小秩的失败参数为 $X_d$。失败指对该参数满足 (3) 的高度集合不平稳。即使 d 不是可用临界点，也可用同一定义。由 Λ 的闭性，$X=(X_d:d<c)\in V_\Lambda$。由第 3 条共同有 club $C_0$ 回避每一个 $d<c,u\in X_d$ 的成功高度。标号对可以编码为 $V_\Lambda$ 元素。

取 $a=(1,X)$，令 C 为 $C_0$ 的极限点所成 club。给定 $H\in C$ 及满足 (3) 的 y。

假如有输出且可以满足 (3)，则有 $u^*\in y(X)(c)$、$i<c$，使

$$
 i\in R(y|V_\Lambda,c,u^*),\qquad \operatorname{cf}H>r_{i+1}.
$$

在 $C_0\cap H$ 和闭于 y 的序数的交中，取 $\nu>\Lambda+\omega$、$\operatorname{cf}\nu=r_{i+1}$。具体地，递增地交替超过所需 club 的下一点与当前点的 y 像，取长度 $r_{i+1}$ 的连续构造的上确界即可。因 $y(r_{i+1})=r_{i+1}$，由连续性 $y(\nu)=\nu$。用第一节取得 $z$，令 $d=\operatorname{crit}(z)$，要求 (1) 对 X 和 r 成立，(2) 对 Λ 成立。于是

$$
   z(d)=c,\qquad z(X_d)=y(X)(c),\qquad z(z|V_\Lambda)=y|V_\Lambda .
$$

在高端“存在 $u^*\in y(X)(c)$，有一个输出 i 且 $r_i<\operatorname{cf}\nu$”需稍加措辞。$\nu$ 不属于 $V_\nu$，可以只把 $\delta=\operatorname{cf}\nu=r_{i+1}$ 作为低参数，要求 $z(\delta)=y(\delta)=\delta$；此要求可在 (1) 中一并加入。因此用 $z:V_\nu\to V_\nu$ 反射存在断言，有 $u\in X_d$ 输出某 $i'<d$，其中 $r_{i'}<\delta$。这使 $z$ 在 $\nu\in C_0$ 上成为低处禁用的见证，矛盾。并未要求特定 $u^*$ 预先在 z 的像中。

若 $R(y|V_\Lambda,c,a)=\varnothing$ 且 $\operatorname{cf}H>r_1$，改取 $\operatorname{cf}\nu=r_1$，仍按第一节取 z。由 $y(X)(c)$ 的所有元素均无输出，反射得 $X_d$ 的所有元素对 z 均无输出。$X_d$ 非空，仍与 $C_0$ 矛盾。故只剩 $r_0<\operatorname{cf}H\le r_1$，由所取相邻正则基数得 (4)。证毕。

Λ 的强闭性只用于打包 $X$，也可改为足够大的共尾度和有限元组的秩余量。

## 4　未过的检验

不能用“只允许对每张低图都能输出的总程序”抹去 (4)。要从 $X_d$ 中程序全为总的推出 $(1,X)$ 本身总，需要任意低图 $q:V_\Lambda\to V_\Lambda$ 都能断言 $q(X)(c)$ 中的程序对自己有输出。量化这些低图涉及再上一层。已有高图 y 能保证其自身低处限制上的某些传递，不能代替对任意 q 的检验。

也不能要求非空的低图族 Q 使每个 $q\in Q$ 都有某个足够高的扩张 $y$，满足 $q\in y(Q)$。这里 Q 不含恒等图。若 c 为其中最小临界点，取对应 q，则 $y(Q)$ 中最小临界点为 $y(c)>c$，矛盾。

最后，仅知两个 club 在高端可数共尾时不能保证交集无界，即使 $C_0\cap H$ 在 H 闭无界。若去掉 (3) 的首项而直接以无输出作成功，会在这里失效。
