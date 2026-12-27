# 自下标原则 $P_\kappa(\kappa)$ 的反证检验

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

2026-12-25。以下用纯 ZF，延续[两轮乘法表规则](two-rounds.zh-CN.md)和[此前对 $P_2$ 的反证检验](P2-inconsistency-tests.zh-CN.md)。这是纸面推导。

**结论。** 尚未从这一假设推出矛盾，也没有一致性证明。得到了最小见证必须违反的反射性质，以及任何见证下都必须出现的嵌入配置。第 5、6 节给出两个具体障碍，说明把局部嵌入拼在一起时哪些推断会出错。

## 1　定义和下标

$P_0$ 不加要求。$P_{\alpha+1}(\delta)$ 要求 $\delta$ 是不可数正则基数，并且对每个以 $\delta$ 为元素的传递集 $M$ 和每个闭无界集 $C\subseteq\delta$，存在初等自嵌入 $j:M\to M$，满足

$$
\mu=\operatorname{crit}(j)\in C,\qquad P_\alpha(\mu).
$$

临界点是首个被移动的序数。对非零极限序数 $\lambda$ 取

$$
P_\lambda(\delta)\ \longleftrightarrow\
\forall\alpha<\lambda\ P_\alpha(\delta).
$$

对给定的下标和基数界，在该界内的序数集合上作递归即可。后继算子在 ZF 中可以量化全体传递集，输出仍由分离公理得到。增大基数界不改变已有部分，因为临界点严格小于当前的界。这样得到一个统一的一阶定义。

由归纳，层级随下标增加而递减，且 $P_\alpha(\delta)$ 蕴含 $\alpha\le\delta$。后一个断言的后继步用 $\alpha\le\mu<\delta$。所以 $P_{\kappa+1}(\kappa)$ 立即矛盾。本文问的是

$$
\exists\kappa\ \bigl(\kappa\text{ 是不可数正则基数且 }P_\kappa(\kappa)\bigr).
$$

此处 $\kappa$ 是极限序数。每个 $\alpha<\kappa$ 可以各自选嵌入。若要求同一个临界点 $\mu<\kappa$ 兼具所有层级，取 $\alpha=\mu+1$ 就矛盾。极限步没有这个要求。

下文令 $S_\alpha$ 为满足 $P_\alpha$ 的不可数正则基数所成的类，特别地 $S_0$ 取全体不可数正则基数。$T_\alpha=S_\alpha\setminus S_{\alpha+1}$。实际作为参数时均截取到指定序数以下。

可以要求嵌入作用在任意足够高的极限秩 $V_\theta$ 上，并固定给定的有限元组 $p$。只要把 $V_\theta\setminus\{p\}$ 作为一个新元素添到 $V_\theta$，新元素由不属于任何其他元素而可定义，再由缺项恢复 $p$。反方向，固定任给的 $M$ 后限制嵌入即可。在这些秩上，临界点 $\mu$ 必为不可数正则基数，且 $V_\mu$ 逐点固定。若 $\mu$ 有更短的共尾映射，其定义域及各个值均固定，不可能共尾于 $j(\mu)>\mu$。这些事实也说明只在 $S_0$ 里加正则性不影响第一层的检验。

## 2　等价的平稳反射问题

记 $\operatorname{acc}(C)$ 为 $C$ 的非零极限点集。集合在不可数正则基数 $\delta$ 中平稳，是指它和每个闭无界集相交。

**命题 1。** 对不可数正则基数 $\delta$，有

$$
P_\delta(\delta)\quad\longleftrightarrow\quad
\forall\alpha<\delta\quad S_\alpha\cap\delta\text{ 在 }\delta\text{ 中平稳}.
$$

正向对每个 $\alpha$ 用 $P_{\alpha+1}(\delta)$，在高秩上取嵌入。反向给定 $M\ni\delta$ 和 $\delta$ 上的闭无界集 $C$。对任意 $\alpha<\delta$，取

$$
\lambda\in S_{\alpha+1}\cap\operatorname{acc}(C)\cap\delta.
$$

由于 $M$ 传递，$\lambda\in M$。在 $\lambda$ 处对同一个 $M$ 和 $C\cap\lambda$ 应用 $P_{\alpha+1}(\lambda)$ 即可得到 $P_{\alpha+1}(\delta)$ 所需的嵌入。所有后继层成立即得极限层。$\square$

同一论证给出两个常用的单层蕴含

$$
P_{\alpha+1}(\delta)
\ \Longrightarrow\ S_\alpha\cap\delta\text{ 平稳},
\qquad
S_\alpha\cap\delta\text{ 平稳}
\ \Longrightarrow\ P_\alpha(\delta).
$$

第二个蕴含对后继层直接用上一段的方法，对极限层逐层应用。

**命题 2。** 若 $\kappa$ 是最小见证，令

$$
R=\{(\alpha,\mu)\in\kappa^2:\mu\in S_\alpha\}.
$$

则 $R$ 的每个截面都在 $\kappa$ 中平稳，但对每个不可数正则 $\delta<\kappa$，都有 $\alpha<\delta$ 使 $S_\alpha\cap\delta$ 非平稳。特别地，$\kappa$ 不是弱临界基数（weakly critical）。

前两句由命题 1 及最小性立即得到。最后一句采用 [Hayut–Karagila，定义 3.1](https://arxiv.org/pdf/1805.02533#page=8)。事实上只需排除以下单一情形。有传递集 $X,N$，$X$ 包含 $\kappa,V_\kappa,R$ 为元素，且有初等嵌入 $i:X\to N$，临界点恰好为 $\kappa$。

在 $N$ 内取 $\delta=\kappa<i(\kappa)$。$\delta$ 仍是不可数正则基数，且 $i(R)$ 在 $\kappa^2$ 上与 $R$ 一致。$N$ 所看到的每个 $\kappa$ 上的闭无界集在外部确实闭无界。因此 $N$ 满足

$$
\exists\delta<i(\kappa)\quad
\bigl[\delta\text{ 不可数正则}\ \land\
\forall\alpha<\delta\ \forall C\subseteq\delta\text{ club}\
\exists\mu\in C\ ((\alpha,\mu)\in i(R))\bigr].
$$

这句话可直接检验有序对，无需假定 $N$ 有分离公理去组成每个截面。由初等性拉回 $X$，得到某个 $\delta<\kappa$。由于 $V_\kappa\subseteq X$，检查这个 $\delta$ 所需的所有闭无界集、函数都在 $X$ 中，故外部也成立，与最小性矛盾。$\square$

更一般地，若一个见证 $\kappa$ 弱临界，则它以下的见证在 $\kappa$ 中平稳。任给闭无界集 $D\subseteq\kappa$，把 $R,D$ 一并编码进参数，在反射的公式中增加 $\delta\in i(D)$。因为 $i(D)$ 包含 $D$ 且闭，$\kappa\in i(D)$，其余推导不变。

这排除了在最小见证上使用以它本身为临界点的强嵌入。原原则只保证临界点严格更小。较小临界点即使有很强的反射能力，也不能把它直接换成 $\kappa$。

## 3　能指定临界点的精确层级

以下 $\kappa$ 为任意见证。称 $A\subseteq\kappa$ 可命中，如果对每个给定的结构、有限元组参数和闭无界集，都可以在足够高的指定极限秩上取固定参数的初等自嵌入，使临界点属于 $A$ 和该闭无界集的交。结构本身可列入参数。

**命题 3。** 每个 $\alpha<\kappa$ 的 $T_\alpha\cap\kappa$ 都可命中。因此即使指定同一个结构，也有 $\kappa$ 个两两不交的平稳临界点集合。

给定闭无界集 $C$，取

$$
\lambda=\min(S_{\alpha+1}\cap\operatorname{acc}(C)\cap\kappa).
$$

命题 1 保证存在。$\lambda$ 不可数正则，故 $\operatorname{acc}(C)\cap\lambda$ 仍闭无界。在 $\lambda$ 处对指定结构和这个闭无界集用 $P_{\alpha+1}$，得到临界点 $\mu\in S_\alpha$。若 $\mu\in S_{\alpha+1}$，则 $\mu$ 是更小的候选，矛盾。因此 $\mu\in T_\alpha$。$\square$

**加强。** 对固定的高秩和参数，可命中的集合 $A$ 中平稳多个 $\mu$ 都满足

$$
\sup\{e(\mu):e\text{ 满足指定条件},\
\operatorname{crit}(e)=\mu\}=\kappa .
$$

这里指定条件包括固定 $\kappa$。若在某个闭无界集上失败，把每个候选点的像的上确界记为 $b(\mu)<\kappa$，其他点填 0。令 $E$ 为 $b$ 的闭合点集。再要求 $e$ 固定 $E$，使 $\mu$ 命中 $A$、原闭无界集与 $E$ 的交。于是 $e(\mu)\in E$，给出 $b(\mu)<e(\mu)$，矛盾。这个论证沿用 [Bagaria、Koellner、Woodin 的闭合点方法](https://par.nsf.gov/servlets/purl/10149501#page=19)。只把小集合 $E$ 当成参数。

**为什么普通的平稳集分割反证没有直接给出矛盾。** 令

$$
B_\alpha=\{\mu\in S_\alpha:S_\alpha\cap\mu
                 \text{ 在 }\mu\text{ 中非平稳}\}.
$$

则 $B_\alpha\subseteq T_\alpha$。对每个不可数正则 $\delta$，$S_\alpha\cap\delta$ 平稳当且仅当 $B_\alpha\cap\delta$ 平稳。非平凡方向取 $S_\alpha\cap\operatorname{acc}(C)\cap\delta$ 的最小元 $\mu$，$\operatorname{acc}(C)\cap\mu$ 就见证所需的非平稳性。

所以每个 $B_\alpha\cap\kappa$ 平稳，且在自己的每一个点都不反射。然而只要 $\alpha<\xi$，它就在每一个 $\mu\in B_\xi$ 反射，因为 $P_{\alpha+1}(\mu)$ 成立。把几个不同的层合并，就失去了逐点不反射的性质。

更精确地，若 $j$ 固定 $B_\alpha\cap\kappa$，且 $\mu$ 是其中一点，$j$ 把所有小于 $\mu$ 的序数映到 $\mu$ 以下，则 $j(\mu)=\mu$。否则任给 $\mu$ 上的闭无界集 $C$，$\mu$ 是 $j(C)$ 的极限点且低于 $j(\mu)$，故 $\mu\in j(C)$，由初等性 $B_\alpha\cap C\ne\varnothing$，矛盾。这个固定点论证也见 [Goldberg，定理 3.13](https://math.berkeley.edu/~goldberg/Papers/MeasurableCardinalsAndChoicelessAxioms.pdf#page=13)。若 $j$ 固定整张表 $R$，但移动下标 $\alpha$，则它把这一层送到另一层，缺少上述固定集合的前提。

## 4　两个嵌入交换，却移动对方的临界点

先取 $j:V_\theta\to V_\theta$ 固定 $\kappa,R$，临界点为 $\gamma<\kappa$。再在更高的 $V_\Theta$ 上用命题 3 和加强，固定 $j,\theta,\kappa,R$，选取第二个临界点

$$
\beta\in T_\gamma\cap\kappa,\qquad
\gamma<\beta,\qquad j[\beta]\subseteq\beta .
$$

最后一个条件只需命中 $j$ 在 $\kappa$ 上的闭合点集。固定这个 $\beta$，可以选 $k:V_\Theta\to V_\Theta$ 使

$$
\operatorname{crit}(k)=\beta,\qquad
k(\beta)>\sup_{n<\omega}j^n(\beta).
$$

上确界小于 $\kappa$，因为 $\kappa$ 正则。由 $k(j)=j$ 得 $k\circ j=j\circ k$ 在 $V_\theta$ 上成立。然而

$$
j(\beta)\in T_{j(\gamma)},\qquad
\beta<j(\beta)<k(\beta).
$$

这里 $\beta$ 与 $j(\beta)$ 层级不同，故必被移动。更强地，$\beta$ 不在 $j$ 的值域内。若 $j(\xi)=\beta$，由 $j(R)=R$ 及精确层级的唯一性，$\gamma$ 就会是某个序数的像，和 $\gamma=\operatorname{crit}(j)$ 矛盾。

两个嵌入在序数上产生一个很直观的排列。令 $b_{m,n}=k^m(j^n(\beta))$，则

$$
b_{m,n}<b_{m,n+1}<b_{m+1,0},\qquad
j(b_{m,n})=b_{m,n+1},\qquad
k(b_{m,n})=b_{m+1,n}.
$$

每一行的第 $n$ 项的精确层级都是 $j^n(\gamma)$，因为 $j^n(\gamma)<\beta$，被 $k$ 固定。这里用同一映射的复合幂，排列的序型是 $\omega^2$。

## 5　一次看似可行的反射，究竟在哪里失败

由于 $\beta\in T_\gamma$，$S_{\gamma+1}\cap\beta$ 非平稳。假如能对每个 $\beta$ 上的闭无界集 $C$ 都证明 $j(\beta)\in k(C)$，就能得出矛盾。事实上 $j(\gamma)\ge\gamma+1$，所以 $j(\beta)\in S_{\gamma+1}$。又 $k$ 固定 $S_{\gamma+1}\cap\kappa$，初等性将交点拉回就会给出 $C\cap S_{\gamma+1}\ne\varnothing$。

以下这个闭无界集直接否定了那一步。

$$
C_j=\{\xi<\beta:\forall\zeta<\xi\quad j(\zeta)<\xi\}.
$$

这是 $j\restriction\beta$ 的闭合点集。由 $k(j)=j$，

$$
k(C_j)=\{\xi<k(\beta):\forall\zeta<\xi\quad j(\zeta)<\xi\}.
$$

它包含 $\beta$，却不包含 $j(\beta)$。取 $\zeta=\beta$ 即可见。实际上它不包含任何 $j^n(\beta)$（$n\ge1$），因为可用前一项检验。

甚至把所有可能用于上述反射的点一次收齐也不行。令

$$
D_k=\bigcap\{k(C):C\subseteq\beta\text{ 是闭无界集}\}.
$$

它包含 $\beta$，并且是 $k(\beta)$ 上的闭无界集。证明后半句时用到 $k(\beta)\in T_\gamma$ 和 $\gamma\ge1$，故 $k(\beta)$ 是 Club Berkeley。对任意 Club Berkeley 基数 $\rho$ 和 $\xi<\rho$，不存在 $V_\xi$ 到 $\rho$ 的满射，否则固定满射并取临界点在 $(\xi,\rho)$ 的嵌入，临界点的原像逐点固定，矛盾。因此也没有从 $V_\xi$ 的子集到 $\rho$ 的共尾映射，由正则性可将共尾值域按递增次序编号成 $\rho$。在这里，索引所有 $C$ 的集合包含在 $V_{\beta+2}$ 中。从任意 $\nu<k(\beta)$ 出发，同时取每个 $k(C)$ 中超过 $\nu$ 的最小元，这些最小元有小于 $k(\beta)$ 的共同严格上界。反复取最小严格上界，迭代 $\omega$ 步取上确界，就落在每个 $k(C)$ 中。

但是

$$
D_k\cap S_{\gamma+1}=\varnothing .
$$

只需取一个避开 $S_{\gamma+1}$ 的闭无界集 $C\subseteq\beta$ 并施行 $k$。另一方面，若在取 $k$ 时一并固定 $S_\gamma\cap\kappa$（前面已固定），则 $S_\gamma\cap\beta$ 平稳。因为对任意 $C$，$\beta\in k(C)\cap S_\gamma$。由初等性 $S_\gamma\cap k(\beta)$ 也平稳，故 $D_k$ 仍平稳地遇到精确层 $T_\gamma$。该方法在相邻两层之间有一道精确的界限。

## 6　即使知道同一个派生超滤，也不能统一控制下一点

继续固定 $\beta,j,\gamma$，让 $k$ 遍历第 4 节中固定同一批参数、临界点同为 $\beta$ 的嵌入。固定一个闭无界集 $C\subseteq\beta$，使 $C\cap S_{\gamma+1}=\varnothing$。令

$$
g(x)=\min\{y\in C:y>x\}\qquad(x<\beta).
$$

**命题 4。** 存在 $\beta\le\xi<\kappa$ 和一族这样的 $k$，使下列数据保持不变，而 $k(g)(\xi)$ 在 $\kappa$ 中无界。

- $k(C)\cap(\xi+1)$。
- 由同一个位置 $\xi$ 派生的超滤 $U^k_\xi=\{A\subseteq\beta:\xi\in k(A)\}$。
- 由临界点 $\beta$ 派生的正规超滤 $U^k_\beta$。

证明。在比 $V_\Theta$ 更高的极限秩上，应用命题 3 和加强，取

$$
\beta<\eta<\kappa,\qquad \eta\in T_{\gamma+1},
$$

使以 $\eta$ 为临界点、固定 $\Theta,\theta,j,\kappa,R$ 的嵌入 $\ell$ 可把 $\eta$ 送到 $\kappa$ 以下任意高处。此时还没有指定一个具体的 $k$。现在选一个 $k$ 使 $k(\beta)>\eta$。由 $k(C)$ 避开 $S_{\gamma+1}$，$\eta\notin k(C)$。因为 $k(C)$ 闭且含 $\beta$，故

$$
\xi=\max(k(C)\cap\eta)
$$

存在，且 $\beta\le\xi<\eta<k(g)(\xi)$。让 $k'=\ell(k)$。这是同一秩上的嵌入，仍满足参数条件，临界点仍是 $\beta$。$\ell$ 逐点固定 $V_\eta$，因而 $\xi,C,g$ 及列出的三项数据都固定。由初等性，它们对 $k'$ 的取值与对 $k$ 的取值相同。但

$$
k'(g)(\xi)=\ell(k(g)(\xi))>\ell(\eta).
$$

右端可任意高。这证明了命题。$\square$

因此，试图由上述局部信息给所有这些嵌入在同一位置的下一闭无界点找一个小于 $\kappa$ 的统一界，会在这个位置失败。证明只用到了已经给定的映射和每次存在一个合适的 $\ell$，没有选取一条长嵌入序列。

## 7　与所有预先指定的序数层级比较

令 $T$ 是 ZF 加上单一断言

$$
\forall\alpha\in\mathrm{Ord}\ \forall\xi\in\mathrm{Ord}\
\exists\delta>\xi\ P_\alpha(\delta).
$$

**命题 5。** 若 $\kappa$ 是自下标见证，则 $V_\kappa\models T$。

首先，$\kappa$ 是 Club Berkeley，故如第 5 节所证，任何 $V_\xi$ 的子集（$\xi<\kappa$）都不能共尾映到 $\kappa$。如果 $V_\kappa$ 中某个由公式定义的函数违反替代公理，其值的秩便在 $\kappa$ 中无界。外部由该集合结构的满足关系收集这些秩，就有了上述不可能的共尾映射。其余 ZF 公理由极限秩的封闭性和外部 ZF 得到。

其次，对 $\alpha,\delta<\kappa$，外部 $P_\alpha(\delta)$ 向下传到 $V_\kappa$。按 $\alpha$ 归纳，后继步中对于 $V_\kappa$ 内任意给定的 $M,C$，外部取到的 $j:M\to M$ 仍属于 $V_\kappa$，集合结构的初等性绝对。对它的临界点用归纳假设即可。极限步直接取全称量词。命题 1 又保证每个 $S_\alpha\cap\kappa$ 无界，故得结论。$\square$

甚至对任意 $A\subseteq V_\kappa$，每个 $S_\alpha\cap\kappa$ 都会遇到用 $A$ 和任意集合参数在 $(V_\kappa,\in,A)$ 里定义的闭无界序数类，因为从外部看它就是 $\kappa$ 上的闭无界集。这里仅使用外部层级向下传递，未假定内部计算的 $S_\alpha$ 与外部完全相同。

因此自下标原则证明 $T$ 有传递集模型。若 $T$ 一致，由第二不完备定理，$T$ 不能反过来证明存在自下标见证。这是相对强度结论，不能据此断言自下标原则一致。

### 为什么反射所有一阶公式也不够

对每个 $\alpha<\kappa$，平稳多个 $\beta\in T_\alpha\cap\kappa$ 同时满足

$$
(V_\beta,\in,R\cap\beta^2)\ \prec\ (V_\kappa,\in,R).
$$

用命题 3 的加强，令 $\beta$ 可以作固定 $R,\kappa$ 的嵌入的临界点，且其像在 $\kappa$ 中任意高。对左边结构中的参数，若右边结构满足某个存在公式，令 $\xi$ 为一个见证所能具有的最小秩。每个这样的嵌入都固定这些参数和右边的结构，故固定 $\xi$。如果 $\xi\ge\beta$，取 $e(\beta)>\xi$ 就有 $e(\xi)>\xi$，矛盾。因此某个见证在 $V_\beta$ 中。由 Tarski–Vaught 判据即得。

特别取 $\alpha=0$。这些 $\beta$ 在外部连 $P_1$ 都不满足，但 $V_\beta\models T$，甚至外部表 $R$ 所编码的每个低于 $\beta$ 的层级都在 $\beta$ 中无界。仍然有 $S_1\cap\beta$ 非平稳，因为若它平稳，命题 1 后面的单层蕴含就给出 $P_1(\beta)$。那个避开 $S_1$ 的闭无界集是 $\beta$ 的无界子集，秩为 $\beta$，不在 $V_\beta$ 里。这给出了一阶反射和所需的同时平稳反射之间的具体差别。

还可以预先指定任意 $A\subseteq V_\kappa$，在两边加上对应的谓词，取嵌入时一并固定 $A$。对这样得到的 $\beta\in T_\alpha$，要求 $\beta>\alpha+1$，则外部存在闭无界集避开 $S_{\alpha+1}\cap\beta$，但没有一个能在 $(V_\beta,\in,R\cap\beta^2,A\cap V_\beta)$ 中用内部参数定义出来。否则同一个公式和参数在大结构中也定义一个闭无界的序数类，且避开表中第 $\alpha+1$ 层。外部把它收集成 $\kappa$ 的子集就与命题 1 矛盾。

## 8　还缺什么

要走最小见证反证，只需让命题 2 的这张特定表在某个较小的不可数正则 $\delta$ 同时反射。现有推导能保证每个固定的 $\alpha$ 在所有更高层的点反射，也能任意指定临界点的精确层级。还缺少一个 $\delta$，使所有 $\alpha<\delta$ 都在同一个 $\delta$ 反射。

如果寻求交换嵌入的矛盾，第 4 节给出必须出现的具体配置。仅由交换关系推断 $j(\beta)=\beta$ 尚无依据。第 5 节否定了用 $j(\beta)$ 代替 $\beta$ 来反射所有闭无界集的一种尝试。第 6 节则否定了仅凭所列超滤资料统一约束所有像的尝试。这些是必要条件和失败路线，不构成候选原则的相对一致性证明。
