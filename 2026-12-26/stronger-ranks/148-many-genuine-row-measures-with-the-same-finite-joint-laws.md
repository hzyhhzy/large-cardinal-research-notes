# 148　相同的任意有限联合分布与低秩检验，仍有许多正规细整行超滤

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的 $\mathsf{RowU}$。本篇在同一个 $d,D$ 上多用一级。与 [146](146-commuting-pointwise-but-the-pushforward-loses-both-properties.md) 的逐项推前不同，这里新得到的每张整行超滤仍满足原有的全部正规性和高一层选择。两种搬运甚至可以使用同一个动作。

## 一　上一层怎样搬运整张超滤

假设 $\mathsf{RowU}_{m+1}(d,D)$，$m\ge2$，令见证为 $\mathcal H$。将每个样本的 $Q_A$ 限制到 $V_{a_A+m}$，其余资料不变，得到自然投影 $\pi$。则

$$
                \pi_*\mathcal H\quad\text{见证}\quad
                         \mathsf{RowU}_m(d,D).                         \tag{1}
$$

投影后的细性由原细性及秩的保持得到。给下一级非空表，拉到原行上用 142 式 (1)，再把得到的 $Y\subseteq V_{d+m+1}$ 截到 $V_{d+m}$。由于原来要求取到的每个候选都已是 $V_{a_A+m}$ 的子集，截后仍是所需取值。这也证明 [145](145-all-low-maps-lift-through-the-same-row-ultrafilter.md) 的作用在重叠段一致，即

$$
                 \widehat t_{\mathcal H}\restriction V_{d+m+1}
                              =\widehat t_{\pi_*\mathcal H}.
$$

以下允许 $\mathcal G$ 为**任意**一张见证 $\mathsf{RowU}_m(d,D)$ 的超滤，不限于 (1) 的投影。记 $\mathcal A=\mathcal A_m(d,D)$，$W(\mathcal G)$ 为 [144 式 (6)](144-no-fiberwise-probability-even-with-an-actual-joint-ultrafilter.md) 的联合检验列超滤。它是 ${}^\omega d$ 上的 $d$ 完备超滤，首坐标投影为 $D$。

对 $t\in I_D$，写 $T=\widehat t_{\mathcal H}$。若 $T(D)=D$，则

$$
       T(\mathcal G)\text{ 也见证 }\mathsf{RowU}_m(d,D),\qquad
                         W(T(\mathcal G))=T(W(\mathcal G)).             \tag{2}
$$

确实，$\mathcal A$ 及其任一子集在 $V_{d+m+1}$ 中，$\mathcal G\in V_{d+m+2}$，且两条公理的全部表都能在这个高度检验。检验列 $s^A$ 也可在此计算。用 $T$ 在 $V_{d+m+2}$ 的初等性即得。

## 二　保留给定的有限投影和成批事件

给定任一 $N<\omega$，以及 ${}^\omega d$ 上的一批事件 $\mathscr Y$，可由某个 $I\in V_d$ 的子集编号。存在非平凡 $t\in I_D$，使上述 $T$ 固定 $D$、每个 $Y\in\mathscr Y$，以及

$$
                      \operatorname{pr}_{0,\ldots,N} W(\mathcal G).    \tag{3}
$$

这里是完整的有限元组分布，因而也同时固定所有这些坐标的边缘分布。

先把这些事件合成单个 $V_d$ 上的谓词。$d$ 不可数正则，故 ${}^\omega d\subseteq V_d$。要求临界点大于 $I$ 的秩，逐点固定所有标签。把 (3) 用规范的序数配对改写成一张 $d$ 上的 $d$ 完备超滤，和 $D$ 一起作为两个保护对象。

这里需要 145 第二节的一点推广。对任意预定的有限张 $d$ 完备超滤 $E$，同一方法可使 $T(E)=E$。确实对 $\mathcal H$ 几乎每个样本，$E=Q_A(E_A)$，其中 $E_A$ 是 $a_A$ 上的 $a_A$ 完备超滤。在 $a_A$ 处每张 $h\in G_A$ 的充分高限制已提供长外图，因此由[旧稿 25 第一节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 可使用 $\rho_{a_A}(E_A)$。用 131 同时保护这些有限个序数，再按 145 对全部候选前缀用多值正规性取定一个即可。这样得到的是保留指定谓词的整份低图作用的同构副本。取其中非平凡成员即得所述 $t$。

## 三　任意一张联合超滤附近都有两两分离的无穷列

保持第二节的资料。定义

$$
            \mathcal G^{(k)}=T^k(\mathcal G),\qquad
                         W^{(k)}=W(\mathcal G^{(k)}).
$$

由 (2)，这是一列真正的 $\mathsf{RowU}_m(d,D)$ 见证及其联合分布。每个 $W^{(k)}$ 在 (3) 的有限元组联合分布及整批 $\mathscr Y$ 事件上都与 $W(\mathcal G)$ 一致。

但这批 $W^{(k)}$ 有两两不交的大集。记 $W_n$ 为 $W(\mathcal G)$ 的第 $n$ 坐标投影。由 145 式 (6)，某个 $n$ 有 $F_t\notin W_n$。该结论适用于原 $\mathcal G$ 的任意非平凡低图，不要求 $T$ 来自原 $\mathcal G$。按 146 第三节给出正整数 $l$ 和不交集合 $E_r\subseteq d$，满足

$$
                    E_l\in W_n,\qquad T(E_r)=E_{r+1}\quad(r\ge1).
$$

则

$$
       \{s\in{}^\omega d:s(n)\in E_{l+k}\}\in W^{(k)},\qquad
       \{A\in\mathcal A:s_n^A\in E_{l+k}\}\in\mathcal G^{(k)} .          \tag{4}
$$

显然 $n>N$，否则保持 (3) 与 (4) 冲突。

若 $\mathcal G=\pi_*\mathcal H$，还可比较同一 $T$ 给出的两张超滤

$$
           T(\mathcal G),\qquad (A\mapsto T(A))_*\mathcal G .
$$

两者都测量 $\mathcal A$，临界点投影均为 $D$，并且都含有 (4) 中 $k=1$ 那个大集。但第一张保留整个 $\mathsf{RowU}_m$，第二张按 146 连基于值域的单值正规性和细性都失去。故不能把“把测度作为一个集合搬运”和“逐样本推前”两种操作等同。

## 四　还可避开任意一批较小的竞争者

在第二节所给的事件与投影条件下，所有实际 $W(\mathcal G')$ 的集合不能由 $V_d$ 中某个集合的子集满射。更具体，任给用 $I\in V_d$ 的子集编号的一批竞争超滤 $P_i$ 于 ${}^\omega d$，仍能取到满足所给条件又不等于任何 $P_i$ 的实际联合分布。

只看 $P_i\ne W(\mathcal G)$ 的下标。对每个这样的 $i$，非空集合

$$
                  F_i=W(\mathcal G)\setminus P_i
$$

由 $V_{d+1}$ 中的事件组成。以 $\mathcal H$ 的细性，每个
$\{A:\operatorname{ran}Q_A\cap F_i\ne\varnothing\}$
都大。由 142 第四节，可以在同一个样本 $A$ 上对所有 $i$ 同时命中。无须按 $i$ 选事件。把这个 $\operatorname{ran}Q_A$ 中所有属于 $W(\mathcal G)$ 的事件一起放进第二节的 $\mathscr Y$，仍能由 $V_d$ 中的集合编号。于是 (4) 中每个 $k>0$ 都给一张不同于 $W(\mathcal G)$ 的实际联合分布，同时含有每个 $F_i$ 中的某个事件。它也就不同于全部所列竞争者。

这里的“不小”针对由低秩集合的部分满射。没有断言这些联合分布可良序，也没有假设能递归作可数次独立选择，(4) 整列由一个已经选定的图生成。
