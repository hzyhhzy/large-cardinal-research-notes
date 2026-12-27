# 08　共同上图与完全相同的低处限制

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

工作于 ZF。使用 [Q](../cross-checks/incoming/02-club-cuts.zh-CN.md) 及 [07](07-regressive-cover.zh-CN.md) 的记号。这里把前一稿的覆盖结论用在整族图上。第 3、4 节给出一个不同于提高临界点首跳的结论。可以保持很长的低处限制完全相同，在一处更高的固定坐标上却有平稳多可能值。

## 1　Q 控制首个幂集，R 控制整张图

固定任意背景条件 $A,H$，允许进一步加强它们。给定一族 $e_i\in E(A,H)$，$i\in I\in V_\theta$，源高度为 $\sigma_i$，$e_i(\rho_i)=\theta$。闭性给出 $\sup_i\sigma_i<\theta$。取另一张图 $g\in E(A,H)$，写其源为 $V_\tau$，$g(r)=\theta$，要求

$$
               \operatorname{crit}(g)>
                         \max(\operatorname{rank}(I),\sup_i\sigma_i)+\omega.
 \tag{1}
$$

以下对任一指定族分别取 g，不选取全体族的上图。

**由 Q 可加上的要求。** 对全部 $i\in I$ 和 $X\subseteq V_{\rho_i}$ 同时有

$$
              g(e_i(X)\cap V_r)=e_i(X).
 \tag{2}
$$

因为 $(i,X)$ 的指标在一个固定的低秩内，而值 $e_i(X)$ 是 $V_\theta$ 的子集，所以这整个带下标的关系可编进一个着色。用 (1) 固定下标即得。因此每张 $e_i|V_{\rho_i+1}$ 经 $g|V_{r+1}$ 分解，在下端的因子是

$$
 h_i:V_{\rho_i+1}\to V_{r+1},\qquad h_i(X)=e_i(X)\cap V_r .
$$

因 $g\circ h_i=e_i$ 在这些域上成立，且外侧两张图初等，$h_i$ 也初等。其在 $V_{\rho_i}$ 上与 $e_i$ 完全一致。

**由 $R=D_{00}$ 可再加上的要求。** 令高处外部谓词编码全部 $(i,x,e_i(x))$。要求 $M_g^0$ 初等于这一展开。由 (1) 所有 $i$ 和 $x\in V_{\sigma_i}$ 已属于 $M_g^0$，所以 $e_i(x)$ 也属于 $M_g^0$。现在有完整分解

$$
 k_i=g^{-1}\circ e_i:V_{\sigma_i}\to V_\tau,\qquad
 k_i|V_{\rho_i+1}=h_i .
$$

$k_i$ 初等，共尾，临界点等于 $e_i$ 的临界点，且 $k_i(\rho_i)=r$。它是底为 $r$、目标为 $\tau$ 的单次 Q 图，搬运着色 $A\cap V_r$ 的相应迹。共尾性是因为 $g\circ k_i$ 共尾。切点甚至精确相等

$$
                               D_{k_i}=D_{e_i}.
 \tag{3}
$$

确实，对每个 $\eta<\sigma_i$ 和 $\rho_i$ 上 club C，有 $g(\eta)=\eta$，故 $\eta\in k_i(C)$ 当且仅当 $\eta\in e_i(C)$。由复合图在切点上的共尾性得 $k_i[D_{k_i}]$ 共尾。

对 $\eta<\sigma_i$，从种子 $e_i[V_\eta]$ 导出的超滤也完全相同

$$
 \{X\subseteq\mathcal P(V_\eta):e_i[V_\eta]\in e_i(X)\}
 =
 \{X\subseteq\mathcal P(V_\eta):k_i[V_\eta]\in k_i(X)\}.
 \tag{4}
$$

因为 $k_i|V_\eta$ 是 $V_\tau$ 中的有界图，且 $g$ 逐点固定 $V_\eta$，所以 $g(k_i[V_\eta])=e_i[V_\eta]$。这些公式不需要对 $g$ 的全部外部幂集假定初等性。

## 2　直极限的精确含义

只用 Q 时，以 (1) 对单张图的高度不等式和 (2) 作为上图关系。它是传递的。若 e 经 g、g 经 l，则对 $X\subseteq V_{\rho_e}$，把 $g(e(X)\cap V_{\rho_g})=e(X)$ 代入关于 l 的式子即可。分解因子的复合相容性由上图的单射性推出。取恒等箭头后，得到对 $V_\theta$ 内任意指标集的给定族均有共同上界的有向系统。其 $V_{\rho_e+1}$ 这些秩段的初等直极限就是 $V_{\theta+1}$，因为任意 $Y\subseteq V_\theta$ 都可加到背景着色中，因而出现在某个像内。

用 R 时，在上图关系里再要求值域包含。由第 1 节仍有同样的有向性。此时 $V_{\sigma_e}$ 以完整因子 $k$ 为箭头的初等直极限就是 $V_\gamma$。任意 $y\in V_\gamma$ 用外部单点谓词即可要求进入一个像。这两个描述都是按评价映射 $(e,x)\mapsto e(x)$ 识别直极限。若两个评价相同，取共同上图后它们的原像由单射性相同。

各个 $e^+$ 的像也穷尽 $V_{\gamma+1}$。给定一个 $Y\subseteq V_\gamma$，要求 $M_e^0$ 初等于 Y 的展开，那么对每个 $\eta<\sigma_e$ 都有 $Y\cap V_{e(\eta)}\in M_e^0$。取原像合并即可。对因子有 $(g\circ k)^+=g^+\circ k^+$，由共尾截段计算。这里得到后继秩在成员关系意义的直极限。若用 $D_{11}$ 并限于 $e^+$ 初等的节点，同样的构造给出后继秩的初等直极限。只用 R 时未证明每张 $e^+$ 初等。

## 3　任意给定的低处图记录都不能决定高处图

现在假定 R。任取 $\eta<\gamma$。给每张 $e\in E(A,H)$ 一个记录

$$
 L(e)=\big(\sigma_e,\rho_e,\operatorname{crit}(e),
       \{(x,e(x)):x\in V_{\sigma_e},\ e(x)\in V_\eta\}\big).
 \tag{5}
$$

还可加入任一个事先指定的取值于 $Y_0\in V_\gamma$ 的分类参数。令 Y 为这些记录所在的一个集合，$Y\in V_\gamma$，因为原像都在 $V_\theta$，所记的值都在 $V_\eta$。不要求所有图本身在 $V_\gamma$ 内。

**结论。** 有任意高的正则 $\Omega<\gamma$，使得对每个平稳 $P\subseteq\Omega$，有一个固定记录 $l\in Y$ 和一个固定的序数坐标 $x<\sigma_l$，满足

$$
 S=\{\alpha\in P:\exists e\in E(A,H)\
             (L(e)=l,\ e(x)=\alpha)\}
                 \text{ 在 }\Omega\text{ 中平稳}.
 \tag{6}
$$

也可另取任意高的可测 $\Omega<\gamma$，对每个 $\Omega$ 完备非主超滤 U 在 $\Omega$ 上，得到某个这样的记录和坐标，使相应的值集属于 U。此处超滤结论不假定 U 正规。

**证明。** R 蕴涵 Q，故由 [Q 的基本计算](../cross-checks/incoming/02-club-cuts.zh-CN.md) 有 $V_\gamma\models\mathrm{ZF}+\mathsf L(\theta)$。由 [任意秩取样](../principles/04-arbitrary-ranks.md) 的下界，在 $V_\gamma$ 内有 rank Berkeley 基数。以下在这个模型内选取足够高的正则 $\Omega$。由 [Goldberg，Corollary 2.5、Lemma 2.6、Theorem 2.20](https://arxiv.org/pdf/2106.05916#page=6)，可先取一个 almost supercompact 基数 $\nu$ 至少为 $\mathcal P(Y\times\theta)$ 的 Hartogs 数，再取任意高的正则 $\Omega\ge\nu$。由同文 [Theorem 3.3 和 Lemma 3.5](https://arxiv.org/pdf/2106.05916#page=12)，$\Omega$ 上的 club 滤对 $Y\times\theta$ 索引的交封闭，包括只知每项含一个 club 而未选取这些 club 的情形。

第 2 节的覆盖性说明，每个 $\alpha\in P$ 是某个 $e(x)$。初等性使得相应 $x$ 为小于 $\theta$ 的序数。从而 $P$ 是 (6) 中按 $(l,x)$ 所得集合的并。虽然定义这些集合时使用了外部图，整张集合表的秩只需略高于 $Y,\theta,\Omega$，故属于 $V_\gamma$。若各项都不平稳，由上述交封闭性即矛盾。所有固定 $\Omega$ 的平稳性检验均在 $V_\gamma$ 中绝对。

若选可测 $\Omega$，使用 [Goldberg，Theorem 3.13](https://arxiv.org/pdf/2106.05916#page=16) 取任意高这样的序数。对 $\Omega$ 完备超滤使用同一 Lemma 3.5，取 $P=\Omega$。若每个值集都不属于 U，则它们的补在 U 内有空交，矛盾。

可把 (6) 中的 $\eta$ 取成 $\theta+\delta$，其中 $\delta<\theta$ 任给。要求 $\beta>\delta$，则 $e(\rho+\delta)=\theta+\delta$，故同一记录的所有图在整个 $V_{\rho+\delta}$ 上相同。当 $\delta\ge 1$ 时，它们还有相同的 $D_e$，因为 $\sigma$ 相同且 $e(C)$ 对每个 $C\subseteq\rho$ 都相同。取 $\Omega>\theta+\delta$，此时 (6) 中 $x>\rho+\delta$，否则像值不可能在 $\Omega$ 中无界。

## 4　把同一记录的平稳多可能值压到低秩之间

现在只把 R 加强到 $D_{01}$，见 [07](07-regressive-cover.zh-CN.md)。取第 3 节中 $\eta\ge\theta+1$ 时的 $l,x,\Omega,S$，令 $l$ 中的公共源高度为 $\sigma$。则有一张 $g:V_\tau\to V_\gamma$，$g(r)=\theta$，$\operatorname{crit}(g)>\sigma$，以及 $\bar\Omega\in(r,\tau)$ 和一族

$$
                          k:V_\sigma\to V_\tau ,
$$

使得每个 k 都是第 1 节给出的完整因子，并且

$$
            \{k(x):k\text{ 属于该族}\}\ \supseteq\ \bar S,
       \qquad g(\bar\Omega)=\Omega,\quad g(\bar S)=S.
 \tag{7}
$$

因而 $\bar S$ 在正则 $\bar\Omega$ 中平稳。若第 3 节采用可测版本，可把 U 也放进 g 的像，得到值集属于 $g^{-1}(U)$ 的结论。

**证明。** 对每个 $\alpha\in S$，指定合法输出为所有满足 $L(e)=l$ 和 $e(x)=\alpha$ 的图 e。其图编码是 $V_\gamma$ 的子集。把这条左全关系用于 $D_{01}$，无效输入另填默认值。可由单独的带标签要求同时把 $\Omega,S$ 和 U（如使用）放入 $M_g^0$。令 $\operatorname{crit}(g)>\sigma$，并使 g 满足背景 $A,H$。

对每个 $\bar\alpha\in\bar S$，$\alpha=g(\bar\alpha)$ 有某个合格的 $e\in M_g^1$。因 g 逐点固定 $V_\sigma$，且 $e=g^+(\bar e)$，在谓词下的初等性给出 $\bar e:V_\sigma\to V_\tau$，$g\circ\bar e=e$。也可以逐点验证 $e[V_\sigma]\subseteq M_g^0$。因此 $k=\bar e$ 是所需因子，$k(x)=\bar\alpha$。取所有这样的 k 即可，不选取 $\bar\alpha\mapsto k$ 的函数。

此处第 1 节的 (2) 若需要也可同时保证。当 $\eta\ge\theta$ 时，记录已含全部 $e|V_{\rho+1}$ 的值中秩小于 $\theta$ 的部分，但对秩恰为 $\theta$ 的值须取 $\eta\ge\theta+1$。从一开始采用 $\eta\ge\theta+1$，即可把公共的 $e(X)$ 据 (2) 一起编码进选 g 使用的着色。此时全族 $D_k$ 相同，若还取 $\eta=\theta+\delta$、$1\le\delta<\theta$，则全部 k 在 $V_{\rho+\delta}$ 上相同，因为其复合 g 后的值已相同。

$\rho$ 可命中任意预定的 $\theta$ 上 club，只须把它放入原来的 A。对这同一个 $\rho$，$r$ 仍可独立命中任意另给的 club，只须再加强选 g 时的着色。还可把 $V_\xi\prec V_\theta$ 的 club 放入两次着色，得到 $V_\rho\prec V_\sigma\prec V_\theta$ 和 $V_r\prec V_\tau\prec V_\theta$。因此这些低处图族及其平稳性都是 $V_\theta$ 中的真实集合结论。

## 5　未推出的内容

(7) 是同一坐标的整族像值。它没有给每个像值选一张代表，也没有要求分支之间互相固定。特别地，这个坐标在可指定的共同低处限制之上，不是共同临界点。只用 R 仍有 (6)，但本篇从 (6) 一次性得到 (7) 的步骤使用了 $D_{01}$。
