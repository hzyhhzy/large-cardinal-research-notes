# 69　让原来的顶点进入新目标集

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇把两种要求合并在一次图的延拓里。用这条规则可推出[第 66 篇](66-exact-and-lift.zh-CN.md)的 $F$ 以及很多 $F$ 的集合模型。公理本身不提旧体系、游戏秩、可证性或一致性。

继续在 ZF 中，$\delta$ 不可数正则，$L>\delta$ 封闭。适用图指固定 $\delta$，临界点低于 $\delta$ 的初等图。以下高度均指大于 $\delta$ 的封闭高度。

## 69.1　条件 $K(\delta,L)$

有一个非空的集合族 $\mathscr C$，成员是 $L$ 中由高度组成的平稳集。

任给 $D\in\mathscr C$ 和 $P\subseteq V_L$，能取 $T\in\mathscr C,\ T\subseteq D$，使每个 $\lambda\in T$ 都有一个谓词 $R\subseteq V_\lambda$ 满足下面两条。

1. 对任意 $Q\subseteq V_\lambda$ 和闭无界 $C\subseteq\delta$，存在适用自图 $u$ 保持 $R,Q$ 两个谓词且临界点在 $C$ 内。
2. 对每一个保持 $R$ 的适用自图 $u:V_\lambda\to V_\lambda$、每个 $\nu\in T$ 大于 $\lambda$ 和任意极限高度 $\eta>L+\omega$，都有适用初等嵌入 $e:V_\eta\to V_\zeta$，$\zeta$ 极限，满足

   $$
   \begin{gathered}
   e\restriction V_\lambda=u,\qquad e(\lambda)=\nu,\\
   e\restriction V_L:(V_L,\in,P)\longrightarrow(V_L,\in,P)
       \ \text{初等},\\
   e(L)>\eta,\qquad L\in e(T).
   \end{gathered}
   $$

第一条阻止低处没有图而造成的空真。各个 $R$ 可以分别存在，不声明同时选择它们。不要求 $e(T)\cap L=T$。只有**旧输入** $D$ 被编入 $P$ 时，才自动得到 $e(D)\cap L=D$。

这一机制要求原顶点落在目标集的像中，同时要求无需保留高处未知参数的低层图能够按指定方向延拓。最后一行只标一个种子 $L$，没有令所有延拓产生同一超滤。

## 69.2　只看内部自图

定义 $K_0(\delta,L)$ 为去掉向外移动的版本。第二条只要求有 $V_L(P)$ 的适用自图延拓 $u$ 并将 $\lambda$ 送到 $\nu$，去掉 $\eta,\zeta$ 和最后一行。原来的 $\mathscr C$ 即可见证 $K_0$。

给定 $D\in\mathscr C$，对每个高谓词 $A\subseteq V_L$ 用一次 $K_0$，总有 $\lambda\in D$ 附有允许适用图在任意界以上延拓的谓词。故 $D$ 是[第 68 篇末节](68-coherent-stationary.zh-CN.md)所说的正集。记此性质为 $G(\delta,L,D)$。这句只量化本层和以下的对象，连同 $K_0$ 本身在 $V_{L+\omega\cdot 2}$ 内即可准确检验。

## 69.3　由顶点入像推出自由延拓的反射

任取 $D\in\mathscr C$。把 $D$ 本身作为高处谓词。用 $K$ 给出 $T\subseteq D$ 和一张高度足够的向外图 $e$。由取迹和顶点入像，

$$
e(D)\cap L=D,\qquad L\in e(T)\subseteq e(D).
$$

取迹用的是 $e\restriction V_L$ 的谓词初等性，证明同[第 65 篇](65-descending-board.zh-CN.md)第二节。

目标内 $L$ 仍然封闭，而且有 $G(\delta,L,e(D)\cap L)$。后一项正是上节证明的 $G(\delta,L,D)$。把“存在 $\theta\in e(D)$ 使 $G(\delta,\theta,e(D)\cap\theta)$”沿 $e$ 拉回，得到

$$
\exists\theta\in D\quad G(\delta,\theta,D\cap\theta).
$$

还可以先把任意闭无界 $E\subseteq L$ 加入谓词，因 $L\in e(E)$，得满足上式的 $\theta$ 在 $L$ 平稳。

这一步没有假设低处各个正集本身都属于同一超滤。

## 69.4　旧条件及其集合模型

对任意 $P\subseteq V_L$，由 $K$ 第一、二条的低处部分，取出的 $T$ 有[第 66 篇](66-exact-and-lift.zh-CN.md)的精确移动。再对 $D=T$ 用上节，有 $\theta\in T$ 使 $G(\delta,\theta,T\cap\theta)$。这正给出一次自由延拓。所以

$$
K(\delta,L)\ \Longrightarrow\ F(\delta,L).
$$

特别地，每个 $\mathscr C$ 中的集合都有一个子集，在其上多层游戏的秩处处达到最高可能值。

还有[第 61 篇](61-discontinuity.zh-CN.md)的 $J(\delta,L)$。给定高处谓词 $P$、要求的临界点范围与任意大的源高度，任选一对 $\lambda<\nu$ 属于所给 $T$，由两条条件得到对应 $e$。其在 $V_L$ 内保留谓词，且 $e[L]\subseteq L$。所以 $J$ 成立。

本层的 $F$ 和 $K_0$ 都可在固定的有限秩余量里表达。由 $J$ 推出的 $H$，取 $\chi=L+\omega\cdot3$，以 $\mathscr C$ 作高参数，得到平稳多个 $\mu<L$，每个有 $\mu+\omega<b<L$，有一张 $i:V_b\to V_\chi$ 将 $\mu$ 送到 $L$ 并固定 $\delta$。因为 $\chi=L+\omega\cdot3$，由初等性 $b=\mu+\omega\cdot3$，或直接在 $V_\chi$ 中要求足够的余量。故两条件在 $V_b$ 中成立且绝对。综上

$$
\boxed{\{\mu<L: F(\delta,\mu)\land K_0(\delta,\mu)\}\text{ 在 }L\text{ 平稳}.}
$$

$V_L$ 也是有任意高这种高度的 ZF 模型。每个低处 $F$ 又给出平稳多个满秩点。

## 69.5　更精确的相对下压

若 $D\in\mathscr C$，上式检查 $\mu$ 时可再限制在 $D$ 中。直接用第 61 篇第三节的证明，把 $D$ 和任意给定的闭无界集一起标入高处谓词，使用给这个 $D$ 的图，就有 $L\in e(D)$，所以原来用 $\mu^*=L$ 作的见证仍然有效。

同理可令取出的 $\mu\in D$ 处同时反射任意事先给出的高参数和全部低参数的真值。此处并不推断低处已经看到整个向外的 $K$。后者要对任意大的源高度量化。

## 69.6　当前限制

* 集合族须允许按输入缩小目标集。若先固定同一个非空 $T$ 再允许所有 $P$，输入任一指定 $\lambda\in T$ 的单点即可反证。
* $D\in\mathscr C$ 不等于 $D$ 的每个平稳子集也在 $\mathscr C$。后一要求同[第 68 篇](68-coherent-stationary.zh-CN.md)末节冲突。
* 在 $D$ 上给定挑战时，所得的 $T$ 尚未给出一张同时为每个 $\lambda$ 选好保护谓词或自图的表。[第 67 篇](67-no-inherited-guard.zh-CN.md)的限制仍然有效。
* 尚未证明 $K$ 或 $K_0$ 的一致性。最可疑的地方是“每个适用 $u$ 都能延拓”。后续应独立检验这个全称量词。
