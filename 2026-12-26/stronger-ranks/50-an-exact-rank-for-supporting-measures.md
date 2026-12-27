# 50　支撑测度的内部比较与精确秩

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇先在 ZF 中证明一般定理。最后才假定 [10](10-outer-measure.md)。比较只使用 [19](19-separating-the-support-from-the-outer-map.md) 中的共同支撑测度和两项检验。主要结论是秩可由同一张低处序数表取商计算。

## 一　比较关系

固定 $Y\subseteq d$，对 $\alpha\le d$ 令 $\mathcal A_\alpha(Y)$ 为下列 $C$ 的全体。

* $\alpha$ 封闭，$P(\alpha,C),Q(\alpha,C)$ 成立。
* $Y\cap\alpha\in C$，且 ${}^\alpha\alpha/C$ 是良序。

在 $\alpha<d$ 处只需知道 $Y\cap\alpha$。不再加别的测试。若 $\alpha$ 不封闭，族为空。以下省略函数中的参数 $Y$。

在 $\mathcal A_\alpha$ 上定义 $B\triangleleft C$，当且仅当有 $w=(w_\xi:\xi<\alpha)$，在 $C$ 几乎处处 $w_\xi\in\mathcal A_\xi$，且

$$
             Z\in B\quad\Longleftrightarrow\quad
                 \{\xi:Z\cap\xi\in w_\xi\}\in C
                          \qquad (Z\subseteq\alpha).       \tag{1}
$$

空位置填空集。以下有三条基本性质。

1. **求和封闭。** 只要 $C\in\mathcal A_\alpha$，且 $w$ 几乎处处合格，(1) 给出的 $B$ 就在 $\mathcal A_\alpha$ 中。由 [49](49-pulling-back-predicates-along-a-measure.md) 第一节，带超滤谓词的真值在两边一致。按该篇第二节作编码，得到 $P,Q$ 及正规、完备性。$Y\cap\alpha\in B$ 直接从 (1) 得到。函数商良序用该篇第三节的比较，因为本处已知几乎处处局部函数商良序，逐点取局部序号即可。这里不需要 $w$ 是由一张图得出的。
2. **模 $C$ 唯一。** 两个表示若在一个 $C$ 大集上给出不同超滤，在每个这样的位置考虑前者大而后者小的全部 $\xi$ 的子集。$Q$ 的关系表条款给一个统一的截段代表，和 (1) 矛盾。代表可限制到序数。
3. **前驱比较。** 若 $B,B'$ 都是 $C$ 的前驱，对应表为 $w,w'$，则

$$
           B\triangleleft B'
              \quad\Longleftrightarrow\quad
            w_\xi\triangleleft w'_\xi
                      \quad\text{在 }C\text{ 几乎处处}.   \tag{2}
$$

从左向右取 $B$ 经 $B'$ 的表 $u$。完整性条件 $u_\nu\in\mathcal A_\nu$ 在 $B'$ 下大，故 $u\restriction\xi$ 在 $w'_\xi$ 下几乎处处合格，对 $C$ 几乎所有 $\xi$ 成立。将它经 $w'_\xi$ 求和得到 $v_\xi$。两次代入 (1) 得 $v$ 给出 $B$ 经 $C$ 的表示。这也证明了传递性。由唯一性 $v=w$ 模 $C$。反向在各 $\xi$ 处取所有可能的局部表示表，每张都能用 $V_\xi$ 的子集编码，因为第 $\nu<\xi$ 项属于 $V_\xi$。用 $C$ 的关系表条款得到单个 $u$，在几乎所有 $\xi$ 处其限制给出所需的局部表。为使限制逐项正确，用标签将 $(\nu,u_\nu)$ 当作编码元素，并对越出 $V_{\nu+3}$ 的值和无效位置统一填空。各处的有效性及任意 $Z$ 上的等式由 (1) 依次代回，得 $B\triangleleft B'$。

## 二　良基性和一个局部选择事实

对 $\alpha$ 归纳。记低处已得的秩为 $r_\xi$，高度为 $k_\xi=\sup\{r_\xi(B)+1:B\in\mathcal A_\xi\}$。在 $\mathcal A_\alpha$ 非空时，对每个 $\xi<\alpha$ 都有 $k_\xi<\alpha$。这是因为 $\alpha$ 封闭，低处族及关系在 $V_\alpha$ 中，良基递归及秩也在其中。

对固定 $C\in\mathcal A_\alpha$ 的每个前驱 $B$，用其唯一的表模 $C$ 定义

$$
                          [\xi\mapsto r_\xi(w_\xi)]_C .   \tag{3}
$$

无效点填零，方括号表示从零开始的序位。由 (2) 这是严格保序的序数值。若有非空子族，先在其中取任一 $C$。若它还有该子族内的前驱，就在这些前驱中取 (3) 最小者，由传递性它是该子族的极小元。关系良基，故 $r_\alpha,k_\alpha$ 定义完成。

现在固定 $C\in\mathcal A_\alpha$。由 $P(\alpha,C)$ 选一族 [07](07-stationary-equations.md) 的图，跳点集 $S\in C$。对足够晚的 $\xi\in S$，有以 $\xi$ 为临界点、目标无界于 $\alpha$ 的长图，即 07 的换临界点族的有界限制。还有较早的一张图固定 $\xi$，临界点小于 $\xi$。所以在这样的 $\xi$，每个 $\xi$ 完备超滤都可由其在[旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 中的秩和一项 $\xi$ 的子集唯一指定。这是[旧稿 24 第二节](../../2026-12-25/obstructions/24-first-gap.zh-CN.md)的同层隔离论证，秩按高度 $\xi$ 的函数商计算。所有运算都在 $V_\alpha$ 内有足够余量，不要求在各点选定实现图。

因此，设对 $C$ 几乎所有 $\xi$，给出任意非空的 $\mathcal D_\xi\subseteq\mathcal A_\xi$。可以在 $C$ 几乎处处选出一个 $w_\xi\in\mathcal D_\xi$，同时得到一张表。具体地，先取 $\mathcal D_\xi$ 中可达的最小旧秩，再令 $T_\xi$ 为在该层可唯一指定一张合格超滤的所有隔离集。对 $T_\xi\subseteq V_{\xi+1}$ 使用 $C$ 的关系表条款，取一项统一的截段代表，再以唯一性恢复所需表。没有选择每个 $\xi$ 上的良序或实现图。

## 三　精确计算

对 $C\in\mathcal A_\alpha$ 及任一前驱 $B$ 有

$$
 \boxed{\qquad
          r_\alpha(B)=[\xi\mapsto r_\xi(w_\xi)]_C,\qquad
          r_\alpha(C)=[\xi\mapsto k_\xi]_C .
       \qquad}                                             \tag{4}
$$

为证第一式，若某函数 $f$ 模 $C$ 严格小于 (3) 所用的函数，则几乎处处 $w_\xi$ 有秩恰为 $f(\xi)$ 的前驱。这里用到传递良基关系中一个点以下的秩值恰好铺满其秩。否则在所有秩至少为目标序数的前驱中取秩最小者，它的秩只能等于目标。对局部这样的前驱用第二节的选择事实，得到一张表 $v$。经 $C$ 求和，按 (2) 得到 $B$ 的一个前驱，其 (3) 值为 $[f]_C$。故 (3) 在每一处前驱上都恰好铺满低处的每一个值，由秩递归得到第一式。

对第二式，同样令 $f$ 在模 $C$ 意义下严格小于 $\xi\mapsto k_\xi$。第二节给一张表，几乎处处从 $\mathcal A_\xi$ 中取秩为 $f(\xi)$ 的成员。求和后 (3) 正是 $[f]_C$，反向的严格上界显然。证毕。

特别地，若 $o(C)=\operatorname{otp}({}^\alpha\alpha/C)$，则

$$
                      r_\alpha(C)<o(C).
$$

这个不等式未要求 $C$ 是任何外图直接导出的测度。

## 四　移动定理

若 $q$ 是某个足够高的初等自图，固定 $\alpha$ 和 $Y\cap\alpha$，并且 $C\in\mathcal A_\alpha$，则

$$
                  q(C)\ne C\quad\Longrightarrow\quad
                     C\triangleleft q(C).
$$

事实上令 $t=q\restriction V_\alpha$。若 $q(C)$ 含 $F_t$，由每个 $Z\subseteq\alpha$ 与 $q(Z)$ 在 $F_t$ 上一致，可得 $C=q(C)$。故在不相等时，$q(C)$ 集中于移动点。在各移动点 $\xi$ 取

$$
                       w_\xi=\{Z\subseteq\xi:\xi\in t(Z)\}.
$$

由 [49 第二节](49-pulling-back-predicates-along-a-measure.md)，$w$ 经 $q(C)$ 的和为 $C$，并且 $P,Q$ 在几乎处处的 $w_\xi$ 上成立。由 (1) 有 $Y\cap\xi\in w_\xi$ 几乎处处。局部函数商由在 $\xi$ 求值保序嵌入 $t(\xi)$。所以这正是一份合格表示。

因而在 $\alpha=d$ 满足 10 时，每个 $r_d$ 层也有同层隔离。证明沿用旧稿 24 第二节，取高处图时先要求保持 $Y$，由 [24](24-finite-ordinal-parameters.md) 可行。尾图固定给定的秩值后，由移动定理逐点固定这一层。于是层宽小于 $d$，再用外图的小收集给出隔离集。

## 五　秩高恰好识别高秩理想

最后设 $10(d)$，取 [28](28-bounded-sequences.md) 的 $W'$、$K=K_d$ 与原秩表 $R$。令

$$
         I=\{Y\subseteq d:
             \sup\{R(C)+1:C\in\mathcal A_d(Y)\}<K\}.
$$

此时全部 $d$ 完备超滤的函数商良序，故这里与 [47](47-splitting-the-rank-ideal.md) 对 $P,Q$ 族给出的 $I$ 相同。又各个低处比较表、在 $d$ 上的关系及其秩都在 $W'$ 中计算正确。低处的表可编码到 $V_d$ 的子集，关系所需的见证表同样可这样编码。两模型都看见全部候选及相同的关系。良基关系的秩在传递模型间一致。

由 (4) 有 $k_d(Y)\le K$。且有精确等价

$$
                  \boxed{\quad Y\notin I
                       \quad\Longleftrightarrow\quad
                                  k_d(Y)=K .\quad}          \tag{5}
$$

事实上只要 $R$ 或 $r_d$ 中有一个在该族上的值有界于 $K$，用其界的 $V_{d+1}$ 编码和单项隔离集配对，就可从 $V_{d+1}$ 的某个子集满射到该族。此即 28 第四节的编码法，且对 $r_d$ 使用第四节的隔离。于是另一张表也有界，否则违背 $W'$ 中不存在从 $V_{d+1}$ 的子集共尾到 $K$ 的函数。证明只需这种编码，不需要把 $V_L$ 中的全部良序搬进 $W'$。

由 [20](20-virtual-support-at-the-first-target.md)，原支撑测度 $D$ 的每个 $Y$ 都满足 (5) 的右边。特别地全部支撑测度的这一内部比较关系有高度 $K$。目前没有得到每个较低秩的点都是每个较高秩点的前驱。
