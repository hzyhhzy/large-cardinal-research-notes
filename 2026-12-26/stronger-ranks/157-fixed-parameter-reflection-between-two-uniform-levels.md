# 157　把所有参数同时保持改为每次只指定一个参数，会在两个相邻层之间再出现无限多步

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [156](156-full-measures-between-adjacent-predicate-levels.md) 的 $\mathsf{Row}_\omega^{(n)}$、$\mathcal N_n$ 与 $P^{(n)}(A)$。本篇只在同一列有限层正规测度上改变共同分支的性质。最重要的区别是，分支可以依赖所给的那一个高端谓词，而 $P^{(n)}$ 对该分支的全部局部参数同时成立。

## 一　共同分支所要保留的真值

设 $0\le n\le l<\omega$。令 $\mathcal T_n^l(d,D,\vec{\mathcal G})$ 表示以下条件。

1. $d,D$ 如 156，$\vec{\mathcal G}=(\mathcal G_m:m\ge2)$ 是相容的测度塔，每个 $\mathcal G_m$ 见证 $\mathsf{RowU}_m(d,D)$，相容指任意较高一层的投影等于相应低层。
2. 任给 $Y_m\in\mathcal G_m$ 的单一序列及任意 $Z\subseteq X_d$，存在 $A\in\mathcal A_\omega(d,D)$，满足

$$
 \begin{gathered}
         \forall m\ge2\quad\pi_m A\in Y_m,\qquad P^{(n)}(A),\\
          Z_A=Q_A^{-1}[Z],\qquad Q_A^+(Z_A)=Z,\\
      (X_{a_A},X_{a_A}^+)\models\varphi(Z_A)
         \quad\Longleftrightarrow\quad
      (X_d,X_d^+)\models\varphi(Z)
                  \qquad(\varphi\in\Sigma^1_l).
 \end{gathered}                                                       \tag{1}
$$

最后一行只用列出的一个谓词参数，整个 $\Sigma^1_l$ 公式集同时检验。参数可事先打包任意有限元组。

令 $\mathcal T_n^{<\omega}$ 表示同一塔通过每个有限 $l$ 的检验。另令 $\mathcal T_n^\infty$ 表示对每个给定的 $Z$ 和各层大集序列，可以选**同一张**分支使 (1) 最后一行对所有公式同时成立。

在 $l=n$ 时，第二条等价于各层大集都有满足 $P^{(n)}$ 的分支。确实，每个固定 $Z$ 的截段 $Z\cap V_{d+k}$ 都可要求在相应较高一层行图的值域内，每层只多交有限个细性条件，便自动有 $Q_A^+(Z_A)=Z$。其余真值由 $P^{(n)}$ 得到。同理，在 (1) 中可任意规定 $a_A$ 位于一个指定的 $D$ 大集内。

## 二　从测度出发的两种反射

若 $\mathcal N_n(d,D)$，令 $\vec{\mathcal G}$ 为其投影。则

$$
                \mathcal T_n^\infty(d,D,\vec{\mathcal G}) .           \tag{2}
$$

事实上对固定的 $Z$ 和各层大集，这些分支在 $\mathcal K$ 下测度一。用 156 式 (2)、(3)、(5)，再对可数个大集和所有公式码取交。这里 156 式 (5) 对任意固定复杂度都成立，即使 $n=0$。

更有

$$
           \mathcal N_n(d,D)\ \Longrightarrow\
             V_d\models\exists\mathcal T_n^{<\omega}.                  \tag{3}
$$

取一个 $X_d$ 上的谓词 $P$，编码 $d,D,\vec{\mathcal G}$，塔的每个坐标作带下标的单个元素记录。对每个固定 $l$，$\mathcal T_n^l$ 是两类结构中关于 $P$ 的一个断言。由 (2) 对参数 $P$ 取得一张通过全部公式的分支 $A$。局部 $P_A$ 因此编码一套参数及一个塔，通过每个 $l$ 的检验。其第一、第二分量恰是 $a_A,B_A$，因为 $Q_A(a_A)=d$ 及 $Q_A(B_A)=D$。上端各塔坐标在 $Q_A$ 值域中，若有需要也可事先通过各层细性要求此点。

局部这张塔在 $V_d$ 内，关于所有 $l$ 的外部断言已经足以保证 $V_d$ 内对整个自然数集成立。这里没有使用关于 $X_d^+$ 的内部完整真值表。由同一证明还有

$$
                 \mathcal T_n^\infty(d,D,\vec{\mathcal G})\
                      \Longrightarrow\
                      V_d\models\exists\mathcal T_n^{<\omega}.
$$

在 (3) 中满足结论的端点集合可取为 $D$ 大集。

## 三　每三个固定块就得到一次新的传递模型下降

有

$$
               \mathcal T_n^{l+3}(d,D,\vec{\mathcal G})
                        \ \Longrightarrow\
                  V_d\models\exists\mathcal T_n^l.                    \tag{4}
$$

证明仍用同一个谓词 $P$。只需核对 $\mathcal T_n^l$ 在两类语言中可写为 $\Pi^1_{l+3}$ 公式。塔本身的检验只需第一类量词，因为任意具体有限层所需的图、测度、满足关系和候选表全部在 $X_d$ 中，并有统一的有限层检查。对分支条件，先取一个全称谓词块表示 $Z$ 和序列 $(Y_m)_m$，再取存在谓词块表示 $A$ 和核验第一类初等性需要的真值表。

余下的 $P^{(n)}(A)$ 在 $n>0$ 时可用 $\Pi^1_n$ 表示，在 $n=0$ 时直接略去，见 156 第三节。核对最后一行 (1)，对统一给定的公式码 $e$，局部真值是第一类条件，目标真值是 $\Sigma^1_l$ 条件。$l=0$ 时用第一类满足关系的唯一性写成 $\Pi^1_1$ 检验。$l>0$ 时，两种方向的蕴含分别能写成 $\Sigma^1_l,\Pi^1_l$ 条件。将公式码 $e$ 和要检验的方向都放进新的最前全称谓词块，码可用单点谓词表示，后面另用 $l$ 块就够。由此得到总计 $l+3$ 块的界。该估计没有把 $\forall e\ \exists W$ 换成存在一列见证 $W_e$。

所以在较高要求中用 (1) 对固定的 $P$ 及这一条公式取真值，便得 (4)。相应的局部见证有同一个 $a_A,B_A$ 和搬回的塔。再次可以规定 $a_A$ 落在任意给定的 $D$ 大集上。

## 四　最低的分支条件也足以给出更低的一张图

由 $\mathcal T_n^n(d,D,\vec{\mathcal G})$ 先取一张 $P^{(n)}(A)$ 成立的行。对每个 $m$，在该层取

$$
                  Y_m=\{C_m:\pi_m A\triangleleft C_m\}.
$$

由 143 式 (4) 均为大集。再用同一分支原则取得 $P^{(n)}(C)$ 成立的真实行 $C$，且各截段都满足上述关系。由 156 第四节的相容分解和复合消去，

$$
            \mathcal T_n^n(d,D,\vec{\mathcal G})
                   \ \Longrightarrow\
                 V_d\models\exists\mathsf{Row}_\omega^{(n)}.           \tag{5}
$$

合起来，对每个固定 $n$，以下箭头各给一个传递 ZF 集合模型

$$
 \mathsf{Row}_\omega^{(n+1)}
   \ \Longrightarrow\ \mathcal N_n
   \ \Longrightarrow\ \mathcal T_n^{<\omega}
   \ \Longrightarrow\ \mathcal T_n^{n+3k}
   \ \Longrightarrow\ \cdots\
   \Longrightarrow\ \mathcal T_n^n
   \ \Longrightarrow\ \mathsf{Row}_\omega^{(n)} .
$$

这里 $k>0$ 任意，省略的每一步下调三个块。$\mathcal T_n^{<\omega}$ 到任意固定层也可先用更高的有限层再用 (4)。没有声称相邻最优间隔就是三。上端各项只要有最小的实现高度，其较低原则都能在该高度以下的传递模型中成立而较高原则不成立，原因是这些以实际有限层测度、所有子集和真值表定义的检验在封闭秩段内绝对。

这一区分来自参数量词的次序与单塔分支能同时保持多少真值。各级都没有把一个额外传递模型的存在当成定义的一部分。
