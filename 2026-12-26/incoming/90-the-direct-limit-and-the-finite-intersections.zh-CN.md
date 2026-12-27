# 90　直接极限和全部有限支持交的初等性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里把[83](83-all-increasing-maps-act-on-the-stable-model.zh-CN.md) 的 W 识别为直接极限。无限宇宙版本参见 [Schlutzenberg，Reinhardt cardinals and iterates of V，引理 3.3、定义 3.11 与引理 3.13](https://arxiv.org/pdf/2002.01215#page=10)。本篇给出在封闭集合高度 d 上的有界论证，并由等值部分的计算补上[85 第三节](85-exact-finite-support-and-all-range-intersections.zh-CN.md) 此前留下的有限交。

## 一　有界良基性

仍只设 $q:V_d\prec V_d$ 非平凡，记 $q_i$ 为应用尾图。写

$$
       T_{i,j}=q_{j-1}\circ\cdots\circ q_i=q_i^{j-i}\quad(i\le j).
\tag{1}
$$

$i=j$ 时为恒等图。第二式由 83 式 (1) 逐步换位。按这些图将各层 $V_d$ 取通常直接极限，记代表为 $[i,x]$。每个阶段到极限都是初等映射。对存在量词从极限往回看时，把代表及所用见证搬到任意共同的较晚层即可。

给定 q 固定的充分大极限高度 $\Gamma<d$。所有尾图都固定它。在 $\omega\times\Gamma$ 上令

$$
      (j,\alpha)\lhd(i,\beta)\quad\Longleftrightarrow\quad
                          j>i,\ \alpha<T_{i,j}(\beta).
$$

这个关系良基。若有坏点，即属于某个无极小元的非空子集的点，取有坏点的某一层 i，令 $\beta$ 为该层最小的坏序数。坏性只用这一层以后的图序列。$q_i$ 把从第 i 项开始的限制图列送去掉首项的限制图列，所以第 $i+1$ 层的最小坏序数是 $q_i(\beta)$。逐步搬运，每个 $j>i$ 的最小坏序数就是 $T_{i,j}(\beta)$。这与 $(i,\beta)$ 有坏前驱矛盾。这里的定义和计算都在 $V_d$ 中，没有从坏性选择可数降链。

若极限中存在无极小元的非空子集，固定其中一个代表并在其秩上方取这样的 $\Gamma$。收集该子集中所有秩小于 $\Gamma$ 的代表的层号与秩。每个这样的代表都可在某个更晚层上找到秩更低的成员代表，仍属于所收集的范围。这就给出上面的矛盾。故极限良基。

将极限坍缩为传递模型 N，写 $e_i:V_d\to N$ 为各层映射。$e_i(x)$ 连同全部成员的传递闭包，可在上述 $\Gamma$ 足够大时仅用 $\omega\times V_\Gamma$ 的代表计算。因此实际坍缩的每个对象都在 $V_d$，且可在 $V_d$ 用 $x$ 及从第 i 项起的限制图列定义。因 $e_0$ 在序数上不减，N 的高度恰是 d。

## 二　极限的识别

由有界计算及初等性，

$$
                 q_i(e_i(x))=e_{i+1}(q_i(x))=e_i(x).
\tag{2}
$$

因为 N 传递，所以 $N\subseteq W$。同时有一张 $q_\omega:N\prec N$，在任一上述高度上由

$$
             q_\omega\restriction V_{e_i(\Gamma)}^N=
                           e_i(q_i\restriction V_\Gamma)
\tag{3}
$$

给出。相容性来自尾图关系，且 $q_\omega e_i=e_i q_i$。任意有限个参数可放进同一 $e_i$ 的值域验证初等性。其所有有界限制都在 N 中。

对任意最终稳定对象 x 令 $x^*=e_i(x)$，其中 i 取到 $q_i(x)=x$。由 (1) 此值与 i 的选取无关。星号保持并反映这些对象之间的真实成员关系。尤其在 N 上，星号有在 N 内的任意有界限制。理由如下。取 $y=e_i(x)$。由 (2)，

$$
                      y^*=e_i(e_i(x)).
$$

右边是把计算 $e_i(x)$ 的有界定义沿 $e_i$ 搬入 N。由 (3)，在 N 内它等于从 $q_\omega$ 出发作同一直接极限的第零层对 y 的取值。给定 N 中任意高的所需界，可取超过此界的 $e_0(\Gamma)$。在该界下由 (3) 的限制图在 N 内一次计算所需坍缩。因此整个所需的星号限制属于 N。这也说明计算不依赖表示 y 的层 i。

现在对 $x\in W$ 按秩归纳。设 x 的所有成员都已在 N 中，取 $\alpha=\operatorname{rank}(x)$。因 $x^*\in N$，

$$
                     x=\{y\in V_\alpha^N:y^*\in x^*\}\in N .
$$

右边使用刚才的星号限制。得到 $W=N$，且星号在 W 上正是由 (3) 再作一轮直接极限时的第零层映射。

## 三　等值部分恰是较早的像

对 $i<j$，在整个 $V_d$ 上有

$$
                       q_i(y)=q_j(y)
                         \ \Longleftrightarrow\
                              y\in\operatorname{ran}T_{i,j}.
\tag{4}
$$

一个方向由 (1) 及换位关系。反向在充分大的共同固定段内计算，因 $q_j=q_i(q_{j-1})$ 对限制图成立，$q_i(y)$ 属于 $q_i(q_{j-1})$ 的值域给出 $y=q_{j-1}(z)$。若 $j=i+1$ 已得所需结论。否则

$$
     q_j(q_i(z))=q_i(q_{j-1}(z))=q_i(y)=q_j(y),
$$

故 $q_i(z)=q_{j-1}(z)$，按差距归纳即可。

于是对每个 i 有

$$
            \boxed{\qquad W\cap\operatorname{Fix}(q_i)=e_i[V_d].\qquad}
\tag{5}
$$

从右往左为 (2)。若左边的对象写为 $e_j(y)$，可取 $j>i$。将该层的坍缩计算沿 $q_i$ 搬运，此时第 j 项起的限制图列同样左移一项，故

$$
       e_{j+1}(q_i(y))=q_i(e_j(y))=e_j(y)=e_{j+1}(q_j(y)).
$$

用 (4) 得 $y\in\operatorname{ran}T_{i,j}$ 即可。

## 四　任意多个值域的交

按 85 的记号，给定 $S\subseteq\omega$，写

$$
              X_S=\{x\in W:I(x)\subseteq S\}.
$$

若 S 无限，$X_S$ 是相应严格增枚举的初等值域，同构于 W。若 $S=m$ 为自然数初段，$I(x)\subseteq m$ 当且仅当所有 $q_j(x)$ 在 $j\ge m$ 时相同。因 x 最终固定，这等价于 $q_m(x)=x$。由 (5)，

$$
                           X_m=e_m[V_d]\prec W .
$$

对任意 m 元集 S，取任意将前 m 项送到 S 的严格增映射 g。由 85 的支持公式及值域判据，

$$
                           X_S=J_g[e_m[V_d]]\prec W .
$$

尤其是 $X_\varnothing=e_0[V_d]$。所以在 W 中，85 的值域交即使只剩有限个允许位置，甚至不剩任何位置，也仍是初等子结构，其坍缩是原来的 $V_d$。这里说的是 W 中的值域交，不把同一结论扩展到可能不外延的 E。
