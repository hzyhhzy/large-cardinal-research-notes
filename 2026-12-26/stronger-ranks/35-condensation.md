# 35　用 $K\times X$ 编号整个 $H$

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [28](28-bounded-sequences.md) 与 [30](30-hereditary-small-model.md)。本篇在

$$
          W'=L(X,\mathscr U_d,\mathcal A,\vec Z,R)
$$

内部进行。记 $K=\Theta(X)$，$\delta=\operatorname{dom}(\vec Z)<K$。初始数据为 $X=V_{d+1}$、$d$ 完备超滤全体 $\mathscr U_d$、它的子族 $\mathcal A$、一张长度 $\delta$ 的 $\mathcal P(X)$ 值表 $\vec Z$，以及 $R:\mathscr U_d\to K$。每层 $R^{-1}(\{\alpha\})$ 的每一项可由一项 $Y\subseteq d$ 在该层中隔离。证明只用这项性质，不要求有全体超滤的良序。

取 $B$ 为上述五个初始参数的传递闭包，含五个参数本身。写 $L_\eta(B)$ 表示从 $B$ 开始、后继取带有限参数的可定义子集、极限取并的构造。因为起始集传递，各层保持传递且递增。对 $\max\{d,\delta\}<\alpha<K$，定义 $B_\alpha$ 为将 $\mathscr U_d,\mathcal A,R$ 三处先限制为 $R$ 值小于 $\alpha$ 的部分，再取相应的传递闭包。保留 $X,\vec Z$ 不变。

**定理。**

$$
     H=\bigcup\{L_\eta(B_\alpha):
                  \max\{d,\delta\}<\alpha<K,\ \eta<K\}.
              \tag{1}
$$

因此有一张满射 $E:K\times X\to H$，其图可用 $\mathcal C$ 中的类表示。

## 一　小集合的初等闭包

若 $\mathfrak M$ 是集合结构，语言可数，给定其论域的一个小子集 $a$，则在 $\mathfrak M$ 内有小的初等子结构 $N$ 包含 $a$ 的每个成员。这里“小”始终指可由 $X$ 的子集满射。

按 [30 第一节](30-hereditary-small-model.md) 的可定义部分满射，对每个带参数的存在要求取最早序号处的全部合格 $X$ 输入给出的见证。这是小的一批。对已经收集的小集上全部有限参数和公式同时做，再取可数次闭包。各步按同一规则确定，由小并封闭性，最终集合仍小。按存在见证判据它给出初等子结构。此处没有逐个任取一名见证。

## 二　凝聚

取 $a\in H$，使 $a\in L_\gamma(B)$。在充分高的 $W'$ 秩段中取第一节的 $N$，包含下列资料。

* $\operatorname{tc}(\{a\})$ 与 $X$ 的每个成员。
* $X,\mathscr U_d,\mathcal A,\vec Z,R,B,d,\delta,K,\gamma$ 各自作为元素。
* 到 $\gamma$ 为止的层表，各层满足关系及 [32](32-uniform-coding.md) 的 $\Pi$。

秩段取到这些集合、它们所用的序偶与有限列、相关满足关系和判定定义子集所需的资料都可直接计算。也可把这些表和投影作为结构中给定的关系。

若 $\beta\in N\cap K$，则 $\mathcal P(\beta)\subseteq N$，因为 $\pi_\beta\in N$，且 $X\subseteq N$。特别地 $\beta\subseteq N$。所以 $N\cap K=\alpha<K$。严格小于是因 $N$ 小。且 $\alpha>\max\{d,\delta\}$。

令 $\sigma$ 为 $N$ 的传递坍缩。$N$ 的成员关系外延由初等性得到，良基由真实成员关系的限制得到。由于所含的传递闭包，$\sigma(a)=a$，$\sigma$ 在 $X$ 的成员上为恒等，且 $\sigma(X)=X$。

若 $B_0\in N\cap\mathscr U_d$，则 $R(B_0)\in N\cap K=\alpha$。反之，若 $R(B_0)<\alpha$，以这一层号和一个隔离它的 $Y\subseteq d$ 为参数，能从 $\mathscr U_d,R$ 唯一读出 $B_0$，故 $B_0\in N$。每张这样读出的 $B_0$ 都是 $X$ 的子集，在坍缩下不变。因此

$$
       \sigma(\mathscr U_d)=\{B_0:R(B_0)<\alpha\}.
$$

同一检验给出 $\mathcal A,R$ 的相应限制。$\vec Z$ 的每个下标都在 $N$ 中，每一项是 $X$ 的子集，故这张表也不变。于是 $\sigma(B)=B_\alpha$。取传递闭包时没有额外成员遗漏，因为其成员均可由某个初始对象出发沿有限步成员关系到达，这个存在要求在 $N$ 中仍可见证。

对 $\beta\in N\cap(\gamma+1)$ 按序归纳，有

$$
                \sigma(L_\beta(B))=L_{\sigma(\beta)}(B_\alpha).
$$

初始步已证。若 $\beta$ 为后继，则前驱在 $N$ 中，旧层的满足关系经坍缩是新层的实际满足关系，可按每个有限公式归纳验证。旧层可定义子集若在 $N$ 中，定义式及有限参数可在 $N$ 中取得。反向，坍缩层的任意有限参数和公式都来自 $N$ 中这样的定义资料，所定义的子集由唯一性也在 $N$ 中。极限时，任一较早出现的成员若在 $N$ 中，其出现层也可在 $N$ 中取到，故坍缩后正好取并。

令 $\eta=\sigma(\gamma)$。它是小集 $N\cap\gamma$ 的序型，故 $\eta<K$。由 $a\in L_\gamma(B)$ 和 $\sigma(a)=a$ 得 $a\in L_\eta(B_\alpha)$。这证明 (1) 从左到右。

## 三　反向包含和统一编号

$R$ 的每一层可用 $d$ 的子集编号，所以 $R$ 值小于 $\alpha$ 的所有超滤构成小集。连同 $\vec Z$ 有小的下标集、所有项均为 $X$ 的子集，得 $B_\alpha$ 小。按 [30 第一节](30-hereditary-small-model.md) 的小并封闭性，$\eta<K$ 时 $L_\eta(B_\alpha)$ 仍小。后继只需公式和有限参数，极限时指标 $\eta$ 本身小。各层传递，故其任一成员都属于 $H$，证明反向包含。

对每个 $(\alpha,\eta)$ 取 [30](30-hereditary-small-model.md) 的编码中首次出现满射 $X\to L_\eta(B_\alpha)$ 的序号，合并该序号的全部合格编入与求值输入。所得满射由指标统一指定。$K$ 为无限初始序数，$K\times K$ 可编码入 $K$。配合 $X$ 内的配对，可把它们并成所求的 $E$。无效下标填空集即可。因为 $H$ 对有限配对封闭，图为 $H$ 的子集，属于 $\mathcal C$。
