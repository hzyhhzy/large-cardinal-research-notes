# 114　一批共同作用如何保证内模型中的正则性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[26](26-inner-feedback-model.md) 利用一个最小目标构造内模型，并在该模型中把外部可数共尾的 $K_d$ 变为正则。这里要加入其他高度的真实共尾列。只要一批自图仍能同时固定新增参数，就能保留正则性。这一版只用单个 $d$ 处的 $10$ 数据，无需 $10$ 的最小目标。

## 一　条件

在封闭的 $V_L$ 内选定

* 一张 $e:V_{d+\omega\cdot2}\prec V_{H+\omega\cdot2}$，临界点 $d$，$e(d)=H<L$，及 $D=U_e$，其中 $P(d,D)$ 成立。
* 一个额外参数 $F\in V_L$，取 $F$ 为低秩下标集上的一张表，表值是序数的可数列或它与某个序数的有序对。下标集及各下标都在 $V_d$ 内。所有这些资料合在一起有界于 $L$。

记 $X=V_{d+1}$，$\mathscr U_d$ 是全部 $d$ 完备超滤，$K_d$ 使用旧稿 [25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的定义。以下为外部条件

$$
 \begin{split}
 (\ast)\qquad&\text{任给 }x\in X,\ \xi<d\text{ 及有限个 }\alpha_\ell<L,\text{ 有 }Q:V_L\prec V_L,\\
      &\xi<\operatorname{crit}(Q)<d,\quad
          Q(d)=d,\quad Q(F)=F,\quad Q(x)=x,\quad Q(\alpha_\ell)=\alpha_\ell.
 \end{split}
$$

若表有序数标签，要求 $Q$ 逐项固定各下标及表值。取 $\xi$ 超过下标集的秩，就有这个性质。下面只用这些外部图，不假定它们作为元素属于目标内模型。

在 $V_L$ 内取

$$
                          N=L(X,\mathscr U_d,F)
$$

即从这些参数的传递闭包开始，逐层取带有限参数的可定义子集。它是同一高度的传递 ZF 模型。本文证明

$$
 \boxed{\quad
   N\models P(d,D),\qquad
   N\models K_d=\Theta(X)=\operatorname{cf}K_d,\qquad
   N\models\neg\exists s:V_{d+1}\prec V_{J+1}\,
                                (\operatorname{crit}(s)=d).\quad}        \tag{1}
$$

中间的 $K_d$ 仍是外部可数共尾的那个序数。$J$ 在最后一项中也作存在量化。

## 二　哪些对象能被固定

旧稿 [24](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 和 25 所需的低临界点自图，可取 $P(d,D)$ 中一次响应成员 $u$ 的 $e(u)$，同 112 第二节。计算只涉及 $H$ 内的结构。于是每张 $B\in\mathscr U_d$ 属于 $\mathcal W_d$，并可由 $\rho_d(B)$ 和单个 $A\subseteq d$ 在对应层隔离。又

$$
                K_d=\sup_{B\in\mathscr U_d}\operatorname{otp}({}^dd/B)
                   =\sup_{B\in\mathscr U_d}(\rho_d(B)+1).
$$

两侧均没有最大项，每个超滤的函数商序型至少为其比较秩。

给定有限个 $N$ 中的元素和任意附加的 $x\in X$，可在 $(\ast)$ 中使它们全部被同一张 $Q$ 固定。逐层追溯各元素的定义只需有限棵有限树。初始对象除 $X,\mathscr U_d,F$ 本身外，超滤可用上一段的秩和隔离集，表的各项及其传递闭包用下标及序数，其他低秩对象在 $X$ 中。合并有限个 $X$ 参数作一次输入即可。这样得到的 $Q\restriction N$ 是 $N$ 的初等自图，因为构造 $N$ 的参数都被保持，可在 $V_L$ 中逐公式相对化。

## 三　小收集和正则性的证明

先核对所需的小收集。给定一列非空的 $A_n\subseteq X$，在 $e$ 的目标中，实际的 $e[X]$ 同时命中各 $e(A_n)$，而且能由 $X\in V_H$ 编号。沿 $e$ 拉回，有 $\zeta<d$ 和一张 $I\to X$ 的表，同时命中各 $A_n$，其中 $I\subseteq V_\zeta$。用 $(i,y)$ 其中 $i\in I,y$ 属于第 $i$ 项，将整张表连同有效下标编码到一个 $V_d$ 子集。通过 $(\ast)$ 取保持这个码的 $Q$，同时要求临界点大于 $\zeta$。这样整表的每一项都被固定。

反设有 $G\in N$ 从 $X$ 的子集共尾到 $K_d$。取 $e$ 在 $d$ 处的标准检验列

$$
            s_0=d,\qquad
            D_n=\{Y\subseteq d:s_n\in e(Y)\},\qquad
            s_{n+1}=\rho_d(D_n).
$$

它由旧稿 25 给出，在外部共尾到 $K_d$。逐个 $n$ 考虑如下数据 $(x,f)$，可用一个 $X$ 的成员表示：

$$
 \begin{gathered}
      x\in\operatorname{dom}G,\qquad G(x)>s_{n+1},\qquad f:d\to d,\\
      \exists B\in\mathscr U_d\quad
       \rho_d(B)=\min\{\rho_d(C):C\in\mathscr U_d,\ \rho_d(C)>G(x)\},
                     \quad [f]_B=s_{n+1}.
 \end{gathered}
$$

末式指 $f$ 在函数商良序中的序号。由第二节，每个这样的数据集非空。

用小收集及第二节得到一张 $Q$，它固定 $G$，且对每个 $n$ 都固定至少一组这样的 $x,f$。不取任何候选序列。对该 $n$ 任取一组被固定的数据，$Q$ 固定 $G(x)$，于是固定所示最小秩。旧稿 63 的移动引理表明它逐点固定该秩的每个 $B$，所以固定 $[f]_B=s_{n+1}$。再用同一引理，$Q$ 固定 $D_n$，对所有 $n$ 成立。这与旧稿 [63](../../2026-12-25/main/63-countable-test.zh-CN.md) 矛盾，因 $Q\restriction V_d$ 非平凡，其固定点集会同时属于所有 $D_n$。

所以 $N$ 没有从 $X$ 的子集共尾到 $K_d$ 的函数。另一方面，$N$ 有全部 $d\to d$ 的函数和全部 $d$ 完备超滤。函数商的良序和序型相同，通过各商的序号映射，$K_d$ 下每个序数都是 $X$ 的部分满射像。因此 $\Theta^N(X)=K_d$，且 $K_d$ 在 $N$ 中正则。这没有把外部的可数共尾列加入 $N$。

## 四　保存支撑，排除内部短图

由 [09](09-external-coding.md)，每次 $P(d,D)$ 的响应都有一个 $X$ 内的外码，可在 $N$ 中解码。低处的真值、方程和测度检验都绝对，故 $N\models P(d,D)$。$d$ 封闭也在 $N$ 中保持。

若 $N$ 有最后一项所排除的 $s$，取第二节的一张 $Q$ 固定 $s$ 本身。由初等性，$Q\restriction N$ 固定在 $N$ 内由 $s$ 算出的旧稿 63 标准检验列。因此 $Q\restriction V_d$ 保持这些测度逐项的成员判定。它的图属于 $X\subset N$，所以可在 $N$ 内直接用 63 的对角计算得到矛盾。此处用的是内部的短图检验，不必假定 $N$ 的 $V_{J+1}$ 与外部相同。

由此得 (1)。另有一个便于后文引用的事实。对于任何 $Y\in N$，从 $Y$ 在 $N$ 中唯一定义出的对象仍在第二节的有限固定范围内。把额外表选成其他高度的共尾列时，允许它们在 $N$ 中真实共尾，同时本高度仍按第三节正则。
