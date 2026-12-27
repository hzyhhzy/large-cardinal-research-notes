# 每个交换投影的典型纤维都支持无小集的种子测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [97](97-ternary-invariant.md)。这里的 $f:X_*^m\to T$，$T=\operatorname{ran}f$，在 $P$ 中，$U=f_*Q^m$ 与 $Q$ 交换。没有假定 $U$ 非主。因此以下结论也约束任一整块 $Q^m$ 大集。

设 $D\in Q^m$，写

$$
                C_t=\{\vec x\in D:f(\vec x)=t\}.
$$

**定理。** 对 $U$ 几乎所有 $t$，在 $G$ 有一个 $Q$ 的推前 $V_t$ 集中于 $C_t$，且 $V_t$ 不含任何可良序的集合。特别不可能在积大集上令 $f$ 的每个纤维可良序，即使并无指定的良序列。对于这些 $t$ 可以同时要求 $V_t$ 的每一个坐标投影都不含可良序的集合。这里只给出逐个存在，未选出一张 $t\mapsto V_t$ 表。

## 1　移位种子避开有界生成的子结构

写 $a=k|W,\ a_1=k_1|W,\ Q_1=q(Q)$，以及

$$
                       B(a)=[a^+[X_*]]_W
$$

为 [迭代 57](../iterations/57-i1-bounded-ultrapower.md) 的有界种子底集。它含 $W$，在 $X_*$ 内初等。关键是

$$
                           X_*\setminus B(a)\in Q_1.              \tag{1}
$$

为此，在 $k_1$ 的种子 $a_1$ 处计算 $k_1(B(a))=B(a_1\cdot a)$。而 $h=a_1\cdot a$ 属于 $a_1^+[X_*]$，因而在 $B(a_1)$ 内。两张低图 $h,a_1$ 的临界点分别为 $\lambda,\lambda_1$，故由 [迭代 80 式 (1)](../iterations/80-bounded-mutual-obstruction.md)，

$$
                                a_1\notin B(h).
$$

于是得 (1)。所检验底集以及 $X_*$ 的幂集在 $P,G,G_1$ 都相同。

若 $E\subseteq X_*$ 在 $G$ 可良序，则

$$
                                k(E)\subseteq B(a).              \tag{2}
$$

事实上，良序本身编码为 $X_*^2$ 的子集，在 $P$ 内仍是良序。参见 [迭代 107 §1](../iterations/107-common-small-projection.md)，把该稿的 $\nu$ 可测性沿 $I_0$ 搬到 $P$，在 $P$ 中没有从 $(\lambda_*^+)^P$ 到 $X_*$ 的单射。故在 $P$ 中 $E$ 可由 $W$ 的子集枚举。这种映射有平坦代码，取 $k$ 像后整张表的码在 $a^+[X_*]$，在 $W$ 上求值即得 (2)。

还可以把 (2) 的前提推广到任一给定的集合 $E$ 满足 $k(E)\subseteq B(a)$。按 [迭代 104 §1](../iterations/104-common-constructible-actions.md) 在 $P$ 上的版本，这个条件等价于给定的 $k$ 与有界种子嵌入 $b_a$ 在 $E$ 上的**集合像**相等。

## 2　把一个大集放进某个纤维

对 $\vec b\in X_*^m$ 定义

$$
 V_{\vec b}=\{A\subseteq X_*^m:A\in G,\ \vec b\in q(A)\}.
$$

这是 $G$ 中 $Q$ 的一个推前。具体地在 $w\in Z$ 处逐项取 $(w^+)^{-1}(b_i)$，逆算失败时补一个默认值。其 $q$ 像在 $a$ 处恰好给出 $\vec b$，因为 $a^+=k|X_*$。若各 $b_i\notin B(a)$，则由第一节，每个坐标测度都避开所有可良序集合，故原测度也如此。

只要 $A\in Q^m$，下面的集合就属于 $U$：

$$
  S_A=\{t:\exists \vec b\in (X_*\setminus B(a))^m\
        [\vec b\in k(A\cap D)\ \land\ k(f)(\vec b)=k(t)]\}.        \tag{3}
$$

的确，如其补集 $F\in U$，则

$$
     k(A\cap D)\cap k(f)^{-1}[k(F)]\in Q_1^m.
$$

由交换判据 $k[T]\in q(U)$，故还可把输出限制在 $k[T]\cap k(F)=k[F]$ 上，又由 (1) 可要求每个坐标都在 $B(a)$ 之外。所得任意见证都给 $t\in F\cap S_A$，矛盾。因此 (3) 成立。

取 $A=X_*^m$。对 $t\in S_A$ 及任意见证 $\vec b$，有 $\vec b\in k(C_t)$，因而 $C_t\in V_{\vec b}$。结合第一节，得定理。一般的 $A$ 允许同时要求 $A\in V_{\vec b}$，但不能同时对所有 $A\in Q^m$ 这样要求。

## 3　原纤维与新样本的联合律

在 $Q_1^m$ 几乎处处定义

$$
                       h(\vec b)=(k|T)^{-1}(k(f)(\vec b)).
$$

仍用 $k[T]\in q(U)$ 可见 $h_*Q_1^m=U$。在 $G$ 内先取 $\vec b$ 按 $Q_1^m$，再取 $\vec u$ 按 $V_{\vec b}$。所得第二坐标的边缘分布正是 $Q^m$，因为

$$
      (Q_1^m\vec b)\quad A\in V_{\vec b}
       \quad\Longleftrightarrow\quad k(A)\in Q_1^m
       \quad\Longleftrightarrow\quad A\in Q^m.
$$

而 $f(\vec u)=h(\vec b)$ 在该联合律下几乎处处成立。若 $m=1$，还可要求所用 $Q$ 样本 $w$ 与新样本 $u=(w^+)^{-1}(b)$ 为有序根对。具体以最后 $Q$ 量词的种子 $a$ 检验，所需变为 $\operatorname{crit}a<\operatorname{crit}b,\ a\in b^+[X_*]$。这对 $Q_1$ 几乎所有 $b$ 成立，前者由临界点投影，后者在 $k_1$ 的种子处就是 $k_1(a)\in a_1^+[X_*]$。

由此即使只问 97 的图分量是否都可良序，也已经有否定结论。对每张图及给定 $Q^m$ 大集，积几乎所有起点的分量与该大集的交都不可良序，因为取分量为函数值的投影满足 97 式 (3)。该分析还没有判定这些分量是否有一个属于 $Q^m$。
