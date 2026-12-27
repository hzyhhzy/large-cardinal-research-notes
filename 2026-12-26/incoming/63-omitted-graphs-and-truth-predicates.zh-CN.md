# 63　逐层遗漏的两种显式见证，整张外图和真值表

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇只假设 $\Lambda$ 封闭及 $j:V_\Lambda\prec V_\Lambda$ 非平凡，不需要低临界点图或比较秩。第一节的对角论证可单独使用。

## 一　整张图不能是自己输出的一个截面

设 $a<b$ 为无限极限，$P:\mathcal P(V_a)\to\mathcal P(V_b)$ 满足 $P(X)\cap V_a=X$，以及对每组有限给定的谓词

$$
                  (V_a,\in,\vec X)\prec(V_b,\in,P(\vec X)).
\tag{1}
$$

令

$$
 C_P=\{(X,y):X\subseteq V_a,\ y\in P(X)\}\subseteq V_b,\qquad
                          B_u=\{t:(u,t)\in B\}.
$$

则

$$
                     C_P\ne P(G)_u\quad(G\subseteq V_a,\ u\in V_b).
\tag{2}
$$

若有相等，按秩递归定义 $X\subseteq V_a$。它只含形为 $(z,\alpha)$ 的点，$\alpha$ 为序数，条件是

$$
             (z,\alpha)\in X
          \iff \bigl(z,(X\cap V_\alpha,(z,\alpha))\bigr)\notin G.
\tag{3}
$$

取通常的有序对编码，$\operatorname{rank}(z,\alpha)>\alpha$，故右侧只用到较早的判断。每个截段 $X\cap V_\alpha$ 都是 $V_a$ 中的一个集合，(3) 是带两个谓词的单个一阶要求。(1) 使同一条式子在 $V_b$ 中对 $P(X),P(G)$ 成立。取 $z=u,\alpha=a$，得到

$$
 \begin{split}
       (u,a)\in P(X)
          &\iff \bigl(u,(X,(u,a))\bigr)\notin P(G)\\
          &\iff (X,(u,a))\notin C_P
           \iff (u,a)\notin P(X),
 \end{split}
$$

矛盾。其实只需转移这一条递归恒等式。无需断言 $V_{a+1}$ 和 $V_{b+1}$ 之间的全初等性。

## 二　临界列上每一层都有同一个截面刻画

沿用 [61](61-fixed-extensions-without-the-second-map.zh-CN.md) 的 $d_n=j^n(d)$、$\delta=\sup_n d_n$、$P(X)=\bigcup_k j^k(X)$。现在记

$$
          P_n=j^n(P),\qquad S_n=\operatorname{ran}P_n,\qquad
          C_n=C_{P_n},\qquad S_\infty=\bigcup_n S_n.
$$

$P_n$ 的源是 $\mathcal P(V_{d_n})$，目标仍是 $\mathcal P(V_\delta)$。取应用尾图 $j_n$ 在 $V_\Lambda$ 上的完整版本。即对每个 j 固定的充分大极限 $\Gamma<\Lambda$，令

$$
                    j_n|V_\Gamma=j^n(j|V_\Gamma).
$$

各限制相容。可取无界多的 $\Gamma$ 还满足 $V_\Gamma\prec V_\Lambda$。确实对各公式和各个有界秩的参数取存在见证的最小秩界，依 $\Lambda$ 封闭同时越过这些界，再交替越过 j 像，迭代到可数上确界。故 $j_n:V_\Lambda\prec V_\Lambda$，其临界点为 $d_n$。

由 61 第一节或沿 $j^n$ 搬运该节的有界段计算，有

$$
 \begin{split}
       S_n&=\{Y\subseteq V_\delta:j_n(Y)=Y\},\\
       Y\in S_n&\quad\Longrightarrow\quad Y=P_n(Y\cap V_{d_n}),\\
       j_n(S_n)&=S_{n+1},\qquad S_n\subseteq S_{n+1}.
 \end{split}
\tag{4}
$$

每个 $P_n$ 都满足 (1) 的相应版本。对任意 $A\subseteq V_\Lambda$ 写

$$
        \mathcal D(A)=V_{\delta+1}\cap
            \operatorname{dcl}^{V_\Lambda}(A\cup V_\delta).
$$

这里 $V_\delta$ 中的任意元素都可作个体参数。置

$$
           D_n=\mathcal D(\operatorname{Fix}j_n).
$$

则

$$
               D_n=\mathcal D(S_n)=\{B_u:B\in S_n,\ u\in V_\delta\}.
\tag{5}
$$

给定以 $z\in\operatorname{Fix}j_n$ 和 $u\in V_\delta$ 为参数的唯一定义，把 u 改成变量，在 $V_\Lambda$ 中收集各处唯一所得子集的成员关系，无唯一值时填空。所得 $B\subseteq V_\delta$ 只用 $\delta,z$ 定义，故 $B\in S_n$。反向用截面运算即可。即使原定义用任意高的 j 尾图不动元也如此。

## 三　每一层中间都有两次严格扩张

有

$$
          \boxed{\qquad
             D_n\ \subsetneq\ \mathcal D(\{C_n\})\
                    \subsetneq\ D_{n+1}.
                       \qquad}
\tag{6}
$$

第一包含来自 $S_n$ 的每个成员都是 $C_n$ 的截面，下标在 $V_{d_n+1}\subseteq V_\delta$。由 (2) 和 (5)，$C_n\notin D_n$。而 $C_n\in S_{n+1}$，因为 $j_{n+1}$ 逐点固定 $V_{d_n+1}$，所有 $P_n(X)$ 属于 $S_n\subseteq S_{n+1}$，所以它固定作为函数的 $P_n$ 及其关系码 $C_n$。这给出第二包含。

第二个严格性有另一种直接见证。对任一 $z\in V_\Lambda$ 在外部作

$$
     T_z=\{(\ulcorner\varphi\urcorner,\vec x):
       \vec x\in V_\delta^{<\omega},\quad
            V_\Lambda\models\varphi(z,\vec x)\}\subseteq V_\delta .
$$

若 $j_{n+1}(z)=z$，则 $T_z\in S_{n+1}$。这是因为每个固定公式的真值截面都能在 $V_\Lambda$ 中由 $z,\delta$ 定义，故各截面被固定。外部收集的整张表秩低于 $\Lambda$，且公式码全被固定，故整张表被固定。这里没有在 $V_\Lambda$ 中用其自身的整张真值表作定义。

同时 $T_z\notin\mathcal D(\{z\})$。否则有一张由 $z,u$ 定义的真值表，其中 $u\in V_\delta$ 可打包全部额外参数。将这个定义代回真值判断，再用对角句对自己的公式码和参数 u 取否定，立即矛盾。具体地，若 $\psi(z,u,i,x)$ 对公式 i 和一个自由参数 x 给出真值，取公式 $\theta(z,x)$ 满足

$$
                 \theta(z,x)\iff
                          \neg\psi(z,x,\ulcorner\theta\urcorner,x),
$$

在 $x=u$ 处即得矛盾。复合参数与公式码可用固定的通常语法编码。取 $z=C_n$ 就给出 (6) 后一严格性的显式见证。

## 四　整个并集

由 (5)，$S_n\subseteq D_n$。反向，若 $Y=B_u$，取 $m\ge n$ 使 $u\in V_{d_m}$，由 $B\in S_m$ 知 $Y\in S_m$。所以

$$
               S_\infty=\bigcup_n D_n
                       =\bigcup_n\mathcal D(\{C_n\}).
\tag{7}
$$

$S_\infty$ 作为集合被 j 固定。每个 $S_n$ 本身也可用其关系码 $C_n$ 和下标域从 $V_\delta$ 中的个体参数定义。但 (6) 给出，不能用任一固定层的全部不动参数和低秩个体参数，逐个定义出下一层全部成员。

更一般地，若 $z\in V_\Lambda$ 被某张 $j_n$ 固定，则连 $T_z$ 都在 $S_\infty$ 内又不在 $\mathcal D(\{z\})$ 内。因此 $S_\infty$ 不能由一个这样的 z 定义一张从 $V_\delta$ 到它的满射。外部当然有一张满射，用给定的整列 $P_n$ 及每步的低秩输入即可。这一区别发生在可用参数的范围上。
