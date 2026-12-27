# 73　首式加平稳性，向下反射所有单调 $\Pi^1_2$ 算子的最大不动点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇用 [07](../stronger-ranks/07-stationary-equations.md) 的第一式，证明一条比单个存在类见证更强的反射结论。论证参考 [08 第四节](../stronger-ranks/08-direct-limit.md) 的正确性计算。这里不要求第二式，并把共同临界点本身加入要比较的高度。关键额外步骤是用一张预良序记录可能很长的全部失败阶段。

## 一　两个方向的类正确性

设 $\Lambda$ 封闭，K 是 $V_\Lambda$ 上临界点同为 d 的初等自图族，首跳集 S 平稳，并有

$$
   i(d)<j(d) \quad\Longrightarrow\quad i(j(X))=j(X)
                               \qquad(X\subseteq V_d).
\tag{1}
$$

两个高度 $d,i(d)$ 都封闭。对 $X\subseteq V_d$，定义

$$
               \pi(X)=\bigcup_{j\in K}j(X).
$$

在每个 $b=i(d)$ 处有 $\pi(X)\cap V_b=i(X)$。事实上对 $j>i$，将 $j(X)\cap V_d=X$ 沿 i 搬运，用 (1) 即得 $j(X)\cap V_b=i(X)$。同首跳的两张图可取共同的更晚成员作比较。

以 $\mathfrak V_a$ 表示两类结构，第一类是 $V_a$ 的集合，第二类是 $V_a$ 的全部子集。允许有限多个类参数，集合参数不写出。则

$$
  \mathfrak V_d\models\exists Y\,\varphi(Y,X)
       \quad\Longleftrightarrow\quad
  \mathfrak V_\Lambda\models\exists Y\,\varphi(Y,\pi(X)),
\tag{2}
$$

其中 $\varphi$ 只量化第一类。集合参数来自 $V_d$，在右侧仍用原参数。多类参数可用标签合并。

对正向，给定低处 Y，比较各首跳 b 处的结构 $(V_b,\in,i(X),i(Y))$。从 d 到 b 由 i 给出初等包含。从 $b=i(d)$ 到 $c=j(d)>b$，用 $r=i\cdot j$ 给出初等包含。确实

$$
          r(i(X))=i(j(X))=j(X),\qquad r(i(Y))=j(Y),
$$

而 r 的临界点是 b。取链并即可。反向取高处的实际见证，在全部这几个谓词下，对检验 $\varphi$ 所需的有限多个公式作反射。所得 club 遇到 S，在该 b 处将见证截到 $V_b$ 即可。反射的 club 可由所有参数元组对应的最小见证秩界得到，$\Lambda$ 封闭保证有界，不需逐个选取见证。再沿 i 拉回这个存在断言。由否定也有 $\Pi^1_1$ 的双向正确性。

固定 $i\in K$ 及 $b=i(d)$，对 $Z\subseteq V_b$ 令

$$
                    \pi_i(Z)=\bigcup_{j>i}(i\cdot j)(Z).
$$

族 $\{i\cdot j:j>i\}$ 在 b 处仍满足 (1)，首跳为 S 的整个晚段。前者是把 (1) 带着对 $V_d$ 子集的全称量词沿 i 搬运，后者来自 $i(j(d))=j(d)$。涉及应用的有界等式可在任意大的共同固定段上验证，见 07。于是 (2) 也对 $b,\pi_i$ 成立，并有

$$
                         \pi_i(i(X))=\pi(X).
\tag{3}
$$

这里没有使用不同中间点之间的一般三角合成式。

## 二　可以逐点升高的失败证明

设低处有

$$
    \mathfrak V_d\models
       (\forall x\in V_d)\ \exists B\ \forall Z\ \psi(x,X,B,Z),
\tag{4}
$$

其中 $\psi$ 只量化集合，B、Z 为类。那么高处有相同断言，以 $\pi(X)$ 代 X，所有 $x\in V_\Lambda$ 都允许。

固定高处 x，取 $b=i(d)$ 足够大使 $x\in V_b$。由 i 的初等性，(4) 在 b 处对 $i(X)$ 成立，尤其在这个 x 处可取一个 B。沿 $\pi_i$ 使用 (2) 的 $\Pi^1_1$ 方向和 (3)，得到高处见证 $\pi_i(B)$。这里 x 无需在 i 的值域内。也不必有一张表给每个 x 同时指定 B。若 (4) 的全称范围限定为某个已给的类，方法完全一样。

## 三　最大不动点的下行定理

给定固定定义的算子

$$
      x\in\Phi_a(P,X)
          \quad\Longleftrightarrow\quad
          \mathfrak V_a\models \forall B\ \exists Z\
                                   \varphi(x,P,X,B,Z),
\tag{5}
$$

$\varphi$ 只量化第一类，P 为 $V_a$ 的子集。允许任意有限多个同类参数 X 和低处集合参数。假设在所比较的两端，算子关于 P 都单调。记 $G_a(X)$ 为使 $P\subseteq\Phi_a(P,X)$ 的最大 P，也就是最大不动点。

**定理。**

$$
                         G_\Lambda(\pi(X))\subseteq\pi(G_d(X)).
\tag{6}
$$

特别地，每个 $x\in V_d$ 若在高处能一直保留，便在低处也能一直保留。这同时允许高处的证据使用任意外部类，且断言覆盖全部满足 (5) 的单调算子。

**证明。** 在低处令 $P^0=V_d$，$P^{\xi+1}=P^\xi\cap\Phi_d(P^\xi,X)$，极限取交。单调性保证其最终值为 $G_d(X)$。阶段可能高于 d，仍会停止，因为始终不停止会给出从任意序数到 $\mathcal P(V_d)$ 的单射。

记 $L=V_d\setminus G_d(X)$。在 L 上写 $x\preceq y$，若 x 首次被删的阶段不晚于 y 的。这个预良序和 L 均可编码为 $V_d$ 的子集。对 $x\in L$ 置

$$
                H_x=\{y\in V_d:y\notin L\ \text{或}\ x\preceq y\}.
$$

若 x 是从 $P^\xi$ 到 $P^{\xi+1}$ 时被删，则 $H_x=P^\xi$，故

$$
                x\notin\Phi_d(H_x,X)\qquad(x\in L).
\tag{7}
$$

不需要把阶段序数本身放入低处结构。

将 $L,\preceq,X$ 一起沿 $\pi$ 抬起。高处的预良序仍良基，因为“每个非空子类有极小元”是 $\Pi^1_1$，可用 (2)。直接用这种表述避免从非良基偷取一个可数下降列。又 (7) 对每个 x 的形式正好是 $\exists B\,\forall Z$ 后接第一类公式，其中 $H_x$ 按定义代入。由第二节，(7) 对 $\pi(L)$ 的所有元素都是真的。

若 $P\subseteq\Phi_\Lambda(P,\pi(X))$ 与 $\pi(L)$ 有交，取交中按该预良序最早的一项 x。那么 $P\subseteq H_x$，这里 $H_x$ 已按高处的参数重算。单调性给出

$$
            x\in\Phi_\Lambda(P,\pi(X))
                         \subseteq\Phi_\Lambda(H_x,\pi(X)),
$$

与刚抬起的 (7) 冲突。故所有这样的 P 都在 $\pi(G_d(X))$ 中，得到 (6)。

## 四　界线

定理是向下反射。低处 P 满足 (5) 并不意味着抬起后的 $\pi(P)$ 已对高处所有外部类通过检验。特别是把 (5) 中的见证 Z 换成一张先验给定、必须通过所有 B 的同一张类，不能继续按第二节搬运失败断言。下一篇将用这个量词边界计算对平稳两式族的下界。
