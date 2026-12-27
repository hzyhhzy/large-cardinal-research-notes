# 在 $B$ 上同时反射所有有界结构

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [10](../main/10-canonical-transfer.md) 的假设、记号和输入，特别是手稿 *A canonical model of set theory* 与 [Cramer, Definition 3.2 和 Theorem 3.7](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=20)。以下结论只需 $K_0=L(B)$，不要求 $W$ 上已有一个可用的测度。

## 1　外层统一反射

令 $X=V_{\lambda+1}, M=L(X), H=J_\Theta(X)$，$W=N^{V_\lambda}, B=V_{\lambda+1}^{K_0}$。对 $\gamma<\lambda$ 记

$$
 X_\gamma=V_{\gamma+1},\qquad W_\gamma=V_\gamma^W,\qquad
 B_\gamma=V_{\gamma+1}^W .
$$

这里 $\lambda$ 参数下写 $W,B$；不假定 $B$ 是 $W$ 的元素。对 $g:B_\gamma\to B$ 记

$$
                  [g]=\{(b,t): b\in B_\gamma,\ t\in g(b)\}.
$$

从这个集合和定义域可恢复 $g$，空值亦可。

**命题 1。** 有共尾多的 $\delta<\lambda$ 满足 $V_\delta\prec V_\lambda$ 及如下统一性质。任取 $\beta<\delta$ 和在 $H$ 中的一个结构

$$
        \mathcal T=(T,\in,\lambda,V_\lambda,X,W,B,\ldots)
$$

其中 $T$ 传递，列出的常量在 $T$ 内，可有任意给定的可数列附加常量和有限元关系。存在 $M$ 中的初等嵌入

$$
 e:(T',\in,\gamma,V_\gamma,X_\gamma,W_\gamma,B_\gamma,\ldots)
        \longrightarrow \mathcal T
$$

满足

* 源结构属于 $V_\delta$，$T'$ 传递；
* $\beta<\kappa=\operatorname{crit}(e)<\gamma<\delta$，$e(\kappa)=\delta$；
* $V_\kappa\prec V_\gamma\prec V_\lambda$，$\operatorname{cf}(\gamma)=\omega$；
* $[e|B_\gamma]\in B$。

可以要求 $\delta$ 在 $V_\lambda$ 中 extendible。性质按每个 $\delta$ 对**全部**上述结构成立，嵌入可随结构及 $\beta$ 而变。没有给出选取嵌入的统一函数。

### 统一反例的编码

若从某个 $\zeta<\lambda$ 起没有这样的 $\delta$，则对每个高于 $\zeta$、满足 $V_\delta\prec V_\lambda$ 且在 $V_\lambda$ 中 extendible 的 $\delta$，取反例 $(\beta_\delta,\mathcal T_\delta)$。可把整列反例放入 $H$。

具体地，由 [01](../main/01-escape-and-stationarity.md) 所列的有界层事实，在 $M$ 中先给每个指标取出现某个反例的最小层。正则性给统一界 $a<\Theta$。固定 $M$ 中满射 $p:X\to J_a(X)$，取足够大的这个层，使所有结构底集的元素也在层内。在外部 ZFC 中对每个相关的 $\delta$ 选一份反例的 $p$-原像。全列原像以序号及其对应集合的元素作标记，平编码在单个 $X$-元素里。由此在 $M$ 中恢复全列，其遗传范围由 $X$ 满射覆盖，因而在 $H$ 中。这里以及下文可用 [10](../main/10-canonical-transfer.md) 的良基关系编码判据。对 $p$ 的图自身同样适用。

只需记录无嵌入是如何检验的。源结构是 $V_\delta$ 的元素。对每个候选函数 $e:T'\to T_\delta$，可用一个 $X$-元素记录逐点的 $p$-原像，按 $T'$ 的元素加标记。这样所有外部候选也都被覆盖。基本要求与初等性用集合满足关系逐式检验。满足关系的全部表可以预先记录，包括 $V_\gamma,V_\delta,V_\lambda$ 等所需的表，均可由 $X$ 覆盖。检验 $[e|B_\gamma]\in B$ 时直接量化 $B$ 的元素，核对各个标记。这样反例的断言只量化给定的集合、记录、有限列及 $X$ 的元素，不要求有 $T_\delta$ 的幂集。可在某个足够高的 good $J_\alpha(X)$ 内断言存在上述整列记录。$V_\delta\prec V_\lambda$ 的判据只用两个**集合**的满足关系。

### 在下端再用一次临界点

按 Cramer 的逆极限反射，在 $\bar\alpha,\bar\lambda<\lambda$ 得到同一失败断言。由 [10](../main/10-canonical-transfer.md)，

$$
 V_{\bar\lambda}\prec V_\lambda,\quad \operatorname{cf}(\bar\lambda)=\omega,\quad
 \bar W=W_{\bar\lambda},\quad \bar B=B_{\bar\lambda}.
$$

所有下端记录在 $V_\lambda$ 里，且 $\bar X=V_{\bar\lambda+1}$ 是完整的。由于上述编码，在 $V_\lambda$ 中**也不存在**要求的下端嵌入。确切地说，若有则用下端满射把其图逐点拉回到 $\bar X$，用选择公理把各原像同时编码在 $\bar X$ 的一个元素中，违背记录。满射在这里只须覆盖记录中的目标底集。

取逆极限的一个分量 $s:V_\lambda\to V_\lambda$，临界点 $\delta$ 高于 $\bar\zeta$ 和 $V_\lambda$ 的最小 extendible $\delta_0$。这是可行的，因为各分量临界点共尾于 $\bar\lambda$。由 10 的临界点论证，$V_\delta\prec V_\lambda$，且 $\delta$ 在 $V_\lambda$ 中 extendible，因而也通过 $V_{\bar\lambda}$ 的两项检验。故有一份下端反例
$(\beta,\mathcal A)$ 针对这个 $\delta$。现在**固定这份反例**。取有限次普通复合 $r=s^n$ 使 $r(\delta)$ 超过 $\mathcal A$ 的秩和 $\bar\lambda$。这一步不用 $r$ 固定整列反例或固定它的 $\delta$ 项。

在 $V_\lambda$ 中，对参数 $r(\delta),r(\bar\lambda),r(\beta)=\beta,r(\mathcal A)$，原来的 $\mathcal A$ 连同 $r|\operatorname{dom}(\mathcal A)$ 就是所需的小副本。这里 $\operatorname{dom}(\mathcal A)$ 指结构底集。该限制在 $V_\lambda$ 中，因为源、目标结构均有界。初等性由集合满足关系给出。临界点为 $\delta$，其像为 $r(\delta)$。从 $V_{\bar\lambda}\prec V_\lambda$ 对每条公式在 $V_\lambda$ 内表达该条公式的正确性并应用 $r$，得 $V_{r(\bar\lambda)}\prec V_\lambda$。所以

$$
                   V_\delta\prec V_{\bar\lambda}\prec V_{r(\bar\lambda)}.
$$

同样，$r(\bar W)=W_{r(\bar\lambda)}$ 且 $r(\bar B)=B_{r(\bar\lambda)}$，这里用 $W$ 在 $V_\lambda$ 中无参可定义。

最后，$r|\bar B$ 的图在 $W$ 内。按 10 的证明，使用手稿 Theorem 3.7 在 $V_\lambda$ 中给出的 $\delta_0$-逼近。对任意小 $W$-样本投影到 $\bar B$ 得 $u$。非空时用 $h:V_\xi^W\twoheadrightarrow u,\ \xi<\delta_0$，则 $r(h)(v)=r(h(v))$ ，故限制在 $u$ 上的图在 $W$ 内。由逼近得全图在 $W$ 内。于是 $[r|\bar B]\in W$，且它是 $W_{r(\bar\lambda)}$ 的子集，故属于 $B_{r(\bar\lambda)}$。这验证了最后一项。

对 $V_\lambda$ 上的 $r$ 用初等性回到 $(\delta,\bar\lambda,\beta,\mathcal A)$，得到与下端记录冲突的副本。命题得证。

## 2　转回无选择的模型

**命题 2。** 固定命题 1 中任一 $\delta$。在 $K_0$ 中，任取 $\beta<\delta$ 及可由 $B$ 满射的传递集 $P$，其中含 $\lambda,W,B$ 为元素。给 $(P,\in,\lambda,W,B)$ 任加可数列常量和有限元关系。存在从 $V_\delta^{K_0}$ 里的对应传递结构到它的初等嵌入 $d\in K_0$，满足

$$
 d(\gamma,W_\gamma,B_\gamma)=(\lambda,W,B),\qquad
 \beta<\kappa=\operatorname{crit}(d)<\gamma<\delta,\quad d(\kappa)=\delta,\quad
 W_\kappa\prec W_\gamma\prec W,\qquad \operatorname{cf}(\gamma)=\omega.
$$

常量像的写法表示逐项作用。

证明。在 $M$ 中，把该结构、$K_0$ 内一个满射 $p:B\to P$、所有必要的常量放入更大的传递结构，作为命题 1 的参数。它们确实在 $H$，因为传递闭包均由 $X$ 覆盖。对于所得 $e$，记 $g=e|B_\gamma$。由编码条款 $g\in K_0$。由于 $p$ 在射程内且源内对应的 $p'$ 真是满射，其在 $P$ 上的射程部分正是

$$
                        S=p[g[B_\gamma]].
$$

这里“$p'$ 真是满射”只用传递性及有界公式。$S$ 在 $K_0$ 里，在 $K_0$ 中坍缩它并反转坍缩得到 $d$。坍缩得到的源集由唯一性就是原来 $P$ 的前像，因而属于 $V_\delta$。把附加关系经 $d$ 拉回也在该秩界内。由无参定义和 $V_\kappa\prec V_\gamma\prec V_\lambda$ 有 $W_\kappa\prec W_\gamma\prec W$。小高度 $\gamma$ 的共尾列在 $W$ 中由可数封闭保证。证毕。

可直接用命题 1 处理 $B$ 自身的可数语言展开 $\mathcal B=(B,\in,\lambda,W,\ldots)$。此时 $g:B_\gamma\to B$ 本身给出初等嵌入，附加关系的前像由逆像重建。特别地 $S=g[B_\gamma]\prec\mathcal B$，$S\cap\delta=\kappa$，且

$$
          W_\kappa\subseteq S,\qquad S\cap W=g[W_\gamma].
$$

这里 $W,\lambda\in B$。限制映射固定 $W_\kappa$ 可由外层 $e$ 在 $V_\gamma$ 上的初等性和临界点得出，也可在下端证明中直接把“固定 $V_\kappa$ 的每个元素”列为嵌入要求。

同一结论可用于 10 的 $K$ 及 [12](../main/12-determinacy-with-i0.md) 的 $D$。$K\subseteq M$，所以证明原样适用。对 $D$，先将底集、关系和满射编码为 $B$ 上的良基外延商、谓词和标记，利用 $\mathcal P^D(B)=\mathcal P^{K_0}(B)$ 在 $K_0$ 中复原。对 $B$ 自身只需把附加关系直接编码成一个 $B$ 上的子集。

**界限。** 此处允许每个单独的 $B$-可满射结构，包含每个低于 $\Theta_B^{K_0}$ 的构造层及其给定的展开。未把 $K_0$ 的整个 $\mathcal P(B)$ 当作 $H$ 元素，也未推出一个测度能同时决定全部试验。
