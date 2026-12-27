# 多个根的普通复合和有界种子支配

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [81](81-root-domination.md)–[82](82-square-root-rigidity.md) 的一般 I1 环境。写 $j_0=j$、$j_{r+1}=j_r\cdot j_r$，$k^n$ 表示普通复合幂。$X$ 上正延拓的取值也简写作低图取值。本稿定义的全部有界种子模型均用 [57](57-i1-bounded-ultrapower.md)。

## 1. 不同长度的比较

设 $n\ge1$，$p,y$ 为两张 I1 低图，满足

$$
     p\cdot p=k^n,\qquad p\cdot k=k_n,\qquad
                 y\cdot y=k,\qquad B(p)\subseteq B(y).
                                                                    \tag{1}
$$

则

$$
                    p(\alpha)\ge y(\alpha)\qquad(\alpha<\mu).
                                                                    \tag{2}
$$

这里 $k$ 也为 I1 低图，所有临界列共尾于 $\mu$。

固定 $n$，若失败，在 $L(X)$ 内对**所有**允许的 $(p,y,k)$ 取最小的违例 $\alpha$。在 $X$ 中沿 $p^+$ 搬运 (1) 的等式和底集包含。令

$$
               p'=k^n,\qquad y'=p\cdot y,\qquad k'=k_n .
$$

则这三者也满足 (1) 及

$$
                      p'(p(\alpha))<y'(p(\alpha)).
$$

三者均在 $B(y)$ 中，因它们都是 $p$ 的逐点像。按 81 §2，它们在 $L(B(y))$ 中仍满足 (1) 和相应的 I1 条件，且违例输入 $p(\alpha)<y(\alpha)$。沿 $b_y$ 反映，得到低于 $\alpha$ 的新违例，矛盾。此处只用到 $p$ 作用后的三张低图都在 $B(y)$，并未假定 $k^n$ 和 $k_n$ 是同一张图。

还有一条不依赖 (2) 的反映公式。若有 (1)，则存在某张 $z$，满足

$$
       z\cdot z=y_n,\qquad B(y^n)\subseteq B(z).
                                                                    \tag{3}
$$

理由是上面 $(p',y',k')$ 的首尾两项满足

$$
                    p'=b_y(y^n),\qquad k'=b_y(y_n),
$$

其中 $b_y(y_n)=k_n$ 由 $b_y(y)=k$ 得到。若 $\operatorname{crit}p=\operatorname{crit}y$，则 $p(\operatorname{crit}y)=\operatorname{crit}(k^n)=\operatorname{crit}k=y(\operatorname{crit}y)$，此时还可要求 $\operatorname{crit}z=\operatorname{crit}y$。因为 $\operatorname{crit}y'=p(\operatorname{crit}y)=b_y(\operatorname{crit}y)$。

## 2. 有序元组

取 $k$ 的低图根组 $x_0,\ldots,x_{n-1}$，满足

$$
        \operatorname{crit}x_0<\cdots<\operatorname{crit}x_{n-1},
             \qquad x_i\in\operatorname{ran}x_j^+\quad(i<j).
$$

令 $p=x_0\circ\cdots\circ x_{n-1}$。则

$$
 \begin{aligned}
 B(p)&=\bigcap_{i<n}B(x_i),\\
 p\cdot x_i&=k_{i+1}^{\,n-i-1}(k_i),\\
 p\cdot p&=k^n,\qquad p\cdot k=k_n .
 \end{aligned}                                                     \tag{4}
$$

第一行因 $x_0$ 属于余下元组复合的有界种子底集，用 [80 式 (3)](80-bounded-mutual-obstruction.md) 逐次剥去最小项。第二行中较晚的根 $x_j$ 在 $x_i$ 上按 $k$ 作用，因 $x_j\circ x_j=k\circ x_j$。再说明多次作用。若 $j>i$，则 $k,x_i$ 都在 $x_j$ 的值域内，故各个 $k^m(x_i)$ 也都在其中。于是右侧 $n-i-1$ 个因子依次产生 $k^{n-i-1}(x_i)$。再施 $x_i$ 和前面各项，用 $x_h\cdot k_l=k_{l+1}$，得第二行。

最后 $p\cdot k=k_n$ 立即成立。第二行各因子的普通复合为 $k^n$，归纳时先取最左项 $k_1^{n-1}(k)$，余项乘积按归纳是 $k_1^{n-1}$，二者合成 $k_1^{n-1}\circ k=k^n$。这正是 $p\cdot p$。

因此对两组相同长度的上述元组，只要一个元组的全部有界种子底集的交包含于另一个元组的相应交，两个元组必逐项相同。由 (4) 和 82 得普通复合相等，然后用 (4) 第二行和正延拓单射性逐个解出每一项。

## 3. 对实际下标的应用

回到首次极限底集，取任意非空 $A\subseteq\omega$。在含 $X_*,R_A$ 的传递模型中用实际参数 $k=J_\omega|Y$ 定义

$$
             D_A^0=\{y\in X_*:y\text{ 为 I1 根},\
                         y\cdot y=k,\ R_A\subseteq B(y)\}.
$$

这里 $D_A^0$ 是低图集合，不是高图扩张 $D_A$。有

$$
                     \min\{\operatorname{crit}y:y\in D_A^0\}
                                   =\kappa_{\min A}.                 \tag{5}
$$

因为每张候选图都有 [79](79-hull-support.md) 的有限非空支撑 $F(y)\subseteq A$。以 $p=g_{F(y)}$ 的低图应用 (4)、(2)，得到
$\operatorname{crit}y\ge\operatorname{crit}p=\kappa_{\min F(y)}$。另一方面 $x_{\min A}\in D_A^0$。

更精确地，令 $i=\min A$，则

$$
            D_A^0\cap B_i=\varnothing
                 \quad\text{在临界点为 }\kappa_i
                           \text{ 的低图上}.
                                                                    \tag{6}
$$

取 $y$ 见证反例，选有限支撑 $F=F(y)$。由 (5) 必有 $i=\min F$。若 $F$ 单项，用 82 和 $x_i\notin B_i$ 即矛盾。否则令 $x=x_i$，$q=g_{F\setminus\{i\}}$ 的低图。$p=x\circ q$，故

$$
             B(p)=B(x)\cap B(x\cdot q).
$$

在 $L(B(x))$ 中，$B(x\cdot q)$ 的内部版本便为 $B(p)$，它包含于内部的 $B(y)$。而 $y\cdot y=k=x\cdot x$ 与 $\operatorname{crit}y=\kappa_i<x(\kappa_i)$ 都在该模型成立。沿 $b_x$ 反映，存在一个根 $z$，满足

$$
              z\cdot z=x,\qquad B(q)\subseteq B(z),\qquad
                         \operatorname{crit}z<\kappa_i .
$$

施 $x^+$ 得 $x\cdot z$ 是 $k$ 的根，且 $B(p)\subseteq B(x\cdot q)\subseteq B(x\cdot z)$。其临界点是 $\operatorname{crit}z<\kappa_i$，与 (5) 矛盾。

同样，若 $y\in D_A^0$ 的临界点为 $\kappa_i$，则 $x_i\notin B(y)$。否则用 $x_i$ 反取 $R_A$ 中的原像得到 $R_{A\setminus\{i\}}\subseteq B(y)$，与 (5) 或 57 矛盾。本稿未证明临界点最小的候选图唯一。
