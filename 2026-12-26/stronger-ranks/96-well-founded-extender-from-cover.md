# 96　由覆盖直接恢复良基的长超积

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[89](89-shifting-over-all-high-parameters.md) 的 $\mathsf{PredCover}(L,U)$ 已足够。记 $M_c=V_{c+\theta}$，$\theta=\omega\cdot2$。本篇不要求任何入射图在第二类量词存在的公式上初等。关键是整批覆盖能把任意一个**外部指定的反例集合**送回一张真实图上。

## 一　标准化表和谓词原像

对给定的 $E=(E_j:j<\omega)$，写

$$
          E(X)=\bigcup_j E_j(X)\subseteq M_L\qquad(X\subseteq V_L).
$$

对每张 $t\in\mathcal T_E$ 写 $a=\operatorname{crit}(t)$。低处的对应运算为

$$
          E^t(X)=t(X)\cap M_a\qquad(X\subseteq V_a).
                                                               \tag{1}
$$

下文将整列 $E$ 编为 $M_L$ 上的谓词，将 $E^t$ 编为 $M_a$ 上的谓词。由 [90 第一节](90-successive-reflection-with-one-extra-rank.md)，有

$$
                   t^*(E^t)=E,
$$

而 $t^*$ 对两边带对应自由谓词参数的第一类公式保持真值。

对任意 $B\subseteq M_L$，存在这样的 $t$ 和 $B_0\subseteq M_a$ 使 $t^*(B_0)=B$。事实上把全部 $B\cap V_{L+\omega+j}$ 作为一批输入，选同一张 $t$ 覆盖。其各个原像取限制相容，取并即可。同样可以同时取任意 $V_L$ 中集合所编号的一批谓词和集合参数的原像。

## 二　项与局部求值

取全部项

$$
                        (f,x),\qquad
              f:V_L\to V_L,\quad x\in M_L .
$$

用通常有序对编码，项全在 $M_L$ 中。定义

$$
 \begin{split}
   (f,x)\sim(g,y)&\iff (x,y)\in E(\{(u,v)\in V_L^2:f(u)=g(v)\}),\\
   (f,x)\mathrel{\epsilon}(g,y)&\iff
                    (x,y)\in E(\{(u,v)\in V_L^2:f(u)\in g(v)\}).
 \end{split}                                                    \tag{2}
$$

把每个 $V_L$ 换成 $V_a$、每个 $M_L$ 换成 $M_a$、$E$ 换成 $E^t$，得到源端的定义。对低处项有真实求值

$$
                          (f,x)\longmapsto t(f)(x)\in V_L.
                                                               \tag{3}
$$

这里 $x\in M_a\subset V_L$，无须对它再施 $t$。由 (1)，低处两种关系在 (3) 下恰好就是相等与属于。因此 (2) 给出等价关系及与之相容的成员关系。确实，这两条是带表谓词的第一类断言，源端成立即可沿 $t^*$ 搬运。

同理对任何 $x\in M_L$，

$$
          D_x=\{X\subseteq V_L:x\in E(X)\}
$$

是超滤，对由 $V_L$ 内集合编号的交封闭。源端对应的单个超滤由 $x\in M_a$ 在 $t$ 中求值，源端小编号集被 $t$ 逐点固定。所说交的闭包可在第一类中对任意 $I\in V_L$ 及任意给定 $I$ 编号的子集表统一检验。有限元组用同样编码处理。特别 $D_L$ 限于 $L$ 上的子集给出 $U$，此条在源端正是 $a\in t(Y)\iff Y\in U_t$。

## 三　良基性无须相依选择

假定 (2) 在商上不良基。取一个非空且无极小元的子集，把其中的等价类全部展开成代表项，得到 $B\subseteq M_L$。则

$$
             B\ne\varnothing,\qquad
             \forall u\in B\ \exists v\in B\quad v\mathrel{\epsilon}u.
$$

按第一节取一张 $t$ 覆盖 $B$ 的所有截段，得到 $B_0$。上述断言连同 $B$ 的成员全是项，都是带 $B,E$ 的第一类公式。因此 $B_0$ 在源端给出同一反例。但 (3) 将 $B_0$ 送到一个实际非空集合，对其中每一点都有该集合内一个成员，违反基础。故商良基。

这个证明处理的是全部非空子集。未借用从可数完备到超幂良基的选择原则，也未从没有可数下降序列推出良基性。

## 四　全部种子与序数商的长度

记 $[f,x]$ 为项类。映射 $x\mapsto[\operatorname{id},x]$ 把 $M_L$ 嵌成遗传封闭的一部分。即它保持、反映相等及成员关系，且若

$$
                    [g,y]\mathrel{\epsilon}[\operatorname{id},x],
$$

则对某个 $z\in x$，$[g,y]=[\operatorname{id},z]$。这些断言在源端由 (3) 以及 $M_a$ 传递直接得到，故同样搬运。每个 $x\in V_L$ 对应的种子项还等于任一以 $x$ 为常值的项。

只用 $f:V_L\to L$ 的序数项，按 $\epsilon$ 取序型 $\delta$。这是良序，线性由 (3) 搬运，良基性由第三节。由上段，序数种子恰给出最初的 $L+\theta$ 这一段。实际上

$$
        \boxed{\qquad
              \Lambda(L)<\delta<\Theta(M_L),\qquad
              \Lambda(L)=\sup_{j<\omega}\Theta(V_{L+\omega+j}).
                    \qquad}                                    \tag{4}
$$

右边由全部项均可在 $M_L$ 中编码。对严格左界，在 $V_L$ 上取函数 $f$，在预良序码处返回其序型，无效处返回零。对每个 $R\in M_L$ 的预良序码，取序数项 $[f,R]$。两个这样的项比较，恰如两个预良序的序型比较。因为预良序的比较可用集合内的同构与严格初段判定，两个有界秩的码之间所需关系仍在 $M_L$ 内，且在源端 $t(f)(R_0)$ 正是 $R_0$ 的真实序型。上述断言于是可按第一类公式搬运。

再取 $h$ 在序数 $\xi<L$ 处返回 $\Theta(V_{\xi+\theta})$，其余处填零。源端对应函数在 $a$ 的图像值为 $\Theta(V_{a+\theta})$，严格大于所有 $M_a$ 内预良序码的序型。所以 $[h,L]$ 严格大于前段全部 $[f,R]$。这些码的序型已铺满 $\Lambda(L)$ 以下，故 (4) 成立。

## 五　仍需区分的性质

一般项的商已良基，尚未证明它在全体项上外延，亦未证明对任意关系都可为存在量词选到代表函数。因而不能仅由本篇宣称得到对整个 $V_L$ 的完全初等超积。对有足够见证函数的结构，可在同一商中同时取得真正的初等嵌入，见下一篇。
