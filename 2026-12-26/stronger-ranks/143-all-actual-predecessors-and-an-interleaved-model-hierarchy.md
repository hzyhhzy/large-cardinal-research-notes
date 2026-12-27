# 143　所有真实前行都能同时因子分解，及一条新的传递模型链

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

只假设 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的 $\mathsf{RowU}_m(d,D)$。记 $\mathcal A=\mathcal A_m(d,D)$，见证为 $\mathcal G$。每个样本 $A=(a_A,B_A,G_A,Q_A)$，置 $M_A=\operatorname{ran}Q_A$。图与族的编码均按 142 第二节。

## 一　整个前段的计算

对 $A,C\in\mathcal A$ 写 $A\triangleleft C$，若 $a_A<a_C$ 且有

$$
 \begin{aligned}
    &\mathsf{Row}_m(a_A,a_C,G_{A,C},Q_{A,C}),\qquad
             U_{Q_{A,C}}=B_A,\quad Q_{A,C}(B_A)=B_C,\\
    &Q_A=Q_C\circ Q_{A,C},\qquad G_A=Q_C(G_{A,C}).                      \tag{1}
 \end{aligned}
$$

两张中间数据唯一。对每个固定 $C$，可将 $\mathcal A_m(a_C,B_C)$ 的码逐个送到 $M_C$。当 $C$ 满足下面的 (2) 时，其像恰好是 $C$ 的全部前行。

**定理一。** 在 $\mathcal G$ 几乎每个 $C$ 上有

$$
 \boxed{\qquad
      \{A:A\triangleleft C\}=\mathcal A\cap M_C
                    =Q_C[\mathcal A_m(a_C,B_C)] .\qquad}              \tag{2}
$$

这还保持所有前行之间的次序和中间图的取值。

由 142 式 (6)，在 $V_{d+m+1}$ 内取固定的公式

$$
             Z=\mathcal A_m(d,D).
$$

源端的谓词参数 $Z=\mathcal A$ 的表示元正是 $Q_C^{-1}[\mathcal A]$。因此在几乎每个 $C$ 上

$$
             Q_C^{-1}[\mathcal A]=\mathcal A_m(a_C,B_C).
$$

这给出 (2) 的第二个等号。若 $A'= (a,B,G',Q')$ 位于右侧原像，$Q_C(A')=A$，因为 $a+m<a_C$，$Q_C$ 逐点固定 $V_{a+m}$。于是 $Q_A=Q_C\circ Q'$，且 $G_A=Q_C(G')$，正好给出 (1)。反过来，(1) 所给的中间行的码位于 $\mathcal A_m(a_C,B_C)$，其像正是 $A$，这给第一个等号。各处说 $Q_C(A')$ 都指作用在码上。

对次序也可将 $\{(A,A'):A\triangleleft A'\}$ 作单独谓词再取一次 142 式 (6)。一切涉及严格更小端点的中间图和族都在 $V_{a_C}$，故其取值逐项不动。也可直接从 (1) 的分解式用单射性消去左边相同的 $Q_C$。

## 二　任意谓词和有限多种分解同时成立

给定 $V_{d+m}$ 上任意有限多个谓词 $\vec Z$，有

$$
   (M_C,\in,\vec Z\restriction M_C)
          \prec (V_{d+m},\in,\vec Z)
                     \quad\text{在 }\mathcal G\text{ 几乎处处}.           \tag{3}
$$

可以用 142 式 (6) 搬运带谓词的逐条真值，也可以不使用高一层均匀选择。直接做 Tarski–Vaught 检验时，若某公式失败于一个大集，则每个这样的 $C$ 都有一组 $M_C$ 内的有限参数，外侧存在见证而 $M_C$ 中找不到。由 142 式 (4) 的多值正规性逐次固定各参数，或一次把元组编码取定。取一个对应的外部见证，由细性它又属于几乎每个 $M_C$，矛盾。对所有公式取可数交即可。

尤其对每张固定的真实行 $A\in\mathcal A$，由细性及 (2)，

$$
                \{C\in\mathcal A:A\triangleleft C\}\in\mathcal G.       \tag{4}
$$

这里没有先把 $A$ 限到一个大集上。任意用 $V_d$ 中集合编号的一族真实行，只要已给出这族，就可以同时要求 (4)。由 (2) 及多值正规性，若在几乎每个 $C$ 处有非空前行集合 $J(C)$，则存在一个固定 $A$ 在几乎处处属于 $J(C)$。

写 $\mathcal G^{[n]}$ 为有序的 $n$ 次 Fubini 积，左端在外。由 (4)，几乎每个元组
$(A_0,\ldots,A_{n-1})$ 都两两满足 $A_i\triangleleft A_k$ 对 $i<k$。记 $G_{ik},Q_{ik}$ 为 (1) 中的中间数据。则对 $i<k<\ell$，

$$
 \begin{gathered}
        Q_{i\ell}=Q_{k\ell}\circ Q_{ik},\qquad
        G_{i\ell}=Q_{k\ell}(G_{ik}),\qquad
        a_{A_k}\in S_{i\ell}.
 \end{gathered}                                                       \tag{5}
$$

前两项分别代入 (1)，用 $Q_{A_\ell}$ 单射消去即得，第三项由 $S_{ik}\in B_{A_k}=U_{Q_{k\ell}}$。[139](139-a-single-ambient-map-gives-a-compatible-array-of-rows.md) 式 (4)、(5) 的早图精确截断和整张图交换也照样成立，只需要 $\mathsf{Row}_2$ 低截段。

## 三　有限层之间的传递模型

在 (4) 中取一对 $A\triangleleft C$。它的中间行高度 $a_C<d$，故

$$
             \mathsf{RowU}_m(d,D)\quad\Longrightarrow\quad
                      V_d\models\exists\mathsf{Row}_m .               \tag{6}
$$

而且在 $D$ 几乎每个 $b<d$ 处都可以把它作为中间行的目标。若先固定了 $A$，依然在 $D$ 几乎每个 $b$ 处能让中间行的源为 $a_A$，并保持对应的 $B_A$ 和 (1) 的分解式。

合并 142 式 (2)，下面每一步都给出传递 ZF 集合模型，$m\ge2$：

$$
         \mathsf{Row}_{m+1}\Longrightarrow\mathsf{RowU}_m
                          \Longrightarrow\mathsf{Row}_m .
$$

可继续接到 108 的 $\mathsf{Row}_2$ 和 [137](137-one-extra-type-and-a-transitive-model-hierarchy.md) 的传递模型链。相应的最小性陈述见下节。

## 四　最小目标的具体分离

固定 $a$，取供 $\mathsf{Row}_m(a,d,G,Q)$ 成立的最小 $d$，允许族、图改变。令 $D=Q(U_Q)$。则这张行是真实的，但

$$
                             \neg\mathsf{RowU}_m(d,D).
$$

否则把指定的 $A=(a,U_Q,G,Q)$ 代入 (4)，便得到一张目标更小、源仍为 $a$ 的中间行，矛盾。特别不能在这个 $d$ 上用相同高支撑实现 142 的取样与选择原则。

反过来，若 $\mathsf{RowU}_m(d,D)$ 且 $d$ 是所有此类见证中最小的高度，则从任意 $a<d$ 到 $d$ 都无 $\mathsf{Row}_{m+1}$，因为 142 会给出 $\mathsf{RowU}_m(a,B)$。但在 $d$ 的 $D$ 几乎每个可能源上，都有到 $d$ 的 $\mathsf{Row}_m$，因为它们正是 $\mathcal G$ 的样本。这样，两个高度下界各有一个明白的固定数据分离，不依赖在超滤纤维中作选择，也不宣称取得了独立相容性。
