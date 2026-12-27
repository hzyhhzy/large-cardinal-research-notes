# 69　同一作用所在的模型给出任意高目标的原像

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里从 63、64 抽出一个不提外图 $p$、标准种子或比较秩的公理。作用部分要求每张通过同一测度检验的低图，都按同一复合规则作用在一个完整的传递 ZF 模型。反射部分要求任意给定的目标都有一个源结构位于这样一个模型里。后文给出相对上界、传递模型下界及不要求真外图的分离。

## 一　作用条件

在 ZF 中，给定封闭高度 $d$，令 $X=V_{d+1}$，$K=\Theta(X)$。某集合小，指它是 $X$ 的一个子集的满射像。用 $H$ 表示传递闭包小的集合所成的类，传递闭包含自身。

对 $d$ 上非主正规 $d$ 完备超滤 $C$，令

$$
                 I_C=\{a:V_d\prec V_d:F_a\in C\},
              \qquad F_a=\{\xi<d:a(\xi)=\xi\}.
$$

它含恒等图，对复合封闭。定义 $\operatorname{Act}(d,N,C,\rho)$ 如下。

* $N$ 是小的传递 ZF 模型，$X\in N$。
* $\rho$ 把每个 $a\in I_C$ 送到一张初等自图 $\rho(a):N\prec N$，固定 $d$，且限制到 $V_d$ 等于 $a$。它把恒等图送到恒等图，并且

$$
                          \rho(a\circ b)=\rho(a)\circ\rho(b).
$$

* 对每个 $y\in N$，有一族 $J\subseteq I_C$ 满足 [07](07-stationary-equations.md) 的两条方程，有共同临界点 $c<d$，且

$$
             \{a(c):a\in J\}\in C,\qquad
                         \forall a\in J\quad\rho(a)(y)=y .
$$

这里两条方程按 $V_d$ 上的图理解，不需要对 $N$ 的外部图定义应用运算。第一跳集的测度归属已经保证在 $d$ 中平稳。

记 $\mathsf{Act}(d)$ 为存在这样一组见证。低图的复合作用在选 $y$ 之前已经给定。模型 $N$ 自身不必含 $C$ 或 $\rho$。

## 二　目标原像原则

令 $\mathsf{CondAct}(d)$ 表示以下一条要求。$K=\Theta(X)>d$ 正则。对任意带有限个附加关系和常元的集合结构

$$
                   \mathfrak A=(A,\in,X,d,K,\ldots)
$$

其中 $A$ 传递且包含列出的常元，存在一组 $\operatorname{Act}(d,N,C,\rho)$ 和

$$
              \overline{\mathfrak A}=(\bar A,\in,X,d,\bar K,\ldots)\in N,
                  \qquad \bar K=\Theta^N(X)<K .
$$

要求 $\bar A$ 传递，$\bar K$ 在环境中正则，且从 $\overline{\mathfrak A}$ 到 $\mathfrak A$ 有 [64 第一节](64-virtual-targets-and-actual-bounded-maps.md) 的可延长有限部分初等图族，所有已有对应在 $X\cup\bar K$ 上均恒等，常元对应到指定常元。特别地，$\bar K$ 对应到 $K$。有限关系和常元可用标准标签一次编码。

不要求预先有一张从整个源到整个目标的初等图。若另有 $g:K\times X\twoheadrightarrow A$，可以把它作为三元图关系加入结构。此时有真图 $l:\overline{\mathfrak A}\prec\mathfrak A$。按

$$
                    l(\bar g(\xi,x))=g(\xi,x)
                                     \quad(\xi<\bar K,\ x\in X)
$$

定义。任意有限多个输入和它们的值都能由同一张有限部分图处理，所以等价的输入有相同输出，且所得整图初等。特别 $l$ 的临界点为 $\bar K$。

## 三　[10](10-outer-measure.md) 给出的相对上界

**定理。** 若 $10(d)$，则 [28](28-bounded-sequences.md) 的 $W'$ 满足 $\mathsf{CondAct}(d)$，且在 $W'$ 中没有任何临界点为 $d$ 的真短外图 $V_{d+1}\prec V_{L'+1}$。

沿用 [63](63-full-transitive-model-towers.md) 的真实 $N_D$ 和 $\iota_0:N_D\prec W'$。模型和测度都在 $W'$。对每一张 $a\in I_D$，外部的 $q=p(a)$ 固定 $d$，保持 $W'$，在 $T_d\cap W'$ 上有初等限制，理由同 65 第二节。置

$$
                      \rho(a)=\iota_0^{-1}q\iota_0 .
$$

整个 $\rho$ 在 $W'$ 里。事实上在未坍缩的商上，对代表函数作

$$
                       [f]_D\longmapsto[a^+(f)]_D
$$

即可，其中 $a^+$ 对 $V_d$ 子集按各有界截段取像再取并。算式由 $q(p(f)(d))=p(a^+(f))(d)$ 保证。所有低输入和代表函数均可编码于 $X$。复合等式直接由 $p$ 对复合的保持得到，初等性由 $\iota_0[N_D]\prec W'$ 和像集在 $q$ 下封闭得到。图在 $V_d$ 上确为 $a$，因 $q$ 延伸 $a$，而 $\iota_0$ 不动这一段。

任给 $y\in N_D$，取 $\iota_0(y)=p(f)(d)$。用 10 对函数码 $f\in X$ 取族，则每张诱导图固定 $y$，整个低族由 [09](09-external-coding.md) 的外码在 $W'$ 内得到。这证明作用条件。

现对 $\mathfrak A\in W'\cap T_d$，取 $\iota_0$ 下的原像。域的传递性及常元条件由初等性，$\bar K=\sigma$ 在 $W'$ 正则。外部真图的每个有限限制在 $W'$ 中，故 64 第一节给出内部可延长性。若第二节对任意 $\mathfrak A$ 失败，按 [30](30-hereditary-small-model.md) 的最小可用序数标签和一项 $X$ 输入，把反例取在 $T_d$ 中即矛盾。最后用 [26 第三节](26-inner-feedback-model.md) 得到没有短外图。

同样有传递集合模型下界。取 $V_L$ 中大于 $K+\omega$ 的充分高封闭高度 $\Delta$，则 $V_\Delta^{W'}$ 满足刚才的全部结论。事实上小传递模型的高度小于 $K$，作用图及低测度只高出有限秩；对秩小于 $\Delta$ 的给定目标，有限部分图系统的秩也只比两端的秩上界多出有界余量。$K$ 的满射界及正则性在该截段都一致，没有短图仍可用 26 第三节。由 [24](24-finite-ordinal-parameters.md) 这样的 $\Delta$ 无界。再由 $V_d\prec V_L$，在 $V_d$ 中也有无界多个更低的 $e$，各有传递 ZF 模型满足 $\mathsf{CondAct}(e)$ 和同一处没有短外图。

## 四　从原像原则单独推出的强度下界

**覆盖。** 在 $\mathsf{CondAct}(d)$ 下，任给 $z\in H$ 和闭无界 $B\subseteq K$，有一组 $\operatorname{Act}(d,N,C,\rho)$ 使

$$
                            z\in N,\qquad \Theta^N(X)\in B .
$$

取 $g:X\twoheadrightarrow\operatorname{tc}(\{z\})$。第二节的 $A$ 可取足够高的传递秩段，把 $g,z,B$ 作为常元。有限部分图给出 $\bar B=B\cap\bar K$：对每个 $\xi<\bar K$，要求图在该点定义即可。此集在 $\bar K$ 无界，故 $\bar K\in B$。

同样对 $x\in X$，对应 $\bar g(x)\mapsto g(x)$。因为有限个 $x$ 和其值可同时放入一张图，这是一个良定义的双射，而且保持并反映成员关系。两边值域都是传递集，故为恒等，且 $\bar z=z$。这里不用较低的 $\bar A$ 具有任何一般的正确性。可将 $g$ 的值域作为单独常元，传递性、满射性及 $z$ 在值域内都是有界断言。

**内含见证。** 任取一份旧见证 $(N_0,C_0,\rho_0)$。它本身在 $H$ 中。图族的全部序偶只涉及 $X,N_0$ 和有限标签，$\rho_0$ 以 $X$ 编号，每张图以 $N_0$ 编号。用一张给定的 $N_0$ 满射加 $X$ 内的有限配对即可编码传递闭包。于是由覆盖有另一份见证，其模型 $N_1$ 包含这组旧见证以及所用的小满射。

在 $N_1$ 中旧见证仍满足 $\operatorname{Act}(d,N_0,C_0,\rho_0)$。两处共有 $X$，所以 $I_{C_0}$ 相同。正规性和完备性向下成立，集合模型的初等性绝对。对每个 $y\in N_0$ 的响应族有 09 的外码，故族本身在 $N_1$ 中。这里显式保留小满射，以免把外部的小错误地当成内部的小。

因此 $\mathsf{CondAct}(d)$ 给出传递 ZF 模型满足同一处的 $\mathsf{Act}(d)$，并且能反复取包住此前全部见证的模型，做到任意给定的有限步。没有在这个抽象原则中预设可数依赖选择。

**再低一层。** 单独的 $\mathsf{Act}(d)$ 已推出 [19](19-separating-the-support-from-the-outer-map.md) 的 $P(d,C)$。给定 $x\in X$，取 $y=x$。$\rho(a)$ 在 $X$ 上的作用必为 $a^+$，所以低族保持 $x$。而且 $N$ 本身是满足 07 的传递 ZF 模型，按 09 所有响应都可由 $X$ 恢复。19 第一节进一步给出 $V_d$ 中无界多个满足 11 的高度。

综上，在同一个 $d$ 上，上界给出的模型可以满足原像原则又没有短外图。下界中一次原像覆盖就给出一个完整作用见证所在的传递 ZF 模型。没有从这些蕴涵推出 10、原像原则或作用原则的无条件一致性，也没有把给定高度的分离误作存在断言之间的等价或严格不可逆。
