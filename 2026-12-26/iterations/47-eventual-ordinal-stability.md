# 无条件的序数逐点稳定与遗漏位的无限复合

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿用 [极限模型 13](../limit-models/13-trace-extensions.md)、[极限模型 15](../limit-models/15-sparse-ultrafilters.md) 的序数超滤子保持，不需要 [极限模型 39](../limit-models/39-stable-representations.md) 的全阶绝对性。取无限 $B\subseteq\omega$。$Q_B$ 内原始稀疏生成元 $F=J_0^B$ 在 $M_B$ 上作 proper 作用，保持 $X_*,k|\Theta$，$Y_B=\operatorname{Fix}(F)\cap\Theta$。本稿 $Y=V_{\lambda_*}^P$，$H_*=L_\Theta(X_*)^P$。按 [23](23-iterated-root-support.md)，对 $c\notin B$ 置

$$
      l_c=|B\cap c|,\qquad
      z_c=g_{B\cap c}\cdot v_c,\qquad h_c=z_c|Y=g_{B\cap c}(x_c).
$$

定义 $P_n$ 为 $c<n,c\notin B$ 的 $z_c$ 按小下标在左的普通复合。$P_n$ 在此仅为映射，不指一个模型。

**定理。** 对每个 $\xi<\Theta$，

$$
                    (\forall^\infty c\notin B)\quad z_c(\xi)=\xi.
                    \tag{1}
$$

因而 $q(\xi)=\lim_nP_n(\xi)$ 是实际的最终值，给出严格递增图 $q:\Theta\to\Theta$，属于 $N$。有

$$
 \begin{aligned}
      q[\Theta]&=\bigcap_{c\notin B}z_c[\Theta],\\
      q\circ e_B&=I_0|\Theta,\qquad e_B=I_0^B|\Theta,\\
      q[\Theta]\cap Y_B&=I_0[\Theta],\\
      L(X,q)&=L(X,\langle z_c:c\notin B\rangle).
 \end{aligned}                                                     \tag{2}
$$

在 $Y$ 上相应的逐点极限就是 [09](09-first-limit-enlargement.md) 的 $T$。这里未把 $q$ 当作 $H_*$ 自嵌入的序数图，$B$ 余无限时 $T\notin X_*$。

## 1. 一条将序数逐点判据从固定点推广到所有点的引理

设 $R_n\subseteq\Theta$ 是一列外部谓词，$n<\omega$。要求每个 $\xi<\Theta$ 都满足

$$
   R_n\cap\xi\in M_B,\qquad F(R_n\cap\xi)=R_n\cap F(\xi)
                   \quad(n<\omega),                                \tag{3}
$$

并要求 $\langle R_n\cap\xi:n<\omega\rangle\in M$。这里不要求整列已在 $M_B$ 内。则

$$
   (\forall \eta\in Y_B)(\forall^\infty n)\ \eta\notin R_n
                  \quad\Longrightarrow\quad
   (\forall \xi<\Theta)(\forall^\infty n)\ \xi\notin R_n.
                                                                  \tag{4}
$$

若不然，取最小的反例 $\xi$。由左边有 $F(\xi)>\xi$。在 $\xi$ 上由 $F$ 及种子 $\xi$ 导出

$$
               U=\{A\in\mathcal P^{M_B}(\xi):\xi\in F(A)\}.
$$

这是 $M_B$ 的可数完备超滤子。归属用 ad 13 §2 的同一编码论证经稀疏搬运。具体地，$\mathcal P^{M_B}(\xi)$ 是 $X_B$ 的满射像，取任一这样的满射 $p$。用 $F(p)$、$F|X_B$ 可由 $F(p(y))=F(p)(F(y))$ 在 $M_B$ 中重建全部所需限制。可数完备性因为 $F$ 固定 $\omega$。按 ad 15，存在 $M$ 中的可数完备超滤子 $\bar U$ 延拓 $U$。

对每个满足 $\xi\in R_n$ 的 $n$，由 (3) 得 $R_n\cap\xi\in U$。这些集合在 $M$ 中组成一个无限列，取其在 $\bar U$ 意义下的共同点，就有 $\eta<\xi$ 同样落在无穷多个 $R_n$ 内。矛盾。

## 2. 同一低码固定每张有界图

设 $z\in N$ 是 $H_*$ 上的真图，低码 $a=z|Y\in X_*$，且 $F(a)=a$。则

$$
                 F(z|L_\gamma(X_*))=z|L_{F(\gamma)}(X_*)
                           \qquad(\gamma<\Theta).                  \tag{5}
$$

所写限制均在 $P$。事实上按 [主 28](../main/28-finite-support.md) 这张图在某个有限混合极限 $O_{[0,r)}$ 中。该模型与 $P$ 对 $X_*$ 的子集一致，故用两个有界层的 $X_*$ 满射编码限制图，得到归属。$F$ 保持 $P=L(X_*)$，故把这些限制送到相容的一列图。按 $H_*$ 的集合满足关系逐公式搬运，取并给出 $H_*$ 上的真图，低码仍是 $a$。这个计算可在 $N$ 中做，因为 $F|L_\Theta(X_B)$ 在 $Q_B$ 内，所需的 $P$ 上的作用也可由低码和序数作用计算。更直接地，用 $M_B$ 中的参数 $X_*$ 和 $\gamma<\Theta$，以构造定义项及 $X_*$ 参数处理 $L_\gamma(X_*)$ 上的限制图，图在 $H_*$ 中。由 [主 26 §1](../main/26-independent-roots.md) 的唯一性，所得并等于 $z$。这证明 (5)。

对 $c\notin B$，$h_c$ 固定，因为 $h_c\in I_0^B[X_B]$，见 09 §4、[40 §1](40-incomparable-low-bases.md)。故每个 $z_c$ 满足 (5)。取 $R_c=\{\eta<\Theta:z_c(\eta)\ne\eta\}$，其余 $c\in B$ 置 $R_c=\varnothing$，则满足 (3)。每组有界限制列在 $N$ 中且逐项属于 $M$，故在 $M$，见 [主 22](../main/22-intersection.md)。

对 $\eta\in Y_B$，它在所有 $v_b$，$b\in B$ 的值域中，且在其余充分晚的 $v_c$ 的值域中。由升序有限复合值域等于值域交，及

$$
             g_{(B\cap c)\cup\{c\}}=z_c\circ g_{B\cap c},
$$

得 $\eta\in z_c[\Theta]$ 对充分晚的 $c\notin B$ 成立。于是 $z_c(\eta)=k_{l_c}(\eta)$，因为 $z_c\cdot z_c=k_{l_c}$。$B$ 无限，故 $l_c\to\infty$，另一方面 $k_l$ 的序数作用逐点最终恒等。由 (4) 即得 (1)。

## 3. 无限复合的值域和因子

先看有限复合。若 $b<c$ 都遗漏，则 $h_b$ 属于每个 $v_a$ 的值域，其中 $a\in(B\cap c)\cup\{c\}$。对 $a<b$ 用前缀，$a>b$ 时用 $x_b$ 及前缀各项均在该值域中。因此 $h_b$ 也在 $z_c$ 的值域中。由 [23 §1](23-iterated-root-support.md) 所用的等化子和低图唯一性，$z_c\cdot z_b=k_{l_c}\cdot z_b$，故

$$
                  z_b(\eta)\in z_c[\Theta]
                         \iff \eta\in z_c[\Theta] .
$$

从最小因子依次剥去，得 $P_n[\Theta]=\bigcap_{c<n,c\notin B}z_c[\Theta]$。

据 (1)，$q$ 的取值逐个最终不变。因而 $q$ 严格递增且其值域包含在 (2) 第一式右边。反向取右边的 $\eta$，$P_n^{-1}(\eta)$ 是一列不增的序数，最终等于某个 $\xi$，显然 $q(\xi)=\eta$。

按 [28 式 (5)](28-seed-hulls.md) 的有限恒等式，

$$
       I_0(\xi)=g_{[0,n)}(I_n(\xi))
               =P_n(g_{B\cap n}(I_n(\xi))).
$$

另一方面 $e_B(\xi)=g_{B\cap n}(I_{l_n}^B(\xi))$，这里 $l_n=|B\cap n|$。对于给定 $\xi$，$I_n(\xi)$ 和 $I_{l_n}^B(\xi)$ 充分晚时都等于 $s(\xi)$，因为两个系统的下一轮移位同为 $k$。故 $q(e_B(\xi))=I_0(\xi)$。又 (5) 使每个 $P_n$ 与 $F$ 在序数上交换，故 $q$ 与 $F$ 交换。由单射性，

$$
                       q(\xi)\in Y_B\iff \xi\in Y_B.
$$

这就给出 (2) 第三式。

最后，$q$ 从整列定义，且逐点支配各 $z_c|\Theta$。在 $L(X,q)$ 中用 $q$ 的极限闭点 club，取在 $P$ 中共尾度为 $\omega$ 的点时需小心。可直接用 [36 式 (4)](36-stationary-indices.md) 中任一在该模型仍平稳的块，例如指标 $0$ 的块，它在 $N$ 中仍平稳。交上 $C_s$ 后各点都在 $P$ 中有可数共尾列，故给每个 $z_c$ 无界的共同固定点。由已在 $M$ 中的全部低码及无界固定层，在 $L(X,q)$ 中恢复全部真图。得到 (2) 末式。
