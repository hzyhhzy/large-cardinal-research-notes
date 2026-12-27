# 11　以整个平稳族为取样对象的正规超滤

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

背景为 ZF。使用 [01](01-common-support.md) 的封闭高度与 [07](07-stationary-equations.md) 的两条方程。本篇给出一个位于 07 和 [10](10-outer-measure.md) 之间的原则。下文证明的是假设之间的推导，并未建立相容性。

## 一　新原则

对封闭高度 $a$，记 $\mathcal D_a$ 为所有能由

$$
 p:V_{a+\omega\cdot2}\prec V_{b+\omega\cdot2},\qquad
 \operatorname{crit}(p)=a,\quad p(a)=b
$$

在种子 $a$ 处导出的超滤。它是集合。每个 $D\in\mathcal D_a$ 都正规，含全部闭无界集。

令 $\mathcal I_a$ 的元素为二元组 $z=(K,D)$。其中 $K$ 是 $V_a$ 上有共同临界点 $c(z)$、满足 07 两条方程的一族初等自图，$D\in\mathcal D_a$，跳点集 $S_K\in D$。暂不指定额外谓词。固定 $X\subseteq V_a$，说 $z$ 保持 $X$，指 $K$ 中每张图都保持 $X$ 作谓词。这里对任何单独 $z$ 都允许同时有许多被保持的 $X$。

考虑如下原则 $N(a)$。存在 $\mathcal I_a$ 上的超滤 $W$，满足以下要求。

1. 对每个 $X\subseteq V_a$，保持 $X$ 的 $z$ 在 $W$ 下几乎处处。
2. $W$ 对每个由 $V_a$ 中某集合编号的既有大集族封闭取交。若函数 $f$ 满足 $f(z)\in V_{c(z)}$ 在 $W$ 下几乎处处，则 $f$ 在 $W$ 下几乎处处为常值。
3. $U=c_*W$ 属于 $\mathcal D_a$。

第二条的正规性仅针对小于取样临界点的秩。它不对 $V_{c(z)+1}$ 中任意值作出同一断言。事实上第三条对第二条给出了锋利的限制，见第五节。

## 二　临界点投影恰好等于所取测度的平均

若 $B\subseteq a$，则在 $W$ 下几乎处处

$$
                           B\in D\ \longleftrightarrow\ c(z)\in B .
$$

因为几乎每个 $z$ 都保持 $B$，故 $S_K$ 上的取值常等于 $B$ 在 $c(z)$ 处的取值。于是

$$
             U=\{B\subseteq a:\{(K,D): B\in D\}\in W\}.
$$

两个运算的来源不同。左边只读共同临界点，右边只读整张测度。

写 $G$ 为 $W$ 在 $\mathcal D_a$ 上的投影。对每个 $X\subseteq V_a$，令 $R_X$ 为所有 $D\in\mathcal D_a$ 中有某一保持 $X$ 的 $K$ 使 $(K,D)\in\mathcal I_a$ 者。则对每个 $X$ 有 $R_X\in G$，而 $G$ 的平均是 $U$。若 $G$ 主，则主点必为 $U$，且 10 在 $a$ 成立。若 $G$ 非主，我们不能将 $\forall^G D\,\exists K$ 交换成 $\exists K\,\forall^G D$。

## 三　由 10 制造低处真正的 $W$

**定理。** 若 10 在 $\Theta$ 成立，则平稳多个 $a<\Theta$ 满足 $N(a)$，且这一点在 $V_\Theta$ 中也成立。事实上第一轮任取的族的共同临界点都可以作 $a$。

记 10 的共同外测度为 $D_0$。先求任意一个响应 $K$，令其临界点为 $a$，跳点集为 $S$。由 [09](09-external-coding.md) 的外部编码，存在 $C\subseteq V_\Theta$ 编码 $K$ 的全体成员及其求值关系。具体可用每个 $i\in K$ 在其跳点以后首个跳点 $b$ 处的限制 $(b,i\restriction V_b)$。晚于该跳点的过渡保持 $i$，故此码唯一确定 $i$。同一 $C$ 另标出 $a,S$。

再取 10 对 $C$ 的响应 $K'$，其临界点为 $d$，跳点集为 $S'$。由于 $S'\in D_0$ 且 $S\in D_0$，可取共同跳点。相应的 $K'$ 成员保持 $S$，故 $d\in S$。取 $j\in K$ 使 $j(a)=d$。记

$$
 B=\{X\subseteq d:d\in h(X)\}\qquad(h\in K').
$$

这张测度与 $h$ 无关，见 [05](05-coherent-family.md)。并且 $S\cap d\in B$，因为 $h(S\cap d)=S\cap h(d)$ 且 $d\in S$。在 $V_\Theta$ 内 $B\in\mathcal D_d$，以任一 $h$ 的有界限制即可作证。

将早于 $j$ 的所有 $i\in K$ 限制到 $V_d$，得到 $H$。它们均固定 $d$，限制保持两条方程，且跳点集是 $S\cap d$。所以 $z_*=(H,B)\in\mathcal I_d$，且 $c(z_*)=a$。对每个 $X\subseteq V_a$，这个**相同**的 $z_*$ 保持 $j(X)$，因为第一条方程给出 $i(j(X))=j(X)$。

现在暂在 $V_\Theta$ 中理解 $\mathcal I_a$ 及 $\mathcal D_a$。定义

$$
                  W=\{A\subseteq\mathcal I_a:z_*\in j(A)\}.
$$

这确是 $\mathcal I_a$ 上的超滤，因为 $j(\mathcal I_a)=\mathcal I_d$。所有这些集合以及 $W$ 的秩都小于 $\Theta$，故 $W\in V_\Theta$。第一条由上一段给出。第二条由 $j$ 逐点固定 $V_a$ 得出。尤其若 $f(z)\in V_{c(z)}$ 几乎处处，则 $j(f)(z_*)\in V_a$，故这个值本身就是 $f$ 的几乎处处常值。最后

$$
              c_*W=\{X\subseteq a:a\in j(X)\}=U_K
$$

是原来 $K$ 的共同测度。$j$ 的有界限制证明它属于 $\mathcal D_a$。也可在外部验证平均等式。每个 $h\in K'$ 将 $j$ 的编码送到某个成员 $k\in K$ 的编码。对每个 $\xi<\Theta$，$h(j\restriction V_\xi)=k\restriction V_{h(\xi)}$，从而 $k=h\cdot j$。于是对 $X\subseteq a$ 有

$$
 j(X)\in B\iff d\in h(j(X))\iff d\in k(X)
 \iff a\in k(X)\iff X\in U_K.
$$

中间用了 $k(a)=h(d)>d$ 和 $j(k(X))=k(X)$。

若在全宇宙计算 $\mathcal D_a$，可能因允许更高的外图而变大。将 $W$ 沿原取样空间到新取样空间的包含映射推前即可。最初的 $K$ 可以为任意事先给定的闭无界集作响应。共同临界点落在该集内的论证见 01，故得平稳性。

## 四　模型下界

若 $N(a)$ 成立，对任意 $X\subseteq V_a$，可取一个保持 $X$ 的 $(K,D)$。特别地，07 在 $a$ 成立。设 $b=c(K,D)$，$S=S_K$。由导出 $D$ 的外图及 $S\in D$，有

$$
 \{\eta\in S:S\cap\eta\text{ 在 }\eta\text{ 中平稳}\}\in D.
$$

这里用到目标是足够高的满秩段，可以正确判定 $S$ 在 $a$ 中平稳。取 $j\in K$ 跳到这样的 $\eta$，限制所有更早成员到 $V_\eta$。它们的跳点集在 $\eta$ 平稳，且对每个 $Y\subseteq V_b$ 同时保持 $j(Y)$。沿 $j$ 分别拉回各个 $Y$ 的存在断言，得到 $07(b)$。

用 $X$ 标记任意闭无界集，得到平稳多个这样的 $b$。因此存在如下传递模型推论。

$$
\begin{aligned}
 10(\Theta)&\ \Longrightarrow\
 V_\Theta\models\mathrm{ZF}+\text{“有无界多个 }a\text{ 满足 }N(a)\text{”},\\
 N(a)&\ \Longrightarrow\
 V_a\models\mathrm{ZF}+\text{“有无界多个 }b\text{ 满足 07”}.
\end{aligned}
$$

前面所得平稳性是在外部对每个闭无界集说的。后一推论只用了第一条和取样空间的定义。

## 五　两条边界

若第二条还对 $f(z)\in V_{c(z)+1}$ 的任意值成立，取 $f(z)=c(z)$ 就与 $c_*W$ 非主矛盾。在这一层可以证明一个更合适的条件。若 $f(z)\subseteq V_{c(z)}$，令

$$
 Y=\{x\in V_a:\{z:x\in f(z)\}\in W\}.
$$

则 $f(z)=Y\cap V_{c(z)}$ 几乎处处。若几乎处处有非空对称差，取对称差中元素秩的最小值。它严格小于 $c(z)$，故由正规性可固定为某个 $\xi<a$。对每个 $x\in V_{\xi+1}$，$f(z)$ 和 $Y$ 在 $x$ 处几乎处处一致。由第二条可将全部这些一致集同时取交，与最小秩是 $\xi$ 矛盾。此处没有从每个非空对称差挑一个点。

若换成 $f(z)\subseteq V_{c(z)+1}$，要求 $f(z)=Y\cap V_{c(z)+1}$ 几乎处处，取 $f(z)=\{c(z)\}$ 即矛盾。任意两个不同临界点处的这些截段都互不相容。

还不能把 10 的“共同外测度支持每个输入”当作每个输入都从某个固定选择函数得到一个跳点上的代表。后者与 [10 第二节](10-outer-measure.md) 的可数检验冲突。这里 $W$ 给每个取样点一个完整的族，完全没有选取族内的一张图。
