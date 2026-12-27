# 16　同一早图使类模型严格缩小

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仍在 [15](15-supported-sets-and-the-measure.md) 的条件下工作。写 $T=S\cap d$，$N=M_d$，$D=j(U)$，$D^*=D\cap N$。记 $i<j$。以下出现的 $i(N)$ 表示在 $V_\Theta$ 里对集合 $N$ 施用 $i$，一般不能替换为逐点像。

## 一　严格下降

**定理。** 有

$$
           V_d\subseteq i(N)\prec N,\qquad i(N)\ne N,\qquad
           i(D^*)=D^*\cap i(N).
$$

而且 $i\restriction V_d\in N\setminus i(N)$。因此

$$
              N\supsetneq i(N)\supsetneq i^2(N)\supsetneq\cdots
$$

是一条有相同集合部分的初等子结构链，各处的测度在较小的类部分上一致。

先固定 $i<l<j$，记 $b=l(a)$。阶段映射 $E_{lj}$ 有码

$$
                  C_l=\{(X,y):X\in V_{b+1},\ y\in E_{lj}(X)\}.
$$

它属于 $N$，因任意 $l<m<n<j$ 时 $m\cdot n$ 逐点固定 $V_{b+1}$，并固定各 $E_{lj}(X)$，用 15 第一节即可。由 [08](08-direct-limit.md) 的作用计算，$i$ 把 $N$ 中的每个类送到 $N$ 中。也可直接看出这一点。取充分晚的 $m<n<j$，则 $m\cdot n$ 与 $i$ 交换，并固定给定的类，故也固定它在 $i$ 下的像。

因此 $i(C_l)\in N$。由于 $i(b)=b$，它是 $i(E_{lj})$ 在 $V_{b+1}$ 上的整张码。对每个 $X\in V_{b+1}$，在这张码中取截面，得

$$
                            i(E_{lj})(X)\in N.
$$

从而该阶段的像整个包含于 $N$。这些阶段在 $i(N)$ 中共尾，因为 $i$ 固定 $T$ 中足够晚的每个点。即使经过 $i$ 后指标集增加了新成员，每个新成员也早于某个上述阶段。故 $i(N)\subseteq N$。

给定 $i(N)$ 中有限多个参数。取一个足够晚的 $b=l(a)$ 使参数在 $i(N)$ 中已由 $i(E_{lj})$ 表示，在 $N$ 中也已由 $E_{lj}$ 表示。两处的原像都是在 $V_b$ 上的截断。因此对每个给定公式，两处都与同一个 $V_{b+1}$ 上的真值相同，得 $i(N)\prec N$。

由 15 第一节，$D^*$ 是 $N$ 中在 $T$ 上最终为真的序数类。搬运后，$i(D^*)$ 对 $i(N)$ 和 $i(T)$ 有同一描述。每个 $i(N)$ 中的序数类在 $i(T)$ 上最终常值。因 $i(T)$ 包含原来的 $T$ 的一段尾巴，这个值就是 $T$ 上的最终常值，故有定理中的测度等式。

最后 $i\restriction V_d\in N$，因图被所有充分晚的过渡保持。若它也在 $i(N)$，则对于所有充分晚的 $l<m<j$，

$$
               i(l\cdot m\restriction V_d)
$$

会保持该图。这里括号内意指 $(l\cdot m)\restriction V_d$。写 $e=(l\cdot m)\restriction V_d$，$t=i\restriction V_d$，则 $i(e)\circ t=t\circ e$，而保持该图给出 $i(e)\circ t=t\circ i(e)$。由 $t$ 的单射性得 $i(e)=e$。这不可能。令 $b=l(a)$，则 $i(b)=b$，$i$ 会固定 $e\restriction V_{b+1}$。由此图在 $b$ 处定义的[可数检验列](../../2026-12-25/main/63-countable-test.zh-CN.md)也将被 $i$ 固定，和其临界点 $a<b$ 矛盾。定理证毕。

## 二　两条恢复公式

第一条只用较小模型与被遗漏的那张图。若 $t=i\restriction V_d$，则

$$
                     N=\{t^{-1}[Y]:Y\in i(N)\}.
$$

任取 $X\in N$，可用 $Y=i(X)\in i(N)$。反向则用 $Y,t\in N$ 及 15 第二节的截面定义。把 $X$ 看成 $V_d$ 的子集即可覆盖全部元素。

第二条是不指定早图时的恢复。对每个 $X\in N$，所有足够晚的 $l<j$ 都满足 $X\in l(N)$。事实上取 $l$ 严格晚于 $X$ 的一个支撑。对 $l<m<n<j$，两个过渡 $l\cdot m$ 与 $l\cdot n$ 都固定 $X$，于是由

$$
             l\cdot(m\cdot n)=(l\cdot m)\cdot(l\cdot n)
$$

及应用与复合的关系，$l\cdot(m\cdot n)$ 也固定 $X$。这些正是 $l(N)$ 的一族共尾过渡在 $V_d$ 上的限制。沿共尾阶段使用 15 第一节的重构证明即可。这给出

$$
                      N=\bigcup_{l<j}l(N)
$$

以及更强的逐元素最终包含。并未证明按跳点排好的各 $l(N)$ 两两包含。

## 三　一个确实会被固定的测度

在 $V_\Theta$ 中令 $\mathcal F$ 是所有 $B\in\mathcal D_d$ 满足 $B\cap N=D^*$ 者，$\mathcal D_d$ 采用 [11](11-normal-measure-on-families.md) 的定义。$D\in\mathcal F$，因为任一 $j\cdot k$ 在相应有界秩段上的限制实现 $D$。第一节说明

$$
                                \mathcal F\subseteq i(\mathcal F).
$$

故 $\delta=\min\{\rho_d(B):B\in\mathcal F\}$ 满足 $i(\delta)\le\delta$，从而 $i(\delta)=\delta$。这里 $\rho_d$ 为可数检验中的局部关系秩。按该秩的严格性，达到此最小值的**每个** $B$ 都被所有 $i<j$ 固定。特别地它们都含各早图的固定点集，这一点亦可从 $N$ 中的尾段判据直接读出。

尚不能断言 $D$ 本身达到最小秩，也未证明某个最小者具有全部高处过渡的可延伸性。单张被固定的测度并不等同于固定了由一张实际高图产生的整列检验测度。
