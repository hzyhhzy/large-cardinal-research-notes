# 补位的商强迫在提升模型上仍然泛型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [03](03-prikry-presentation.md)、[04](04-intermediate-models.md)、[15](15-finite-lifts-and-forcing.md)、[26](../main/26-independent-roots.md)、[27](../main/27-expanded-sparse.md)。固定无限 $A=\{a_0<a_1<\cdots\}\subseteq\omega$，用 27 的

$$
 M_A=G[\vec x_A]=L(X_A),\quad Q_A=L(X_A,\vec v_A),
 \qquad M=L(X),\quad D_A=L(X,\vec v_A).
$$

下面给出 $M_A$ 内的偏序 $\mathbb R_A$，使整列 $\vec x$ 给出的同一个滤子 $H$ 满足

$$
    H\text{ 是 }Q_A\text{ 上的 }\mathbb R_A\text{ 泛型},\qquad
    M=M_A[H],\qquad D_A=Q_A[H].
    \tag{1}
$$

由此

$$
                     M\cap Q_A=M_A .
                     \tag{2}
$$

关键在于通过稀疏迭代的嵌套值域选取有界层内的尾集见证。商强迫中同一 stem 上的两个尾集不能直接断言相容。

## 1. 商的定义及其泛型

先在 $G$ 中取 03 的 $\mathbb R$，$B=\operatorname{RO}(\mathbb R)$，$p\mapsto e_p$ 为稠密映射。称 $\vec z$ 为典范序列名。$\mathbb R$ 强迫 $\vec z_A$ 给出 $G$ 上的 $\mathbb R$ 泛型。这可按每一个 $G$ 中的稠密集检验。任意条件都可以接上真实 $\vec x$ 的足够晚的尾部得到穿过它的泛型，且该泛型的 $A$ 子列仍是有限合法前缀接充分晚的无限子列，亦为泛型，见 03、04。因此没有条件能强迫错过给定稠密集。该论证也适用于滤子性质。

以 $\dot U_A$ 记该子列诱导的 $B$-超滤名。布尔值映射

$$
     i:B\to B,\qquad i(b)=\|\check b\in\dot U_A\|
$$

为完备布尔同态。对任意 $G$ 中的族，泛型超滤若含其上确界则含其中一项，由相应稠密集即知。无需 $i$ 单射。令 $C=\operatorname{ran}i$，$\pi_C(b)=\bigwedge\{c\in C:b\le c\}$。设 $U_H$ 为 $H=H_{\vec x}$ 诱导的 $B$-泛型，$K=U_H\cap C$。则 $K$ 在 $C$ 上泛型，且 $G[K]=G[\vec x_A]$，因 $i^{-1}[K]=U_{H_{\vec x_A}}$ 且 $K=i[U_{H_{\vec x_A}}]$。

在 $M_A=G[K]$ 中取

$$
    \mathbb R_A=\{p\in\mathbb R:\pi_C(e_p)\in K\},
    \tag{3}
$$

继承原顺序。$H$ 是 $M_A$ 上的 $\mathbb R_A$ 泛型。为避免选择假设，给出稠密性论证。若 $c\in K$ 强迫某个 $C$-名 $\dot D$ 在此商中稠密，取 $e_p\le c$，则 $\pi_C(e_p)$ 强迫 $p$ 在商内。从而有 $0<d\le\pi_C(e_p)$ 及 $q\le p$ 使 $d$ 强迫 $q\in\dot D$。此时 $d\le\pi_C(e_q)$，故 $d\wedge e_q\ne0$。于是可取 $r\le q$ 且 $e_r\le d$。所有这样的 $r$ 在 $c$ 以下稠密，命中即给出所求的 $q\in H$。同时 $M=M_A[H]$。

(3) 中的存活判据等价于

$$
    e_p\wedge i(e_r)\ne0\quad\text{对每个 }r\in H_{\vec x_A}.
    \tag{4}
$$

因为 $i(e_r)$ 在 $K$ 中构成滤子基。特别若 $p=(t,B_0)$ 存活，则 $t$ 在保留位与 $\vec x_A$ 相符，且 $t$ 中每一项均早于每个未出现的保留根。取指定到该保留根为止的真实子列 stem 应用 (4) 即知。另一个有用事实是对任意存活的 $p$，有任意长的存活延长。否则某个非零 $c\le\pi_C(e_p)$ 会在 $C$ 中强迫无此延长，但 $c\wedge e_p$ 在 $B$ 中有任意长的原偏序延长，映回 $C$ 就矛盾。

## 2. 确保有补位的尾集

对 $D\in U$ 用 04 §3–4 的算子取

$$
       D_0=D,\quad D_{r+1}=D_r',\quad
       D_\infty=\bigcap_{r<\omega}D_r\in U .
$$

这里的 $U$ 为 03 的根测度。若合法 stem $t$ 与保留位相符，且 $t$ 中每项均早于每个未来保留根，又有

$$
          a\in A,\ a\ge |t|\ \Longrightarrow\ x_a\in D_\infty,
          \tag{5}
$$

则 $(t,D)\in\mathbb R_A$。

事实上给定 (4) 的 $r$，只须继续指定足够多的保留位以覆盖其 stem。其间缺位从右往左填。按原下标 $j$ 处理缺位时，已定后缀由 $D_{j+1}$ 中点组成，每个原 $t$ 中的点和在左侧尚未处理的保留点都是该后缀的共同前驱。由 04 的 $\Phi_{D_j}$，可选 $D_j$ 中点支配这有限族又早于后缀每一项。这样得到的有限合法序列延长 $t$ 且新点都在 $D$ 中。之后接一条足够晚的真实 $\vec x$ 尾部，还要求在 $D$ 和 $r$ 的尾集内。整列穿过 $(t,D)$，其 $A$ 子列穿过 $r$，故 (4) 成立。全程只需有限补位。

还会使用 03 §2 的稍广形式。对 $G$ 中的 $F:X_*\to U$ 有

$$
       \{x\in Z:\forall z\in\operatorname{ran}x^+\quad x\in F(z)\}\in U .
       \tag{6}
$$

同样 $F$ 的关系码在 $P$。在 $k$ 像中检查种子 $i_*$，其正扩张值域恰为 $k\,''X_*$，故要求逐一成立。

## 3. 统一有界的见证

$Q_A$ 的 $X_A$ 子集均在 $M_A$ 中，且其中没有 $X_A\to\Theta$ 的共尾函数，这是 27 搬运的原结论。在 $Q_A$ 中有一列初等映射 $I_m^A:M_A\to P$，即从稀疏提升后的生成元按同一内部迭代定义的映射。记 $R_m=\operatorname{ran}I_m^A$。由 27 搬运有限迭代至极限的关系，有

$$
    R_m\subseteq R_{m+1},\qquad \bigcup_m R_m=P,\qquad
    R_m\cap X_*\subseteq\operatorname{ran}x_{a_m}^+ .
    \tag{7}
$$

最后一式亦由 03 的 $I_m|X=x_m^+\circ(I_{m+1}|X)$ 直接搬运。$R_m$ 作为类在 $Q_A$ 内统一定义即可。

取 $E\in Q_A$ 是 $\mathbb R_A$ 的开稠密集。令 $m(t)=\min\{m:a_m\ge |t|\}$。称 $(t,B_1)\in E$ 合格，若

$$
                  B_1\in R_{m(t)}.
$$

合格条件依然稠密。先取任意一个 $E$ 中的延长，保持其尾集，把 stem 延长到足够长使尾集进入 $R_{m(t)}$。若任意长的存活延长另有较小尾集，把尾集换回去也仍是存活延长，因存活向上封闭。

对每个有合格见证的 $t$，在 $Q_A$ 中取最小 $\rho(t)<\Theta$ 使某合格见证的尾集在 $L_{\rho(t)}(X_*)^P$ 中。此处 $\mathcal P^P(X_*)\subseteq L_\Theta(X_*)^P$。stem 由 $X_*$ 编码，后者在 $M_A$ 中由 $X_A$ 满射，例如使用 (7) 的 $I_m^A|X_A$，这些低映射在 $M_A$ 中由根列尾复合统一给出。故有共同严格上界 $\rho<\Theta$。令

$$
    E'=\{(t,B_1)\in E:\ (t,B_1)\text{ 合格且 }B_1\in L_\rho(X_*)^P\}.
$$

$E'$ 在 $M_A$ 中，因为 $P$ 中有满射 $\pi:X_*\to L_\rho(X_*)^P$，故此截断关系可由 $X_A$ 的子集编码。即使合格性是在 $Q_A$ 中判的，也不影响结论。

## 4. 截断后的向下闭包仍稠密

固定任意 $p=(s,B_0)\in\mathbb R_A$。在 $G$ 中对 $z\in X_*$ 定义

$$
    F(z)=
       \begin{cases}
         (B_0\cap\pi(z))_\infty &\pi(z)\in U,\\
         Z &\text{其他情况}.
       \end{cases}
$$

由 (6) 和 03 的尾判据，所有充分晚的保留根 $x_a$ 都满足

$$
                \forall z\in\operatorname{ran}x_a^+\quad x_a\in F(z).
$$

另由 (7) 有 $\pi\in R_m$ 对所有充分大 $m$ 成立。

在 $p$ 下取任意足够长的合格延长 $(t,B_2)$，使所有未来保留根及 $m=m(t)$ 达到这两个阈值。保持 $t$ 不变，取 $(t,B_1)\in E'$，未要求 $B_1\subseteq B_0$。因 $B_1,\pi\in R_m$，由初等性可取

$$
      z\in R_m\cap X_*,\qquad \pi(z)=B_1.
$$

由 (7)，这个**同一个** $z$ 在每个未来保留根 $x_a^+$ 的值域内。因此所有这些根都在 $(B_0\cap B_1)_\infty$ 内。由 (5)，$(t,B_0\cap B_1)$ 存活，且同时延长 $p$ 和 $(t,B_1)$。这就证明 $E'$ 的向下闭包在 $\mathbb R_A$ 中稠密。

这个向下闭包属于 $M_A$ 且包含于 $E$，所以 $H$ 遇到 $E$。由此 $H$ 在 $Q_A$ 上也泛型。$Q_A[H]$ 同时包含 $M_A[H]=M$ 和 $\vec v_A$，反向包含由名字递归，得 (1)。

## 5. 交

若 (2) 失败，取 $y\in M\cap Q_A$ 是不在 $M_A$ 内的最小秩反例。于是 $y\subseteq V_\eta^{M_A}$ 对某个 $\eta$ 成立。取 $M_A$ 中名字 $\sigma$ 使 $\sigma_H=y$。在 $Q_A$ 中有 $p\in H$ 强迫 $\sigma=\check y$，于是

$$
        y=\{z\in V_\eta^{M_A}:p\Vdash\check z\in\sigma\}.
$$

同一偏序和给定名字之间的原子强迫关系对 $M_A,Q_A$ 绝对，故右侧属于 $M_A$，矛盾。

因而在方块 $M_A\subseteq M,Q_A\subseteq D_A$ 中，下两边的交恰为 $M_A$，上两边的并生成 $D_A$。这尚未包含两个任意 $D_A,D_B$ 的交公式。
