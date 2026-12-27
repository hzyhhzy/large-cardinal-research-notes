# 62　固定参数的可定义闭包就是种子包，真实记录表自动精确搬运

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇把 [61](61-fixed-extensions-without-the-second-map.zh-CN.md) 再简化。在一张完整自图 $j:V_\Lambda\prec V_\Lambda$ 下，无须任何额外固定高点，亦无须把有限多次检验取交。使用 $\Lambda$ 封闭、$d=\operatorname{crit}j$ 封闭。第三节起才用 [56 第四节](56-decreasing-real-supports-and-regular-gaps.zh-CN.md) 的 $R(d)$。

## 一　对每个种子都有精确闭包式

记 $L=j(d)$，$\delta=\sup_n j^n(d)$，$\mathscr F=\{x\in V_\Lambda:j(x)=x\}$，$P(Y)=\bigcup_n j^n(Y)$。对每个 $\eta<L$ 置

$$
         H_\eta^j=\{j(f)(\eta):f:d\to V_d\}.
$$

可定义闭包在指定结构中用有限参数和逐条一阶公式求唯一值。则

$$
 \boxed{\quad
  H_\eta^j
    =V_L\cap\operatorname{dcl}^{V_\Lambda}(\mathscr F\cup\{\eta\})
    =V_L\cap\operatorname{dcl}^{V_\Lambda}
                             ((\mathscr F\cap V_{\delta+1})\cup\{\eta\}).
 \quad}
\tag{1}
$$

对正向，把 f 看作 $V_d$ 的子集。$P(f)$ 是 j 固定的函数，$P(f)(\eta)=j(f)(\eta)$，见 61 式 (1)。反向，若 $x\in V_L$ 是用 j 固定的参数 z 和 $\eta$ 由公式 $\varphi$ 唯一指定的值，就在每个 $\xi<d$ 上用同一公式对 $z,\xi$ 取唯一值，要求该值属于 $V_d$，否则填空。得到 $f:d\to V_d$。在 $V_\Lambda$ 中沿 j 搬运这条定义即得 $j(f)(\eta)=x$。此处取唯一值的公式在整个 $V_\Lambda$ 计算，秩限制只加在所得值上。

于是只要一个按 a 作成的表 $A(a)$ 对每个固定定义式由 z 和 a 唯一指定，且 $A(a)\in V_d$ 对 $a<d$ 成立，就有

$$
                       j(A|d)(d)=A(d).
\tag{2}
$$

这是 $A(d)$ 本身的精确等式。若对所有充分高的实际图有要求，量词在 $\Lambda$ 内跑遍所有相应的集合图，故同样适用。若要求存在一张定义域为整个 $V_\Lambda$ 的图，不能直接套 (2)。

## 二　真实的记录表和它的共同标记

对 $z\in\mathscr F$，令 $A_z(a)=\mathcal A_a(z)$ 是 [59 第一节](59-fixed-parameter-actual-rank-splitting.zh-CN.md) 的记录表。它列出固定 z、临界点 a、由任意高的集合自图真实给出的全部可数记录。在非封闭点或 $R(a)$ 失败时照旧填空。每项的秩低于 $a+\omega\cdot 2$。即使 z 的秩很高，这张表的值也很低。

这些记录完全可以在 $V_\Lambda$ 中由 $z,a$ 定义。所问的是对每个 $\gamma$ 是否存在极限高度 $\Gamma>\gamma$ 和 $V_\Gamma$ 上一张相应的集合图，它的记录等于所给记录。低处比较关系、初等性及真值只用各个有界的完整秩段。故把 $g=A_z|d$ 作为函数图编码，$g\subseteq V_d$，有

$$
           A_z(d)=j(g)(d)=P(g)(d),\qquad j(P(g))=P(g).
\tag{3}
$$

记 $z'=(z,P(g))$。任何充分高的自图 F 若临界点 d 且固定 $z'$，则

$$
                F(g)=P(g)\cap V_{F(d)},\qquad
                F(g)(d)=A_z(d)\in H_d^F.
\tag{4}
$$

这里的 $H_d^F$ 用种子 d，即过去按所处位置编号的 $H_0$。因此一次在 $V_{\delta+1}$ 中新增的标记就能让所有这样的 F 在其自己的首个种子包内读到原处的整张记录表。F 无须是 j 的限制，也无须在 $V_\Lambda$ 上初等。

## 三　直接对原处的每个实际记录分歧

以下设 $R(d)$。由 j 的固定极限点无界，有 $t_j\in A_z(d)$ 对每个 $z\in\mathscr F$ 成立。任取

$$
                t\in A_{z'}(d),\qquad W=t(0),\qquad X\in W.
$$

则有 $t\in C\subseteq A_z(d)$，所有记录的首项都含 X，且

$$
 \begin{split}
 \operatorname{otp}\{\rho_d(v(n)):v\in C,\ v|n=u|n\}
                  &=K_d\qquad(u\in C,\ n<\omega),\\
 \operatorname{otp}\bigl(\{\rho_d(v(n)):v\in C,\ v|n=t|n\}
                           \cap\rho_d(t(n))\bigr)&=\rho_d(t(n))
                           \qquad(n<\omega).
 \end{split}
\tag{5}
$$

证法只需选一张足够高、记录为 t、固定 $z'$ 的 F。由 (4) 直接使用 [59 第四节](59-fixed-parameter-actual-rank-splitting.zh-CN.md) 的稳定集证明，取其中的 $D=A_z(d)$ 即可。取 $t=t_j$ 时甚至直接用 j 和 (3)。

特别地令

$$
     m(z)=\min\{\rho_d(t(0)):t\in A_z(d)\},\qquad U=U_j.
$$

则

$$
  m(z)<m(z')<\rho_d(U),\qquad
     \sup_{Y\subseteq V_d}m(P(Y))=\rho_d(U).
\tag{6}
$$

首个严格不等式用 (5) 于达到 $m(z')$ 的记录，次个用 (5) 于 $t_j$ 且把 z 换成 $z'$。上确界等式同 60 第五节，利用 $P(f)$ 可指定任一 $\gamma<\rho_d(U)$ 的读数。61 第三节的长严格递增列也就可完全使用本节的版本。

还有精确的低处严格性。以 $\mathcal R_a(z)$ 记 $A_z(a)$ 的首项族，则

$$
              \{a<d:\mathcal R_a(z')\subsetneq\mathcal R_a(z)\}
                               \in U.
\tag{7}
$$

因为在 d 处由 (6) 已有严格性，而两张低处表沿 j 在 d 处恰是两张真实表。包含在每个 a 处都成立，严格性在 U 大集上成立。

若 $z=P(Y)$，可直接把 Y 和 g 编为一个 $Y^+\subseteq V_d$。固定 $P(Y^+)$ 与同时固定 $P(Y),P(g)$ 等价。这个等价对低处临界点也成立，因为只有两个自然数标签。所以 (6) 的继承步和 (7) 都可以一直在同一 $V_{\delta+1}$ 中进行，不增加参数的秩余量。

## 四　定义范围的分界

结合 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，令 $s_0=d$、$s_{n+1}=\rho_d(D^j_{s_n})$。对所有 n，

$$
 \operatorname{dcl}^{V_\Lambda}(\mathscr F\cup\{s_n\})\cap K_d
                                    =s_{n+1}.
\tag{8}
$$

这允许任意高的 j 固定参数，等号左边仍可改为仅允许 $\mathscr F\cap V_{\delta+1}$。故在第一步，$U_j$ 及 $\rho_d(U_j)$ 均不能由 d 和有限多个 j 固定参数在 $V_\Lambda$ 中定义，尽管包含 $U_j$ 的全部真实测度族却能如此定义。每个后续步骤也有相同的遗漏。

对 $V_\Lambda$ 外部给出的任意策略、真图及以它们作高阶量化得到的表，本篇没有自动的精确搬运。若只知道许多有界高度上的图，各自不在整个 $V_\Lambda$ 上初等，59 的额外高点反射仍有独立用途。
