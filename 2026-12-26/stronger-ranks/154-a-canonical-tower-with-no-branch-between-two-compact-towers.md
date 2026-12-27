# 154　同一套有限层测度经一次初等搬运，出现没有任何分支的测度塔

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取 [151](151-many-complete-lifts-of-identical-projections-but-no-multivalued-normal-one.md) 的最小源 $d$ 和见证 $(d,L,H,p)$。本篇用 [149](149-a-definable-ultrafilter-and-genuine-branches-through-every-level.md) 式 (2) 直接从 $p$ 取出的 $\mathcal E$ 及 $\mathcal G_m$，$D=U_p$。以下所有集合和图都在 $V_L$ 内，即使定义过程中用过 $p$ 或 $h\in H$ 的外部限制。

结论有两层。其一，存在实际的 $\mathsf{Row}_\omega$，其每个有限层的规范测度都满足 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的完整选择条件，却有一列各层大集连**一条相容的有限行序列**都没有。其二，这样一列测度夹在两套真实有分支的测度之间，两次搬运在 $V_{\xi+\omega}$ 上都完全初等。

## 一　有限行序列的并

若给定一列 $A_m\in\mathcal A_m(a,B)$ 且对每个 $m\ge2$ 有
$\pi_{m+1,m}A_{m+1}=A_m$，则有唯一的
$A\in\mathcal A_\omega(a,B)$ 使 $\pi_m A=A_m$。

只要验证图的并 $Q:X_u\to X_a$ 初等，其中 $u$ 为共同源，$X_\xi=V_{\xi+\omega}$。事实上，对任意有限个谓词 $Z\subseteq X_u$，以

$$
                  Q^+(Z)=\bigcup_k Q(Z\cap V_{u+k})
$$

作目标谓词，$Q$ 在带这些谓词的第一类结构上也初等。

给定公式 $\varphi$ 和界 $k<\omega$，把使源结构中 $\varphi$ 成立的、所有自由变量位于 $V_{u+k}$ 的元组集合记为 $T_{\varphi,k}$。这些集合属于 $X_u$。按公式归纳证明 $Q(T_{\varphi,k})$ 就是目标结构的对应表。原子情形只用有界秩和谓词的相应截段，布尔运算同理。若 $\varphi=\exists y\,\psi$，先对每个 $\ell\ge k$ 把 $T_{\psi,\ell}$ 限制到原参数在 $V_{u+k}$ 中，再投影掉 $y$。各个投影表都装在同一有界秩内，其整条 $\omega$ 序列也在 $X_u$ 的一个有界秩中。用足够高的有限层搬运这条序列，每个坐标的像由归纳假设确定。取并就是所求等式。这里并未要求搬运所有 $T_{\psi,\ell}$ 组成的无界序列。

其余行条件只用共同的族、共同的第二层和测度，已全部成立。反向的限制显然，故下文的“有分支”可以等价地用相容的有限行序列或真实极限行表达。这个论证也说明任意一张 $Q:X_u\prec X_a$ 的自然延长都保持第一类结构带任意谓词的真值，但没有保证它保持对谓词本身的量词。

## 二　全部可能种子

固定 $h\in H$，令 $b=h(d)$，$\mathcal A=\mathcal A_\omega(d,D)$。取

$$
 \begin{aligned}
       T^h_m&=\bigcap_{Y\in\mathcal G_m} h(Y),\\
       Z&=\{z\in h(\mathcal A):\forall m\ge2\ \pi_m z\in T^h_m\}.
 \end{aligned}                                                       \tag{1}
$$

每个 $T^h_m$ 都属于 $h(\mathcal G_m)$，因为 $\mathcal G_m\in V_b$，可用作该层的完备性指标。[151](151-many-complete-lifts-of-identical-projections-but-no-multivalued-normal-one.md) 第二节对同一 $h$ 的构造给出 $Z\ne\varnothing$，甚至对每个给定的 $n$ 都有 $z\in Z$ 满足 [150](150-arbitrary-finite-approximations-and-an-empty-countable-intersection.md) 的 $P_n$。每张种子均使相应的 $h$ 导出全域超滤，投影为全部 $\mathcal G_m$。

按 [152](152-the-limit-action-survives-every-completion-and-a-seed-gap.md) 式 (6)、(7)，写 $z=(c,B,G,Q)$ 时有

$$
          d<c<b,\qquad
           X_d\xrightarrow{\ r\ }X_c\xrightarrow{\ Q\ } X_b,\qquad
         r=Q^{-1}\circ h\restriction X_d,\qquad r(D)=B,\quad Q(B)=h(D).
                                                                        \tag{2}
$$

两个箭头都完全初等，临界点分别为 $d,c$，且 $U_r=D,\ U_Q=B$。复合的自然延长就是 $h\restriction X_d^+$，这里 $X_\xi^+=V_{\xi+\omega+1}$。

令

$$
     \mathcal G'_m=r(\mathcal G_m),\qquad
                       T'_m=\bigcap_{Y\in\mathcal G_m}r(Y).
$$

由于 $c$ 封闭且严格高于 $d$，同样有

$$
          T'_m\in\mathcal G'_m,\qquad
          Q(\mathcal G'_m)=h(\mathcal G_m),\qquad
                           Q(T'_m)=T^h_m .                            \tag{3}
$$

最后一式使用 $\mathcal G_m\in V_c$，$Q$ 逐点固定这个指标集合，且 $Y\mapsto r(Y)$ 在这个指标集上的整张表属于 $X_c$。每项 $\mathcal G'_m$ 都见证 $\mathsf{RowU}_m(c,B)$，各层投影相容。所有这些检验都只需要有限余量。

## 三　中间测度塔正是该行自己的规范塔

对任一真实极限行 $A=(u,C,F,J)$ 及 $m\ge2$，定义

$$
       \mathcal U_m(A)=
       \{Y\subseteq\mathcal A_m(u,C):\pi_m A\in J(Y)\}.
$$

这正是 142 的种子测度。对第二节的每个 $z\in Z$ 均有

$$
                          \mathcal G'_m=\mathcal U_m(z).              \tag{4}
$$

固定 $m$。在 $d$ 处考虑检验

$$
                       Q_A(\mathcal U_m(A))=\mathcal G_m .
$$

它只用 $\pi_{m+2}A$，因为 $\mathcal U_m(A)$ 是 $\mathcal P(\mathcal A_m(a_A,B_A))$ 的子集，依 142 的编码属于 $V_{a_A+m+2}$。用 $p$ 的种子 $A_*=(d,D,H,p\restriction X_d)$ 检验，按定义正有 $\mathcal U_m(A_*)=\mathcal G_m$，而后者的像为 $p(\mathcal G_m)$。因此上述事件的有限层版本属于 $\mathcal G_{m+2}$。由 (1)，$z$ 通过经 $h$ 搬运的检验，故有

$$
            Q(\mathcal U_m(z))=h(\mathcal G_m)=Q(\mathcal G'_m).
$$

由单射性得到 (4)。

## 四　从最小源种子读出无分支

取 $z\in Z$，令 $c$ 在所有这些种子中最小。则

$$
       \boxed{\qquad
               T'_m\in\mathcal U_m(z)\quad(m\ge2),\qquad
        \text{不存在相容的序列 }A'_m\in T'_m\quad(m\ge2).
                    \qquad}                                         \tag{5}
$$

否则由第一节得到 $A'=(u,C,F,J)\in\mathcal A_\omega(c,B)$。考虑

$$
                           z'=(u,C,Q(F),Q\circ J).
$$

它是 $\mathcal A_\omega(b,h(D))=h(\mathcal A)$ 中的真实极限行。确实 $u+\omega<c$，故 $Q$ 逐点固定 $X_u$ 和低端资料；两图的普通复合完全初等，族的 07 条件、支撑检验和第一幂集规范对应都由 $Q$ 在 $X_c$ 内搬运。每个有限截段均有

$$
                    \pi_m z'=Q(A'_m)\in Q(T'_m)=T^h_m.
$$

这里按 142 的码计算，域 $V_{u+m}$ 整体和逐点都不动。于是 $z'\in Z$，却有 $a_{z'}=u<c$，矛盾。证明没有把 $Q^+$ 当成完全初等图。

由 (5)，这套实际规范塔不可能是任何可数完备的全域超滤在所有有限层上的投影，也不可能是任何 $\mathsf{RowDef}_\omega(c,B)$ 见证的投影。前者会给可数交，后者会给 149 式 (6)。但它两旁的

$$
       (\mathcal G_m)_m\ \xrightarrow{\ r\ }\
              (\mathcal U_m(z))_m\ \xrightarrow{\ Q\ }\
                       (h(\mathcal G_m))_m
$$

都能通过任意指定各层大集的共同分支检验，都有 151 的许多全域完备延长。这里箭头在每层上直接作用于测度本身，整列按带自然数标签的图编码时由相应自然延长搬运。两次合成保持 $X_d^+$ 的全部真值。

## 五　第一种失败已经出现在一次存在谓词量词

把 $(T'_m)_m$ 用带标签的 $X_c$ 子集 $T'$ 编码。其自然像 $Q^+(T')$ 是 $(T_m^h)_m$ 的同种编码，因为每个固定下标的值有共同指定的有限秩界，在该界内直接用 (3)。断言“存在一条贯穿这些层的相容序列”只用一个存在谓词量词，谓词记录各有限行的码；核对其层间限制和各层归属全是第一类检验。由 (5)，源端为假，而目标端以 $z$ 的全部截段作证。因此

$$
                   Q^+\text{ 不保持 }\Sigma^1_1\text{ 真值}.           \tag{6}
$$

第一节说明它仍保持所有纯第一类公式带任意谓词参数的真值。

同样，对 $(d,D,(\mathcal G_m)_m)$ 断言“任给一列各阶大集，都有一条贯穿它们的分支”。可把整个大集序列作为一个全称谓词，分支作为一个存在谓词，所以这是 $\Pi^1_2$ 断言。在 $d$ 处为真，而经 $r^+$ 到 $c$ 处被 (5) 否定。故复合的两个因子在高一层都不完全初等，其中一个甚至在 (6) 已失败。

这里使用的是没有分支，未从此推出树有良基秩。也没有排除在 $c$ 上另有投影不同的极限取样。上界仍是一次 $\mathsf{Row}_{\omega+1}$，而这些分离及其中涉及的全部见证已经在 [152](152-the-limit-action-survives-every-completion-and-a-seed-gap.md) 的传递模型内。
