# 106　低参数的绝对计算域、同目标一致性和逐层存在的 club 测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

保留[105](105-the-canonical-union-and-its-ordinal-height.zh-CN.md) 的 $\Omega,\mathcal H$。本篇不使用分歧对，只需固定 a 且临界点在 a 中无界的 $V_d$ 自图。令

$$
              \mathcal B=\mathcal H\cap\mathcal P(a),\qquad
              U_*=\operatorname{Club}^V(a)\cap\mathcal B.
$$

## 一　绝对计算的范围

对秩小于 $\Omega$ 的 x，以下等价。

1. $x\in\bigcup_{\beta<a}L(V_\beta)$。
2. 有 $\beta<a$，使任一高度 d、含 $V_\beta$ 的传递 ZF 模型都含 x。
3. 对任意充分高的下界，存在临界点超过此界且固定 a 的 q，使 $x\in V_{\bar a(q)}^{N(q)}$。

第一条到第二条用[104](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md) 的绝对性，或者直接在每个这样的模型中重作 $L(V_\beta)$ 的层次。第二条到第三条取临界点足够高的 q，同时要求 $\bar a(q)$ 超过 x 的秩，可用 105 式 (2) 达到。最后一步即 105 的并公式。由 104 的有限低码，实际还有更具体的描述。任一这样的 x 都是用某个 $V_\beta$ 中的一张有限下标转移表、有限个其他低参数以及序数 a 所作的绝对坍缩的一个指定值。含这些参数和 a 的任意传递 ZF 模型都会算出实际的 x。

对 $\mathcal H\cap V_{a+1}$ 还有只有一层余量的结果。若 $p,p':V_{a+1}\prec V_{b+1}$ 具有相同临界点 a 和相同目标，则

$$
             p\restriction(\mathcal H\cap V_{a+1})
                   =p'\restriction(\mathcal H\cap V_{a+1}).
\tag{1}
$$

对每个 X 先取 q 使 $X\in V_{a+1}^{N(q)}$。由[102 第二节](102-all-outgoing-maps-agree-on-the-terminal-rank.zh-CN.md)，X 的低表和标签均在 $V_a$ 中，两图都固定。它们在目标处使用同一张表和同一个新长度 b，而坍缩唯一，所以两值相同。这段证明不要求 $b<d$，该界只在还要把目标结构认成原迭代的一层时才用。

## 二　整个布尔代数上的 club 判定

对任一所用 q，临界列 $(c_\xi:\xi<a)$ 在外部连续递增共尾于 a。由[96](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 的有限表示，若 $Y\in\mathcal P^{N(q)}(a)$，便有

$$
               Y\text{ 含有此列的一个尾段}
                    \quad\Longleftrightarrow\quad a\in q_a(Y).
\tag{2}
$$

具体地，在 Y 的有限下标之后插入一个新位置，用它代表 $c_\xi$。将这个位置改放到 a，得到 $q_a(Y)$ 和 a 的同一比较。这只用一个位置，和[97](97-two-external-club-filters-inside-one-model.zh-CN.md) 的低投影相同。因而 Y 或其补集包含该列的一个尾段。由于 a 外部正则，(2) 又等价于 Y 包含外部 club。

由 105 第三节，$\mathcal B$ 是布尔代数，对任何外部低秩下标的并交封闭。$U_*$ 在此代数上是超滤。它对这些下标的交封闭，因为任意低秩下标族都能放入同一 $N(q)$，再在其中对 $q_a$ 的临界点测度用完备性。若退缩函数的图属于 $\mathcal H$，则在 $U_*$ 下几乎处处为常值，亦用同一模型。同时可在一个模型内检验任意给定的低秩下标函数族。

## 三　每个低层所需的测度在另一个低层中已有

对每个 $\beta<a$，令

$$
            U_\beta=\operatorname{Club}^V(a)\cap L(V_\beta).
$$

则存在 $\gamma<a$ 使

$$
                               U_\beta\in L(V_\gamma).
\tag{3}
$$

取 $\operatorname{crit}(q)>\beta$。在 $N(q)$ 中，(2) 的右边定义了一张实际的正规测度，因为 $q_a$ 的有界图在该模型中。将其限制到 $L(V_\beta)$ 所见的 a 的子集，所得即为 $U_\beta$，这里用 104 式 (3) 核对外部范围。于是 $U_\beta\in N(q)$，其秩低于 $\bar a(q)$。再用 105 的并公式即得 (3)。

然而 $U_*\notin\mathcal H$。否则在某个 $N(q)$ 中已有 $U_*$。任意 $Y\in\mathcal B$ 满足 Y 或其补集在 $U_*$，所以所有这些 Y 都在 $N(q)$ 中。但外部 q 的前 $\omega$ 个临界点组成的集合是 a 的有界子集，属于 $\mathcal B$，其在 $\delta(q)$ 共尾，故不在 $N(q)$。矛盾。

同一论证表明 $\mathcal B$ 不能作为一个集合属于 $\mathcal H$。这些结论给出逐层存在与共同域的确切差别，没有声称 $L(V_\beta)$ 自己已含本层的 club 测度。
