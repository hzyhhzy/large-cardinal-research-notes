# 54　同迹分歧可以准确发生在真实支撑测度的秩上

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [51](51-stationary-complete-levels.md) 的 $\sigma=r(D)=R(D)$ 和 [52](52-stationary-ultraproduct-reflection.md) 的两类结构。这里把 [53](53-moving-the-first-gap.md) 的低图向上多取一段，并使它固定 $D$ 本身。它在编码结构上的作用固定 $\sigma$，沿 $p$ 提升后的另一张图必须移动 $\sigma$。

## 一　结论

任意给定 $P\in T_p\cap\mathcal C$ 及 $\zeta<d$，存在两张外部初等自图 $u,v$ 作用在

$$
                (H,\mathcal C,\in,P,E,\Pi,X,d)
$$

上，保留所有显示的标记，满足

$$
 \begin{gathered}
    \zeta<\operatorname{crit}(u)=\operatorname{crit}(v)<d,\qquad
    u\restriction X=v\restriction X,\\
    u(D)=D,\qquad u(\sigma)=\sigma<v(\sigma),\\
    u(\beta)=v(\beta)\quad(\beta<\sigma),\qquad
    u(\beta)\ne v(\beta)\quad(\sigma\le\beta<K).
 \end{gathered}                                                \tag{1}
$$

这里 $E,\Pi$ 用图关系表示。两图在 $H$ 上的等值集恰为 $H_\sigma$。尤其可把 [31](31-two-external-actions.md) 中出现的同迹分歧首点直接指定为 $\sigma$。结论关于 $P$ 的假设不能删去。若 $P=\{D\}$，第二张图便不能保持 $P$。

## 二　把结构放在低图可以作用的秩内

由 [50](50-an-exact-rank-for-supporting-measures.md)，$\mathcal A$ 中 $r$ 的值恰好取遍 $K$。这是因为高度为 $K$，且传递良基关系中每一点以下的秩值都铺满其秩。故 $\mathcal A$ 上按 $r$ 比较的预良序就是 $K$ 的码。用

$$
                  (B,x)\longmapsto E(r(B),x)
                         \quad(B\in\mathcal A,\ x\in X)
$$

再给 $H$ 编码。每个类以相应原像来编码。把第一节结构的等号、成员、求值、标记等关系及有效编号集全部换成这些码上的关系。另加解码结果恰为某个给定 $X$ 成员、某个给定 $\mathcal A$ 成员、某个预良序码所指序数的三个关系，保证这些对象上的作用相容。记这有限组数据为 $G$。

整组 $G$ 属于 $V_{d+\omega}$，因为只用到了 $\mathcal A,X$ 及其有限积和有限次幂集。它在 $V_L$ 中由 $d,P$ 及既定的统一编号定义，因而属于 $T_p$。在 [32](32-uniform-coding.md) 的 $\Pi$ 有选择余地时，用 52 第三节的最小序数标签和一个 $X$ 输入，先把一张表取在 $T_p$ 中，再将它作为标记。所有需要固定的对象都可预先放入一个有限组 $\vec a\in T_p^{<\omega}$，包括 $G$ 和 $P$。取 $f_i:d\to V_d$ 满足 $p(f_i)(d)=a_i$。

## 三　最小化具有额外高度的低图

在 $V_L$ 内取所有满足下列条件的初等自图 $t:V_{d+\omega}\prec V_{d+\omega}$。

$$
   \zeta<\operatorname{crit}(t)<d,\qquad
   t(d)=d,\quad t(D)=D,\quad t(G)=G,\quad t(f_i)=f_i .
$$

这族非空。确实，$D$ 由其秩和一项隔离集定义，$G$ 及各项 $f_i$ 也都可在 $V_L$ 用有限个序数和 $X$ 参数定义。由 [24](24-finite-ordinal-parameters.md) 先在高处取图固定这些对象，再限制到 $V_{d+\omega}$。对 $G$ 及其中各标记均要求固定，可用有限有序表保证。

取临界点最小的 $t$。它在 $G$ 的码上诱导第一张图 $u$。初等性直接来自对码结构的公式相对化。特别地

$$
                  u(r(B))=r(t(B)),\qquad u(D)=D,\qquad u(\sigma)=\sigma .
$$

它还满足 $F_{t\restriction V_d}\in D$，因为 $t(D)=D$，用[旧稿 63 末节](../../2026-12-25/main/63-countable-test.zh-CN.md) 的递归对角即可。

令 $v=p(t)$。它是 $V_{L+\omega}$ 上的初等自图，固定 $L$，并因上述固定点集归属而固定 $d$。在 $V_{d+1}$ 上 $v$ 与 $t$ 一致，由在 $V_d$ 各有界截段上取像即得。于是二者在 $X$ 上都给出 $u$ 的作用。对任意 $f:d\to V_d$，这次有直接的等式

$$
                     v(p(f)(d))=p(t(f))(d),
$$

因为 $f\in V_{d+\omega}$。所以 $v$ 固定每个 $a_i$，特别地固定 $G,P$，并且 $v[\sigma]\subseteq\sigma$。

若 $v(\sigma)=\sigma$，则 $v(D)=D$，由 53 第一节同样的移动引理。于是 $v$ 固定了定义低图族的全部参数，包括 $f_i$ 本身，故固定其最小临界点，矛盾。得到 $v(\sigma)>\sigma$。

## 四　两边在整个低段一致

任取 $\beta<\sigma$，写

$$
                   \beta=[f]_D=p(f)(d),\qquad f:d\to d .
$$

这两个序号相等，用的是 $\sigma$ 以下没有漏点。以 $B\in\mathcal A$ 满足 $r(B)=\beta$，则

$$
                      u(\beta)=r(t(B))=[t(f)]_D .
$$

等号右侧的搬运可在 $V_{d+\omega}$ 进行。只要断言预良序码中 $B$ 以下的商序与函数商中 $f$ 以下的商序同构，所用同构及两边的码都只高出 $d$ 有限层。不要求 $\beta$ 本身是低图定义域中的序数。

另一方面，

$$
                 v(\beta)=p(t(f))(d)<\sigma .
$$

因再次位于首漏点以下，这个序数就是 $[t(f)]_D$。故 $u,v$ 在 $\sigma$ 以下处处相同。

若 $\beta>\sigma$ 而 $u(\beta)=v(\beta)$，取 $x\in X$ 使 $\pi_\beta(x)=\sigma$，即把 $\sigma$ 看作 $\beta$ 的子集。两图对该输入和表以及下标的作用相同，就应当在 $\sigma$ 上相同，矛盾。最后用 [36 第一节](36-the-seed-cut.md) 的最小读出序数，得两图在 $H$ 上的等值集恰为 $H_\sigma$。

## 五　对反射的改进

以

$$
                        U_*=\{A\in\mathcal P(\sigma)^{W'}:
                                          \sigma\in v(A)\}
$$

作 [53 第二节](53-moving-the-first-gap.md) 的超滤。因为 $u,v$ 在 $H_\sigma$ 上相同且 $u(\sigma)=\sigma$，现在对所有两类量词公式和全部有限 $\vec a\in H_\sigma^{<\omega}$，同一张 $U_*$ 满足

$$
           \{\beta<\sigma:(H,\mathcal C,\in,P)
                                  \models\varphi(\beta,\vec a)\}\in U_*
            \quad\Longleftrightarrow\quad
                    (H,\mathcal C,\in,P)\models\varphi(\sigma,\vec a).
$$

确实，左边沿 $v$ 判定变为在 $\sigma,v(\vec a)$ 处为真，右边沿 $u$ 判定变为在 $\sigma,u(\vec a)$ 处为真。

仍可按 52 第四节把此附加结论放回任意 $P\in\mathcal C$ 的平稳多点上，预先给定任意 $\zeta<d$ 的完备长度。这一步带回的是同一张超滤对所有公式和集合参数的结论，没有把外部两图本身放入内模型。
