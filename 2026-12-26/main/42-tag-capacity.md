# 42　局部见证的标签容量与严格递增的交滤子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [34](../rank-forks/34-uniform-seed-prediction.md)、[37](../rank-forks/37-local-wellfoundedness-test.md) 的假设和 $x,c=m(x),p,F,\mathcal W=\mathcal W_x,C_A,\mathcal C$。在 ZF 中给出必要条件，尚未推出 rank Berkeley 矛盾。

## 1　可同时读出的参数

称 OD 集 $\mathcal Z$ 可读，若每个 $z\in\mathcal Z$ 有一张 $x$ 上的表 $h$，使每个充分高的上图 $e$ 都满足 $e(h)(x)=z$，高度门槛对全部 $z$ 共同。可将这条件改写成由共同秩界以下所有 $h$ 的像形成的集合，因而不要求选择一张代表表。以下各例均可读。

* $\mathcal C$ 可读。用 $A\subseteq x$ 作参数，低表在 $v$ 处输出 $C^v_{A\cap v}$。由 37 第三节，目标读到 $C_{e(A)\cap x}=C_A$。
* $\mathcal P(V_c)$ 可读。用 $R\subseteq V_c$ 作参数，低处取 $R\cap V_{m(v)}$，未定义取默认值。目标处读到 $e(R)\cap V_c=R$，因 $e(m)(x)=c$ 且 $e$ 逐点固定 $V_c$。同法可读 **实际给出代表表** $(A_z:z\in V_c)$ 所诱导的 $(C_{A_z}:z\in V_c)$。不假设每个 $\mathcal C$ 值表都有代表表。
* 给定 $A_n\subseteq x^n$ 的一张表，对每个 $n<\omega$ 记录全部 $(W_0,\ldots,W_{n-1})\in\mathcal W^n$ 中使 $A_n\in W_0\otimes\cdots\otimes W_{n-1}$ 的元组。所有这样实现的记录组成可读集。因为 $e(A_n)\cap x^n$ 和 $A_n$ 在 $\operatorname{Fix}_x(d)^n$ 上相同，且每个因子都含该不动点集。也可用 $V_c$ 中的标签作额外下标。有限个可读集的直积、不交并仍可读。

## 2　同时严格支配

设 $D$ 是 $x$ 上的良基滤子，包含全部 $\operatorname{Fix}_x(h)$，$h\in\mathcal H_x$。若 $e(g)(x)=D$，则

$$
 \forall Z\in D\qquad
          \{0<v<x:Z\cap v\in g(v)\}\in W_e.                 \tag{1}
$$

因 $e(Z)\cap x$ 与 $Z$ 在 $\operatorname{Fix}_x(d)$ 上相同。并且 $g(v)$ 是 $v$ 上良基滤子这一条件在 $W_e$ 几乎处处成立，按 37 第一节的固定判定界检验。

令 $S\subseteq\mathcal W$ 非空。若对每个 $W\in S$ 至少有一个充分高的实现 $e$，$W=W_e$ 且 $e(g)(x)=D$ 为同一合格滤子，则同一低表在 $\bigcap S$ 几乎处处合格，(1) 也对该交成立。因此

$$
                            D<_k\bigcap S.                    \tag{2}
$$

特别是两者不同，只用 37 第一节的直接反自指证明即可。这里对 $W$ 的存在量词不需同时选择见证。

## 3　把一张标签表换成严格上升的链

设 $\eta$ 是序数，$\pi:\mathcal Z\rightharpoonup\eta$ 是 OD 部分满射。则有一张 OD 的递增链

$$
         D_0\subsetneq D_1\subsetneq\cdots\subsetneq D_\eta,
            \qquad j<i\le\eta\Longrightarrow D_j<_kD_i,        \tag{3}
$$

每个 $D_i$ 是 $\mathcal W$ 的非空 OD 子族的交。

用 $F$ 预测有序对 $(\pi,P)$，其中 $P$ 是长至多 $\eta$ 的序列，项为 $\mathcal W$ 的非空子族的交。固定充分高的高度门槛使第一节的标签及第二节计算都正确。递归令 $S_i$ 为所有超过门槛的见证 $W_e$ 的集合，要求

$$
        e(F)(x)=(\pi,P),\qquad
        P\restriction i=(D_j:j<i),\qquad i\le\operatorname{lh}P.
$$

令 $D_i=\bigcap S_i$。递归由序数参数唯一确定，每一步都有 OD 的历史，所以可预测恰等于历史的 $P$，从而 $S_i$ 非空。由于 $S_i$ 随 $i$ 递减，$D_i$ 随之递增。给定 $j<i$，选一个读作 $z$ 的低表 $h$ 使 $\pi(z)=j$。在 $v$ 处读取 $F(v)$ 这对函数中的第二项在第一项作用于 $h(v)$ 给出的位置的值，失败取默认值。故对实现 $S_i$ 的全部见证读到 $D_j$。由 (2) 得 (3)。源端只用了取值规则，不把 $\pi$、$P$ 或 $j$ 当成不动参数。

## 4　容量相等与上界

约定 $\Theta_{\rm OD}(Y)$ 为没有 OD 部分满射 $Y\rightharpoonup\xi$ 的最小序数 $\xi$。对于任一可读集 $\mathcal Z$，有

$$
       \Theta_{\rm OD}(\mathcal Z)\le\Theta_{\rm OD}(\mathcal C)
                         =:\lambda<\delta.                     \tag{4}
$$

第一项不等式由 (3) 给出。每个 $A\in D_{j+1}\setminus D_j$ 都可仅凭其 $C_A$ 确定这一层差别，因为 $A\in D_i$ 当且仅当 $S_i\subseteq C_A$。故得到 $\mathcal C$ 到 $\eta$ 的 OD 部分满射，不必选择各层的 $A$。

令 $\mathcal S$ 为所有 $\mathcal W$ 的非空 OD 子族构成的集合。在 $x$ 上的良基滤子集取秩，采用 [Goldberg 定理 4.2](https://arxiv.org/pdf/2106.05916#page=17)。令

$$
     B=\{\operatorname{rank}_{<_k}(\bigcap S):S\in\mathcal S\}.
$$

取高真图 $j$，使 $p,x,G(x),\mathcal W$、$B$ 的递增枚举及上述秩表都固定。这里用 rank Berkeley 对有限个序数标记的结果，先以一段秩及有限序数码定义这些 OD 对象。按 34 第五节，$j$ 逐个固定 $\mathcal W$ 中的超滤，故逐个固定 $\mathcal S$ 的成员。于是 $B$ 的每个元素被 $j$ 固定，故 $\operatorname{otp}B\le\operatorname{crit}(j)<\delta$。由严格递增的 (3)，对每个 $\eta<\lambda$ 有 $\eta+1\le\operatorname{otp}B$，得 (4)。

另外 $\lambda$ 在 HOD 中正则。若有长度 $\zeta<\lambda$ 的 OD 共尾序列，就可用最小 OD 码取得各项的部分满射，以第一张标签先取序列下标，再以第二张取该项以下的序数，合成 $\mathcal C^2$ 到 $\lambda$ 的 OD 部分满射。第一节允许两个标签一起读，由 (4) 矛盾。

特别有 $\Theta(V_c)<\lambda$。对每个 $\alpha<\Theta(V_c)$，取 $V_c$ 到 $\alpha$ 的部分满射，其定义域上的秩比较关系可编码成 $V_c$ 的子集，长度恰为 $\alpha$，长度零取空关系。因此取预良序长度这同一条规则给出了 $\mathcal P(V_c)$ 到 $\Theta(V_c)$ 的 OD 部分满射。由第一节和 (4) 得严格不等式。这里尚无 $\lambda$ 的外部正则性，也没有从任一族的 OD 良序推出其成员能同时选定代表。
