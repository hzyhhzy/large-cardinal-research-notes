# 提升高临界点因子到整个有界种子迭代的交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $A=\{a_0<a_1<\cdots\}$ 无限。用 [55](55-bounded-seed-factors.md) 的高因子

$$
         q_A:L_A=L(R_A)\longrightarrow P=L(X_*),\qquad
            \nu<\operatorname{crit}q_A<\Theta
$$

及 [63](63-two-low-parts.md)、[68](68-diagonal-support.md) 的有界种子迭代。这里 $Y=V_{\lambda_*}^P$，$X_*=V_{\lambda_*+1}^P$，$Y_j=V_{\lambda_j}^P$，$\lambda_0=\lambda$，$\sup_j\lambda_j=\lambda_*$。取

$$
 \begin{aligned}
       r_d(m)&=x_{a_m}|Y_{d(m)},& \mathcal C(d)&=[r_d]_{=^*},\\
       W_d&=L(R_A,r_d),& U_d&=L(X_*,r_d),\\
       W&=L(R_A,\mathcal C),& U&=L(X_*,\mathcal C).
 \end{aligned}
$$

模有限类在 $Y^\omega$ 中取。$W$ 即 [70](70-projection-classes.md) 的交模型。令

$$
             T_d=V_{\lambda+1}^{W_d},\quad Z_d=V_{\lambda+1}^{U_d},
         \qquad T_\infty=V_{\lambda+1}^{W},\quad Z_\infty=V_{\lambda+1}^U.
$$

本稿 $U$ 为模型，$T_d$ 以实数而非有限迭代步数为下标。

## 1. 共同树泛型

$L_A$ 与 $P$ 共享 $Y$。两者在 [71](71-diagonal-prikry.md) 中各有限层 $j$ 所取的函数域、测度、投影均相同。这些对象都在 $Y$ 内。具体 $L_A$ 的下一有界种子步 $q$ 的低图 $k=q|Y$ 恰为 $J_\omega|Y$。因为 $b_A(u_0)=I_0^A(u_0)$，右边是原来极限低图，见 55 及 63。对第 $j$ 层测度而言，域的子集在 $Y$ 中，所有测度值仅依赖这一低图。$q_A$ 也把整套参数送到同一套，因为它逐点固定 $Y$，逐点固定 $R_A$ 所有成员，且序列的下标为自然数。

在 $G=P[J_\omega]$ 内取 [03](03-prikry-presentation.md) 的根测度，记为 $\mu$。投影 $x\mapsto x|Y_j$ 把 $\mu$ 送到 71 的 $Q_j$。在 $J_\omega$ 的像中检验种子 $k$，投影后正得 $k|Y_{j+1}$。可以将全部空间限成 [76 §4](76-fiber-symmetry.md) 的严格可投影空间，实际各项都已落在其中。

每个 $r_d$ 对 $L_A$ 泛型，直接由 71。对 $P$ 和 $G$ 也成立。给 $G$ 中任一大后继集赋值，对固定 $m$ 及长度 $m$ 的根前缀先逐项按 $d$ 截短，再对规定的后继集按第 $d(m)$ 层取逆像。这样由 [03 §2](03-prikry-presentation.md) 在 $\mu$ 上取一个对角交。实际根列的充分晚项属于该交，且每个更早的根都早于该项，故 $r_d$ 有 71 的几何性质。$P$ 中的要求也可这样处理。$P$ 的 $\lambda_*$ 选择来自迭代初等性，故 71 的秩论证适用。对 $G$ 则直接用 [极限模型 18 §1](../limit-models/18-projected-generics.md) 最后一段的同值域取树论证，逐层改用给定的 $d$。这只须将整列投影和 $d$ 同时放入一个充分晚的 $\widehat I_m$ 值域。

因此

$$
                     W_d=L_A[r_d],\qquad U_d=P[r_d].
$$

同时 $G[r_d]\subseteq M_A$，并且

$$
                    r_{d+1}\notin G[r_d].                           \tag{1}
$$

这里 $d+1$ 为逐项加一。直接在 $G$ 中用 71 §3，同根余树可以取交。每个细层大集至少有 $\lambda_{d(m)+2}$ 个元素，粗层域只有 $\lambda_{d(m)+1}$ 个元素。这些大小计算在 $Y$ 中进行。

## 2. 整个交上的初等映射

由 [77 §4](77-germ-truth.md) 得到初等映射

$$
          Q:W\longrightarrow U,\qquad Q|L_A=q_A,\qquad
                     Q|\operatorname{tc}(\{\mathcal C\})=\mathrm{id}.
                                                                    \tag{2}
$$

它逐点固定 $W$ 中 $Y$ 的每个子集。因为 $Q(Y)=Y$，且 $Y$ 的元素逐个固定。其序数作用就是 $q_A$，特别 $Q|\Theta\notin M$。还对每个 $z\in W$ 有

$$
             z\in W_d\quad\Longleftrightarrow\quad Q(z)\in U_d .
                                                                    \tag{3}
$$

这是把 $L(R_A,r_d)$ 的类定义按 (2) 取像。$Q|W_d:W_d\to U_d$ 为普通的强迫提升。

令 $W_\infty=W$、$U_\infty=U$，高度指标允许 $\infty$，与任何实数 $d$ 的最小值为 $d$。则

$$
 \begin{aligned}
      T_d&\prec Z_d,\\
    \mathcal P(Y)\cap W_d\cap U_e
        &=\mathcal P(Y)\cap W_{\min(d,e)},\\
                T_d\cap Z_e &=T_{\min(d,e)} .
 \end{aligned}                                                     \tag{4}
$$

第一行用对 $V_{\lambda+1}$ 的初等性及 $Q$ 的逐点固定。第二行用 (3) 和 [72](72-tree-intersections.md)，第三行限制到 $V_\lambda$ 的子集即得。另有

$$
            Z_\infty=\bigcup_{d\in\omega^\omega} Z_d,\qquad
         \mathcal P^U(D)=\bigcup_d\mathcal P^{U_d}(D)\quad(D\in P),
                                                                    \tag{5}
$$

由 77 式 (2)。

## 3. 整套底集不属于另一侧

对每个 $d$ 乃至 $\infty$ 都有

$$
                    R_A\notin U_d,\qquad X_*\notin W_d.
                                                                    \tag{6}
$$

若 $R_A\in U$，由 $R_A\subseteq X_*\in P$ 及 (5)，取 $d$ 使 $R_A\in U_d\subseteq G[r_d]$。由 [58 式 (6)](58-exact-bounded-intersection.md)，$G[R_A]=M_A$，这与 (1) 矛盾。另一侧因为 [63](63-two-low-parts.md) 给出 $W\cap X_*=R_A$，后者真包含于 $X_*$，例如 $x_{a_0}\notin R_A$。

因此对任意 $d,e$，交 $W_d\cap U_e$ **不满足幂集公理**，在 $Y$ 处即失败。若交有 $Y$ 的幂集 $D$，那么在 $U_e$ 中取 $D\cap X_*$。它包含 $R_A$ 的每个成员，因为 $R_A\subseteq X_*\cap L_A$，反向由 $W\cap X_*=R_A$。于是 $R_A\in U_e$，矛盾。

对实数 $d$，还有精确判据

$$
                     T_d=Z_d\iff d\text{ 有界},\qquad
                             T_\infty\subsetneq Z_\infty .
                                                                    \tag{7}
$$

若 $d$ 有界，整个树强迫及其幂集都在 $Y$ 中。任何泛型扩张中的 $V_\lambda$ 子集，都可以用一张旧的 $V_\lambda\times\mathbb T_d$ 子集表给出，记录每个输入和强迫其属于该名的条件。此表也在 $Y$，故两边算出相同的低秩子集。

若 $d$ 无界或 $d=\infty$，则 $T_d\notin U$。在 $W_d$ 中有满射 $c:\lambda\to Y$，由 71 §4 的逐层枚举。其函数图是 $Y$ 的子集，故 $c\in U$。若 $T_d\in U$，便能在 $U$ 中取

$$
                \{z\in X_*: c^{-1}[z]\in T_d\}.
$$

该集合正好是 $X_*\cap W_d=R_A$，再次矛盾。由 $Z_d\in U$ 得 (7)。同一证明还表明，若 $\min(d,e)$ 无界或为 $\infty$，则 $W_d\cap U_e$ 在 $V_\lambda$ 处即无幂集，因为由 (4) 其相应子集总体恰为 $T_{\min(d,e)}$。

以上特别给出 $W$ 和 $U$ 及它们的任意两侧强迫层均不可比较。映射 (2) 使旧域的全部子集逐个进入目标，与整套幂集不能成为目标中的集合相容。没有从 (2) 得到 $M$ 中的高序数图或原来 $M_A\to M$ 的全阶绝对性。
