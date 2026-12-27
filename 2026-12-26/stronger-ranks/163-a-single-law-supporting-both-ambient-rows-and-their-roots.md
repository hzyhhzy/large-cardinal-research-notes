# 163　一次全高取样内含的平稳族与应用根

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [162](162-one-full-height-measure-yields-a-common-map-and-its-square-roots.md) 的非主全域测度 $\mathcal U$ 及 $j,q_M,d,a_M,B_M,D$。以下原则只给一个测度和样本在低处的共同不动谓词条件。得到的高端行、整批低端行、全高应用根以及任意自图的分解全都由这一个见证给出。

## 一　测度形式的规则

要求有封闭 $\Lambda$、$d<\Lambda$ 和一张满足 162 第一节的非主超滤 $\mathcal U$，且几乎处处 $M\cap V_d=V_{a_M}$，$a_M<d$。定义

$$
                              D=(M\mapsto a_M)_*\mathcal U.
$$

另外只要求在几乎每个 $M$ 上有下列低端响应

$$
 \begin{gathered}
       G\text{ 是 }V_d\text{ 上满足 07 两式的初等自图族，}
             \qquad \operatorname{crit}(G)=a_M,\qquad S_G\in D,\\
       \text{对所有 }X\in M\cap V_{d+1}
              \text{，}G\text{ 中的每个成员保持 }X\text{ 作谓词}.
 \end{gathered}                                                       \tag{1}
$$

可在规则中明列 $d$ 封闭且 $D$ 是非主正规 $d$ 完备超滤，这两项也由基本取样条件推出。称此规则 $\mathsf{LawRow}(d,\Lambda)$。

确实 $d$ 是 162 第一节的规范自图 $j$ 的临界点。由细性几乎处处 $d\in M$。于是 $q_M$ 逐点固定 $V_{a_M}$，将 $a_M$ 映到 $d$。由 $q_M\cdot q_M=j$ 得 $\operatorname{crit}(j)=d$。其余由 162 式 (5) 和 01 的临界点计算。因此规则本身不需预先给出 $j$ 或整族高图，也没有要求替每个样本选择一组 (1)。

## 二　与环境自图上的高端行严格相合

令 $b=j(d)$。下列两项等价。

* $\mathcal U$ 通过 (1)。
* 有 $H$ 使 [139](139-a-single-ambient-map-gives-a-compatible-array-of-rows.md) 的 $\mathsf{Row}^j$ 成立。即 $H$ 是 $V_b$ 上满足 07 两式、共同临界点 $d$ 的族，$S_H\in j(D)$，且对每个 $X\subseteq V_d$，全族保持 $j(X)$ 作谓词。

证明先记录一条逐样本的恒等式

$$
                 q_M\restriction M=j\restriction M .                  \tag{2}
$$

由应用恒等式 $j\circ q_M=q_M\circ q_M$ 立即得到。特别 $d,D\in M$ 由 162 式 (5) 可同时要求，故 $q_M(d)=b,\ q_M(D)=j(D)$。

若有 $H$，使 $H\in M$ 几乎处处成立。取 $G=\pi_M(H)$。它在 $V_d$ 上满足所有族、临界点及支撑条件。对任何 $X\in M\cap V_{d+1}$，有 $q_M(X)=j(X)$，故 $G$ 保持 $X$。这是一个样本上同时对所有 $X$ 的结论。

反过来，若有 (1)，取

$$
                   E(M)=\{q_M(G):G\text{ 通过 (1)}\}.
$$

它几乎处处是 $M$ 的非空子集。以 162 的多值正规性得一个固定的 $H$ 几乎处处属于 $E(M)$。临界点、族条件及支撑由搬运立得。对每个给定的 $X\subseteq V_d$，用细性使 $X\in M$，再用 (2) 得 $H$ 保持 $j(X)$。固定的 $H$ 是在给 $X$ 以前取得的，故得所求等价。

## 三　一张测度的多重作用

对几乎每个 $M$，(1) 本身给出

$$
                       \mathsf{Row}^{q_M}
                           \quad\text{在同一环境 }V_\Lambda
                           \text{ 上，以 }a_M,d,G\text{ 为低端资料}.
$$

由 162 式 (5)，$q_M(B_M)=D$。且 $M\cap V_{d+1}=q_M[V_{a_M+1}]$，故共同谓词条件正好成立。上述证明还给出同一高端 $H$ 与沿各 $q_M$ 拉回的 $G=\pi_M(H)$。在这一批真实环境行之间，同时成立

$$
              q_M\cdot q_M=j,\qquad
              q_M(G)=H,\qquad
              q_M(B_M)=D,\qquad q_M(D)=j(D).                           \tag{3}
$$

固定任一 $V_d$ 内指标编号的全高自图族，还可在相同大集上使每个成员 $t$ 都有真实的 $s_M$ 满足 $q_M\cdot s_M=t$，见 162 式 (6)。

还可把任意小批预给的 $V_\Lambda$ 上的谓词全都放进 $q_M^+$ 的值域，无需断言 $q_M^+$ 本身完全初等。原来的 $j^+$ 则已保持全部 $\Sigma^1_1$ 公式。实际 $V_\Lambda$ 是 ZF 模型，允许任意给定的这些外部类作分离和替换参数。保留全高图作类与把所有图当作该模型内部的集合是两种不同的陈述。

## 四　来源及下界

若 $\widetilde j:V_{\Lambda+2}\prec V_{\Lambda+2}$ 限到 $V_\Lambda$ 为一张 139 的 $j$，则

$$
               \mathcal U=\{Y\subseteq\mathcal P(V_\Lambda):
                               j[V_\Lambda]\in\widetilde j(Y)\}
                                                                    \tag{4}
$$

见证 $\mathsf{LawRow}(d,\Lambda)$。种子的传递坍缩就是 $V_\Lambda$，逆为 $j$。细性和单值正规性直接成立，162 的规范常值图由种子计算也是 $j$。于是第二节给 (1)。

核对 (4) 中的秩。$Y$ 是 $V_{\Lambda+1}$ 的子集，故在 $V_{\Lambda+2}$ 中。单值表、受限的多值表以及 $V_{\Lambda+1}$ 元素的有限元组，用标签编码为 $V_{\Lambda+1}$ 的子集。$M\subseteq V_\Lambda$ 上的坍缩图可用 $V_\Lambda$ 上有序对的集合表示，故相关断言在给定秩中可检验。甚至对任意候选表

$$
                  \varnothing\ne F(M)\subseteq V_{\Lambda+1}
                               \quad\mathcal U\text{ 几乎处处},
$$

在种子处取一个 $Y\in\widetilde j(F)(j[V_\Lambda])$。由
$j^{-1}[\widetilde j(Y)]=Y$，得 $q_M^{-1}[Y]\in F(M)$ 几乎处处。因此 (4) 还给 162 第四节的高一层多值选择。

[12](12-return-of-the-jump-set.md) 的 (R) 仅一次响应即可作为来源。取见证成员 $j_0$ 和任一较晚成员 $k$，置 $\Lambda=k(d)$。因 $j_0(\Lambda)=\Lambda$，它在 $V_{\Lambda+2}$ 的限制是所需的 $\widetilde j$。$H$ 为早于 $j_0$ 的那些图在 $V_{j_0(d)}$ 上的限制。故

$$
                   R(\Theta)\ \Longrightarrow\
                  V_\Theta\models\exists d,\Lambda\
                                      \mathsf{LawRow}(d,\Lambda).
$$

亦可指定任意预给的低端 club 标记，见 139 第一节。以 $\mathsf{LawRow}$ 为起点，由 (3) 的每张 $q_M$ 可在 $V_\Lambda$ 内限制到
$V_{a_M+\omega+1}\prec V_{d+\omega+1}$，故有传递模型下界 $\mathsf{Row}_{\omega+1}$，同时在 $D$ 几乎每个 $a<d$ 处有低端行，经上述同一张高端图相接。事实上这些限制还可保留任意给定的低秩位置和其像处的全部真幂集，直至任何有界高度。现有相对上界是 (4)，没有证明任意 139 的 $j$ 自身均能导出这种测度。
