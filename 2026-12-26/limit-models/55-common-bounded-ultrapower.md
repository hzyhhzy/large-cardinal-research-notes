# 同一有界种子超幂在稀疏内外的逐项一致

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [43](43-sparse-approximation.md)、[迭代 09](../iterations/09-first-limit-enlargement.md)、[55](../iterations/55-bounded-seed-factors.md)、[57](../iterations/57-i1-bounded-ultrapower.md)。设 $A$ 无限，$M_A\subseteq M$。用 $V_\lambda$ 长度的函数，实际种子允许在适当的像秩段内取任意单点。称为有界种子超幂，沿用 iterate 55 的记号。

## 1　共同的低图

考虑两种给定 $e$ 的情形。

* $e=I_0^A|V_\lambda:V_\lambda\to W$，$W=V_{\lambda_*}^P$，令 $Y=W$。
* $e:V_\lambda\to V_\lambda$ 是 $M_A$ 中的低图，其正扩张是 $X_A$ 的初等自嵌入，令 $Y=V_\lambda$。例如可以用 $J_j^A$ 的低图。

在两种情形都要求 $e$ 共尾，且 $Y$ 在 $M_A$ 内可由 $\lambda$ 枚举。$e^+$ 限于 $X_A$ 的作用和放到整个 $X$ 的作用区分写为 $e_A^+,e_M^+$。对第二种情形，由 $X_A\prec X$ 逐公式可得 $e_M^+$ 也初等。第一种按 iterate 09 得 $e_M^+:X\to W_A$ 初等。记 $N_0=M_A,N_1=M$ 和 $X^0=X_A,X^1=X$。置

$$
       E_j=\{(e_{N_j}^+ f)(y):
                       f:V_\lambda\to X^j\text{ 属于 }N_j,\ y\in Y\}
              \quad(j=0,1).                                     \tag{1}
$$

这里 $e_{N_0}^+$ 指 $e_A^+$，函数用低秩平坦图编码。则存在按同一规则形成的初等映射

$$
         b_j:N_j\longrightarrow D_j=L(E_j),\qquad
          b_j|X^j=e_{N_j}^+,\quad b_j(X^j)=E_j,\quad
          b_j(V_\lambda)=Y ,
$$

并且

$$
                 \boxed{\ b_1|M_A=b_0,\qquad
                         b_1(X_A)=E_0,\quad D_0\subseteq D_1.\ }   \tag{2}
$$

尤其在 $M$ 中把 $M_A=L(X_A)$ 送过去得到的内部类就是 $D_0$。这与仅在共同的底集成员上作用相同有区别。

## 2　证明

有界种子代表是 $(f,y)$，$y\in Y$，$f:V_\lambda\to N_j$ 为模型内集合函数。对有限元组用平坦配对。公式真值以

$$
          y\in e^+\{v\in V_\lambda:N_j\models\varphi(f(v))\}
$$

计算。用 $\lambda$ 选择给出 Łoś 归纳。在集合大小的秩界内取商，对取前驱封闭，参见 iterate 55、57。对 $N_0$ 直接由两稿给出良基性和坍缩计算。

固定 $y\in Y$，取 $\eta<\lambda$ 使 $y\in V_{e(\eta)}^Y$。此处 $V_{e(\eta)}^Y$ 指 $Y$ 计算的相应秩段，$Y=W$ 时为 $V_{e(\eta)}^P$。判定单个集合是否落入该种子超滤子时，只须先截到 $V_\eta$，再按 $e$ 作用。因两模型的低部相同，这个截断后的超滤子也相同，并且在 $M$ 对可数交封闭。后一条也可直接对 $V_\eta$ 的子集列施 $e$。

给定旧集合 $Z\in M_A$，$M$ 内的 $f:V_\lambda\to Z$ 由 43 的逐点逼近得一列 $f_m\in M_A$ 最终与之相等。在刚才的种子超滤子下，有一个 $f_m$ 与 $f$ 几乎处处相等。事实上若对所有 $m$ 都几乎处处不等，交起相应大集就违反逐点最终相等。因而

$$
          [(f,y)]_{N_1}=[(f_m,y)]_{N_1}.                         \tag{3}
$$

若 $f$ 只在大集上取值于 $Z$，先更改其它点即可。

特别，全部序数值代表在新商内都可换成旧代表。比较旧代表的相等、隶属关系只用同一低图，故两个序数商相同。这证明新商也良基。一般代表若有下降链，取秩即给出序数商中的下降链。这里无需在旧模型内同时选择新给定的一列代表，两个商的序数顺序按旧代表的对应在 $M$ 中已是同构。

再看旧代表 $(f,y)$ 的任意新前驱。它有一个代表 $(h,z)$，把两个低点打包后可令 $h$ 的值在大集上属于旧集合 $\bigcup\operatorname{ran}f$。于是按 (3) 改为旧代表。故旧代表全体在新商里对前驱封闭，两个坍缩在旧代表上逐项相同。对常值函数即得 (2)。由恒等函数表示每个 $Y$ 中的点，再看全部 $V_\lambda$ 子集上的作用，即得原先的 $e^+$ 及 (1)，而目标是 $L(E_j)$ 因源满足 $V=L(X^j)$。构造在 $M$ 内也可由低图作集合坍缩逐层定义。

## 3　共同的低集合与强迫

令 $\nu=(\lambda^+)^M$，$\mu$ 取 $Y$ 的高度。则

$$
      b_0(\nu)=b_1(\nu)=\nu,\qquad b_0(\Theta)=b_1(\Theta)=\Theta .
$$

两边均不小于原序数。反向，对 $\nu$ 用 $D_j\subseteq M$ 且 $\mu<\nu$ 在 $M$ 中可由 $\lambda$ 枚举，故不可能有 $D_j$ 中的 $\mu$ 到 $\nu$ 的满射。对 $\Theta$ 用 $E_j$ 在 $M$ 可由 $X$ 枚举，故 $D_j$ 不能有 $E_j$ 到 $\Theta$ 的满射。

有精确的交

$$
       E_1\cap M_A=E_0,\qquad
       D_1\cap M_A\cap\mathcal P(\gamma)
                    =D_0\cap\mathcal P(\gamma)\qquad(\gamma<\nu).  \tag{4}
$$

第一式中若 $z\in E_1\cap M_A$，用 $M_A$ 中的一个 $\lambda\to Y$ 双射，把 $z\subseteq Y$ 以及 $Y,e$ 的必要关系编码到 $X_A$。式 (1) 有一个实现是底集上的一阶判定。由 $X_A\prec X$，可在 $X_A$ 中找到所需的码，得 $z\in E_0$。反向用 (2)。第二式中在 $D_0$ 内取 $\mu$ 到非零 $\gamma$ 的满射，将 $\gamma$ 的子集拉回成 $Y$ 的子集用第一式，零序数平凡。对任何在 $D_0$ 里可单射到 $Y$ 的域都有同样的幂集交公式。

取 [迭代 16](../iterations/16-quotient-genericity.md)、[38](../iterations/38-quotient-homogeneity.md) 给的补位商 $\mathbb R_A\in M_A$ 和真正的 $M_A$ 泛型滤子 $H$，于是 $M=M_A[H]$。由 (2) 及 $b_1$ 的初等性，

$$
             D_1=D_0[b_1(H)],\qquad
          b_1(H)\ \text{对 }D_0\text{ 中的 }b_0(\mathbb R_A)
                    \text{ 泛型}.                                \tag{5}
$$

顶元决定所有旧参数语句的性质也逐公式传过去。因而 (5) 是 $D_1$ 的实际强迫表示，并且 $D_1$ 中以 $D_0$ 参数及序数定义的序数集都在 $D_0$。这里没有断言 $b_1(H)$ 相对于较大的 $M_A$ 也泛型，或把 (4) 扩大到无界秩。

## 4　完整绝对性的等价改写

下列要求等价。

* 存在初等映射 $h:M_A\to M$，固定全部序数和各个 $X_A$ 成员，$h(X_A)=X$。
* 存在初等映射 $H':D_0\to D_1$，固定全部序数和各个 $E_0$ 成员，$H'(E_0)=E_1$。

正向，$h$ 固定所有在 $M_A$ 可用 $\lambda$ 枚举其传递闭包的对象。用其良基外延码及唯一坍缩即可，特别 $e,Y$ 和各 $E_0$ 成员都固定。式 (1) 被送到 $E_1$，故限制到 $D_0$ 即可。反向，$H'b_0$ 和 $b_1$ 对每个共同的 $X_A$ 成员和序数相同。前者用 $H'$ 固定 $E_0$ 成员，后者用 (2)。由两张图的初等性，共同参数的任一固定公式在 $M_A,M$ 中真值相同，再按 [39 §3](39-stable-representations.md) 的码解释得到 $h$。

第二种低图时，取 $e=F|V_\lambda$，$A$ 余无限。由 [54](54-small-complete-seeds.md)，$E_0$ 正是 $X_A$ 上全部对 $M$ 保持可数完备的 $F$ 种子。第一种低图时则 $E_0=R_A$，$D_0=L_A$ 正是 iterate 55 的模型。下稿专门处理这一种，给 (5) 另一种生成公式。
