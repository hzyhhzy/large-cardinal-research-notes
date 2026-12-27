# 66　用精确移动与一次自由延拓推出整个多层游戏封顶

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

以下给出一种不把递归层数写进公理的加强。两种局部行动发生在不同层，不要求高临界点。由它们将推出[第 65 篇](65-descending-board.zh-CN.md)的最高可能秩，并在更低处得到这种最高秩条件的集合模型。

固定正则不可数 $\delta$，称初等自图为适用的，若临界点在 $\delta$ 内且图固定 $\delta$。记 $V_a(P)$ 为 $(V_a,\in,P)$。以下出现的大于 $\delta$ 的高度均封闭。

## 66.1　两条规则

在 $L>\delta$ 上，对每个 $P\subseteq V_L$，要求有平稳集 $T\subseteq(\delta,L)$，每个成员均为封闭高度，满足以下两条。

**精确移动。** 任取 $\lambda<\nu$ 属于 $T$、$Q\subseteq V_\lambda$ 和闭无界 $C\subseteq\delta$，有适用的 $j:V_L(P)\to V_L(P)$，使

$$
\operatorname{crit}(j)\in C,\quad
j(\lambda)=\nu,\quad
j[\lambda]\subseteq\lambda,\quad
j\restriction V_\lambda:V_\lambda(Q)\to V_\lambda(Q)\ \text{初等}.
$$

**一次自由延拓。** 有一个 $\theta\in T$，使对任意 $A\subseteq V_\theta$，能选出某个 $\lambda\in T\cap\theta$ 和 $R\subseteq V_\lambda$。每个适用的 $u:V_\lambda(R)\to V_\lambda(R)$ 都可延拓为适用的 $j:V_\theta(A)\to V_\theta(A)$，且 $j(\lambda)$ 可任意高于事先给出的 $\eta<\theta$。

记合取为 $F(\delta,L)$。在第二条中，$R$ 可以依赖于 $A$。第一条保证没有哪个 $R$ 能通过排除所有适用自图来使延拓条件空真。这里只要有一个 $\theta$ 就够。若在所有 $\theta\in T$ 上强求第二条，则最小的 $\theta$ 立即反证。

## 66.2　精确移动使低于高度的统一秩值无法继续增长

令 $r_\delta(\lambda)$ 如[第 65 篇](65-descending-board.zh-CN.md)。对 $\lambda\in T$，给它任意谓词 $Q$，在 $T$ 内选取更大的目标，第一条就保证相应初局合格。所以 $r_\delta(\lambda)>0$，而非零值必是后继序数。写成

$$
r_\delta(\lambda)=d(\lambda)+1,\qquad d(\lambda)\le\lambda .
$$

$d(\lambda)$ 在 $V_L$ 内由 $\delta,\lambda$ 唯一定义并算对。

若 $\lambda<\nu$ 都在 $T$，且 $d(\lambda)<\lambda$，就在第一条中用低处谓词 $\{d(\lambda)\}$，于是 $j$ 固定 $d(\lambda)$，并将其送为 $d(\nu)$。若 $d(\lambda)=\lambda$，直接用初等性得 $d(\nu)=\nu$。从 $T$ 的最小成员开始，有且只有两种可能：

* $d$ 在整个 $T$ 上恒为一个小于 $\min T$ 的值。
* $d(\lambda)=\lambda$ 对整个 $T$ 都成立。

## 66.3　自由延拓排除常值

先固定 $A$ 和相应的 $\lambda,R$。对任意低处新谓词 $Q$，以两枚自然数标签将 $R,Q$ 合并成 $R\oplus Q$。在任何从 $(\lambda,R\oplus Q)$ 开始的局面外面插入 $(\theta,A)$，同时把原来第一层的谓词换成 $Q$，秩不会降低。

证明从合格性开始。给定新的临界点约束和所有目标界，先用旧局面得到适用的 $u$ 满足原有的低处要求。它也保持 $R$，故可依第二条延拓，在新增的 $\lambda$ 处跨过新给的目标界。原来的所有低处参数与跳跃都原样保留。秩不减由递归定义对最后一个高度归纳，因为插入外层不妨碍后续使用任何更低的新挑战。

假如上一节第一种可能成立，常值记为 $\beta$，则原初局秩至少 $\beta+1$，故

$$
\min_{Q\subseteq V_\lambda}r(((\theta,A),(\lambda,Q)))\ \ge\ \beta+1.
$$

按局面秩的定义，$r(((\theta,A)))\ge\beta+2$。对任意 $A$ 都成立，故 $r_\delta(\theta)\ge\beta+2$，与 $\theta\in T$ 矛盾。

因此

$$
\boxed{\forall\lambda\in T\quad r_\delta(\lambda)=\lambda+1.}
$$

## 66.4　实际的集合模型

对每个 $\lambda\in T$，精确移动使 $\lambda$ 可以越过 $L$ 中任意给定的界。由[第 62 篇第二节](62-free-high-jump.zh-CN.md)，$V_\lambda\prec V_L$。又因 $T$ 在 $L$ 无界且秩计算绝对，

$$
V_L\models\mathrm{ZF}+\text{“有任意高的封闭 }\lambda\text{ 满足 }r_\delta(\lambda)=\lambda+1\text{”}.
$$

每个 $\lambda\in T$ 的 $V_\lambda$ 也满足这套理论。这比单独要求最高点封顶给出的下界更进一步，后者直接只给低处每个已给阈值分别有无界见证。

仅用同一个 $\delta$，公理里没有写入秩、时钟、真理谓词或一致性断言。模型结论来自精确移动与延拓的相互限制。

## 66.5　可削弱处和风险

真正用到的延拓只需保留有限多层所给的谓词、低处跳跃约束和临界点落在相同的闭无界集，并不需要把原来 $u$ 的整个图原样延拓。因此若完整延拓有矛盾，可改成以下条件。

给定选好的 $\theta,A,\lambda,R$，对任意从 $(\lambda,R\oplus Q)$ 开始的有限局面、任意给定的一次目标约束，若有合格自图实现这些约束，则对于每个 $\eta<\theta$，插入 $(\theta,A)$ 并把第二层改为 $(\lambda,Q)$ 后也有自图实现这些约束及 $j(\lambda)>\eta$。

此处只调整一次局部图的存在性，没有引入剩余秩。以上证明仍逐步适用。

完整延拓对于任意局部图可能过强，尤其不可让恒等图参加延拓，否则得到临界点为 $\lambda>\delta$ 的图。在有更低的 Berkeley 时，这已由[主线第 64 篇](../main/64-two-berkeley.zh-CN.md)禁止。现在只允许临界点低于 $\delta$ 的图。[第 64 篇的短种子禁令](64-no-short-seeds.zh-CN.md)仍是对每次延拓的限制。没有得到两种版本的相容性证明。
