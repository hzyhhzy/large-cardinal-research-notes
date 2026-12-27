# 23　孤立切点上的全高图，以及只追加、不修改旧图的规则

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

继续用 [21](21-all-predicates.zh-CN.md) 的 $\lambda,\beta,S,K,U$。本篇的目标 b 是任意一个首跳点，无需 $S\cap b$ 在 b 无界。写

$$
          b=i(\beta),\qquad
          P_b=i|V_{\beta+1},\qquad
          B_b=i(B)\quad(B\subseteq V_\beta).
$$

$P_b$ 和 $B_b$ 均与同首跳代表无关。下面使用 $V_{b+\omega}$，用意在于让图在 b 处同时有任意有限次后继秩的作用。

## 1　只用第一条方程就能使每个切点有无界首跳

对任意 $\eta<b$，有初等自图 $h:V_{b+\omega}\to V_{b+\omega}$ 满足

$$
       \operatorname{crit}(h)=\beta,\quad
       \eta<h(\beta)<b,\quad h(b)=b,\qquad
       \forall X\subseteq V_\beta\quad h(P_b(X))=P_b(X).
 \tag{1}
$$

取 $d=k(\beta)>b$，$r=i\cdot k$。则 $r(P_b)=P_d$，因为 r 逐点固定 $V_{\beta+1}$ 且 $r(i(X))=k(X)$。把上述问题沿 r 搬运，$\beta,\eta$ 均不变。此时 $i|V_{d+\omega}$ 自己就是一个答案，因首跳为 b。拉回即得 (1)。

甚至可以给任意 $F\subseteq V_b$，要求新首跳 g 满足 $(V_g,\in,F\cap V_g)\prec(V_b,\in,F)$。在 d 处用 $r|V_b=\mathrm{id}$ 即知 $g=b$ 合格。也可以把一张图换成首跳序型为任一指定 $\tau<b$ 的一族，全族须在 $\eta$ 以上满足 (1)，彼此满足首个幂集方程，且每个首跳都反射 F。只须取 d 充分高，再用 [21 第一节](21-all-predicates.zh-CN.md) 的切点反射。这里要求一族，不选一列代表。

因此 [固定方程分支 04](../stronger-ranks/04-one-power-set.md) 中逐一固定首个幂集的要求，在每个 b 上都可取原 $i|V_{\beta+\omega\cdot2}$ 实现。此处**未证明**其额外的 $\operatorname{Fix}(h)\cap b\in i(U)$ 条款。搬运后这张测度是 $i(k(U))$，不能仅凭第一条方程换成 $k(U)$。

## 2　加入第二条方程

现在假定对所有先后不同首跳的 $a<i<k$ 有

$$
                             (i\cdot k)\cdot a=a .
 \tag{2}
$$

仍不要求 S 平稳。取 [固定方程分支 08 第一节](../stronger-ranks/08-direct-limit.md) 的转移图

$$
 E_{a,i}=(a\cdot i)|V_{a(\beta)+1}.
$$

由两条方程有 $E_{i,k}E_{a,i}=E_{a,k}$。此外 $r=i\cdot k$ 满足

$$
               r(a|V_{b+\omega})=a|V_{d+\omega}
                              \qquad(a<i).
 \tag{3}
$$

因为 (2) 固定 a 作谓词，而 $r(b+\omega)=d+\omega$。这就是本篇能够在一个固定高度上保留全图的原因。

### 追加规则

在固定 b 上，节点为一个有限列 $(h_n,F_n)_{n<m}$。每个 $h_n$ 是 (1) 所用的全高图，首跳 $g_n=h_n(\beta)$ 严格递增。各图满足两条方程，其中第二条对它们在 $V_b$ 上的限制使用应用。每个 $F_n\subseteq V_b$，并要求

$$
 \begin{aligned}
      &(V_{g_n},\in,F_n\cap V_{g_n})\prec(V_b,\in,F_n),\\
      &\forall n<l<m\quad
           ((h_n|V_b)\cdot(h_l|V_b))^+(F_n)=F_n .
 \end{aligned}
 \tag{4}
$$

挑战为任意 $\eta<b,F\subseteq V_b$。回答只在列尾追加一项 $(h,F)$，首跳大于 $\eta$，仍满足节点要求。旧图作为完整的 $V_{b+\omega}$ 上的图原样保留，故连旧图在首个幂集以上的部分也未改变。

**定理。** 有含空列的一个节点集 L，使每个节点对每次挑战都有 L 中的回答。更强，任何用实际 $a_n\in K$、$a_n(\beta)<b$、按首跳递增得到的节点

$$
           h_n=a_n|V_{b+\omega},\qquad
           F_n=E_{a_n,i}(Y_n),\quad Y_n\subseteq V_{a_n(\beta)}
 \tag{5}
$$

都属于最大 L。

## 3　证明

先核实 (5) 的合格性。第一行 (4) 来自 $E_{a_n,i}$ 在 $V_{a_n(\beta)}$ 上是恒等。第二行是首个幂集方程沿 $a_n$ 传播的结果。在 $d>b$ 处，由 (3) 及转移的三角恒等式，节点的 r 像恰是以同列 $a_n,Y_n$ 在 d 处写出的实际节点。这里使用了标记列有限，且每个 $Y_n$ 的秩小于 b。

对每个 b 使用 [22 第三节](22-moving-failure-ranks.zh-CN.md) 的删除过程。若一个实际节点在 b 处失败，取任何见证其失败秩的挑战 $\eta,F$。到 d 处后，旧列的像仍失败，挑战变为 $\eta,r(F)$。这时追加

$$
                          i|V_{d+\omega},\quad E_{i,k}(F).
$$

它是合格的实际节点，故新列在 d 处的失败秩严格低于旧列在 d 处的失败秩。

此处每步真要取一次 F 和一张代表 i。为了不假定可数选择，固定 S 中一列 $b_0<b_1<\cdots<C$，并设在 $b_0$ 处有一个失败实际节点。在每个 $b_n$ 处看全部失败实际节点，以 (5) 的相同有限数据在 C 处读出它们的失败秩。它们确实仍失败，因为从 $b_n$ 到 C 有上述转移。所有这些序数构成非空集合，取最小者。对给出最小者的那一次 $b_n$，只做一次向 $b_{n+1}$ 的追加，再把比较搬运到 C。旧列在 C 的读数不变，新列读数更低，矛盾。故没有失败实际节点，定理得证。

## 4　两条直接后果

第一，沿 i 在 $\beta$ 处求值，对每个固定 $B\subseteq V_\beta$，U 几乎所有 $\alpha<\beta$ 都有这样的追加集，图作用在 $V_{\beta+\omega}$ 上，临界点为 $\alpha$，全部保持 $\beta,B$。更准确地，可同时保留一个低处图 $P:V_{\alpha+1}\to V_{\beta+1}$ 的全部值，且 $P(B\cap V_\alpha)=B$。这些见证由反射得到，没有预先假定某个 $B$ 的所有低处图都能追加。

第二，在外部用 L 中从空列出发的有限合法历史作力迫。对每个地面 $\eta<b$，要求以后的一项首跳越过它。每个地面 $F\subseteq V_b$ 可以登记，使以后每次都将已登记的有限组谓词编码成当前挑战。于是产生一条首跳共尾的列，且每一张图本来就是地面集合，作用在完整的地面 $V_{b+\omega}$ 上。对每个地面 F，当 n 充分大时，所有 $l>n$ 的转移 $(h_n|V_b)\cdot(h_l|V_b)$ 都保持 F 作谓词。此点比 [22 第六节](22-moving-failure-ranks.zh-CN.md) 中只要求首跳列最终反射 F 更强。

力迫可能加入新集合，并使地面 b 具有可数共尾列。这里并未从有限追加推出地面上有一条贯穿 b 的列。
