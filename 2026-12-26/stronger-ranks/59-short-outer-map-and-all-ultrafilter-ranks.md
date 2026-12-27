# 59　只用一张短外图和一张低临界点自图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里将 [56](56-cofinal-realizations-at-the-full-height.md) 的方法抽出。主定理不假设 [07](07-stationary-equations.md) 或 [10](10-outer-measure.md)，也不需要所有完备超滤可良序或 [32](32-uniform-coding.md) 的幂集编号。以所有序数函数商良序的超滤计算上界。

## 一　结论

在 ZF 中设

$$
                   p:V_{d+1}\prec V_{L+1},
               \qquad \operatorname{crit}(p)=d,\quad p(d)=L,
$$

并且存在 $h:V_L\prec V_L$，固定 $d$，临界点小于 $d$。由[旧稿 63 第一节](../../2026-12-25/main/63-countable-test.zh-CN.md)，$d,L$ 均封闭。记

$$
  \mathcal W_d=\{B:B\text{ 是 }d\text{ 上超滤，且 }{}^dd/B\text{ 良序}\},
 \qquad
  K^{\mathrm{all}}=\sup_{B\in\mathcal W_d}(\rho_d(B)+1),
$$

其中 $\rho_d$ 是旧稿 63 对整个 $\mathcal W_d$ 的比较秩。以下简记为 $\rho$。对 $p$ 递归作

$$
              s_0=d,\qquad B_i=\{Y\subseteq d:s_i\in p(Y)\},
                          \qquad s_{i+1}=\rho(B_i).
$$

每一处种子测度均在 $\mathcal W_d$，由在该点求值给出保序嵌入。比较秩表及 $K^{\mathrm{all}}$ 都在 $V_L$ 内，故递归合法。对同一源与目标的其他短图 $e$ 使用上标 $e$。

**定理。** 给定任意 $n<\omega$，在全部临界点 $d$、目标同为 $L$、满足

$$
                                  B_i^e=B_i\qquad(i<n)
$$

的短图中，

$$
                        \boxed{\quad
                   \sup_e\rho(B_n^e)=K^{\mathrm{all}}.\quad}       \tag{1}
$$

还可保留有限多个指定的 $Z\subseteq V_d$ 上的取值 $e(Z)=p(Z)$，条件为 $h(Z)=Z$。

特别地，不固定前缀时，在固定的同一个目标上，仅由临界点直接导出的非主正规 $d$ 完备超滤的比较秩已经共尾于**全部** $\mathcal W_d$ 的秩。未对 $\mathcal W_d$ 预设任何层隔离。

## 二　两个低秩事实

由旧稿 63 第二、三节，对 $B\in\mathcal W_d$ 有

$$
                          \rho(B)\le o(B)=\operatorname{otp}({}^dd/B).
                                                               \tag{2}
$$

其证明在 $B$ 的所有严格前驱上，给每个前驱取全部求和表示中的最小局部秩商序号。比较关系传递，这给出前驱上严格保序的序数值，且都小于 $o(B)$。故由秩递归得到 (2)。

第二，对任一 $t:V_{d+\omega}\prec V_{d+\omega}$ 固定 $d$，若 $t(B)\ne B$，则

$$
                            B\lhd t(B),\qquad \rho(B)<\rho(t(B)).
                                                               \tag{3}
$$

证明仍用旧稿 63 的移动点求和。只需在每个移动点 $\xi$ 上，以 $\{A\subseteq\xi:\xi\in t(A)\}$ 作系数。其 $d$ 值函数商保序嵌入 $d$，且对每个 $Z\subseteq d$，移动点上 $Z\cap\xi$ 的归属判定就是 $\xi\in t(Z)$。低域足以处理所有用到的图。

比较两个秩的大小在 $V_{d+\omega}$ 内有一致的低秩编码。具体地，$\mathcal W_d$ 和 $\lhd$ 的定义只用高出 $d$ 有限层的集合。要判断 $\rho(B)\le\rho(C)$，可比较展开为有限前驱列的两棵树的根秩。为避免需要在每个分枝选择代表，直接对结点对定义关系，左结点的每个子结点都有右结点的某个子结点与之相关。按左树良基递归，这一关系等价于左秩不大于右秩。关系图属于 $V_{d+\omega}$，也可以直接在其中量化满足此局部等式的关系。故 $t$ 对这张预良序的商序诱导严格递增的 $u:K^{\mathrm{all}}\to K^{\mathrm{all}}$，

$$
                          u(\rho(B))=\rho(t(B)).
$$

这里比较秩取遍 $K^{\mathrm{all}}$，由良基秩递归即可。若 $t$ 固定 $J_\delta=\{B\in\mathcal W_d:\rho(B)<\delta\}$，其中 $\delta<K^{\mathrm{all}}$，则 $u(\delta)=\delta$。取任一秩恰为 $\delta$ 的 $B$，它的严格低秩集合为 $J_\delta$，故其像也在该层。由 (3) 得 $t$ 逐点固定该层。

## 三　在目标的顶层编码整张短图

令 $X=V_{d+1}$。任一短图 $a:V_{d+1}\prec V_{L+1}$ 可由

$$
                   A_a=\{(x,y):x\in X,\ y\in a(x)\}\subseteq V_L
$$

编码。$L$ 为极限，故配对不越出。尤其 $A_a\in V_{L+1}$，并且 $V_{L+1}$ 内可从 $A_a$ 和 $x$ 唯一读出 $a(x)$。

取 $t:V_{d+\omega}\prec V_{d+\omega}$ 固定 $d$，置 $r=t\restriction V_d$，假设 $F_r\in B_0^a$。则

$$
                           q=a(r):V_L\prec V_L,\qquad q(d)=d.
$$

按有界截段取并的延伸 $q^+$ 是 $V_{L+1}$ 的初等自图。事实上 $r^+=t\restriction V_{d+1}$ 初等，且 $r^+(x)$ 是 $V_{d+1}$ 内由 $r,x$ 统一定义的值。故对每个固定公式分别沿 $a$ 搬运由 $r^+$ 保真值的断言，得到 $q^+$ 的初等性。这里没有在 $V_{d+1}$ 内断言存在自身的满足关系。

由 $q^+(A_a)$ 所编码的函数记为 $a'$。它仍是临界点 $d$、目标 $L$ 的短图。对每个公式分别搬运“源结构中的真值等于编码函数输出在当前整个结构中的真值”即可，源 $V_{d+1}$ 在目标中是一个被固定的集合。又 $L$ 为目标的最大序数。由编码中的有界定义，

$$
                          B_i^{a'}=q(B_i^a),\qquad s_i^{a'}=q(s_i^a).
                                                               \tag{4}
$$

固定第一节所选的有限个 $Z$，在以上操作中还要求 $t(Z)=Z$，并要求 $q(B_i^a)=B_i^a$ 对 $i<n$ 成立。于是该操作保留此前缀。还因 $q(Z)=t(Z)=Z$，有

$$
                     a'(Z)=q^+(a(Z))=a(r^+(Z))=a(Z).
$$

这里 $q\restriction V_d=r$，故 $q$ 与 $t$ 在 $X$ 上一致。

## 四　轨道上界

从 $a$ 出发，令 $\delta_a$ 为第三节所允许的任意有限次操作之后的图 $b$ 的 $\rho(B_n^b)+1$ 的上确界，包含零次。在 $V_{L+1}$ 中这个序数可由 $A_a,d,L,n,\vec Z$ 定义。要点是对每个固定步数只需有限多个 $V_L$ 子集，这些可由自然数标签合并成单个 $V_L$ 的子集。整列有限过程的存在性及其每一步的计算都可在该结构中表达。量化 $t:V_{d+\omega}\prec V_{d+\omega}$ 没有高度困难。

计算时不需要在目标内重新检验任何一张短图对当前整个结构的初等性。只要求起始码是指定的 $A_a$，然后按第三节的规则递推，外部已经证明每一步都是真实图。因此对任一允许的第一步 $a'$，由 $q^+$ 初等及接续性，

$$
                         q(\delta_a)=\delta_{a'}\le\delta_a,
                              \qquad q(\delta_a)=\delta_a.       \tag{5}
$$

## 五　排除有界和最大秩

先反设 $\delta=\delta_p<K^{\mathrm{all}}$。在 $V_L$ 中取 $t:V_{d+\omega}\prec V_{d+\omega}$，要求临界点小于 $d$，固定 $d,\vec Z,B_0,\ldots,B_n,J_\delta$。

有这样的非平凡图。取 $h$ 的一个由 $d$ 定义的固定高度 $\Gamma<L$，使其高于上述集合和所有比较秩，并留足余量。例如可用 $\Theta(\mathcal P(\mathcal P(d)))+\omega\cdot 3$。取 $h_m=h^m(h\restriction V_\Gamma)$。按[旧稿 24 第二节](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 的最小反例论证，每个小于 $\Gamma$ 的序数最终都固定。故可使 $\delta$ 和每个 $\rho(B_j)$ 固定。由 (3) 及预良序定义，各 $B_j$ 和 $J_\delta$ 固定。每个 $Z$ 本来已固定，尾图亦固定。再限制到 $V_{d+\omega}$ 即可。

选这样的 $t$ 中临界点最小者，令 $q=p(t\restriction V_d)$。因每张 $B_i$ 对 $i\le n$ 均由 $t$ 固定，由旧稿 63 的递归对角得 $F_{t\restriction V_d}\in B_i$。所以 $q(s_i)=s_i$ 对 $i\le n$ 成立。由 (3) 得 $q$ 固定 $B_i$ 对 $i<n$ 成立。于是操作可用，(5) 给 $q(\delta)=\delta$。

必有 $q(s_{n+1})>s_{n+1}$。否则 $q$ 也固定最后的 $B_n$，就固定了低图候选族的全部定义参数，因而固定最小临界点，矛盾。但 $t$ 在比较秩码上的作用 $u$ 固定 $s_{n+1}=\rho(B_n)$，还固定 $\delta$。取秩为 $\delta$ 的 $E\in\mathcal W_d$。按第二节，$q,t$ 都固定 $E$。因为 $s_{n+1}<\delta\le o(E)$，取 $f:d\to d$ 满足 $[f]_E=s_{n+1}$。于是

$$
                    q(s_{n+1})=[q(f)]_E=[t(f)]_E=u(s_{n+1}),
$$

矛盾。最后一个等号可在低域搬运，所需资料只是函数商中 $f$ 以下的商序与预良序中 $B_n$ 以下的商序之间有同构。这些码都在 $V_{d+\omega}$ 内。证明了 $\delta_p=K^{\mathrm{all}}$。

若 $K^{\mathrm{all}}$ 是后继，则必有可达的 $b$ 使 $\rho(B_n^b)$ 是最大秩。以 $b$ 代替 $p$ 重作最小临界点论证，此次不用 $J_\delta$，仍取同一张 $h$。得到的 $q$ 必移动这个最大秩，却又因它是由 $d$ 定义的最大值而固定它，矛盾。故 $K^{\mathrm{all}}$ 为极限，得到 (1)。

## 六　用于完整高度

在 [56](56-cofinal-realizations-at-the-full-height.md) 的完整余量情形，第三、四节仍用 56 的切片计算。第五节的共同固定秩层论证则原样适用，候选低图域改成 $V_{d+\omega\cdot2}$，无需额外的 $\Pi$ 或 $G$。在 10 下有任意指定 $X$ 参数都可保持的初始图，故 56 的所有保留条件仍可采用。由此还得

$$
           K^{\mathrm{all}}=K_d
$$

且两者都等于固定原目标和原完整余量后的真实支撑测度的秩上确界。原秩表 $R$ 一直是同一全体比较秩在完备超滤上的限制，所以此处两个秩高度的比较没有更换秩函数。
