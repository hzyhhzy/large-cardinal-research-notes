# 161　从只要求单值正规性的相容测度塔恢复一张全高环境自图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇改看 [139](139-a-single-ambient-map-gives-a-compatible-array-of-rows.md) 的环境高度。工作在 ZF，$\Lambda$ 封闭，含义见 [01](01-common-support.md)。以下给一条不用任何初等图作定义的测度原则，精确恢复一张

$$
                           j:V_\Lambda\prec V_\Lambda.
$$

不在原则中放入多值选择、样本初等性、超积的良基性或 Łoś 定理。关键改动是让不同高度的样本相容，并让样本坍缩在更高处包含任意给定的实际秩段。

## 一　测度塔

在每个 $\gamma<\Lambda$ 上有一个 $\mathcal P(V_\gamma)$ 的全域超滤 $\mathcal U_\gamma$。即测量所有由 $M\subseteq V_\gamma$ 组成的事件。要求

1. 投影相容。若 $\gamma<\delta$，则 $N\mapsto N\cap V_\gamma$ 把 $\mathcal U_\delta$ 送到 $\mathcal U_\gamma$。
2. 细性。每个 $x\in V_\gamma$ 几乎处处属于 $M$。单值正规性。每个在几乎处处取值于 $M$ 的函数几乎处处为常值。
3. 几乎每个 $(M,\in)$ 外延，记传递坍缩为 $X_M$，坍缩映射为 $\pi_M$，逆为 $q_M$。对任意 $\xi<\Lambda$，有某个 $\gamma<\Lambda$ 使

$$
                      V_\xi\subseteq X_M\qquad
                                  \mathcal U_\gamma\text{ 几乎处处}. \tag{1}
$$

各层超滤本身在 $V_\Lambda$ 中，整塔是外部给定的集合，等价地可视为该秩段上的一个类谓词。只在共尾一列高度上给塔也足够，前提是各所需较低截段都几乎处处外延。此处直接写成全高塔以简化记号。

若 $N\subseteq V_\delta$，$M=N\cap V_\gamma$，且两者都外延，则

$$
                \pi_N\restriction M=\pi_M,\qquad
                X_M\subseteq X_N,\qquad q_N\restriction X_M=q_M .    \tag{2}
$$

每个属于 $M$ 的元素在 $N$ 中的全体前驱仍在 $M$ 中，所以坍缩递归相同。故 (1) 一旦在某层成立，之后每层也成立。

**定理。** 上述塔与全部初等自图 $j:V_\Lambda\prec V_\Lambda$ 规范地一一对应，允许恒等图。两方向由以下公式给出

$$
 \begin{aligned}
   Y\in\mathcal U_\gamma
                &\quad\Longleftrightarrow\quad j[V_\gamma]\in j(Y),\\
   j(x)=y       &\quad\Longleftrightarrow\quad
       \text{某层上几乎处处 }x\in X_M\text{ 且 }q_M(x)=y.
 \end{aligned}                                                       \tag{3}
$$

两份资料在 $V_\Lambda$ 上作为类谓词互相一阶可定义。

## 二　超积里每个函数值都由一个真实对象表示

用函数 $f:\mathcal P(V_\gamma)\to V_\Lambda$ 作为代表。任何这样给定的函数都有值域落在某个 $V_\xi$，由 $\Lambda$ 封闭。把函数提升到较高层即预合成截段投影。

取足够高的 $\delta$ 使 (1) 对此 $\xi$ 成立。在 $\mathcal U_\delta$ 处考虑

$$
                        N\longmapsto q_N(f(N\cap V_\gamma)).
$$

它几乎处处有定义，且取值于 $N$。按单值正规性有唯一的几乎处处常值，记为 $[f]$。由 (2) 及投影相容性，继续升高 $\delta$ 不改此值。若有两个合适的高度，升到共同高度即可比较。

对任意两个代表，先都提升到共同层，再按上述方法计算。因为 $q_N$ 是成员关系同构，得

$$
          [f]=[g]\ \Longleftrightarrow\ f=g\text{ 几乎处处},
            \qquad
          [f]\in[g]\ \Longleftrightarrow\ f\in g\text{ 几乎处处}.       \tag{4}
$$

这里逐点关系在任一共同的较高层读都一样。另一方面，每个 $y\in V_\gamma$ 都是一个表示值。取 $f(M)=\pi_M(y)$ 在 $y\in M$ 且 $M$ 外延时计算，其余情形给空集。细性与 (2) 给 $[f]=y$。因此 (4) 得到的商正好是整个 $V_\Lambda$，连实际的成员关系也已确定。

## 三　存在量词和任意非空候选的逐层选元

设 $E(M)$ 是一张几乎处处非空的候选表，各候选是 $V_\Lambda$ 中的对象，且整张表属于 $V_\Lambda$。取 $\delta$ 充分高使它的一切取值都属于几乎每个 $X_N$。按第二节，几乎处处

$$
                   q_N(E(N\cap V_\gamma))=[E].
$$

右边非空，因为左边的对象在 $N$ 中已经有成员。任取 $y\in[E]$。用细性使 $y\in N$ 几乎处处，再用坍缩得到

$$
                           \pi_N(y)\in E(N\cap V_\gamma)
                                     \quad\text{几乎处处}.              \tag{5}
$$

这是一张较高层上的实际选元函数，可用空集补齐。它没有替每个低层样本直接挑一项。

特别，对任意 $E(M)\subseteq M$ 的非空多值关系，(5) 的选元属于 $M\subseteq N$。再用高层单值正规性使它成为固定的 $x$，投影回去即得

$$
                          x\in E(M)\quad\mathcal U_\gamma
                                                  \text{ 几乎处处}.
$$

故全部原始测度也都有多值正规性。

按公式归纳，有

$$
 V_\Lambda\models\varphi([f_1],\ldots,[f_k])
       \quad\Longleftrightarrow\quad
 V_\Lambda\models\varphi(f_1(M),\ldots,f_k(M))
                                      \quad\text{几乎处处}.             \tag{6}
$$

原子式用 (4)。若左边存在某见证，任取表示函数，升高下标层，用归纳及投影即可。反向，局部存在式几乎处处真时，令 $E(M)$ 是**最小可能秩**上全部见证的集合。其秩随 $M$ 变化但在 $\Lambda$ 以下有界，由封闭性或 $V_\Lambda$ 的替换公理。因此可用 (5) 在较高层取一个见证代表，按归纳得到左边。由此对常值函数定义 $j(x)=[\operatorname{const}_x]$，即为所求初等自图，且满足 (3) 第二式。

## 四　没有丢失塔的高层信息

对第 $\gamma$ 层取恒等代表 $f(M)=M$。则

$$
                              [f]=j[V_\gamma].                       \tag{7}
$$

右边包含于左边由细性。反向，若 $y\in[f]$，取任一代表 $g$ 使 $[g]=y$，升到共同高度 $\delta$。由 (4) 几乎处处 $g(N)\in N\cap V_\gamma$。于是高层单值正规性给常值 $x\in V_\gamma$，故 $y=j(x)$。从 (4)、(7) 即得 (3) 第一式，原塔逐层精确复原。

反过来，直接给定 $j$ 由 (3) 第一式定义塔。相容性用

$$
                      j[V_\delta]\cap V_{j(\gamma)}=j[V_\gamma],
$$

细性、单值正规性从种子立即可见。种子 $j[V_\gamma]$ 的传递坍缩是 $V_\gamma$，逆坍缩为 $j\restriction V_\gamma$。欲得 (1)，取 $\gamma>j(\xi)$ 即可。欲得 (3) 第二式，对固定 $x$ 取 $\gamma>\operatorname{rank}(j(x))+1$，在种子处把 $j(x)$ 作为逆坍缩的输入，恰得 $j(j(x))$。所以低端的几乎处处常值正是 $j(x)$。这证明两方向互逆。

再有两个可核验的结果。第一，若 $j$ 非恒等，记 $d=\operatorname{crit}(j)$。则对 $\gamma>d$，几乎处处有

$$
                     M\cap V_d=V_a,\qquad a<d,\qquad\pi_M(d)=a.
$$

因为在种子处相应的交为 $j[V_\gamma]\cap V_{j(d)}=V_d$。这一 $a$ 的投影超滤正是 $U_j$。第二，几乎每个 $M$ 都初等于 $V_\gamma$，甚至对任意预给的有限个谓词仍然成立。沿 (3) 在种子处检验，由 $j$ 限到带参数的秩段即可。这些都不需要预先把额外真值条件写入测度定义。

## 五　为什么跨高度的相容性重要

证明实际使用了三件不同的事。无界的坍缩覆盖把给定代表的每个局部值送入更大的逆坍缩域。单值正规性把这些像压成一个真实对象。投影相容性才保证不同层的计算能比较，而且让较高层选出的见证回到原先的存在式。

只给出若干分别很长的样本，不能借 (5) 直接得到一张全高自图。特别 [154](154-a-canonical-tower-with-no-branch-between-two-compact-towers.md) 只有一列有限秩层，不能在那些层里把所有候选的秩界再用 (1) 越过。本篇的相容塔不是由那些短塔自动得来。
