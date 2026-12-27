# 只有保留理想而没有标号时的选择上界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [82](82-normal-generic-points.md) 至 [86](86-unlabelled-counterexample.md)。$R$ 为 $G\subseteq R\subseteq K=G[\vec u]$ 的传递 ZF 中间模型，$\mathcal I=\mathcal I_R$。仍按 82 §4 取 $\mathcal I\in G$，$\mathfrak c=2^{\aleph_0}$ 在共同低秩内计算。

**定理。** 下列条件等价。

$$
 \begin{aligned}
     &R\models\mathrm{AC}_{\mathfrak c},\\
     &\mathcal I\text{ 在 }\subseteq^*\text{ 下有最大元},\\
     &R=G[\vec u_H]\text{ 对某个 }H\subseteq\omega,\\
     &R\models\mathrm{AC}_{\lambda_*}.
 \end{aligned}                                                     \tag{1}
$$

所有高度列都可用，包括单个正规测度重复无限多次。实际上若理想没有最大元，则已在不超过其模有限共尾度的某一长度上发生选择失败。这里 $\mathrm{AC}_{\mathfrak c}$ 只要求由该序数编号的非空集合族有选择函数。

## 1　区间计数

若 $\mathcal I$ 只含有限集，则 $R=G$，见 82 §3。以下取任一无限 $J\in\mathcal I$，按 $j_0<j_1<\cdots$ 枚举。删去有限开头后，实际 $\vec u$ 已严格递增。对每个 $H\subseteq\omega$ 取

$$
                 c_J(H)(n)=|H\cap(j_n,j_{n+1})| .
$$

在 $G$ 中考虑族

$$
           \mathcal F_J=\{f\in\omega^\omega:
                       (\exists H\in\mathcal I)\ f\le^* c_J(H)\}.
$$

这是一个对有限最大值封闭的族。若它有共同上界 $g\in\mathcal F_J$，取 $H\in\mathcal I$ 满足 $g\le^*c_J(H)$，并把 $J$ 并入 $H$。则 $H$ 必为 $\mathcal I$ 的模有限最大元。事实上任一 $L\in\mathcal I$ 若 $L\setminus H$ 无限，则这无限多个点避开 $J$，从而落在无限多个不同的有限区间里。于是 $c_J(H\cup L)>c_J(H)$ 在无限多个位置成立，矛盾。

若 $\mathcal I$ 无最大元，令 $\mu_J$ 是 $\mathcal F_J$ 内无共同上界的最小子族大小，$\mu$ 为 [81](81-ideal-choice.md) 中理想的相应最小无界大小，$\operatorname{cof}^*(\mathcal I)$ 为其模有限共尾度。则

$$
         \mu\le\mu_J\le\operatorname{cof}^*(\mathcal I)
                                                  \le\mathfrak c. \tag{2}
$$

左边因一个族的集合上界也给出计数上界。中间不等式因任一共尾族的计数在 $\mathcal F_J$ 中共尾，而后者无最大元。

## 2　不使用有标表的选择失败

取一个无界的 $f_\xi\in\mathcal F_J,\ \xi<\mu_J$。在 $R$ 中有实际的 $\vec u|J$ 及无标集合 $B_R$。对每个 $\xi$ 令 $W_\xi$ 为所有满足下式的 $(e,\vec v)\in B_R$：

$$
   (\forall^* n)\quad
       |\operatorname{ran}\vec v\cap(u_{j_n},u_{j_{n+1}})|
                                                        \ge f_\xi(n).
$$

每个 $W_\xi$ 非空。取 $H\in\mathcal I$ 使 $f_\xi\le^*c_J(H)$，可把 $J$ 并入以保证 $H$ 无限。相应实际子列就合格。这里计数按值而非出现次数，有限开头的例外只影响有限多个区间。

反设 $R$ 内有选择表 $(e^\xi,\vec v^\xi)_{\xi<\mu_J}$。在 $K$ 中，由 82 式 (1)，每列在某个尾部上由地面下标函数 $b_\xi:[m_\xi,\omega)\to\omega$ 读出，有

$$
                           v^\xi_i=u_{b_\xi(i)}\quad(i\ge m_\xi).
$$

可把这一整列函数和自然数取得在 $G$ 内。具体对每个 $\xi$ 用共同的实数良序取一个可用代码。所得表长 $\mu_J\le\mathfrak c<\lambda$，属于共同的 $V_\lambda$。

因此 $H=\bigcup_{\xi<\mu_J}\operatorname{ran} b_\xi$ 以及 $\vec u|H$ 在 $R$ 内，后者直接由选择表及上述地面代码恢复。于是 $H\in\mathcal I$。对每个 $\xi$，所取尾部在充分晚的区间里计数与原列相同，所以 $f_\xi\le^*c_J(H)$。与无界性矛盾。这证明

$$
                   R\models\neg\mathrm{AC}_{\mu_J}
                        \quad(\mathcal I\text{ 无最大元}).         \tag{3}
$$

## 3　结论

若 $R\models\mathrm{AC}_{\mathfrak c}$，由 (2)、(3) 知 $\mathcal I$ 有模有限最大元 $H$。此时由 $\vec u|H$ 可恢复整张有标表，按 85 得 $R=G[\vec u_H]$。也可直接用 79 §1 以 $R$ 作第二个模型，因 $R\subseteq K$ 即得同一结论。按 81 §1，每个这种子列模型都有 $\mathrm{AC}_{\lambda_*}$，从而有 $\mathrm{AC}_{\mathfrak c}$。这证明 (1)。
