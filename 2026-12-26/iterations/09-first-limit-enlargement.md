# 首次极限基底的另一个初等扩张

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [03](03-prikry-presentation.md)、[05](05-sparse-iteration.md)、[07](07-elementary-subsequences.md)。先固定无限 $A\subseteq\omega$，令 $f$ 为其递增枚举，$a_n=f(n)$，$Y=V_{\lambda_*}^P$，$X_*=V_{\lambda_*+1}^P$。以 $p\cdot q=p^+(q)$ 记应用，以 $\circ$ 记普通复合。图均作平坦编码。

## 1. 由 $X_A\prec X$ 提升

在 $M_A$ 中，令 $d_m:V_\lambda\to Y$ 由

$$
     d_m(y)=x_{a_m}\circ\cdots\circ x_{a_{n-1}}(y)
        \qquad(n\ge m,\ \operatorname{rank}(y)<\kappa_{a_n})
$$

给出。右侧最终不变。$d_m$ 及其在 $X_A$ 上的正扩张是 03 的 $I_m$ 在 $\Pi_f$ 下的像（各取适当限制），从而

$$
    D_m^A:X_A\to X_*,\qquad
    D_m^A(z)=\bigcup_{\gamma<\lambda}d_m(z\cap V_\gamma)
$$

是初等映射，且 $X_*=\bigcup_m D_m^A\,''X_A$。在 $M$ 中用同一公式定义 $D_m$，输入放宽为 $X$。令

$$
      W_A=\bigcup_{m<\omega}D_m\,''X .
$$

则

$$
      X_*\prec W_A,\qquad D_m:X\to W_A\text{ 初等},\qquad
      \bigcup W_A=Y.
      \tag{1}
$$

为说明所用语言，$Y$ 在 $M_A$ 中大小为 $\lambda$。事实上 $Y=\bigcup_m d_m\,''V_\lambda$，且有 $V_\lambda$ 的 $\lambda$ 枚举。用一个固定的双射 $\lambda\to Y$ 将 $Y$ 的隶属关系、平坦配对、以及全部 $d_m$ 的求值关系一并编码在 $X_A$ 中。$Y$ 的子集用其下标集编码，故 $D_m$ 以及 $W_A$ 的成员关系和隶属关系都是 $X$ 上的解释，用相同的代码在 $X_A$ 上给出 $D_m^A$ 及 $X_*$。对每个给定公式作翻译，07 就给出前两项。最后一项由 $Y\subseteq X_*$ 和 $W_A\subseteq\mathcal P(Y)$。特别 $W_A$ 传递，且它的每个元素在任意 $\gamma<\lambda_*$ 处的有界截段均在 $Y$ 内。后一断言也可直接从 $X_*$ 搬运。

若 $A$ 余无限，则 $W_A\supsetneq X_*$。事实上对 $z\in X\setminus X_A$，若 $D_0(z)\in X_*$，则其 $Y$ 下标代码在 $X_A$ 中。由 07 在 $X_A$ 中也有一个原像，与 $D_0$ 单射矛盾。

## 2. 新序列及其所有有界投影

记 $\lambda_i=k^i(\lambda)$。取 $B=\omega\setminus A$ 无限，按递增次序写成 $\langle b_i:i<\omega\rangle$，令 $r_i=|A\cap b_i|$。由 [04](04-intermediate-models.md) 有 $\vec\kappa_B\notin X_A$，故

$$
     z=D_0(\vec\kappa_B)\in W_A\setminus X_*,\qquad
     z(i)=x_{a_0}\circ\cdots\circ x_{a_{r_i-1}}(\kappa_{b_i}).
     \tag{2}
$$

序列用平坦图表示。$r_i>0$ 时 $\lambda_{r_i-1}<z(i)<\lambda_{r_i}$，因每个 $x_a$ 把自身临界点送到 $\lambda$，把 $\lambda_j$ 送到 $\lambda_{j+1}$。这后一事实也可从 $x_a\cdot x_a=i_*$ 得出。

对任意 $\eta<\lambda_*$、任意 $F:\omega\times\lambda_*\to\eta$ 属于 $P$，均有

$$
         \langle F(i,z(i)):i<\omega\rangle\in P.
$$

事实上 $F$ 的图在 $X_*$ 中。由 (1)，$W_A$ 对该图与 $z$ 的逐坐标求值列封闭，因为同样的全称断言在 $X_*$ 中成立。所得序列有界，故在 $Y$ 内。投影也可用整个有限前缀，因为有限元组照样可由低秩对象编码。

## 3. 从稀疏重编号得到平方根

写 $t=\Pi_f\restriction V_\lambda\in X$，由 07 有初等自嵌入 $t^+:X\to X$。令

$$
    T=D_0(t)\in W_A.
$$

按 (1) 对每个固定的公式搬运初等性，$T^+:W_A\to W_A$ 是初等自嵌入。又

$$
   D_0(t^+(z))=I_0(z)=T^+(D_0(z))\qquad(z\in X).
   \tag{3}
$$

第一等式利用 $\Pi_f(I_0\restriction X)=D_0^A$ 及 $I_0(z)$ 被 $\Pi_f$ 固定。这里每个 $I_0(z)$ 被所有有限 $j_n$ 固定，故被其在 $G$ 上的逐点稳定值固定。第二等式是应用运算的定义经 $D_0$ 搬运。

特别有

$$
        T\cdot T=I_0(t)\in X_*.
$$

$T$ 自身却不属于 $X_*$（$B$ 无限）。事实上若 $t\in X_A$，可如下用 $\vec\kappa_A$ 恢复完整临界列。$t(\kappa_n)=\kappa_{a_n}$，所以在 $M_A$ 中以 $t$ 为参数取该序列的唯一逐项原像，即得 $\vec\kappa$，与 04 矛盾。由第 1 节的原像论证 $D_0(t)\notin X_*$。

若 $b_0=\min B$，则 $\operatorname{crit}(T)=D_0(\kappa_{b_0})=z(0)$。写 $\lambda_n=D_0(\kappa_{a_n})$，可得更完整的交错作用

$$
      T(z(i))=\lambda_{b_i},\qquad
      T(\lambda_n)=\lambda_{a_n}.
$$

这里 $\lambda_n=D_0(\kappa_{a_n})$ 是用 $\Pi_f$ 搬运 $I_0(\kappa_n)=\lambda_n$ 得到的，$\lambda_n$ 被 $\Pi_f$ 固定。

## 4. 一列属于 $W_A$ 的根

令 $p_r=x_{a_0}\circ\cdots\circ x_{a_{r-1}}$，取 $p_0=\operatorname{id}_Y$。定义

$$
         y_i=p_{r_i}^+(x_{b_i})\in X_*.
$$

整列 $\vec y$ 属于 $W_A$。为证此事，记 05 中 $e_m=\Pi_{f_m}$，其中 $f_m$ 枚举 $A\cup m$。则有

$$
    D_{r_i}^A\bigl(e_{b_i+1}(i_{b_i})\bigr)=x_{b_i}.
$$

事实上把 $I_{b_i+1}(i_{b_i})=x_{b_i}$ 由 $e_{b_i+1}$ 搬运，右端不动。左端的映射用根的尾复合公式计算，前 $b_i+1$ 项以后正是从 $a_{r_i}$ 开始的尾部。于是

$$
    y_i=D_0\bigl(e_{b_i+1}(i_{b_i})\bigr),
$$

用同样的有限复合公式。括号内整列低秩图可在外界编码于 $X$，故 $\vec y\in W_A$。每个 $y_i$ 的临界点是 $z(i)$，且

$$
     y_i\cdot y_i=i^{*}_{r_i},\qquad
     i^{*}_0=i_*,\quad i^{*}_{j+1}=i^{*}_j\cdot i^{*}_j .
$$

这由 $x_a\cdot x_a=i_*$ 及 $x_a\cdot i^{*}_j=i^{*}_{j+1}$ 归纳得到。

还有逐点最终稳定的复合式

$$
       T=\lim_{\ell\to\omega}y_0\circ\cdots\circ y_{\ell-1}.
       \tag{4}
$$

验证时要注意 (3) 在 $D_0$ 的值域上给出等式，单靠该式不能推出两个映射在整个 $Y$ 上相等。可直接在 $V_\lambda$ 上用 05 的分解

$$
      e_m=e_{m+1}\circ j_m\qquad(m\notin A)
$$

（只对遗漏位置插入相应因子）。对 $b_i\in B$，写 $t_i=e_{b_i+1}(i_{b_i})$，由初等性在 $V_\lambda$ 上有 $e_{b_i}\restriction V_\lambda=t_i\circ(e_{b_i+1}\restriction V_\lambda)$。迭代，并用充分晚的 $e_m$ 在给定低秩点上恒等，即得 $t=\lim_\ell t_0\circ\cdots\circ t_{\ell-1}$。该断言在 $X$ 上可表达，施 $D_0$ 后得到 (4)。
