# 124　一个共同的临界点、一张内部超滤，把整个偏序一同压回公共核心

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [122](122-high-cofinal-sequences-add-no-hereditarily-small-sets.md)、[123](123-a-common-divergent-pair-and-two-missing-full-actions.md)。以下只用 $W_J=L(X,\mathscr U_d,R_d,F_J)$ 这一批。写 $W=W_\tau$，即保留整表，$W_\varnothing$ 为没有任何表项的一座，$K=K_d$。这批模型有完全相同的遗传小结构 $H$。取 $W_\varnothing$ 中按 [35](35-condensation.md) 构造的

$$
          E:K\times X\twoheadrightarrow H,\qquad H_k=E[k\times X].
$$

## 一　同一对图可同时检验整个偏序

取两处足够高的原首跳 $\lambda<\eta$，使 $V_\lambda,V_\eta\prec V_L$，在 $W$ 内记

$$
            A_J=V_\lambda^{W_J},\quad
            \mathcal A=(A_J:J\subseteq\tau),\qquad R=V_\eta^W .
$$

可取 $\eta>\lambda+\omega$，使全部初始参数及 $K,H,E$ 在 $V_\lambda$ 中。各 $A_J$ 与 $R$ 都是传递 ZF 模型，$\mathcal A\in R$。后者因为用 $F,J$ 截取子表后，在 $W$ 内也可算同一逐层定义的构造，故同时得到全部截段。要在 $R$ 中检验共尾性，不能预设整张 $\gamma$ 表属于 $W$。这里只用

$$
          \chi_j=\sup\{\text{表中标签 }j\text{ 的序列的各项}\}.
$$

故整张 $\chi$ 表在 $W$ 内，取 $\lambda$ 足够高使它在 $R$ 中。下文不用 $\gamma$ 表作为 $R$ 的内部参数。

给定 $W$ 中任意一个 $K$ 上闭无界集 $C$，以及 $R$ 中有限组额外参数 $p$。由 123 取两张高图 $u,v$，使

$$
 \begin{gathered}
              u\restriction X=v\restriction X,\qquad
              d<k=u(k)<v(k)=\ell<K,\\
              u(\beta)=v(\beta)\ (\beta<k),\qquad
              u(\beta)\ne v(\beta)\ (k\le\beta<K).
 \end{gathered}                                                        \tag{1}
$$

在 $K$ 上 $k$ 可任意高。要求两图固定 $C,p,\mathcal A,R,H,E,\eta,\lambda,K,X,d,D,F,\tau,\mathscr U_d,R_d$ 及整张 $\chi$ 表。再固定用于给 $R$ 的成员编号的一张部分满射 $g:\theta\times X\rightharpoonup R$，其中 $\theta$ 是序数，$g\in W$。它存在于 $W$ 的理由见 122 第三节。在应用 123 之前将图域高取到这些标记之上。$k$ 是外部正则基数，并且 $k\in C$，因为对每个 $\beta<k$，$C$ 在 $\beta$ 之后的第一点在两图下有相同的像，故仍小于 $k$。

## 二　共同的初等子结构

在 $W$ 内，从 $H_k$ 的全部成员及 $R$ 中所列的有限组固定参数开始，包括 $E,H,K,\mathcal A,p,\lambda,\chi,d,D,X,F,\tau,\mathscr U_d,R_d$。也把 $X$ 的每个成员加入。对 $R$ 作 $\omega$ 步见证闭包，按 [30](30-hereditary-small-model.md) 每次取给定要求的最小可行序数标签，再纳入该标签处全部合格的 $g$ 值。得到小的

$$
                                   M\prec R .
$$

这里 $g$ 在 $W$ 中操作，不要求它属于 $R$。构造 $M$ 也不使用 $u,v$ 作参数，只用 $k$ 及以上资料。

有 $u(a)=v(a)$ 对所有 $a\in M$ 成立。起始时由 (1) 和 $E$ 得到。若定义见证的参数都有相同的像，则最小序数标签也有相同的像。即使这一标签大于 $K$ 也如此，因为它是从各参数、$g,R$ 及集合满足关系唯一读出的。再由两图在 $X$ 上相同，所有新纳入的见证仍有相同的像。由此

$$
                           M\cap K=k,\qquad M\cap H=H_k .              \tag{2}
$$

第一式的反向包含还可直接从 $H_k$ 读出。若 $\beta<k$，取使某个 $x\in X$ 满足 $E(\alpha,x)=\beta$ 的最小 $\alpha$。两图在 $\beta$ 上相同，故在 $\alpha$ 上也相同，从而 $\alpha<k$。对 $a\in M\cap H$ 同法得第二式。又 $M\cap H$ 传递，因为每个 $a\in M\cap H$ 在 $M$ 内都有由 $X$ 的子集到其传递闭包的满射，且 $X\subseteq M$。

记 $\sigma:M\to\bar R$ 为传递坍缩，$r=\sigma^{-1}$。则

$$
               \bar R\in H,\quad r:\bar R\prec R,\quad
               \operatorname{crit}(r)=k,\quad r(k)=K,\quad
               r\restriction H_k=\mathrm{id}.                          \tag{3}
$$

这里 $\bar R$ 是小的传递集合。它满足 ZF，并包含 $X$ 及它的每个成员。若要 $D$ 本身也在 $H_k$ 中被逐点保留，只需把 $k$ 的预定下界取得足够高，因为 $D$ 是 $H$ 的成员。

因 $\mathcal A\in M$，且 $\mathcal P(\tau)$ 连同各个下标都被坍缩固定，令

$$
               \bar{\mathcal A}=\sigma(\mathcal A)
                      =(\bar A_J:J\subseteq\tau).
$$

每个 $\bar A_J$ 是传递 ZF 模型，全部具有同一高度 $\bar\lambda=\sigma(\lambda)$。它们真实具有 [117](117-a-power-set-of-transitive-models-with-common-actions.md) 的包含关系、共同 $X$、同一个 $P(d,D)$、有正则的 $\Theta(X)=k$、无内部短图和逐项独立的共尾性判定。这里共同的待检验序数换成 $\bar\chi_j=\sigma(\chi_j)$。用 119 的前提时照样换成该篇的弱支撑条件。它们在 $X$ 以上的幂集与 $d$ 完备超滤全体只按各自内部计算，不要求和外部相同。各项断言由 $R$ 中对集合模型的真值沿 (3) 拉回，再用传递性和集合真值的绝对性。

每一座有同一 $r$ 的限制

$$
                          r_J:\bar A_J\prec A_J,\qquad
                          \operatorname{crit}(r_J)=k,\quad r_J(k)=K.
$$

事实上在 $\bar R$ 中对 $\bar A_J$ 计算真值，再沿 $r$ 搬运即可。因 $K\in A_J$，有 $k\in\bar A_J$。故在任意两座交叠部分上，转移图的取值完全相同。整个 $\bar{\mathcal A}\in H$，已在**空表模型**中。这里的反向坍缩图 $r$ 只要求属于 $W$。

## 三　所有转移图共用一张在空表模型中的超滤

令

$$
                U=\{B\in\mathcal P(k)^W:k\in v(B)\}.
$$

按 [32](32-uniform-coding.md) 在 $W_\varnothing$ 中有 $X$ 到 $\mathcal P(k)^{W_\varnothing}$ 的满射。该篇第一节的证明只要能保持一张内部表的低临界点自图，这里有 123 的图。由 122，此幂集恰是 $\mathcal P(k)^W$，并且是 $H$ 的元素。按 30 第三节，从一张满射、其像及 $v$ 的低迹可在 $H$ 中恢复 $v\restriction\mathcal P(k)^W$，故 $U\in H$。它在 $W$ 中是非主超滤，可要求它对任一事先指定的 $\xi<d$ 长的交封闭，只需取两图的临界点大于 $\xi$。它包含所有 $W$ 中的 $k$ 上闭无界集，因为 $v[k]=u[k]$ 在 $k$ 共尾且 $k<\ell$。

**关键恒等式。** 对任一 $B\in\bar R$ 且 $B\subseteq k$，均有

$$
                             B\in U\iff k\in r(B).                     \tag{4}
$$

令 $A=r(B)\in M$。由 (3) 得 $B=A\cap k$。于是

$$
 \begin{aligned}
         k\in v(B)
           &\iff k\in v(A)        && (k<v(k))\\
           &\iff k\in u(A)        && (A\in M)\\
           &\iff k\in A           && (u(k)=k).
 \end{aligned}
$$

这证明了 (4)。它同时适用于每个 $r_J$。因此在每个 $\bar A_J$ 的集合和函数组成的论域上，这张超滤对所有内部长度小于 $k$ 的序列满足完备性，并对内部退缩函数满足正规性。后者因为若 $r(f)(k)<k$，这个值被 $r$ 固定，再对相应纤维使用 (4)。没有将这种相对正规性扩为对整个 $W$ 的 $k$ 完备正规性。

## 四　平稳性

第二节的 $M$ 可由 $k$ 及属于 $W$ 的固定参数单值计算。因此在 $W$ 中，以 $k$ 为变量，检验 (2)、(3)、关于 $\bar{\mathcal A}$ 及 $r_J$ 的各项结论，并要求存在 $U\in H$ 具有第三节性质。通过者组成 $W$ 中的平稳集。因为对 $W$ 内的每个闭无界集 $C$，第一节选出的 $k$ 通过这些检验，且属于 $C$。其中 $C$ 用来选图，不加入第二节的闭包种子。

还有一个只在空表模型内部表述的下界。仅要求有传递 ZF 模型 $\bar R\in H$，其内有同高模型图 $\bar{\mathcal A}$ 及上述第一阶性质，另有 $U\in H$ 包含所有内部闭无界集并在 $\bar R$ 的序列和函数上 $k$ 完备正规。此要求不提 $r,\mathcal A,W$。所有需要的见证都属于共同的 $H$，$k$ 上的幂集也共同。每个 $W$ 中闭无界集都能命中这样一个点，故在 $W_\varnothing$ 中满足该要求的正则 $k$ 也构成平稳集。这一层只把小模型图和相对测度放回去，不需要把构造它们的两张高图放回去。
