# 76　平稳多座模型的转移、包含和作用同时相容

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里加强 [75](75-one-well-founded-target.md) 的最后一节。给每个合格支撑加上一个检验，要求它的全部自图都保持较低处的整张表。用沿序数的递归避免循环。既能固定任意指定的短列，也能说明较低下标发生移动时各自图的行为。

## 一　整张表的构造

在 $W'$ 中用 75 的 $A,g,E,Z$。对 $\gamma<K$ 递归定义 $P(\gamma)$。若 $\gamma$ 不可用，令 $P(\gamma)=\varnothing$。否则对通过 75 第四节检验的每个 $C$ 追加以下两项。

1. 对每个 $\eta<\gamma$，$P(\eta)\in H_\gamma$。
2. $P\restriction\gamma\in N_C$，且对每个 $a\in I_C$，有

$$
                      \rho_C(a)(P\restriction\gamma)=P\restriction\gamma .
                                                               \tag{1}
$$

把通过的全部记录收作 $P(\gamma)$。一份记录是

$$
    (C,N_C,\tau_C,\rho_C,M_\gamma,g_\gamma,\widehat\rho_C,
                              P\restriction\gamma).
                                                               \tag{2}
$$

$\widehat\rho_C$ 表示限制到 $M_\gamma$ 的作用。写 $S=\{\gamma<K:P(\gamma)\ne\varnothing\}$，称记录首项为该层的支撑。对同一个 $C$ 的记录唯一。

每个 $P(\gamma)\in H$。按 $\gamma$ 归纳，$P\restriction\gamma$ 是小长的表，其项都遗传小，故由 [30](30-hereditary-small-model.md) 也遗传小。每份记录里的商、作用和代表表都小，见 [73 第一节](73-compatible-actions-on-a-tower.md)。同层的 $C$ 可用同层隔离集在 $X$ 中编号，故全部记录组成的集合也遗传小。这里没有选出每层某一张支撑。

## 二　平稳性

$P$ 在 $W'$ 中存在，并在 $V_L$ 中由 $d$ 唯一定义。先验证 $D$ 在 $\sigma=R(D)$ 仍通过。对每个 $\eta<\sigma$，由 $P,\eta\in T_d$ 得

$$
                      P(\eta)\in T_d\cap H=H_\sigma .
$$

因而 (2) 作为对较低层的记法时，全部分量都在这个传递集合中。又 $P\in T_d\cap W'$，故有 $\iota^{-1}(P)\in N_D$。其定义域为 $\sigma$，且第 $\eta$ 项正是 $P(\eta)$，因为 $\iota$ 在 $H_\sigma$ 恒等。于是

$$
                          \iota^{-1}(P)=P\restriction\sigma .
$$

每个 $a\in I_D$ 的高处图 $p(a)$ 固定 $d$，故固定整张 $P$，由此 (1) 成立。

按 [61 第二节](61-stationary-branching-and-avoidance.md)，$S$ 平稳。对任意 $Y\in D$，令

$$
                    S_Y=\{\gamma\in S:\text{该层有支撑 }C
                                                 \text{ 且 }Y\in C\}.
$$

它仍平稳，因为 $S_Y\in W'\cap T_d$ 且 $\sigma\in S_Y$。这里先完成不带 $Y$ 的递归，再筛选支撑。否则高处图未必固定那张带 $Y$ 的表。

## 三　整张表作为谓词

把 $P,g$ 的图作为外加谓词看待，令

$$
           \mathfrak A=(A,\in,d,K,H,P,g),\qquad
           \mathfrak M_\gamma=(M_\gamma,\in,d,\gamma,H_\gamma,
                                             P\restriction\gamma,g_\gamma).
$$

谓词按元组关系表示。条件 1 保证对 $\gamma\in S$，$P\restriction\gamma$ 的每个值都属于 $M_\gamma$，所以这是合法结构。取

$$
          S^*=\{\gamma\in S:\mu_\gamma:\mathfrak M_\gamma
                                                  \prec\mathfrak A\}.
$$

它与每个 $S_Y$ 的交均平稳。

为此，$\gamma\in S$ 时，谓词 $P$ 在 $A[\gamma]$ 的限制坍缩后恰为 $P\restriction\gamma$，用 $A[\gamma]\cap K=\gamma$ 和条件 1。$g$ 的限制同理。对每个 $\alpha<K$，用 $A[\alpha]$ 的有限参数，在 $\mathfrak A$ 中求各个有见证的存在公式的首个可用 $g$ 标签。参数和公式的全体小，这些标签有共同上界 $<K$，由 $W'$ 内不存在小集共尾到 $K$ 的函数。对所得上界函数取闭点，得闭无界多的 $\gamma$ 满足 $A[\gamma]\prec\mathfrak A$，这里左侧取相应谓词的限制。与 $S_Y$ 交即得结论。

## 四　高处作用如何搬动低处模型

给定 $\gamma\in S$ 的支撑 $B$，取 $a\in I_B$，写

$$
                  q=\rho_B(a),\qquad \hat q=\widehat\rho_B(a).
$$

$q$ 是 $N_B$ 的初等自图。它固定 $M_\gamma,g_\gamma,P\restriction\gamma,d$ 及 $\gamma=\Theta^{N_B}(X)$，故 $\hat q$ 对整座 $\mathfrak M_\gamma$ 初等。这里在 $N_B$ 里用集合结构的满足关系，外加谓词可以不属于 $M_\gamma$。

对任一 $\eta\in S\cap\gamma$，有 $M_\eta\in H_\gamma\subseteq M_\gamma$，从而 $M_\eta\subseteq M_\gamma$。指定其任意支撑 $C$。若 $\eta'=q(\eta)$，则 $\eta'\in S\cap\gamma$，且 (2) 的整份记录被 $q$ 送到 $\eta'$ 处以 $C'=q(C)$ 为首项的一份记录。特别有

$$
                  q\restriction N_C:N_C\prec N_{C'},\qquad
                  \hat q\restriction M_\eta:M_\eta\prec M_{\eta'}.
$$

由 75 的转移定义式 (3)，对 $\xi<\eta<\gamma$ 均在 $S$ 中时有

$$
            q(l_{\xi\eta})=l_{q(\xi),q(\eta)},\qquad
            q(l_{\eta\gamma})=l_{q(\eta),\gamma}.
                                                               \tag{3}
$$

这些图在 $N_B$ 中，只用相应的两张编号即可恢复。若 $\gamma\in S^*$，则 $\eta\in S^*$ 当且仅当 $l_{\eta\gamma}$ 对带谓词的结构初等，这是在 $N_B$ 中也可准确检验的条件。因此 $q$ 也保持 $S^*\cap\gamma$。

若 $\eta'=\eta$，则对该层**每一**支撑 $C$ 都有

$$
  C'=C,\qquad a\in I_C,\qquad
         q\restriction N_C=\rho_C(a),\qquad
         \hat q\restriction M_\eta=\widehat\rho_C(a).
                                                               \tag{4}
$$

第一项值得单独说明。若 $C'\ne C$，则低图移动点集属于 $C'$，否则对所有 $Y\subseteq d$，$q(Y)$ 与 $Y$ 在 $C'$ 下等值，给出 $Y\in C$ 当且仅当 $Y\in C'$。在移动点 $\alpha$ 取

$$
                 w_\alpha=\{Y\subseteq\alpha:\alpha\in a(Y)\}.
$$

在 $V_L$ 内，这是 [旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的合法比较表。商序通过 $f\mapsto a(f)(\alpha)$ 良序，对 $Y\subseteq d$ 有 $Y\cap\alpha\in w_\alpha$ 当且仅当 $\alpha\in q(Y)$。故 $C\lhd C'$，与 $R(C)=R(C')=\eta$ 矛盾。只在构造比较表时到 $V_L$ 读外部秩，无需假设 $N_B$ 正确计算全部超滤的比较关系。

现在 $q(C)=C$，由 [74 第一节](74-one-normal-support-for-many-actions.md) 知 $F_a\in C$。记录由 $C$ 唯一确定，故 $\tau_C$ 也固定。由代表求值公式即得 (4)。同时，对任意 $b\in I_C$，有

$$
     a\cdot b\in I_C,\qquad
     q(\widehat\rho_C(b))=\widehat\rho_C(a\cdot b),\qquad
     \widehat\rho_C(a)\widehat\rho_C(b)
                    =\widehat\rho_C(a\cdot b)\widehat\rho_C(a).
                                                               \tag{5}
$$

无须预先假设某一层的 $I_C$ 对应用封闭。

## 五　任意短列上一批共同的图

任取 $T\subseteq S$ 满足 $\operatorname{otp}(T)=\tau<d$，允许同时指定一项 $Y\in D$。在平稳多的 $\gamma\in S^*\cap S_Y$ 处，可以对整批低层作如下安排。先使 $\gamma>\sup T$，并让 $H_\gamma$ 含有 $T$ 的递增枚举及一张从 $X$ 的子集到

$$
                            U_T=\bigcup_{\eta\in T}M_\eta
$$

的满射 $\pi$。空列时用空函数。做得到，因为这些对象在 $H=\bigcup_{\gamma<K}H_\gamma$ 中，且 $H_\gamma$ 递增。取该层任何含 $Y$ 的支撑 $B$。

对任意 $x\in X,\nu<d$、任意 $I\in V_d$ 及标记表 $y:I\to U_T$，都有一族 [07](07-stationary-equations.md) 的低图 $J$，其共同临界点 $c>\max(\nu,\tau)$，且

$$
                 S_J=\{a(c):a\in J\}\in B .
$$

每个 $a\in J$ 都保持 $x$，在 $T$ 中的每座模型上固定所有落在该模型内的指定标记，并对 $T$ 中每一点的每一个支撑有 (3) 至 (5)。实际上 $\pi\in M_\gamma$，由 [74 第二节](74-one-normal-support-for-many-actions.md) 的低码恢复，$y\in M_\gamma$。在 $\operatorname{Act}(d,M_\gamma,B,\widehat\rho_B)$ 中同时固定 $x,\nu,T$ 的枚举、$\tau,y,\operatorname{rank}(I)$，则所取各图固定 $T$ 的每个下标，故第四节适用。特别对 $\eta<\zeta$ 均在 $T\cup\{\gamma\}$ 中，各层作用 $\hat a_\eta,\hat a_\zeta$ 满足

$$
             \hat a_\zeta\restriction M_\eta=\hat a_\eta,\qquad
                    l_{\eta\zeta}\hat a_\eta=\hat a_\zeta l_{\eta\zeta}.
                                                               \tag{6}
$$

在 $T$ 的点上取哪一份支撑都给出相同的 $\hat a_\eta$。

还可直接处理以 $J$ 为变量、用复合与应用写出的全部有限项。每个变量固定 $S_J$ 的一条尾段，复合保留这性质，应用也保留，因为

$$
                            (a\cdot b)(a(\xi))=a(b(\xi)).
$$

所以所有项都属于 $I_B$。又 $a\circ b=(a\cdot b)\circ a$，在这些项上用复合作用便有

$$
                   \rho_B(a)\rho_B(b)=\rho_B(a\cdot b)\rho_B(a).
$$

归纳得到每个项的高处作用仍固定所给标记及 $T$ 的全部下标。因此 (3) 至 (6) 对整个项集成立。特别是 $i<j<k$ 在 $J$ 中，$\eta\in T$ 的支撑为 $C$ 时，07 第二式在高处有实际的集合图等式

$$
                 \widehat\rho_B(j\cdot k)(\widehat\rho_C(i))
                                      =\widehat\rho_C(i).
$$

这不要求项集本身具有共同临界点。首跳集属于同一个上层的 $B$，没有宣称它属于所有下层的 $C$。

## 六　整张表不能内置于自己的直极限

在上面取到的系统中

$$
                P\notin A,\qquad
                P\restriction\gamma\notin M_\gamma
                                     \quad(\gamma\in S^*).
$$

若 $P\in A$，就在 $A$ 中读出所有 $M_\eta,g_\eta$，用 75 式 (3) 计算全部转移，再取直极限。每一步是对集合的操作，读出的集合及关系与外部相同。外部该极限的传递坍缩正是 $A$，所以内部也判断良基，所得传递坍缩必为同一集合，导致 $A\in A$。

对 $\gamma\in S^*$，由带谓词的初等性，$S\cap\gamma$ 在 $\gamma$ 中无界。此时较低模型在 $l_{\eta\gamma}$ 下的值域之并恰为 $M_\gamma$，因为 $g_\gamma$ 的每个输入都被覆盖。原论证适用于 $P\restriction\gamma$ 和 $M_\gamma$。

所以在 75 中保留 $M_\gamma\in N_C$ 这两层有实际用途。保存全部旧作用的表可以在 $N_C$ 中被固定，在传递直极限本身只能作为外加谓词使用。这里的矛盾利用表中能恢复一整套共尾的初等转移图，并没有排除单个旧作用或有界长的表进入直极限。
