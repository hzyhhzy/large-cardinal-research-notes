# 114　有限支持构造可作到任意外部序数，且同一长度的高度与起始图无关

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

从一张 $q:V_d\prec V_d$ 出发，d 封闭，q 非平凡。这里没有 d 以上的图，也不需要临界点无界。用[96](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 的有限图 $Q_f$ 和结构 $\mathcal A(\lambda)$，但现在 $\lambda$ 允许是任意外部序数。

**定理。** 所有 $\mathcal A(\lambda)$ 都良基，传递坍缩记为 $(N_\lambda,\in,q_\lambda)$。对每个固定的 $\lambda$，高度 $\operatorname{Ord}\cap N_\lambda$ 对所有这样的 q 都相同。

## 一　以最小支撑位置代替选择下降列

对所有集合长度，有限下标系统和[96 第三节](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 的支持计算都已给出。直接极限的外延性和各有限阶段到极限的初等性是纯结构事实。长度小于 d 时的良基性依[93 第一节](93-a-long-chain-with-one-external-cardinality.zh-CN.md) 及 96 第二节，那里用的是 [Schlutzenberg 引理 3.3](https://arxiv.org/pdf/2002.01215#page=6)。本篇不在 $V_d$ 中调用一个 d 或更长的迭代。

设某长度 $\lambda$ 的极限有非空子集 B 没有极小元。取其中一项 $[S,x]$。在下述过程里每个代表的下标 T 都包含 S。凡在第一项以下沿有限条成员边到达的代表 $[T,y]$，均满足

$$
                 \operatorname{rank}(y)
                       \le Q_f(\operatorname{rank}(x)),
$$

其中 f 是 S 在 T 的位置。这是沿有限条边转到共同下标再用秩严格下降所得，若原路径用了更多下标，再由到共同层的初等性反映。上述上界仅有可数多个可能，故可用同一 $V_\zeta$ 容纳全部标签，$\zeta<d$。

从根 $(S,x)$ 开始。对于已到达的 $(T,y)$，在所有有限 $U\supseteq T$ 中，取第一个使得存在

$$
                  [U,z]\in B,\qquad [U,z]\in[T,y]
$$

的位置 U。这里有限序数集按最大项、长度及字典序排成良序，空集先排。这样的位置存在，因为可给任一坏成员添上 T。把该 U 下**全部**满足条件的 z 都作为后继。于是所得树结点可以用 $V_\zeta$ 元素的有限列编号。位置由此前的列唯一算出，不必选择任何后继标签。

令 L 是这棵树上用过的所有下标中的序数之并，即所有出现过的位置。由有限标签列再加自然数下标可部分满射到 L。故 $\operatorname{otp}(L)<d$，否则就有从某个低秩域部分满射到 d，违反封闭性。把全部下标按 L 的序型压缩，所有比较及成员边仍完全相同。树上代表于是给出一个非空且没有极小元的子集，所在极限长度小于 d，矛盾。

## 二　低秩一致性

由第一节，96 的各个 $J_f$ 以及线性迭代描述适用于任意序数长度。写 $c_\xi=i_{0\xi}(\operatorname{crit}(q))$。后继处

$$
         N_{\xi+1}=N_\xi,\qquad i_{\xi,\xi+1}=q_\xi,\qquad
         c_{\xi+1}=q_\xi(c_\xi)>c_\xi .
$$

每个 $q_\xi$ 是其所在模型的初等自图，这是在带谓词的直接极限中逐公式得到的。每个 $c_\xi$ 在所在模型中封闭，由起始临界点的封闭性和初等性得到。在极限处用序数不减即知 $c_\xi\ge\xi$。

对任意 $\xi\le\lambda$ 有

$$
          \boxed{\quad
          V_{c_\xi}^{N_\lambda}=V_{c_\xi}^{N_\xi},\qquad
          i_{\xi\lambda}\restriction V_{c_\xi}^{N_\xi}
                                      =\mathrm{id}.
          \quad}
\tag{1}
$$

要同时证明满射性，不能只凭固定了低序数就假定两个传递模型有相同的低秩集合。给定 $z=[T,y]\in N_\lambda$，秩低于 $c_\xi$，取严格增图 $f:\xi+n\to\lambda$ 枚举 $\xi\cup T$，其中 $n=|T\setminus\xi|$。由有限表示，$z=J_f(z')$。秩不减，所以 $z'$ 的秩也低于 $c_\xi$。有限后继层的底模型没有改变，$i_{\xi,\xi+n}$ 是同一模型上临界点至少为 $c_\xi$ 的有限复合，故逐点固定 $z'$。于是 $z=i_{\xi\lambda}(z')$。

另一方面，$i_{\xi\lambda}$ 在 $c_\xi$ 以下逐点固定序数。可直接按序数归纳，若 $\alpha<c_\xi$，则 $i_{\xi\lambda}(\alpha)$ 的任一前驱先按相同的 f 退回某个 $\xi+n$，在那里是 $i_{\xi,\xi+n}(\alpha)=\alpha$ 的前驱，因而本已由 $\xi$ 层给出。于是上段给出的满射正是两个秩段间的成员同构。两者传递，故为恒等，证得 (1)。特别地 $c_\lambda=\sup_{\xi<\lambda}c_\xi$ 对极限长度仍成立，因为任一更低序数均由较早一层表示。

在 $\lambda\ge d$ 时各模型可以高过 $V_d$，不能把 93 中有界长度的整模型包含关系照搬过来。式 (1) 只主张所列秩段上的结论。

## 三　两张不同起始图给出同一高度

写 $h_q(\lambda)=\operatorname{Ord}\cap N_\lambda(q)$，另取 $r:V_d\prec V_d$ 非平凡。任何 $N_\lambda(r)$ 的序数都低于某个 $i^r_{0\lambda}(\alpha)$，$\alpha<d$。确实，若它由 $[T,\eta]$ 表示，则取 $\alpha=\eta+1$ 即可。

固定 $\alpha$，以一张低表 F 表示这些初段。对每个有限大小 m，标签为所有小于 $Q^r_{\varnothing\to m}(\alpha)$ 的序数，比较时按两有限下标在并集中的位置转到共同层。所有标签上界和所需转移限制合在一起属于 $V_d$。在任意长度 t，此表给出预良序，商的序型为 $i^r_{0t}(\alpha)$。因此 $V_d$ 满足下述含 F 的一阶断言，任意序数长度的该表比较都给出预良序。这里在 $V_d$ 中只检验 $t<d$。

沿 $j=i^q_{0\lambda}$ 搬运此断言。由于 $c_\lambda\ge\lambda$，$\lambda\in N_\lambda(q)$，故其中可用 $j(F)$ 在长度 $\lambda$ 处计算一张真正的预良序。其商的序型是 $N_\lambda(q)$ 的一个序数。原表在同一外部长度的比较按

$$
                          (T,\eta)\longmapsto(T,j(\eta))
$$

嵌入新表的比较。每一对比较只用有限的位置型，故此处虽然把位置本身保持原样，仍能保持并反映相等和严格序。于是

$$
               i^r_{0\lambda}(\alpha)<h_q(\lambda).
$$

取上确界得 $h_r(\lambda)\le h_q(\lambda)$，反向同理。以下可统一写作 $h_d(\lambda)$。这里不要求 q、r 之间满足任何一个应用等式。
