# 74　一份正规的共同支撑和整列标记

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[73](73-compatible-actions-on-a-tower.md) 的兼容公式在给定低图后才有内容。下面先给一个与标准种子无关的共同支撑引理，再应用于内部无限列。

## 一　一次覆盖给出的共同支撑

在 ZF 中，令 $X=V_{d+1}$。设同一个 $Z\in X$ 给出 [63](63-full-transitive-model-towers.md) 的低处表。考虑下标为 $\xi<\tau$ 的一列

$$
                   (C_\xi,N_\xi,\tau_\xi,\rho_\xi)_{\xi<\tau},
                         \qquad \tau<d .
$$

这里 $C_\xi$ 是 $d$ 完备超滤，$N_\xi$ 是 63 的传递 ZF 商模型，有共同的 $X$，$\tau_\xi$ 是从合法代表到模型的部分满射，$\rho_\xi$ 是 [73](73-compatible-actions-on-a-tower.md) 式 (4) 的规范作用。设这些资料和另给的一套关系、函数或标记均能合并为一个 $z\in H$。特别可附加一张标记表 $(y_\xi)_{\xi<\tau}$，其中 $y_\xi\in N_\xi$。

若有 [69](69-condensation-with-a-single-action.md) 的 $\operatorname{Act}(d,N_*,B,\rho_*)$ 满足 $z,\tau,Z\in N_*$，则同一个正规 $B$ 有如下性质。对任意 $x\in X$、$\nu<d$，有一族 [07](07-stationary-equations.md) 的低图 $J$，共同临界点 $c>\max(\nu,\tau)$，首跳集属于 $B$。每个 $a\in J$ 都满足

$$
  a^+(Z)=Z,\qquad a^+(x)=x,\qquad
  a\in I_B\cap\bigcap_{\xi<\tau}I_{C_\xi},\qquad
  \rho_*(a)\restriction N_\xi=\rho_\xi(a).
                                                               \tag{1}
$$

这些图固定全部指定的 $y_\xi$，并且 $\rho_*(a)$ 固定整张附加表。若附加表中列有各张 $e_{\xi\eta}:N_\xi\prec N_\eta$，则

$$
                     e_{\xi\eta}\rho_\xi(a)=\rho_\eta(a)e_{\xi\eta}.
                                                               \tag{2}
$$

对元素实际包含的两座模型，其上作用也按限制相容。

证明只需在 $N_*$ 中把 $z,\tau,Z,x,\nu$ 合为一个标记，再用作用定义取 $J$。若 $c\le\max(\nu,\tau)$，则共尾首跳不可能与固定 $\max(\nu,\tau)$ 并存。故 $q=\rho_*(a)$ 逐项固定整列及其中指定的每个对象。在 $N_*$ 中有 $X$ 的全体成员。对每个 $C_\xi$，由 $q(C_\xi)=C_\xi$ 知 $F_a\in C_\xi$。具体地，在外面递归取 $A\subseteq d$ 满足

$$
             \alpha\in A\quad\Longleftrightarrow\quad
                       \alpha\notin a(A\cap\alpha).
$$

因为 $A\in X$，有 $q(A)=a^+(A)$。在移动点上 $A,q(A)$ 的真值互反。两者在 $C_\xi$ 中的归属相同，故移动点集不在 $C_\xi$。再由 $q(\tau_\xi)=\tau_\xi$ 和 $q(f)=a^+(f)$ 得 (1)。逐项固定转移图便得 (2)。

若只假设 $\mathsf{SegAct}(d)$ 或 $\mathsf{CondAct}(d)$，也能取到所需的 $N_*$。用 [70](70-iterated-model-lower-bound.md) 第一节或 69 第四节覆盖整个标记即可。在这里一开始便把标记表放入 $z$，所以尚未要求 $B$ 对所有可能的标记表统一。

## 二　内部列上，支撑可先于全部短标记确定

回到 [28](28-bounded-sequences.md) 的 $W'$，取 73 第三节任一内部无限列，令

$$
                     U=\bigcup_{i<\omega}N_i .
$$

模型列、作用列、代表求值表、转移列、$U$ 都在 $H$ 中，用 [30](30-hereditary-small-model.md) 的小并封闭性。先固定一张从 $X$ 的子集到 $U$ 的满射 $\pi$，其图也在 $H$ 中。把以上资料合入 $z$，只用一次 $\mathsf{SegAct}(d)$ 取 $N_*,B,\rho_*$，其中有 $z,Z$。还未指定任何 $U$ 中的标记。

对任意 $I\in V_d$，$W'$ 中任一函数 $y:I\to U$ 都在 $N_*$。因为用 28 第二节的论证，对 $\pi$ 的非空纤维 $\pi^{-1}\{y(i)\}$ 取一份低秩域的命中表。表值在 $X$ 中，整张表可用一个 $X$ 成员编码，命中关系属于 $V_d$。$N_*$ 已含这些码和 $\pi$，故能唯一恢复 $y$。在这一步，纤维表本身无需先在 $N_*$ 中。

因此可以**先取一份正规 $B$**，再给 $I,y,x,\nu$，将 $y$ 及 $\operatorname{rank}(I)$ 放入第一节的标记，使所得 $J$ 逐项固定整个 $y$，同时有

$$
                          J\subseteq J_\infty\cap I_B,\qquad
                          \{a(c):a\in J\}\in B .
$$

对多个短表可一次合并。这里 $B$ 来自包住整个系统的额外作用模型，没有证明它能等于第一项 $C_0$。也没有要求后面的 $C_i$ 正规。

## 三　两个极限上的作用

对第二节的 $J$，每个 $a\in J$ 给出一张真正的初等自图

$$
                         \bigcup_i\rho_i(a):U\prec U .
$$

事实上 $U$ 在 $N_*$ 中，且 $\rho_*(a)$ 固定 $U$ 这个集合。限制到 $U$ 即得结论。没有使用 $N_i\subseteq N_{i+1}$ 本身初等的断言。

另一边，取 $e_{ij}$ 的初等直极限 $P$。有

$$
                    [i,t]\longmapsto[i,\rho_i(a)(t)]
$$

给出其初等自图。由 (2) 良定义，任一有限组参数可移到同一阶段，故初等。这里所说的 $P$ 允许是未坍缩的关系结构。即使在 $N_*$ 内能对 $P$ 作此运算，也不能由此推得 $P$ 良基。

最后，若 $Z$ 就按 63 第一节的固定公式逐个 $\xi$ 在 $V_d$ 中定义，并采用无额外参数的默认值，那么 $Z$ 是 $V_d$ 上无参数可定义的谓词。此时所有 $a:V_d\prec V_d$ 都有 $a^+(Z)=Z$。73 保留 $Z$ 的标记是为了允许使用其他同样给出 (1) 式的低处表码。
