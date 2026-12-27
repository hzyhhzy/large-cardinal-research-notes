# 98　在同一座末模型中，每个中间极限也有两张测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用[97](97-two-external-club-filters-inside-one-model.zh-CN.md) 的末模型 $N=N_a$ 及两列 $c_\xi,k_\xi$。本篇要解决一个额外问题。中途的 $N_\xi$ 中有局部测度，并不能直接推出测度在末模型的限制本身属于 N。这里可用[96](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 的有限表示给出这种限制，且可对 N 的任意子集检验，包括需要较晚下标才能表示的子集。

## 一　把一张外部测度也放到有限下标中

取 $m_0>0$ 满足 $q_{m_0}(k)=k$。令

$$
     H=\{Z\subseteq c\times k:(c,k)\in q^{m_0}(Z)\}.
$$

所有 $m\ge m_0$ 给出同一 H。因为 $q^{m+1}=q_m\circ q^m$，且 $q_m$ 固定 c 和 k。H 是由真图的有限序数种子给出的超滤，所以由[89 第一节](89-internal-local-ultrafilters-and-simultaneous-reflection.zh-CN.md)，可再取 $m\ge m_0$ 使

$$
                     q_j(c,k,H)=(c,k,H)\quad(j\ge m).
\tag{1}
$$

这里对单张 H 取 m，未对任意一列测度假定共同界。

取 $B_\xi=[\xi,\xi+m)$，$\xi<a$。定义

$$
           M_\xi=[B_\xi,H]\in N,\qquad M_a=i_{0a}(H).
$$

按 97 式 (2)，$M_\xi$ 是 N 中 $c_\xi\times k_\xi$ 上的超滤，$M_a$ 是上一章的联合超滤。初等性给出每一张在相应第一坐标的完备性与多值正规性、在第二坐标的弱正规性等。

## 二　准确读取左侧的列

**定理。** 若 $0<\xi\le a$ 为极限，且 $Z\in\mathcal P^N(c_\xi\times k_\xi)$，则

$$
         Z\in M_\xi
       \quad\Longleftrightarrow\quad
         (c_\eta,k_\eta)\in Z\text{ 对所有充分靠近 }\xi
                                   \text{ 的 }\eta<\xi\text{ 成立}.
\tag{2}
$$

$\xi=a$ 已在 97 证明。对 $\xi<a$，为 Z 取一个有限表示，先将 $B_\xi$ 全部并入所用下标。记并后的下标集合为 T，在 $B_\xi$ 以前有 r 项，以后有 t 项，Z 在 T 的标签为 z。

计算 $M_\xi$ 在 T 的标签。前方插入 r 项，后方插入 t 项，所以是

$$
             q_{r+m}^{\,t}(q^r(H))=q^r(H).
$$

等号由 (1) 及 $q_{r+m}q^r=q^r q_m$。因此

$$
       Z\in M_\xi\iff z\in q^r(H)
            \iff (q^r(c),q^r(k))\in q_r^m(z).
\tag{3}
$$

最后一步用 H 的定义沿 $q^r$ 搬运。

取 $\eta<\xi$ 高于 T 中的前 r 项。因 $\xi$ 为极限，$B_\eta$ 完全位于 T 的前 r 项与 $B_\xi$ 之间。将 $B_\eta$ 加入 T 后，Z 的标签恰为 $q_r^m(z)$。而 $(c_\eta,k_\eta)$ 的标签为 $(q^r(c),q^r(k))$，因为后面追加位置时有 (1)。这正是 (3) 的判定，故 (2) 成立。这个计算允许 $t>0$，也允许 Z 本来就用到了 $B_\xi$ 中的位置。

## 三　外部 club 滤与中途限制

若 $\operatorname{cf}^V(\xi)>\omega$，两列在 $\xi$ 以前的部分分别是 $c_\xi,k_\xi$ 的外部 club。两处的外部共尾度都等于 $\operatorname{cf}^V(\xi)$。由 (2) 和 97 的两条 club 相交论证，

$$
       \operatorname{pr}_0(M_\xi)=\operatorname{Club}^V(c_\xi)\cap N,
       \qquad
       \operatorname{pr}_1(M_\xi)=\operatorname{Club}^V(k_\xi)\cap N .
$$

这里 $\operatorname{Club}^V(\theta)$ 记外部所有含 club 的子集。两边的右式都是 N 的实际元素。若 $\operatorname{cf}^V\xi=\omega$，仍有 (2)，但没有把外部所有含 club 的集合作为滤子。

对每个极限 $\xi$，将 97 第二节的有限标签计算用在 $N_\xi$ 本身。该计算只需极限性和 93 的位移界，不需 $\xi$ 正则。于是 $i_{0\xi}(H)$ 按同一条左侧列检验 $N_\xi$ 中的子集。再由 (2)，

$$
                     M_\xi=i_{0\xi}(H)\cap N .
$$

特别地，单纯保留每张中途测度的一个像，通常不够识别真实限制。本篇用 (1) 排除了后续新增下标对该检验的影响。

## 四　聚合不会给出坐标选择

设 $A\in N$ 是 $a\times\kappa$ 的任一子集。对每个充分大的极限 $\xi<a$，

$$
            A\in M_a
        \quad\Longleftrightarrow\quad
               A\cap(c_\xi\times k_\xi)\in M_\xi .
$$

因为 A 在整列上的真值最终恒定，故在充分晚的每个极限处取左侧的最终值，仍是同一真值。相同论证适用两个投影。

不能因此在 N 中预先给出单一函数 F，要求对所有充分大的极限 $\xi<a$ 有 $F(c_\xi,k_\xi)=M_\xi$。若有，照[89 第四节](89-internal-local-ultrafilters-and-simultaneous-reflection.zh-CN.md) 在 N 中作二坐标对角递归，得到与此等价相冲突的集合 A。这是同一个末模型中的逐点存在与整体选择的差异。
