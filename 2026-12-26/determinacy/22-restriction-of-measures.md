# 由序数超滤子的限制识别遗失的集合

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

前两节是纯 ZF + DC 的论证。第三节用于 [07](07-descent.md) 和 [11](11-fixed-point.md) 中的相邻模型，第四节讨论以最小元比较的自然提升。未证所有原始 canonical 模型都满足普遍弱准确定性。

## 1. 可数完备布尔代数的限制定理

在 $M\models\mathrm{ZF}+\mathrm{DC}$ 内工作。约定 $\beta(C)$ 是布尔代数 $C$ 上的可数完备超滤子集，$\beta(X)$ 表示 $\beta(\mathcal P(X))$，从上下文区别两者。设 $X$ 非空且已给定良序，$C\subseteq\mathcal P(X)$ 是含 $X$ 的布尔代数，对可数交封闭。只假设 $[C]^{\le\omega}$ 上有细的可数完备超滤子 $m$。记

$$
       r:\beta(X)\longrightarrow\beta(C),\qquad r(U)=U\cap C.
$$

**定理。** $r$ 满射。对任何 $S\subseteq X$，

$$
      S\in C\quad\Longleftrightarrow\quad
      \forall U_0,U_1\in\beta(X)\
      \bigl(r(U_0)=r(U_1)\Longrightarrow
      (S\in U_0\longleftrightarrow S\in U_1)\bigr).                \tag{1}
$$

特别地，$r$ 为单射当且仅当 $C=\mathcal P(X)$。

证明。对 $v\in\beta(C)$ 和样本 $s$，令

$$
                 a_v(s)=\min\bigcap(v\cap s),
$$

空交取 $X$。交属于 $v$ 故非空。由细性，$(a_v)_*m$ 限制到 $C$ 正好是 $v$。这是同时给所有 $v$ 的一个截面。

若 $S\notin C$，令

$$
       H=\{T\in C:T\subseteq S\ \lor\ T\subseteq X\setminus S\}.
$$

$H$ 无可数子覆盖，否则把其中包含在 $S$ 内的那批取并得到 $S\in C$。于是

$$
                   b(s)=\min(X\setminus\bigcup(s\cap H))
$$

总有定义。$v=r(b_*m)$ 与 $H$ 不交。对每个 $s$，$\bigcap(v\cap s)$ 属于 $v$，必同时遇两色 $S_0=S$ 和 $S_1=X\setminus S$。分别令

$$
         U_i=\bigl(s\mapsto\min(S_i\cap\bigcap(v\cap s))\bigr)_*m .
$$

由细性，二者都扩张 $v$，且 $S_i\in U_i$。这证出 (1) 的实质方向。另一方向直接由限制定义给出。

更精确地，对一个**给定的** $v$，某个扩张含 $S$ 当且仅当 $S$ 遇 $v$ 中每个集合。因而同一纤维对 $S$ 的判定不恒定，当且仅当 $v$ 与 $H$ 不交。证明仍用上面的公式。

### 1.1. 为什么要保留良序

在实数集 $\mathbb R=\omega^\omega$ 上取可数或余可数集合的代数。余可数测度是该代数上的可数完备超滤子。可是 $\mathbb R$ 上的可数完备超滤子全是主超滤子，逐位用可数分拆选出唯一一个实数即可。因此这里限制不满，且限制单射不能推出代数等于全幂集。即使另有 $\omega_1$ 超紧性，这个例子仍然存在。

## 2. 单个新集合对应多少个新判定

对 $S\subseteq X$ 定义

$$
  \partial_C S=\{v\in\beta(C):\text{每个 }T\in v\text{ 都遇 }S
       \text{ 及其补}\}.
$$

在由 $\widehat T=\{v:T\in v\}$ 生成的 Stone 拓扑中，这是由主点标出的两色的闭包之交。这里只取可数完备的点。记 $C[S]$ 为添加 $S$ 后生成的对可数运算封闭的布尔代数。则

$$
 C[S]=\{(S\cap T_0)\cup((X\setminus S)\cap T_1):T_0,T_1\in C\}.
$$

由两色上的运算分别进行可知右边已有所需封闭性。在 $\beta(C[S])\to\beta(C)$ 中，$\partial_C S$ 上的点恰分成两个，其余点不分裂。每条延伸一旦指定是否包含 $S$，在上式所有元素上的取值都已确定，存在性由第 1 节给出。

更一般地，给定一列 $\vec S=\langle S_n:n<\omega\rangle$，记 $c(x)(n)=1$ 当且仅当 $x\in S_n$。对每个 $v\in\beta(C)$，所有扩张 $U\in\beta(X)$ 给出的取值列

$$
             \langle\mathbf 1_{S_n\in U}:n<\omega\rangle
$$

恰为 $\bigcap_{T\in v}c[T]$。必要性由可数完备性，充分性对给定 $z$ 用第 1 节把 $c^{-1}\{z\}$ 加进扩张。由此也可描述 $\beta(C[\vec S])$ 的整条纤维，因为可数运算生成的集合由原子取值确定。

没有用 Stone 空间紧致性或不可数选择。一个相关的覆盖陈述是，若 $H\subseteq C$ 使所有 $\widehat T$（$T\in H$）覆盖 $\beta(C)$，则有可数子覆盖。若没有，用第 1 节的 $b$ 构造避开全部 $H$ 的点即可。反向用可数完备性。

## 3. 传给 $D=F(M)$

设 $M$ 满足 07 的输入，$D=F(M)$。设 $M$ 中 $\omega_1$ 对所需的棋盘有细的可数完备超滤子。对任意序数 $\eta>0$ 置

$$
                  X=\eta,\qquad C=\mathcal P^D(\eta).
$$

$C$ 在 $M$ 中对可数交封闭。事实上取 07 的充分高选取点 $\lambda$，在 $U_\lambda=(M[G])_\lambda$ 内 $D_\lambda=N^{U_\lambda}$ 可数闭，且强迫不添这类可数列。同理所有 $\eta$ 的可数子集、$C$ 的可数子集都相同。这里及下文取 $\lambda$ 高于所用的这些集合和低秩运算。

在 $M$ 中

$$
                     \beta(C)=\beta^D(\eta).                       \tag{2}
$$

从右到左用可数列相同。从左到右，$v\in\beta(C)$ 在 $U_\lambda$ 中是可数完备的 $N^{U_\lambda}$-超滤子。由手稿 *A canonical model of set theory* 的 Proposition 3.1，$v\in N^{U_\lambda}$。故 $v\in D$，也在其中可数完备。此步在 $M$ 内不要求一个选择良序把 $C$ 排好。

故对每个 $\eta$，

$$
           r_\eta:\beta^M(\eta)\longrightarrow\beta^D(\eta)
$$

是满射。以下条件等价。

1. $r_\eta$ 单射。
2. $\mathcal P^M(\eta)=\mathcal P^D(\eta)$。
3. 对每个 $S\in\mathcal P^M(\eta)$ 和每个 $v\in\beta^D(\eta)$，有一个 $T\in v$ 在 $S$ 及其补给出的染色下单色。

这由 (1)、(2) 以及单纤维陈述立即得到。更一般地，(1) 在给定 $S$ 时逐个识别它是否在 $D$ 中。

若 $M=N^V$ 是原始外层的手稿模型，满足 [11 第 6 节](11-fixed-point.md) 的输入，则

$$
 M\models\text{普遍弱准确定性}
      \quad\Longleftrightarrow\quad
          \text{对每个 }\eta>0,\ r_\eta\text{ 单射}.                \tag{3}
$$

正向由 11 的序数集一致。反向稍须说明。由上面条件 2，对每个 $\eta$，两个模型的 $C_\eta$ 相同。在 $M$ 中，任意 $D$ 内的值域游戏已由 07 给出弱准策略。这说明两个外层 $V,U_\lambda$ 对 **$D$ 的事件** 使用同一 club 谓词。为逐层比较 $L(C_\eta)[F_\eta]$，在每个后继阶段只需比较上一层已有的事件。该层按归纳属于 $D$，谓词在该层上的取值相同，于是下一层相同。极限取并即得 $M=D$。最后用 07。这也补充了 11 第 6 节原本以值域游戏确定为前提的议论，在原始模型中所有序数集一致本身就已足够。

若只给一般 $M$，不假设它有上述构造表述或 [11 第 5 节](11-fixed-point.md) 的高层嵌入，则本节只推出序数集一致。

## 4. 借助最小点的保序截面

回到第 1 节，另设 $m$ 来自 $[\mathcal P(X)]^{\le\omega}$ 上一个正规细可数完备测度 $\mu$ 的投影。对 $U\in\beta(X)$ 定义

$$
              b_U(t)=\min\bigcap(U\cap t).
$$

用 $b_U$ 模 $\mu$ 的大小给 $\beta(X)$ 排序，用 $a_v$ 模 $m$ 的大小给 $\beta(C)$ 排序。它们是严格良序。若两个超滤子不同，取分辨它们的集合及其补，细性即得最小点几乎处处不相等。可数完备性排除无限下降列，再用 DC 得良基。

令 $l(v)=(a_v)_*m$。则

$$
           b_{l(v)}(t)=a_v(t\cap C)\qquad\mu\text{-几乎处处}.       \tag{4}
$$

右边作为点，对每个固定 $A\in l(v)$ 几乎处处属于 $A$，故正规性给出它几乎处处属于 $\bigcap(l(v)\cap t)$。反方向由 $l(v)\cap C=v$ 给出。因此 $l$ 严格保序，并且 $l(v)$ 是 $r^{-1}\{v\}$ 中的最小者。对任意 $U$ 有 $l(r(U))\le U$。它还把每个主超滤子送到同一主超滤子，只要 $C$ 包含所有单点。

在第 3 节情形，$\mu$ 可以是 $M$ 内给出的任何这样的测度。其投影 $m$ 在 $D$ 的事件上与 $U_\lambda$ 的外层 club 判定相同。因为 $D$ 的值域游戏有 07 的弱准策略，[20](20-local-strategies.md) 给出所有正规细测度必须尊重该方。因此 $\beta^D(\eta)$ 上用 $m$ 得到的顺序正是手稿 Proposition 3.2 的顺序。若 $M$ 是原始手稿模型，$\mu$ 取原外层 club 测度，则两边的序都取各自外层的顺序。

剩下的障碍可以说得很直接。即使 $l$ 严格保序并固定全部主点，也仍要排除 $l[\beta^D(\eta)]$ 外的非主点。若 $\eta$ 是第一个序数集分歧位置，则这类点都只含无界集。否则某个有界成员让整个超滤子由一个较小序数上的限制决定，唯一性随之成立。
