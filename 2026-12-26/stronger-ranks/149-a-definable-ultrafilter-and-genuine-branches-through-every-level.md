# 149　极限处只多一个后继层，所有有限阶正规测度就有共同真分支

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

有限层的 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 用一个后继层测量所有行的全幂集。到极限层会出现新的区别。由 $\mathsf{Row}_{\omega+1}$ 仍能得到一张作用于**所有真实极限行**的超滤，只要求它在可定义事件上给出判定。每个有限层的投影都是对全幂集的正规测度，彼此高度相容，而且对指定的各阶大集同时有真实极限行经过。下一篇给它不能简单扩大完备性的一条精确界限。

## 一　极限行和一层余量

对 $a<d$，令

$$
       X_a=V_{a+\omega},\qquad X_a^+=V_{a+\omega+1}.
$$

相应地定义 $X_d,X_d^+$。如 142，$\mathsf{Row}_\omega(a,d,G,Q)$ 要求 108 的一行有 $Q:X_a\prec X_d$。记

$$
       \mathcal A_\omega(d,D)=
             \{A=(a,B,G,Q):\mathsf{Row}_\omega(a,d,G,Q),\
                                  U_Q=B,\ Q(B)=D\}.
$$

每个 $Q$ 的定义域远低于 $d$，用通常的有序对把其图编码为 $X_d$ 的子集。连同其他数据用标签合并，仍是 $X_d$ 的子集。所以 $\mathcal A_\omega(d,D)$ 中每个对象都有一个 $X_d^+$ 中的码。这一**类**在 $(X_d^+,\in)$ 中由 $d,D$ 统一定义，因为 $X_d$ 及它的完整真值表已经在 $X_d^+$ 内。这里的“类”仍是外面的集合。

对 $A\in\mathcal A_\omega$，有唯一可能的向上延长规则

$$
             Q_A^+(Y)=\bigcup_{m<\omega}
                             Q_A(Y\cap V_{a_A+m})\qquad(Y\subseteq X_{a_A}).
$$

因为 $Q_A(a_A+m)=d+m$，所有截段彼此相容。没有预设它在 $X_{a_A}^+$ 上完全初等。用 $\mathsf{Row}_{\omega+1}$ 表示额外要求这张图也初等，即 $Q_A^+:X_{a_A}^+\prec X_d^+$。

定义事件代数 $\mathscr B(d,D)$ 为所有能在 $(X_d^+,\in)$ 里用任意有限参数定义的 $\mathcal A_\omega$ 的子集。若给出一个固定公式和参数 $z$，用 $Y_{\varphi,z}$ 表示相应事件。外部有一个满足关系，故这个代数及其超滤都是通常的集合。

## 二　原则和它的来源

要求 $d,D$ 如 142，并有 $\mathscr B(d,D)$ 上的超滤 $\mathcal E$ 满足以下各项。

1. 临界点投影为 $D$。对每个 $x\in X_d$，有 $x\in\operatorname{ran}Q_A$ 在 $\mathcal E$ 几乎处处成立。
2. 在单个定义下对低秩指标取交。若 $I\in V_d$，用一条固定公式、参数和变量 $i\in I$ 定义事件 $Y_i$，且每个 $Y_i\in\mathcal E$，则 $\bigcap_{i\in I}Y_i\in\mathcal E$。
3. 若在 $X_d^+$ 上用一个公式和固定参数给出关系 $F(A,y)$，在几乎每个 $A$ 处有 $y\in X_{a_A}^+$ 满足它，则对某个 $Y\subseteq X_d$，

$$
                      F(A,Q_A^{-1}[Y])
                 \qquad\text{在 }\mathcal E\text{ 几乎处处成立}.          \tag{1}
$$

简记此原则 $\mathsf{RowDef}_\omega(d,D)$。这里的第二条没有允许公式随 $i$ 改变。三个条件都能用集合结构 $X_d^+$ 的满足关系在外部检验。

**定理一。** $\mathsf{Row}_{\omega+1}(d,L,H,p)$ 给出

$$
                      V_L\models\mathsf{RowDef}_\omega(d,D),
                           \qquad D=U_p .
$$

此处 $p$ 表示完整图 $X_d^+\prec X_L^+$。仍然只用一次种子

$$
                  A_*=(d,D,H,p\restriction X_d).
$$

对每个事件采用

$$
               Y_{\varphi,z}\in\mathcal E\quad\Longleftrightarrow\quad
                       X_L^+\models\varphi(A_*,p(z)).                 \tag{2}
$$

若两套参数和公式定义相同事件，则“对所有真实行两式等价”是真正的一阶断言，沿 $p$ 搬运即可，因而 (2) 与表述无关。超滤性、临界点投影和细性直接成立。对第二条，$p$ 逐点固定 $I$ 及整体，且使用同一个公式，故可在种子处一次取全称。对第三条，取一个种子处见证 $Y\in X_d^+$。有

$$
                     Q_{A_*}^{-1}[p(Y)]=Y,
$$

即得 (1)。所得资料在 $V_L$ 中的秩检验都是真实的。

## 三　可定义函数商也恢复完整高一层

现在只用 $\mathsf{RowDef}_\omega$。把每个 $Y\in X_d^+$ 送到可定义的函数 $A\mapsto Q_A^{-1}[Y]$，得

$$
       X_d^+\ \cong\
          \prod_A^{\mathrm{def}} X_{a_A}^+/\mathcal E.                  \tag{3}
$$

右侧仅用在 $X_d^+$ 上由一条公式与有限参数指定的局部值函数。对任意固定公式 $\psi$，有

$$
 \begin{split}
     X_d^+\models\psi(\vec Y)
       \quad\Longleftrightarrow\quad
     X_{a_A}^+\models\psi(Q_A^{-1}[\vec Y])
                  \quad\text{在 }\mathcal E\text{ 几乎处处}.             \tag{4}
 \end{split}
$$

这些局部真值全是可定义事件。

证明同 142，说明必要差别。对一个可定义的非空关系 $E(A)\subseteq\operatorname{ran}Q_A$，用 (1) 选择单点集的原像。细性迫使对应的 $Y$ 只能有一个元素，故有一个固定 $x$ 几乎处处落在 $E(A)$。这给出可定义关系的多值正规性。再用 (1) 取单值表得到满性，细性给单射性。$Y\in X_d$ 时，在其属于值域的大集上，$Q_A^{-1}[Y]$ 正是它的唯一原像点。$Y\notin X_d$ 时，若该原像属于 $X_{a_A}$ 在大集上成立，用可定义关系的多值正规性就有一个固定的像 $x\in X_d$，由单射性得到 $x=Y$，矛盾。这样验证成员关系。验证存在量词时把全体局部见证作为 $F$ 使用 (1)。这就给出 (3)、(4)，未用任意外部序列的交。

## 四　每个有限层都是真正的全幂集超滤

记 $\pi_m(A)$ 为只保留 $Q_A\restriction V_{a_A+m}$ 的第 $m$ 层行，$m\ge2$。则

$$
             \mathcal G_m=(\pi_m)_*\mathcal E
                      \quad\text{见证 }\mathsf{RowU}_m(d,D).           \tag{5}
$$

每个有限层行集、其任一子集、检验用的任一候选表都在 $X_d$ 内，故其逆像为可定义事件，且 (1) 仍可对任意有限层表使用。将统一化的 $Y$ 取相应截段即可。对 $n>m$ 有

$$
                  (\pi_{n,m})_*\mathcal G_n=\mathcal G_m,
$$

这里 $\pi_{n,m}$ 是两有限层间的自然限制。

进一步，给定一列 $Y_m\in\mathcal G_m$，则

$$
 \boxed{\quad
   \{a<d:\exists A\in\mathcal A_\omega(d,D)\
               [a_A=a,\ \forall m\ge2\quad\pi_m(A)\in Y_m]\}\in D .
         \quad}                                                        \tag{6}
$$

确实 $(Y_m:2\le m<\omega)$ 有 $X_d^+$ 中的单一编码。每个 $Y_m$ 在 $d+\omega$ 以下的有界秩中，整列的图是 $X_d$ 的子集。同一公式用 $m$ 取值，再检验相应的限制行。故按第二条能对这些逆像取交。其临界点集必属 $D$。

(6) 不只说每个给定有限测试都能完成。它让所有有限大集同时落在一张**真正的 $\omega$ 层行**上，其中整张 $Q_A$ 已在 $X_{a_A}$ 与 $X_d$ 间完全初等。证明没有从每个非空层选择一列互相延长的节点。

## 五　再加任意一批已经存在的真实极限行

对 $A,C\in\mathcal A_\omega$ 定义 $A\triangleleft C$ 如 [143](143-all-actual-predecessors-and-an-interleaved-model-hierarchy.md) 式 (1)，把 $m$ 换成 $\omega$。对每张固定真实行 $A$ 都有

$$
                     \{C:A\triangleleft C\}\in\mathcal E .             \tag{7}
$$

这里不能直接从细性说 $A\in\operatorname{ran}Q_C$，因为 $A$ 的码本身处于又一层。改用 (4) 对 $A$ 的码反射“这是一张真实极限行”的定义，得几乎处处 $Q_C^{-1}[A]$ 是从 $a_A$ 到 $a_C$ 的真实极限行。低端参数不变，因 $a_A+\omega<a_C$ 在大集上成立。

还要保证反射得到的图和族沿 $Q_C$ 正好给原行资料。对 $A$ 的每一个低输入 $y\in X_{a_A}$，由细性使 $Q_A(y)\in\operatorname{ran}Q_C$。以 $X_{a_A}\in V_d$ 作统一下标集，由第二条同时保证全部输入。对 $G_A\in V_{d+2}$ 再用一次细性。于是局部限制得到的各个截面和整族都是原来的唯一原像点，故 143 式 (1) 的分解式全部成立。这一步说明为何仅有顶层码的拉回还不够。

若 $(A_i:i\in I)$ 是已给的真实行族，$I\in V_d$，照样可同时要求 (7)。整族由带标签的 $X_d$ 子集编码，所以这一批检验和 (6) 的所有检验可以合在一起。于是每个已有小批次都有真上行，任意有限层的大集序列也可同时命中。取一个严格分解得到

$$
        \mathsf{Row}_{\omega+1}\ \Longrightarrow\
              \mathsf{RowDef}_\omega\ \Longrightarrow\ \mathsf{Row}_\omega
$$

的逐步传递模型下界，第二步在 $V_d$ 内。由 139 的一张环境自图显然可取到第一步所需的高度余量。没有得到独立的一致性证明。
