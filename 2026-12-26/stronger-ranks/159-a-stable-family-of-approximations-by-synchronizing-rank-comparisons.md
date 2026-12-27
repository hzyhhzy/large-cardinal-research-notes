# 159　把无穷多个逼近要求放在同一个稳定的分支族里

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [157](157-fixed-parameter-reflection-between-two-uniform-levels.md) 的有限层反射与同一塔的全部有限反射之间，还能插入一个原则。要求一个单一族里的每个成员，无论已经固定多少层，都能在**这个族内部**用任意更高复杂度的成员接续。证明用一个一般的 ZF 引理。它只要求比较失败秩的大小，不需要将所有失败秩压到测度的完备度以下。

## 一　共同分支引理

给定一列集合 $S_m$，$m\ge2$，及相容的限制映射 $\pi_{k,m}:S_k\to S_m$ 和相容的可数完备超滤 $\mathcal G_m$。相容指每个 $(\pi_{k,m})_*\mathcal G_k=\mathcal G_m$，$k>m$。把满足全部限制的序列 $x=(x_m)_m$ 称为分支。设 $(\mathscr B_l:l<\omega)$ 是给定的一列分支集合，满足

$$
        \forall l<\omega\ \forall(Y_m\in\mathcal G_m)_m\
         \exists x\in\mathscr B_l\quad \forall m\ge2\quad x_m\in Y_m.
                                                                    \tag{1}
$$

**引理。** 有 $T_m\in\mathcal G_m$，使

$$
    \boxed{\quad
     \forall m\ \forall u\in T_m\ \forall l\
         \exists x\in\mathscr B_l\quad
              x_m=u,\qquad \forall k\quad x_k\in T_k .
           \quad}                                                    \tag{2}
$$

还可要求 $T_m$ 包含于任意预给的一列大集，各层向下相容。可取满足这些条件的最大子树。

先将给定大集 $Y_m$ 与每个较低大集的逆像作有限交，得到向下相容的起始树 $T^0$。在后继步保留恰好那些 $u\in T^\alpha$，使对每个 $l$ 均有一条经过 $u$ 的 $\mathscr B_l$ 分支全部位于 $T^\alpha$。极限步取交。各树仍向下相容。所有节点是一个集合，故这一递减序列稳定，记最终树为 $T$。若不稳定，迭代到节点幂集的 Hartogs 数会给出相应单射。任何满足 (2) 的子树均在每步保留，故 $T$ 最大。

对被删的节点 $u\in T^0\setminus T$ 记

$$
       r(u)=\text{使 }u\notin T^{\alpha+1}\text{ 的最小 }\alpha,\quad
       l(u)=\text{在 }T^{r(u)}\text{ 中不能接续的最小 }l .
$$

于是任何经过 $u$ 且落在 $T^0$ 的 $\mathscr B_{l(u)}$ 分支，都含某个被删节点 $v$ 且

$$
                               r(v)<r(u).                             \tag{3}
$$

不需要同时选择这些分支或较低节点。

关键是同步所有**比较结果**。对每个 $m$，超滤 $\mathcal G_m$ 判定第 $m$ 个节点几乎处处保留还是被删。若被删，由可数完备性有一个固定的 $l_m$ 使 $l(u)=l_m$ 几乎处处。对任意两个判定为被删的层 $m<k$，超滤 $\mathcal G_k$ 还判定

$$
                       r(\pi_{k,m}v)\ \lessgtr\ r(v)
$$

的三种比较结果之一。由投影相容性，被比较的两个节点几乎处处都已被判为删除。对每个 $k$，把该层自己的判定及与全部较低层的比较结果合为一个大集 $Y'_k\subseteq T_k^0$。每层只需有限次交。各个唯一的大集判定和最小下标不涉及可数选择。

若某一层判定为被删，先用 (1) 以 $l=0$ 取一条命中所有 $Y'_k$ 的分支。该分支上被删节点的秩有最小值，取达到最小值的某层 $m_*$。现在**保持同一列** $Y'_k$，再用 (1) 取 $\mathscr B_{l_{m_*}}$ 的分支。它在第 $m_*$ 层的节点 $u$ 仍被删，$l(u)=l_{m_*}$，且因全部比较结果相同，分支中没有被删节点的秩低于 $r(u)$。这与 (3) 矛盾。故所有 $T_m$ 都是大集，证毕。

允许每个节点有不同的失败秩，即使其上确界远超过任何一个 $\mathcal G_m$ 的完备度，以上论证也不变。第一次取分支是为了从实际序数秩中读一个最小位置。第二次只更换要实现的分支集合。

## 二　同一批实际行中的稳定逼近

令 $\mathcal T_n^{<\omega}(d,D,\vec{\mathcal G})$ 成立。对 $l\ge n$，令 $\mathscr B_l$ 为满足下列条件的真实行 $A\in\mathcal A_\omega(d,D)$ 的全部有限截段所成的分支。

1. $P^{(n)}(A)$ 成立。
2. 存在 $\mathcal T_n^l(a_A,B_A,\vec{\mathcal H})$ 使

$$
                       Q_A(\mathcal H_m)=\mathcal G_m
                                    \qquad(m\ge2).                   \tag{4}
$$

有这样的塔时各项唯一，记为 $\vec{\mathcal H}^A$。

对每个 $l$，给定任意各层大集，157 第三节以 $l+3$ 的要求和参数 $(d,D,\vec{\mathcal G})$ 得到同时命中这些大集的 $\mathscr B_l$ 分支。因此这些分支集合满足第一节 (1)，把起始下标 $n$ 平移到零即可。分支和实际行的对应见 154 第一节。

取引理的 $T_m$，保留所有截段在 $T_m$ 内的 $\mathscr B_n$ 成员，记整行族为 $\mathcal C$。对任意 $A\in\mathcal C$、$k\ge2$、$l\ge n$，都有 $A'\in\mathcal C$ 满足

$$
             \pi_k A'=\pi_k A,\qquad
             \mathcal T_n^l(a_{A'},B_{A'},\vec{\mathcal H}^{A'}).      \tag{5}
$$

这是 (2) 及 $\mathscr B_l\subseteq\mathscr B_n$ 的直接结果。特别 $a_{A'},B_{A'},G_{A'}$ 与原行各项相同。若要求 $k\ge m+2$，由 (4) 和 142 的秩编码有

$$
                                \mathcal H^{A'}_m=\mathcal H^A_m.    \tag{6}
$$

整批 $T_m$ 仍逐层为大，所以 (5) 还可与原先任意一列指定的各阶大集同时实现。

## 三　一档新的传递模型下界

用 $\mathcal P_n(a,B)$ 表示存在一个非空塔族 $\mathfrak F$，每张塔都满足 $\mathcal T_n^n(a,B,\cdot)$，且

$$
 \forall \vec{\mathcal H}\in\mathfrak F\
  \forall m\ge2\ \forall l\ge n\
   \exists \vec{\mathcal H}'\in\mathfrak F\quad
     \left[
       \vec{\mathcal H}'\restriction[2,m]
                       =\vec{\mathcal H}\restriction[2,m]
       \ \land\ \mathcal T_n^l(a,B,\vec{\mathcal H}')
     \right].                                                       \tag{7}
$$

在 (5) 固定某一张行的 $a,B,G$ 后，取族内拥有这些共同资料的全部 $\vec{\mathcal H}^A$ 即可。它们都是 $V_d$ 内的对象，连整个族也在该秩内。若先指定 $a$ 需落在一个 $D$ 大集内，将它放进初始大集就能做到。因此

$$
       \mathcal T_n^{<\omega}(d,D,\vec{\mathcal G})\
                \Longrightarrow\
         \{a<d:V_d\models\exists B\ \mathcal P_n(a,B)\}\in D.          \tag{8}
$$

而 $\mathcal P_n(a,B)$ 给出每个固定 $l$ 的 $\mathcal T_n^{l+3}$ 塔，由 157 式 (4) 得

$$
                  V_a\models\exists\mathcal T_n^l\qquad(l\ge n).
$$

故可把 $\mathcal P_n$ 作为传递模型层次插在 157 的 $\mathcal T_n^{<\omega}$ 和所有固定有限层之间。

取实现 $\mathcal T_n^{<\omega}$ 的最小高度 $d$。在这样的 $V_d$ 内，上述稳定塔族的每个成员都有一个首次失败的有限层次。因此没有成员能独自通过全部层次，且取 $l$ 为该失败层次时 (7) 必须真换一张塔。任给一个有限前缀，族中通过这个前缀的成员只要非空，就有任意多个不同的成员，且每个预给有限反射强度都在该前缀下实现。第二节还保证可保留真实行族和行图的任意有限截段。这个结论没有假设存在通过所有要求的无限分支，也未使用依赖选择。
