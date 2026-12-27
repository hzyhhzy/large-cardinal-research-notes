# 每个回应都必须能重新作为出发点

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[Python](restart.py) · [一整行](strand.zh-CN.md) · [原公理与投影证明](../extensions/81-returning-rows.zh-CN.md)

在定向图里再指定一行作为候选行的清单。从清单中任一已出现的行出发，必须能选回清单中的另一行。旧行含有起跳点，新行里每一点都要能由原来的映射给出。这里没有统一的正规超滤要求，也不要求一张图保持整个回应族。

令 $W(\lambda)$ 为 [第 81 篇](../extensions/81-returning-rows.zh-CN.md) 第 1 节的原始版本，明确要求每个回应中的全部图由一个集合给出。记 $T_W=\mathsf{ZF}+\exists\lambda\,W(\lambda)$。下文是待复核的条件性推导，未证明 $W$ 相容。

$$
\boxed{D_W\text{ 处处有定义}\iff T_W\text{ 对具体停机断言可靠}.}
$$

若处处有定义，$D_W$ 最终严格支配 $T_W$ 加全部真 $\Pi^0_1$ 算术句可证全的每个确定性数值程序，包括[前一版整行程序](strand.py)。前两项仍是 6 和 257。这里已经用了多种有限检查，篇幅超过最早的单列版，价值在于明确测量重启机制本身。

## 1. 原则

$\lambda$ 为强不可达高度，$\mathscr D$ 为非空的 $\lambda$ 的无界子集族。对于任意 $D\in\mathscr D$、任意 $P\subseteq V_\lambda$ 和任意闭无界 $C\subseteq\lambda$，要求存在

$$
\kappa\in D\cap C,\qquad T\in\mathscr D,\qquad T\subseteq D\setminus(\kappa+1),
$$

和一列 $(j_i:i\in T)$，满足

$$
\begin{aligned}
j_i&:(V_\lambda,\in,P)\longrightarrow(V_\lambda,\in,P)\quad\text{初等},\\
\mathrm{crit}(j_i)&=\kappa,\qquad j_i(\kappa)=i,\\
i<m\in T,\quad z\subseteq V_\kappa&\quad\Longrightarrow\quad j_i(j_m(z))=j_m(z).
\end{aligned}
$$

因每个 $D$ 自己又能用来开始下一轮，每个 $D$ 自动平稳。特别是每个 $T$ 的递增枚举都有长度 $\lambda$。任取一次出发，便得到 [Strand 第 1 节](strand.zh-CN.md) 的 $S_\lambda(\lambda)$。但这并未要求每个平稳集都能作出发集。

## 2. 有限条款

以下沿用前三篇的记号。令 $H=[0,h)$，$V=A_{n-1}\cap H$，$U=A_n\cap H$，$X=A_{n-2}\cap H$，$Z=A_n$，$E_Z[x]=E[x]\cap Z$。

从 $A_1$ 选出一行 $r$，要求 $E[r]\cap A_1\ne\varnothing$。这个 $r$ 必须通用于所有轮次。仍对每个 $i+2\le n$ 的轮次做 [Seal 的单图检查](seal.zh-CN.md)，用通常的 $u_{i+1}$。在 $i+3\le n$ 时，另作以下检查。记 $s=i+1$。

对每个 $d\in E[r]\cap A_{s-1}$，各自选择

$$
c\in A_s\cap E[d]\cap H,\quad E[c]=[0,c),\qquad
t\in A_s\cap E[r].
$$

对这次的 $c$ 单独执行 [Strand 第 2 节](strand.zh-CN.md) 的全部检查，即以 $c$ 代替常规的 $u_{i+1}$，仍使用同一轮的旧颜色 $P_i$ 和选图颜色 $P_{i+2}$。因为 $c\in X$，成批映射检查一定会执行。表中由 $f(a,x)$ 给出各张映射的值。

称 $a$ 是链点，若对每个 $x\in E_Z[a]$ 都有

$$
E_Z[x]=\{y\in E_Z[a]:y<x\}.
$$

对 $s\le j\le n-3$ 额外检验

$$
E[t]\cap A_j\cap H
\subseteq E[d]\cap \{f(a,c):a\in A_{j+1}\cap H,\ a\text{ 是链点}\}.
\tag{1}
$$

这里为找到第一个输入 $a$ 留一轮时间。若不规定它的最迟入场轮，任意大证书中的见证可以始终拖在最后，无法保证读回。

## 3. 正向取样

在 $T_W$ 中取见证 $\lambda,\mathscr D$。令真实的 $H=V_\lambda$。对 $D\in\mathscr D$ 用集合

$$
\widehat D=\{V_\alpha:\alpha\in D\}
$$

来表示，令 $r=\{\widehat D:D\in\mathscr D\}$。形成 $A_1$ 时加入 $r$ 和任一 $\widehat D$。这些点都不是 $H$ 的成员，不改变初始满行。$r$ 及额外高标记都在新高顶点选定以前加入。

常规单图检查按 [Vault 第 3 节](vault.zh-CN.md) 和 [Seal 第 4 节](seal.zh-CN.md) 完成。现在看第 $s$ 次扩充时每个已知的 $d=\widehat D$。给定旧颜色和全部低处秩界，把旧颜色在 $H^2$ 上的每种颜色关系编成一个谓词。由第 1 节从 $D$ 出发，可取使 $\kappa$ 在给定秩界以上的回应。加入

$$
c=V_\kappa,\qquad t=\widehat T.
$$

每个 $c$ 都须在本身秩上编号最先，可以依次取更大的临界点。$A_s$ 要加入的通常低顶点也在所有这些 $c$ 之后另选。因此既保留 $u_s$ 的低顶点作用，又让每个候选 $c$ 成为满行。

设 $e:\lambda\to T$ 是递增枚举。对 $a\in H$ 用

$$
f_a=j_{e(\mathrm{rank}(a))}
$$

作成批图。给它们增加 [Strand 第 3 节](strand.zh-CN.md) 的一个编码点。另取一个足够晚的 $j_i$ 给这次的 $c$ 作单图检查。因为 $T$ 无界，它可以使 $i$ 高于第 $c$ 列真实旧颜色的所有优先代表的秩。该单图使用自己的另一标记，不要求整行的第一张图已经超过这个界。否则擅自删去 $T$ 的初段可能让回应集合离开 $\mathscr D$。

若某个 $y\in E[t]\cap A_j\cap H$，则 $y=V_\beta$ 且 $\beta\in T$。取 $a=e^{-1}(\beta)$，把这个序数点加入 $A_{j+1}$。于是 $a$ 是链点，且 $f_a(c)=V_\beta$。这里每个集合论序数的秩就是其本身。这样做只依赖已完成的 $A_j$ 和已选的回应。各轮目标和先前累积的检查只有有限多个，故可在决定下一轮的低秩界之前统一补入这些点。其余标签、像点、行差异等按前两篇补齐。由 $T\subseteq D$ 得 (1)。

## 4. 从无界多个证书读回整个家族

用 [Vault](vault.zh-CN.md) 的方法得到集合模型 $M\models\mathsf{ZF}$ 和强不可达高度 $\lambda$，其 $H=V_\lambda$。在每个有限分量用最小编码选择一份通过所有轮次的 $r$。因为 $r$ 自始属于 $A_1$，它读成模型中的一个集合，并且由 $E[r]\cap A_1\ne\varnothing$ 得 $r\ne\varnothing$。在 $M$ 中定义

$$
D_d=\{\alpha<\lambda:V_\alpha\in d\},\qquad
\mathscr D=\{D_d:d\in r\}.
$$

这是用一个集合参数所作的替代，整个家族都在模型中。此处不能只取外部随便挑出的可数多行。

固定 $d\in r$，以及模型中的任意 $P,C$。取充分晚的固定轮 $i$。$d$ 这时已经在场。按 [Seal 第 5 节](seal.zh-CN.md) 让旧颜色看见扩张结构的真值表、$C$ 的下一点函数及相应秩界。取得本次回应的 $c,t$，二者至迟在 $A_{i+1}$，故都在 $M$ 内，且 $c\in d$，$t\in r$。单图检查的回读只需要 $c$ 是满行并已在指定轮入场，从未用到它必须是当轮最大点。于是

$$
c=V_\kappa,\qquad \kappa\in D_d\cap C.
$$

已可看出 $\mathscr D$ 的每个成员都平稳。成批检查给出 [Strand 第 4 节](strand.zh-CN.md) 的一整列 $(F_\nu:\nu<\lambda)$。它们都保持 $P$，临界点是 $\kappa$，满足对应的低处吸收。

取 $\beta\in D_t$，故 $y=V_\beta\in t\cap H$。令固定标准轮 $j\ge s$ 足够晚，使 $y$ 到了 $A_j$。由 (1)，$y\in d$，且某个链点 $a\in A_{j+1}\cap H$ 满足 $f(a,c)=y$。这个 $a$ 有固定的年龄上界。它读到模型里一定是序数，因为其所有成员的成员都在其中，且成员之间由成员关系线性排列。任何违反这两条的实际见证最终都会出现在 $Z$ 内并违反链点检验。由标签的稳定性，$F_a(V_\kappa)=V_\beta$，即 $F_a(\kappa)=\beta$。因此

$$
D_t\subseteq D_d\setminus(\kappa+1),\qquad
D_t\subseteq\{F_\nu(\kappa):\nu<\lambda\}.
$$

第一像严格递增。在模型里对每个 $\beta\in D_t$ 取唯一的相应下标 $a$，再按此限制整行图，就是第 1 节所需的集合回应。这个限制不用选择公理。$d,P,C$ 任意，所以 $M\models T_W$。可靠性和增长的论证仍按 Vault 第 7 节。

## 5. 直接得到前一版的传递模型

由 $W(\lambda)$ 取一份回应 $(\kappa,T,(j_i:i\in T))$。$T$ 平稳。取

$$
\beta\in T\cap\{\gamma<\lambda:\mathrm{otp}(T\cap\gamma)=\gamma\}.
$$

这样的点存在，因为 $T$ 的递增枚举的极限封闭点集闭无界，并且在这些点以下枚举已经扫过同序型的初段。于是在 $\beta$ 之前已有长度 $\beta$ 的整行。

设 $j=j_\beta$。对 $\kappa$ 上任意闭无界集 $D$ 和任意 $B\subseteq V_\kappa$，由第 1 节的吸收要求，所有较早图都固定 $j(B)$ 和 $j(\kappa)=\beta$。它们在 $V_\beta$ 上的限制，按下标次序组成一条长度 $\beta$、共同临界点 $\kappa\in j(D)$ 的合格图列。沿 $j$ 拉回得到长度 $\kappa$ 的相应合格图列。故

$$
V_\lambda\models \mathsf{ZF}+
\text{“无界多个 }\kappa\text{ 满足 }S_\kappa(\kappa)\text{”}.
$$

任意高的 $\kappa$ 来自最初的闭无界挑战。这里没有用到强得多的[第 81 篇的并图初等性](../extensions/81-returning-rows.zh-CN.md)。

于是外层 $T_W$ 通过这个传递模型可统一证明 [Strand](strand.py) 处处有定义。若本程序总停机，它就最终严格支配 Strand。首项取前述 6 点例子的 $r=1$，第二项取 257 点例子的 $r=1$，这两项还没有成批检查。当前[小脚本](example_strand.py) 只测试首项及标签、成批约束的组件，未搜索更大的输入。
