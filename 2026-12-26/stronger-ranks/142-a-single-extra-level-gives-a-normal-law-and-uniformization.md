# 142　只把 Row 提高一层，便在原临界点得到整行的正规取样和高一层选择

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[141](141-one-normal-measure-on-rows-and-simultaneous-extensions.md) 的长阵列用了环境自图。本篇证得其整行测度部分只需 [108](108-one-row-and-one-extra-level.md) 提高一层。还得到一项更强的选择性质，能对每个样本的**又一层幂集**中的非空集合同时选元。这是接下来一条新的逐步传递模型链的中间原则。

## 一　定义

固定有限 $m\ge2$。记 $\mathsf{Row}_m(a,d,G,Q)$ 表示 108 的一行，惟图要求

$$
            Q:V_{a+m}\prec V_{d+m},\qquad
        Q\restriction V_{a+1}=E_G,\qquad S_G\in Q(U_Q).
$$

所以 $\mathsf{Row}_2$ 即 $\mathsf{Row}$。仍要 $d$ 封闭，$G$ 满足 07 两式，共同临界点 $a$，有无界首跳集。记 $U_Q=\{Y\subseteq a:a\in Q(Y)\}$。

给定封闭 $d$ 及其上的非主正规 $d$ 完备超滤 $D$，记

$$
    \mathcal A_m(d,D)=\{A=(a,B,G,Q):
          \mathsf{Row}_m(a,d,G,Q),\ U_Q=B,\ Q(B)=D\}.
$$

仍以 $a_A,B_A,G_A,Q_A$ 指各分量。称 $\mathsf{RowU}_m(d,D)$ 成立，若有 $\mathcal A_m(d,D)$ 上的超滤 $\mathcal G$，满足下列条件。

1. $A\mapsto a_A$ 把 $\mathcal G$ 送到 $D$，且对每个 $x\in V_{d+m}$，有 $x\in\operatorname{ran}Q_A$ 在 $\mathcal G$ 几乎处处成立。
2. 对每张表，若在几乎每个 $A$ 处给出

$$
               \varnothing\ne F(A)\subseteq V_{a_A+m+1},
$$

则有一个 $Y\subseteq V_{d+m}$，使

$$
           Q_A^{-1}[Y]\in F(A)
                   \qquad\text{在 }\mathcal G\text{ 几乎处处}.           \tag{1}
$$

这里 $Q_A^{-1}[Y]=\{x\in V_{a_A+m}:Q_A(x)\in Y\}$，是作集合原像，不要求 $Y$ 本身在 $Q_A$ 的值域中。第二条既要求有选元，也规定整张表的选元必须来自同一个 $Y$。不必额外要求 $\mathcal G$ 的完备性和正规性。

## 二　低秩编码核对

下面统一把一个 $A$ 当作 $V_{d+m}$ 的一个元素来编号。说明具体的秩安排，以免为谈及所有图而暗中多用一层。

对无限极限 $d$，$V_d$ 能用标准有序对和有限元组编码，取值仍在 $V_d$。若 $V_{d+k}$ 已能把自然数标签与一个元素单射地配到自身，则

$$
     (z_0,\ldots,z_{s-1})
          \longmapsto
     \{\langle0,s\rangle_k\}\cup
       \{\langle i+1,z\rangle_k:i<s,\ z\in z_i\}
$$

将 $V_{d+k+1}$ 的有限元组编码于 $V_{d+k+1}$。下标 $k$ 指前一步的标签编码。由此也可配对两个元素。各编码可以逐层解码，且在本文各初等图下按高度搬运。

每个 $Q(y)$ 是 $V_{d+m-1}$ 的子集，而 $y\in V_{a+m}\subseteq V_d$。故把所有
$(y,z)$ 且 $z\in Q(y)$ 用 $V_{d+m-1}$ 内配对存放，便有一个 $V_{d+m}$ 中的码。定义域由 $a$ 恢复，空截面也被正确读取。$G\in V_{d+2}$，其余分量更低。用有限元组编码，即有 $A$ 的码。检验 $Q$ 的完全初等性只需 $V_{d+m}$ 及低段的满足关系。前者由一个 $V_{d+m}$ 上的谓词给出，故在 $V_{d+m+1}$ 中有完整的检验。

这样 $\mathcal A_m(d,D)$ 及其**任意子集**都属于 $V_{d+m+1}$。(1) 中的表亦可在该秩中编码，因为 $F(A)$ 的候选值全在 $V_d$ 中，把 $(A,y)$ 且 $y\in F(A)$ 存入同层谓词即可。$Q_A(y)$ 的求值、$Q_A^{-1}[Y]$ 的判定和各分量的解码都是固定公式。以下在进行成员、原像等运算时都按这种规范编码。初等图移动一张图的码，等价于搬运它的定义域、目标秩及各个截面关系。

## 三　一次真正种子

**定理一。** 若 $\mathsf{Row}_{m+1}(d,L,H,p)$，则取 $D=U_p$ 有

$$
                         V_L\models\mathsf{RowU}_m(d,D).               \tag{2}
$$

置 $\mathcal A=\mathcal A_m(d,D)$。由第二节，$p(\mathcal A)$ 正是 $\mathcal A_m(L,p(D))$。种子是

$$
        A_*=(d,D,H,p\restriction V_{d+m})\in p(\mathcal A).
$$

定义

$$
                 \mathcal G=\{Z\subseteq\mathcal A:A_*\in p(Z)\}.       \tag{3}
$$

以上各式均使用规范码，特别 $p\restriction V_{d+m}$ 的图码是 $V_{L+m}$ 中的对象。种子临界点为 $d$，故投影为 $D$。每个 $x\in V_{d+m}$ 都满足 $p(x)\in\operatorname{ran}Q_{A_*}$，故有细性。

现在给一张 (1) 的表。在种子上取任一

$$
                         Y\in p(F)(A_*)\subseteq V_{d+m+1}.
$$

这样的 $Y$ 正在 $p$ 的定义域内，故

$$
                         Q_{A_*}^{-1}[p(Y)]=Y .
$$

沿 (3) 即得 (1)。本步只在一个给定的非空集合中取了一项。所得 $\mathcal G$ 自身和这些检验全部位于 $V_L$ 内，(2) 成立。

## 四　多值正规性和完备性都能还原

现在只假设 $\mathsf{RowU}_m(d,D)$。记 $M_A=\operatorname{ran}Q_A$。若在几乎每个 $A$ 上有
$\varnothing\ne E(A)\subseteq M_A$，令

$$
         F(A)=\{\{y\}: y\in V_{a_A+m},\ Q_A(y)\in E(A)\}.
$$

由 (1)，一个固定的 $Y\subseteq V_{d+m}$ 在几乎每个 $M_A$ 上的交是单点，且该点位于 $E(A)$。由细性，$Y$ 不可能有两个不同元素，也不为空。于是存在同一个 $x\in V_{d+m}$ 使

$$
                          x\in E(A)
                 \quad\text{在 }\mathcal G\text{ 几乎处处}.             \tag{4}
$$

这就是含多值关系的正规性。

若 $I\in V_d$ 并有一列 $Z_i\in\mathcal G$，$i\in I$，则几乎处处都有 $I\subseteq M_A$，因为 $D$ 含所有尾段而 $V_{a_A}\subseteq M_A$。若交不大，取 $E(A)=\{i\in I:A\notin Z_i\}$，用 (4) 就得到矛盾。因此 $\mathcal G$ 封闭于这种交，特别 $d$ 完备。

对于 (1) 中只须选取 $V_{a_A+m}$ 元素的版本，(4) 已足够。更准确地，若

$$
                 f(A)\in V_{a_A+m}\quad\text{几乎处处},
$$

则有唯一 $x\in V_{d+m}$ 使 $Q_A(f(A))=x$ 几乎处处。反向解 $Q_A(f(A))=x$ 也总能在大集上逐项唯一完成。这是 141 的 (6) 在本节假设下的版本。

## 五　整个高一层的真实秩段及其精确范围

对 $Y\in V_{d+m+1}$ 令 $Y_A=Q_A^{-1}[Y]$。按几乎处处相等和属于形成函数商。则

$$
               \boxed{\quad
       (V_{d+m+1},\in)\ \cong\
                   \prod_{A} (V_{a_A+m+1},\in)/\mathcal G ,
             \qquad Y\longmapsto [A\mapsto Y_A].\quad}                 \tag{5}
$$

且右边满足逐式的 Łoś 等价。

每个代表都在像中，因为可在 (1) 取单点集 $F(A)$。相异的两个 $Y$ 由某个成员区分，而此成员由细性在几乎每个 $M_A$ 中。若 $Y\in V_{d+m}$，则在 $Y\in M_A$ 的大集上，$Y_A$ 就是 $Y$ 的唯一表示元，即 $Q_A(Y_A)=Y$。这是 $Q_A$ 的原子初等性和 $Y_A$ 的定义。若 $Y\notin V_{d+m}$，则 $Y_A\notin V_{a_A+m}$ 几乎处处，否则由第四节得到一个 $x\in V_{d+m}$ 在几乎处处由 $Y_A$ 表示，和单射性矛盾。合起来就验证了

$$
            Y\in Z\quad\Longleftrightarrow\quad
                      Y_A\in Z_A\text{ 几乎处处}.
$$

Łoś 等价按公式归纳，唯一需要补充的是存在量词。若局部存在式在大集上成立，把全体局部见证作为 (1) 的非空集合，便有一个统一代表。由此对任意固定公式 $\varphi$ 及参数 $\vec Y\in V_{d+m+1}$ 得

$$
    V_{d+m+1}\models\varphi(\vec Y)
      \quad\Longleftrightarrow\quad
    V_{a_A+m+1}\models\varphi(\vec Y_A)
                                  \text{ 在 }\mathcal G\text{ 几乎处处}. \tag{6}
$$

例如 $D_A=Q_A^{-1}[D]=B_A$，$d_A=a_A$。任何 $Z\subseteq V_{d+m}$ 都可以作为全局参数，不要求它在某张指定图的值域中。

这里高一层的统一选元并非对一般超积定理的调用。还可反向核对。在有细性和 (4) 时，(5) 的同构本身就成立。给任意局部代表 $Y'_A\subseteq V_{a_A+m}$，取

$$
             Y=\{x\in V_{d+m}:x\in Q_A[Y'_A]
                                            \text{ 几乎处处}\}.
$$

若 $Y_A\ne Y'_A$ 在大集上成立，把对称差逐点用 $Q_A$ 送出，用 (4) 得一个固定元素，违背 $Y$ 的定义。因此 (1) 中额外的一步，等价于对 $V_{a_A+m+1}$ 中任意非空多值候选表在某个大集上有选元函数。单独的函数商同构不应当直接被当成这一选择性质。

最后，(5) 不能对**再上一层**延伸为全满的函数商。所有表 $A\mapsto f(A)\in V_{a_A+m+2}$ 仍能用 $V_{d+m+1}$ 中的一个码编号，因各值都属于 $V_d$。若其函数商能满射 $V_{d+m+2}$，便有 $V_{d+m+1}$ 的一个子集满射它的全幂集，填默认值后与 Cantor 定理冲突。事实上相同的计数还排除了由这些下标、任意取值在 $V_d$ 的表对 $V_{d+m+2}$ 作满覆盖。

这个界限只适用于固定下标集的表示范围。它没有禁止别的高层超滤，也没有证明不存在更加长的真图。恰恰是由一层真正的 $\mathsf{Row}_{m+1}$，才得到 (3) 的范例和 (5) 的全部高一层。
