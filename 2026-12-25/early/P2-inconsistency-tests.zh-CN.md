# 两轮乘法表原则 $P_2$ 的反证尝试

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

2026-12-25。背景为纯 ZF，采用[原笔记第 1 节的两轮规则](two-rounds.zh-CN.md)。以下是纸面推导，没有 Lean 形式化。本文没有得出 $P_2$ 自相矛盾，也没有得到一致性上界。

## 1　反证目标

记 $S$ 为全体 Club Berkeley 基数的类。说 $j$ 是初等自嵌入时，总以首个被移动的序数为其临界点。以下出现的嵌入都作用在集合上。

原笔记第 2、3、7 节给出等价式。对不可数正则 $\delta$，

$$
P_2(\delta)\ \longleftrightarrow\quad
\forall M\ni\delta\ \forall C\subseteq\delta\text{ club}\quad
\exists j:M\to M\text{ 初等}\quad \operatorname{crit}(j)\in C\cap S .
$$

$M$ 遍历传递集。等价地，可取任意足够大的极限秩 $V_\theta$ 作定义域，要求嵌入固定任给的有限元组参数。一个方向把参数编码成可定义的对象，另一方向固定 $M$ 再限制嵌入。

这里最容易出错的是从局部表达到全局 $S$。若某个 $\kappa<\delta$ 不是 Club Berkeley，就取其失败见证的最小秩。替代公理给出所有这些最小秩的统一上界。把首轮棋盘选在这个界之上，次轮便能根据实际落点选取一个反例。只需为实际出现的那一个落点取见证。

## 2　把第一轮的映射塞进第二轮

假设 $P_2$ 成立，取最小见证 $\delta$。取高秩 $V_\theta$ 上的第一轮嵌入 $j$，临界点为 $\kappa\in S\cap\delta$，使 $j$ 固定 $\delta$ 和 $S\cap\delta$。令

$$
U=\{A\subseteq\kappa:\kappa\in j(A)\}.
$$

它是正规、非主、$\kappa$ 完备的超滤，包含每个闭无界集，且 $S\cap\kappa\in U$。因为 $\kappa\in S$ 是全局性质，可以在更高的 $V_\Theta$ 上取第二个初等自嵌入 $k$，固定 $j,V_\theta$ 及其他指定参数，且 $\mu=\operatorname{crit}(k)$ 落在任意指定的 $\kappa$ 上的闭无界集中。也可以直接把 $j$ 的图作为原棋盘上的额外谓词来要求交换关系。

于是

$$
k\circ j=j\circ k\quad\text{在 }V_\theta\text{ 上},\qquad
k(\kappa)=\kappa,\qquad k(U)=U .
$$

**引理 1。** 若 $k$ 固定序数 $\lambda$ 和其上的一个可数完备超滤 $W$，且定义域足够高，则

$$
\{\beta<\lambda:k(\beta)=\beta\}\in W .
$$

证明。若不然，移动点集 $A$ 在 $W$ 中。由 $k(W)=W$，每个 $k^n(A)$ 都在 $W$ 中。集合 $B=\bigcap_{n<\omega}k^n(A)$ 仍在 $W$ 中，且 $B\subseteq k(B)$。于是

$$
\min B\le\min k(B)=k(\min B)\quad\text{且}\quad
\min k(B)\le\min B.
$$

故 $\min B$ 是不动点，与 $B\subseteq A$ 矛盾。交的序列是对给定映射的递归，不用可数选择。$\square$

因此 $k$ 在 $U$ 几乎处处不动。等价地，$j(k\restriction\kappa)(\kappa)=\kappa$，这里 $k\restriction\kappa$ 是序数上的映射。这排除了用第二轮强迫它在 $U$ 测度一的集合上到处移动的想法。

## 3　两类临界点必须分开

由 $\delta$ 最小，$P_2(\kappa)$ 失败。故有传递集 $M\ni\kappa$ 和闭无界集 $C\subseteq\kappa$，使 $M$ 的初等自嵌入没有临界点落在 $C\cap S$。这只使用一个失败见证。

取 $\Theta$ 足够大，第二轮额外固定 $M,C,S\cap\kappa$。给定任意闭无界集 $D\subseteq\kappa$，令 $\mu$ 落在 $D\cap C\cap\operatorname{acc}(S\cap\kappa)$ 中，其中 $\operatorname{acc}$ 表示极限点集。这个交仍然闭无界，所以仍有合法的 $k$。限制到 $M$ 可知

$$
\mu\notin S,\qquad S\cap\mu\text{ 无界于 }\mu .
$$

$\mu$ 是不可数正则基数，也是普通 Berkeley，因为任意传递集若包含 $\mu$，也包含其下所有较小的 Berkeley 基数，可在任意门槛以上选一个来应用定义。可是 $S\cap\mu$ 必为非平稳集。否则对任意 $\mu$ 上闭无界集 $D$，选 $\alpha\in S\cap\mu$ 为 $D$ 的极限点，在 $\alpha$ 处用 $D\cap\alpha$ 即得 $\mu\in S$。

于是 $\kappa$ 下同时存在两类点。

- $S\cap\kappa$ 属于 $U$。
- 正则、是 Club Berkeley 基数的极限、自身却不是 Club Berkeley 的基数组成平稳集，且这个集不属于 $U$。

所以若能独立证明“正则的 Club Berkeley 极限必为 Club Berkeley”，便会推翻 $P_2$。只用无界性无法把任给闭无界集的极限点与这些较小基数对齐。

**进一步的限制。** 第二类点中甚至有平稳多个 $\mu$，对固定的上述高秩结构和全部给定参数，同一个 $\mu$ 可作临界点使 $k(\mu)$ 在 $\kappa$ 中任意高。证明采用 Bagaria、Koellner、Woodin 的 [Theorem 3.8](https://www.researchgate.net/publication/335275399_LARGE_CARDINALS_BEYOND_CHOICE) 的闭合点论证。若某闭无界集 $D$ 上没有这样的 $\mu$，对每个 $\xi\in D$ 取所有允许的 $k(\xi)$ 的最小上界 $b(\xi)<\kappa$，此处只计入临界点为 $\xi$ 的映射，空集取 0。把 $D$ 先与上段的限制相交。再使 $k$ 固定 $D$ 及闭无界集

$$
E=\{\beta<\kappa:\forall\xi\in D\cap\beta,\ b(\xi)<\beta\},
$$

并取 $\mu\in D\cap E$。只需固定 $E$ 这个小集合，无需把全体嵌入放进自身的定义域。由 $k(\mu)\in E$ 得 $b(\mu)<k(\mu)$，矛盾。

## 4　一个能得出矛盾的附加条件

先去掉命中闭无界集的要求。令 $\rho$ 为满足下式的最小序数。

$$
\forall M\ni\rho\ \exists i:M\to M\text{ 初等},\qquad
\operatorname{crit}(i)\in S\cap\rho .
$$

其中 $M$ 传递。由 $P_2(\delta)$ 知 $\rho\le\delta$。不能擅自把 $\rho$ 等同于 $\delta$。

对每个 $\alpha<\rho$，由最小性有传递集 $M_\alpha\ni\alpha$，在它上面不存在临界点属于 $S\cap\alpha$ 的初等自嵌入。令 $W_\alpha$ 为所有此类**最小秩**见证组成的非空集合。$\langle W_\alpha:\alpha<\rho\rangle$ 由替代公理存在。

给定单个 $\alpha<\rho$，同时固定 $\alpha$ 与一个上述见证，所得临界点必大于 $\alpha$。固定 $\alpha$ 排除等号，限制到见证排除更小的临界点。这还表明 $S\cap\rho$ 无界，$\rho$ 为极限基数。

**定理 2。** 对每个 $\xi<\rho$ 和每个序数 $\nu$，都不存在一个以 $V_\xi\times\nu$ 的子集为定义域的函数 $F$，其值为二元组 $(\alpha,M)$，其中 $M$ 是上面的失败见证，且第一坐标在 $\rho$ 中无界。这里甚至允许见证不是最小秩。

证明。假设有 $F$。取两个足够大的极限秩 $\eta<\Theta$，把 $F$、$\nu$ 以及所用集合放进 $V_\eta$，且 $\Theta>\eta+\omega$。在 $V_\Theta$ 上取初等自嵌入 $i$，使它固定 $\eta,F,\nu,\rho,S\cap\rho$，并且

$$
\xi<\operatorname{crit}(i)\in S\cap\rho .
$$

若 $\rho$ 奇异，再固定一条定义域为 $\operatorname{cf}(\rho)$ 的共尾函数，令临界点大于其定义域。前述固定单个失败见证的办法可把临界点推到任何预先给定的界以上。

令 $e_0=i\restriction V_\eta$，$e_{n+1}=i(e_n)$，$\lambda_n=\operatorname{crit}(e_n)$。每个 $e_n$ 都是 $V_\eta$ 的初等自嵌入，且 $\lambda_n=i^n(\lambda_0)\in S\cap\rho$。注意这里对映射的**图**施行 $i$，与复合幂不同。每个 $e_n$ 都固定 $F,\nu$，且逐点固定 $V_\xi$。

数列 $\lambda_n$ 严格递增且 $\tau=\sup_n\lambda_n<\rho$。若 $\rho$ 正则，这是正则性的直接结果。若 $\rho$ 奇异，刚才固定的共尾函数的每个值都被 $i$ 固定，其中任何一个大于 $\lambda_0$ 的值都是上界。

对每个 $\beta<\nu$，存在 $n$ 使 $e_n(\beta)=\beta$。否则令 $B$ 为所有被每个 $e_n$ 移动的 $\beta<\nu$ 组成的集合。由序列被 $i$ 左移一项，有 $B\subseteq i(B)$。若它非空，最小元被 $i$ 固定，因而也被 $e_0$ 固定，矛盾。

现在取 $F(x,\beta)=(\alpha,M)$ 且 $\alpha>\tau$。选 $n$ 使 $e_n(\beta)=\beta$。因 $x$ 也固定，$e_n(M)=M$。限制到 $M$ 得初等自嵌入，临界点 $\lambda_n\in S\cap\alpha$，与 $M$ 的选择矛盾。$\square$

特别地，若能对这一个特定的非空集合族在无界多个位置上作部分选择，便可推翻 $P_2$。取一条共尾序列还可得 $\mathrm{AC}_{\operatorname{cf}(\rho)}$ 失败。这里的部分选择指一次性给出函数，逐个位置分别有见证已知成立。

这条论证借鉴 [Bagaria、Koellner、Woodin，第 5 节](https://www.researchgate.net/publication/335275399_LARGE_CARDINALS_BEYOND_CHOICE) 对最小 Berkeley 基数的选择障碍。这里使用限定为 Club Berkeley 临界点的最小界。对序数指标的处理使用了上面的最小移动点论证。

## 5　甚至不能统一挑出有限候选

**定理 3。** 给定任意集合参数 $p$ 和任意下界 $\gamma<\rho$，存在 $\gamma<\tau<\rho$，$\operatorname{cf}(\tau)=\omega$，且 $\tau$ 是 Club Berkeley 基数的极限。对每个 $\tau\le\alpha<\rho$，若非空的 $D\subseteq W_\alpha$ 可以从 $p$、有限多个序数和有限多个 $V_\tau$ 中的元素定义，则存在一个从 $\omega$ 到 $D$ 的单射。特别地，$D$ 不可能是单元素集、有限集，甚至不可能是 Dedekind 有限集。

这里“可以定义”精确定为在某个集合秩 $V_\zeta$ 上由公式唯一确定，定义中允许的参数均属于该秩。

证明。所有需要讨论的 $D$ 都在集合 $\bigcup_{\alpha<\rho}\mathcal P(W_\alpha)$ 中。先允许 $V_\rho$ 中的参数。对其中可定义的每个 $D$，取允许定义它的**最小** $\zeta$。利用集合满足关系和替代公理，可以把这些定义秩统一界住，无需选择参数或公式。取第 4 节中 $\eta$ 充分大，超过所有这些秩，且把 $p$ 和序列 $\langle W_\alpha:\alpha<\rho\rangle$ 也放进去。照前面的方法取 $i$，令其固定 $p$，并取 $\lambda_0>\gamma$。仍记 $\tau=\sup_n\lambda_n<\rho$。

每个小于 $\eta$ 的序数最终被全部 $e_n$ 固定。存在某个 $n$ 固定它，已经由定理 2 的最小元论证给出，只需将 $\nu$ 换成 $\eta$。而

$$
e_{n+1}\circ e_n=e_n\circ e_n
$$

在 $V_\eta$ 上成立。$n=0$ 时由 $e_1=i(e_0)$ 得到，之后对等式施行 $i$ 即可。因此一个点一旦固定，后面就始终固定。

现在固定 $\alpha,D$ 及某个允许的定义。取 $n$ 充分大，使 $e_n$ 固定 $\zeta$ 和全部序数参数，且其他低秩参数全部属于 $V_{\lambda_n}$。由初等性 $e_n(D)=D$。选取**一个** $M\in D$。则

$$
M,\quad e_n(M),\quad e_n^2(M),\quad e_n^3(M),\ \ldots
$$

均在 $D$ 中。这里用的是同一个映射的复合幂。若有重复，便有某个正整数 $r$ 及 $M'\in D$ 满足 $e_n^r(M')=M'$。限制 $e_n^r$ 到 $M'$，其临界点仍为 $\lambda_n$，因为序数不会被向下移动。又 $\lambda_n\in S\cap\alpha$，与 $M'\in W_\alpha$ 矛盾。因此该序列单射。$\square$

**推论。** 对这族 $W_\alpha$，在无界多个位置上同时挑出非空有限候选集也不可能。若有这样的函数，就把函数本身用作 $p$，再取定义域中大于 $\tau$ 的 $\alpha$。取值由 $p,\alpha$ 唯一确定，违背定理 3。将“有限”换成“Dedekind 有限”仍然成立。

### 一个必须避开的推理错误

保全集合并不意味着其中有一个元素不动。即使该集合可数，也不能把上一证明中的有限候选论证直接照搬过去。这里有一个直接从同一 $i$ 得到的例子。

写 $\vec\lambda=\langle\lambda_n:n<\omega\rangle$。对每个整数 $a$，令

$$
X_a=\{s\in{}^\omega\tau:\text{对充分大的 }m,\ s(m)=\lambda_{m+a}\}.
$$

只在 $m+a\ge0$ 时使用该下标。它们非空、彼此不交。由于 $i(\tau)=\tau$ 且 $i(\vec\lambda)=\langle\lambda_{n+1}:n<\omega\rangle$，有

$$
i(X_a)=X_{a+1},\qquad
i\bigl(\{X_a:a\in\mathbb Z\}\bigr)=\{X_a:a\in\mathbb Z\}.
$$

后一个集合是可数的，但 $i$ 在它上面没有任何有限周期。这里没有声称 $X_a$ 本身属于 $W_\alpha$，这个例子只排除了从“可数且集合整体固定”直接推到“有周期点”的论证。

## 6　检验强弱

定理 2 的关键前提仅是“存在 $\rho$ 使每个结构都允许某个 Club Berkeley 临界点”。它弱化了 $P_2$ 的闭无界要求。第 3 节则实质上利用了第二轮临界点的平稳性。

原始规则允许对手逐轮选择任意一张表。把为每个 $\alpha$ 分别存在的反例同时装进一张表，需要上面的额外选择步骤。纯 ZF 没有为这个特定集合族自动提供它。特别地，最小秩只能选出 $W_\alpha$，不能据此让某个嵌入逐点固定 $W_\alpha$ 的成员。

仍未排除第一轮全局允许 Club Berkeley 临界点，而第二轮在更小层级中能命中每个闭无界集、却可以被迫避开所有 Club Berkeley 临界点的情形。
