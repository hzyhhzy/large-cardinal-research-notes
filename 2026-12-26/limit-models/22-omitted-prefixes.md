# 余无限遗漏与双向初段读取

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [主稿 26](../main/26-independent-roots.md)、[29](../main/29-support-of-lifts.md)、[30](../main/30-ordinal-support.md) 的原始底集。设 $A\subseteq\omega$，且

$$
 u\in D_A,\qquad u(X_*)=X_*,\qquad u(k|\theta)=k|\theta
$$

是原 $H=L_\theta(X)$ 上的真见证。仍用 $u$ 表示它在 $M$ 上的 proper 延拓。记

$$
   y_j=u(x_j),\qquad
   p_i=g_{A\cap i},\qquad z_i=p_i(\kappa_i)\quad(i\notin A).
$$

这里 $p_i$ 是下标从小到大、最小者在最外的普通复合。下面用到 $u(p_i)$ 时只取 $W=V_{\lambda_*}^P$ 上的低图，即把每个 $x_a$ 换成 $y_a$。这个图属于 $X_*$。

在 $M$ 内，$\vec x,\vec y$ 都是 [iterations 03](../iterations/03-prikry-presentation.md) 的 $Q$ 泛型序列，且 $G[\vec x]=M=G[\vec y]$。这是保留定义参数后施初等性的结果。以下不假定 $G\subseteq G_u$。

## 1　逐个遗漏位置的两个必要条件

对每个 $i\notin A$ 且 $\kappa_i>\operatorname{crit}(u)$，有

$$
 \begin{split}
   &\exists a\in A\cap i\quad x_a\notin\operatorname{ran}(y_i^+),\\
   &\exists b\in A\cap i\quad y_b\notin\operatorname{ran}(x_i^+).
 \end{split}                                                     \tag{1}
$$

这里 $x_i^+,y_i^+$ 是在 $X_*$ 上取有界限制之并得到的作用。任给固定的有限下标集，两个存在量词在充分大的遗漏处都只能由该集以外的下标见证。

由主稿 30，对 $\alpha\le\kappa_i$ 有 $p_i(\alpha)\in Y_A$。对 $A\cap i$ 用有限复合的值域公式，对 $a\in A\setminus i$ 有 $a>i$，剥去外面的低下标因子后用 $\alpha<\kappa_a$。于是

$$
             p_i(\alpha)=u(p_i)(u(\alpha))
                      \qquad(\alpha\le\kappa_i).                 \tag{2}
$$

同理 $z_i\notin R(v_i)$，因为 $\kappa_i\notin R(v_i)$。由根的等值判据 $x_i(z_i)\ne k(z_i)$。保留 $k|\theta$，并用 $u(z_i)=z_i$，给出

$$
                         y_i(z_i)\ne k(z_i).
$$

所以 $z_i\notin\operatorname{ran}y_i$，因为在自己的值域上应用平方根与 $k$ 的作用相同。现在 $\operatorname{crit}(y_i)=u(\kappa_i)>\kappa_i$，最后一个不等式由 $u$ 的临界列共尾于 $\lambda$ 给出。如果所有 $x_a$ 都在 $y_i^+$ 值域，有限次求值便把 $p_i(\kappa_i)$ 放进 $y_i$ 的值域，矛盾。这证明第一行。

反过来，若所有 $y_b$ 都在 $x_i^+$ 值域，因 $a<i$ 时 $x_a$ 本来也在该值域中，故 $p_i,u(p_i)$ 两个低图都在值域中。对 $\alpha<\kappa_i$，从 (2) 左侧及右侧的单射取唯一原像，有

$$
                        u(\alpha)\in\operatorname{ran} x_i\cap\lambda
                                    =\kappa_i .
$$

这会使 $\kappa_i$ 对 $u$ 封闭，和临界列共尾矛盾。最后，任何固定 $c\in X_*$ 都在两列各自充分晚的项的 $+$ 值域中，这是细性及泛型性。因此 (1) 的见证逃离每个固定的有限集。

## 2　初段解码的阻碍

给 $G$ 内的任意两个函数 $F,H:Z^{<\omega}\times\omega\to X_*$，对充分大的每个 $i\notin A$ 都有

$$
 \begin{split}
       \{x_a:a\in A\cap i\}&\not\subseteq
                       \{F(\vec y|i,n):n<\omega\},\\
       \{y_a:a\in A\cap i\}&\not\subseteq
                       \{H(\vec x|i,n):n<\omega\}.
 \end{split}                                                      \tag{3}
$$

事实上对 $t\in Z^{<\omega}$，要求 $F(t,n)$ 对每个 $n<\omega$ 在下一项的 $+$ 值域中给出 $Q$ 大集。由 [14 式 (1)](14-prikry-commutation.md) 对 $t$ 取对角交。合法性使充分晚的 $y_i$ 对 $t=\vec y|i$ 满足这个要求。同样用于 $H$ 和 $x_i$，再用 (1) 即得。

同一结论允许在解码时使用任意固定的有限个 $X_*$ 参数，或一列属于 $G$ 的这样的参数。还允许使用任意更短的前缀，只需把所用长度编码入 $n$。

特别地，取 $G$ 名字 $\tau,\sigma$ 使

$$
                        \vec x=\tau[\vec y],\qquad
                        \vec y=\sigma[\vec x].
$$

在每个充分大的遗漏处 $i$，至少有一个 $a\in A\cap i$，使得 $\tau(a)$ 的实际值不由任何以 $\vec y|j,\ j\le i$ 为茎的条件决定。反向也有一个 $b\in A\cap i$ 满足对应陈述。证明是在每个茎和每个坐标处收集可强迫的 $X_*$ 值，因同茎相容所以至多一个，空缺处填入固定默认值。这给出 (3) 所需的地面函数。这里用的是原始茎与单一大尾集的强迫。

## 3　两个后果

1. 若 $A=\{a_0<a_1<\cdots\}$ 余无限，则不能有 $u(x_{a_j})=x_{a_{j+1}}$ 对充分大的所有 $j$ 成立。事实上此时除固定有限个例外，$A\cap i$ 中的全部 $x_a$ 已出现在 $\vec y|i$，违反 (3)。这个结论只指定保留下来的坐标，未要求 $u$ 在任何遗漏坐标上按下标平移。
2. 若有一个固定正整数 $d$，在某一方向每个充分大的保留下标 $a$ 的值都可由另一列长度 $a+d$ 的前缀经同一地面函数读取，则对每个充分大的遗漏处 $i$，必有 $a\in A\cap i$ 使 $i-a<d$。特别地 $d=1$ 排除余无限遗漏，一般的 $d$ 排除任意长的遗漏区间。证明用 (3)，把有限个初始例外作为参数放入读取函数。

(1)–(3) 允许两个方向同时需要更晚的坐标，故尚未排除任意的余无限 $A$。
