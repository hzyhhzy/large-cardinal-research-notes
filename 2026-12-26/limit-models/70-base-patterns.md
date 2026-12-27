# 原始底集上哪些有限型和无限型可实现

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [65](65-noncrossing-partitions.md) 的非交叉分划及 [67](67-height-reductions.md) 至 [69](69-height-constructions.md) 的层级公式。这里的对象是 $x\in X=V_{\lambda+1}$，检验取 $x\in E_i^s[X]$。只谈分划，不给底集元素另行赋予序数上的优先次序。

令 $F=\{i:x\notin J_i[X]\}$。由 65，全部检验恰由 $F$ 和它的某个非交叉分划给定，每块有限。用 $B_0$ 表示块最大元的集合，$e(i)$ 表示 $i$ 所在块的最大元。沿用 67 的分隔点一词，即某个 $t\in F$ 是单点块，并且不存在 $i<t\le e(i)$。

**定理。** 对给定 $F\subseteq\omega$ 及其有限块的非交叉分划，有以下完整判定。

* $F$ 有限时，可实现当且仅当

$$
      |\{i\in F:i<b\le e(i)\}|
                         \le|\{c\in B_0:c>b\}|\quad(b\in B_0).
                                                                    \tag{1}
$$

  因而所有可实现的有限型都已经能用 $\lambda$ 以下的单个序数实现。
* $F$ 无限时，可实现当且仅当分隔点有无穷多个。所有可实现的无限型都能用一列小于 $\lambda$ 的序数编码实现。

例如把自然数分成连续的二元块，得到的全局型不能在 $X$ 实现，虽然每个有限窗口均由 65 §5 在 $\lambda$ 以下实现。

## 1　有限型的秩界

$F$ 有限时，充分晚的 $J_i(x)$ 两两相同，故都等于 $x$。事实上任意固定秩的初段最终不变。又 $x$ 的传递闭包中其余各元素因秩小于 $\lambda$ 而最终固定。故由遗传最终稳定刻画，$x\in G\cap X\subseteq X_*$。见 [迭代 13](../iterations/13-stationary-truth-reflection.md) 引用的 [Schlutzenberg 第 6 节](https://arxiv.org/pdf/2006.01077#page=34)。下文只需 $x\in X_*$ 这一点。

一般给 $u\in X_*$，设 $\operatorname{rank}u\le\lambda_n$。仍用其在原始 $H$ 上的值域检验。各项保持 $X_*$，有原像时该原像也在 $X_*$，因为原像属于被保持的集合是初等检验。其支撑由 60 有限。写

$$
               a_b=|\{i\in F:i<b\le e(i)\}|,\qquad
               q_b=|\{c\in B_0:c>b\}|.
$$

则

$$
                            a_b\le n+q_b\qquad(b\in F).            \tag{2}
$$

先说明这里可以照用 65–67 中只涉及值域的规则。对 $u=I_s(z)$，检验 $E_i^t$（$i<t\le s$）可沿 $I_s$ 双向搬运，因为

$$
                   E_i^t I_s=I_{s+1}E_i^t,\qquad
                       J_t I_s=I_{s+1}J_t,
$$

且两者的等化子就是被检验的值域。故对 $s>\max F$ 用 $I_s$ 原像即可从 $X$ 的有限前缀算出这里的分划，$u\in I_s[X]$ 用 60。较高位置的检验由同样原理及 60 的末位、空位结论给出。这样不需假设 $X_*\subseteq X$。

对 $(|F|,n)$ 归纳证 (2)。只需证块最大元的断言，因为 $b<e(b)$ 时 $a_{e(b)}\ge a_b+1$，而 $q_{e(b)}\le q_b$。非空时令 $j=\max F,\ D=\{i<j:e(i)=j\}$，写 $d=|D|,\ u=g_D(w)$。若 $d>n$，令 $i=\max D$，则 $g_D(\kappa_i)=\lambda_{d-1}\ge\lambda_n$，故 $\operatorname{rank}w\le\kappa_i$。于是 $J_j$ 固定 $w$ 且与 $g_D$ 交换，故固定 $u$，矛盾。因此 $d\le n$，即得 $j$ 所需的界。

若 $d>0$，则 $\operatorname{rank}w\le\lambda_{n-d}$。由 67 §2 的证明，$F\setminus D$ 上的活动性保留，且 $i<e(i)<j$ 的边全部保留，$w$ 的支撑包含在 $F$ 中。故对 $b\in B_0\setminus\{j\}$，用撇号记 $w$ 的数据，有

$$
             a'_b\ge a_b-|D\cap b|,\qquad
             q'_b\le q_b+|D\setminus b|.
$$

归纳即得 (2)。若 $d=0$，对 $v_j(u)$ 用归纳。其秩至多 $\lambda_{n+1}$，分划恰删掉单点 $j$。其余 $a_b$ 不变，$q_b$ 减一，仍得 (2)。

对 $x\in G\cap X$ 取 $n=0$，得到 (1) 的必要性。充分性是 67 式 (2)，其证明见 69。

## 2　一个活动位置后面必须有分隔点

以下直接取任意 $x\in X$。更一般地，仅给定一族它通过的检验 $\mathcal T$，令

$$
                    U=\bigcup_{(a,s)\in\mathcal T}[a,s).
$$

则

$$
           i\in F\quad\Longrightarrow\quad
                        \exists t\ge i\quad t\notin U.             \tag{3}
$$

若 $i\notin U$ 即可。设 $i\in U$，因 $J_i(x)\ne J_{i+1}(x)$，可令

$$
            \alpha=\min\{\operatorname{rank}z:
                           z\in J_i(x)\mathbin{\triangle}J_{i+1}(x)\}
                      <\lambda.
$$

有 $\alpha\ge\kappa_i$。对任一 $(a,s)\in\mathcal T$ 写 $x=E_a^s(y)$，分三种情形。

* 若 $a>i$，则 $J_i\cdot E_a^s=J_{i+1}\cdot E_a^s=E_{a+1}^{s+1}$。因此两个被比较的集合有这个公共外因子。最小差异秩 $\alpha$ 也在其值域内，由初等性。因此

$$
                       \alpha\notin[\kappa_{a+1},\kappa_{s+1}).
$$

* 若 $a<i<s$，则共同外因子为 $E_a^{s+1}$，同理 $\alpha\notin[\kappa_a,\kappa_{s+1})$，故 $\alpha\ge\kappa_{s+1}$。
* 若 $a=i$，必有 $s>i+1$。令 $y_0=y\cap V_{\kappa_i}$。由于 $E_i^s(\kappa_i)=\kappa_s$ 且

$$
                 E_i^s\circ J_{i+1}^{\circ(s-i-1)}
                                          =J_i^{\circ(s-i)},
$$

  而 $J_{i+1}$ 固定 $y_0$，故 $x\cap V_{\kappa_s}=J_i^{\circ(s-i)}(y_0)$。$J_i,J_{i+1}$ 在这个截段上相等，并都把 $\kappa_s$ 送到 $\kappa_{s+1}$。所以仍有 $\alpha\ge\kappa_{s+1}$。

前两种情形的应用公式由 63 §3 的逐项跳号计算，所用的空缺区间来自 $E_a^s$ 的临界点 $\kappa_a$ 被送到 $\kappa_s$。

因有一个区间包含 $i$，可写 $\kappa_{t+1}\le\alpha<\kappa_{t+2}$，其中 $t\ge i$。若 $a\le t<s$，则以上三种情形中总有一种排除这一取值。故 $t\notin U$，证得 (3)。

取全部正检验作 $\mathcal T$。这时 $t\notin U$ 等价于 $t$ 为分隔点。由 65 式 (5)，每个不活动位置在其自身的 $J_t$ 检验区间内，每个被非单点块覆盖的位置在相应的 $[a,e(a)+1)$ 内。反过来，正检验区间若含活动位置，最大活动位置必须是该检验给出的块最大元，区间中每个活动位置均被该块覆盖。故 $F$ 无限时分隔点无界。

## 3　无限型的实现

给定有无限多个分隔点的型。对每个 $m$，取一个大于 $m$ 的分隔点 $t$，保留 $t$ 及以前的所有块，再从更晚的分隔点中任选足够多个单点块，使有限型满足 (1)。例如取此前所有活动点的个数那么多个即可。按第 1 节，在 $\lambda$ 下取一个实现 $\eta_m$。

每个这样的有限型都通过全局型的所有正检验。对 $t$ 及以前的各块原样保留，对更晚的每个非单点块，其覆盖区间内没有任何被选取的分隔点。故 65 式 (8) 的所有要求均满足。反过来，任一全局负检验在充分晚的有限型上都为负，因为其整个区间已经完整保留。

把 $(\eta_m:m<\omega)$ 按序数有序对图编码为 $x\subseteq V_\lambda$。对每个 $E_i^s$，列的值域检验等价于逐项检验。一向由各坐标投影，另一向若每项均有原像，取各自的唯一原像列即可，因 $E_i^s$ 固定 $\omega$ 每个成员。故 $x$ 恰实现全局型。

由 (3) 还得到，若一族真检验的区间覆盖全部自然数，则在 $X$ 上其共同值域恰是 $I_0[X]\cap X$。因为 $F$ 为空时第 1 节及 60 给出这一包含，反向由全部有限项固定 $I_0[X]$ 中每个成员。
