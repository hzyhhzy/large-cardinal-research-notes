# 哪些输出列能从另一列恢复

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [75](75-shared-coordinates.md)。对非空有限 $S\subset\omega$ 设

$$
         h=\max S,\qquad p_S=g_{S\setminus\{h\}}(x_h),\qquad
                   \rho_S=\operatorname{crit}p_S .
$$

一套按 75 §3 选好的组和实际下标记为 $\mathcal A$。第 $n$ 组的实际因子位置、输出位置分别记为 $F_n,C_n$，末项为 $s_n-1\in C_n$。非空的 $C_n$ 并起来的递增枚举为 $(h_i:i<\omega)$。于是 $\mathcal A$ 实际给出的块为

$$
             S_i=(F_n\cap h_i)\cup\{h_i\},\qquad h_i\in C_n.
$$

写 $\vec p_{\mathcal A}=(p_{S_i}:i<\omega)$，$\vec\rho_{\mathcal A}$ 同理，$d_i=|S_i|-1$，$\delta_{\mathcal A}=\sup_i d_i$。记 $P[\vec u]=L(X_*,\vec u)$，$G[\vec u]=L(X_*,k|\Theta,\vec u)$，即相应的参数生成模型。下标的全部组合数据均在 $G,P$ 内。

## 1　判据

对任意非空有限集列 $\mathcal B=(T_i:i<\omega)$ 只要求 $\min T_i\to\infty$，不要求已有分组。定义
$\mathcal B\le\mathcal A$ 如下。

* 若 $\delta_{\mathcal A}=0$，则几乎所有 $T_i$ 都包含于 $\bigcup_n C_n$。
* 若 $\delta_{\mathcal A}>0$，则几乎所有 $T_i$ 都有某个 $n$ 及非空 $E\subseteq C_n$，使

$$
                    T_i=(F_n\cap\max E)\cup E .                  \tag{1}
$$

“几乎所有”一律指除有限项外。写 $\mathcal B\sqsubseteq\mathcal A$ 表示几乎所有 $T_i$ 都恰好是某个 $S_j$。

**定理。** 下列条件等价。

$$
 \begin{aligned}
        &\mathcal B\le\mathcal A,\\
        &\vec\rho_{\mathcal B}\in G[\vec p_{\mathcal A}],\\
        &G[\vec p_{\mathcal B}]\subseteq G[\vec p_{\mathcal A}],\\
        &P[\vec p_{\mathcal B}]\subseteq P[\vec p_{\mathcal A}].
 \end{aligned}                                                       \tag{2}
$$

特别地，若每组恰好一个输出且 $\delta_{\mathcal A}>0$，则 $\le$ 和 $\sqsubseteq$ 一致。此时判包含只需逐一查实际有限块是否相同。

## 2　必要性所用的等化子

对未使用的下标 $a\notin\bigcup_n(F_n\cup C_n)$，有

$$
       J_a(\vec p_{\mathcal A})=J_{a+1}(\vec p_{\mathcal A}).
                                                                    \tag{3}
$$

这是因为跳过 $a,a+1$ 时只在 $x_a$ 处有差别。对 $a\in F_n$，有

$$
       E_a^{s_n}(\vec p_{\mathcal A})=J_{s_n}(\vec p_{\mathcal A}).
                                                                    \tag{4}
$$

这里 $E_a^s=(J_{s-1}\circ\cdots\circ J_{a+1})\cdot J_a$ 如 [63](63-finite-range-division.md)。

为核对 (4)，较早组的低图、当前组中输出下标小于 $a$ 的低图均被两边固定。较晚组仅用 $x_i,\ i\ge s_n$，两图都把它们送到 $x_{i+1}$，用 75 式 (6) 的单因子情形。当前组中输出下标 $h>a$ 的低图在 $I_{s_n}[X]$ 内，而且属于 $v_a[X_*]$，因为其复合因子中包含 $a$，见 [迭代 23 §1](../iterations/23-iterated-root-support.md) 的值域交。对任意 $z=I_s(w)\in X_*$，

$$
                  E_a^s(z)=J_s(z)\iff z\in v_a[X_*]\quad(a<s).
$$

这与 [65 式 (7)](65-noncrossing-partitions.md) 的证明相同，使用 $E_a^s I_s=I_{s+1}E_a^s$、$J_s I_s=I_{s+1}J_s$ 及 63 式 (4)。从而得 (4)。

对于 $G[\vec p_{\mathcal A}]$ 的每个元素，(3)、(4) 在充分晚的所有相应下标都成立。确实每个元素可由有限个 $G$ 参数和 $\vec p_{\mathcal A}$ 在该模型中定义。若用到所加参数的传递闭包中的元素，除列本身外，其各个有序对及所有下层成员都已在 $G$。对任何固定 $u\in G$，由 [71 式 (2)](71-shifted-measures.md) 有用 $\mathscr R_0$ 和有限个 $x_h$ 的表示。充分晚的 $J_a,E_a^s$ 都固定这些参数，由 [73 §1](73-expanded-block-limit.md) 的计算，这里 $s>a$ 可以变化。故两边把模型的定义参数和所用参数送到相同对象，得所述等化。

## 3　从临界点读回块

假设 (2) 第二项。对充分晚的每个 $T=T_i$，所有相关 (3)、(4) 均可用于 $\rho_T$。这里若某个相交组的因子位置很早，则该组的最大元也有固定的上界，故由 $\min T_i\to\infty$ 可整体避开这些例外组。

由 [60 式 (4)](60-paired-supports.md)，$\rho_T$ 的相邻移位支撑正是 $T$，于是 (3) 排除了全部未使用下标。又由 [65 §4](65-noncrossing-partitions.md)，$\rho_T$ 的值域分划正好是单块 $T$，故 (4) 等价于对每个 $a\in F_n$ 有

$$
       T\cap[a,s_n)=\varnothing
       \quad\text{或}\quad
               a\in T,\quad a<\max T<s_n .                       \tag{5}
$$

当 $\delta_{\mathcal A}=0$ 时已足够。否则充分晚的每个组都以因子位置开头，因为各 $d_i$ 非降且最终正。取 $T$ 触及的第一个组，对它的首因子应用 (5)，知 $T$ 不能再触及其它组。其最大元不能是因子位置，否则 (5) 不能成立。而所有在最大元以前的因子都必须属于 $T$。这恰好得到 (1)。

反过来，(1) 允许仅用这一组已给的输出重算 $p_T$。令 $h=\max E$，则

$$
        p_T=\left(\bigcirc_{j\in E\setminus\{h\}}
                     p_{(F_n\cap j)\cup\{j\}}\right)^+
                                      (p_{(F_n\cap h)\cup\{h\}}). \tag{6}
$$

这是 [迭代 28 式 (5)](../iterations/28-seed-hulls.md)，即逐项用 $u\circ v=(u\cdot v)\circ u$ 把所有因子位置推到右边。若无因子，则对任意来自所用下标的 $T$ 直接使用 $x_j$ 即可。有限多个例外输出均在 $X_*$，计算所需的自然数编码在 $P$，故同时得到 (2) 的末两项。其余蕴涵直接由包含和取临界点得到。

## 4　纯模型的包含有一处区别

现在令 $\mathcal B$ 也来自 75 §3 的分组。对两套组都用该稿的 $R_y,R_z$ 并加相应上标。则

$$
 \begin{aligned}
    R_z^{\mathcal B}\subseteq R_z^{\mathcal A}
                  &\iff \mathcal B\le\mathcal A,\\
    R_y^{\mathcal B}\subseteq R_z^{\mathcal A}
                  &\iff \mathcal B\le\mathcal A,\\
    R_y^{\mathcal B}\subseteq R_y^{\mathcal A}
                  &\iff
              \begin{cases}
                 \mathcal B\le\mathcal A,&\delta_{\mathcal A}<\omega,\\
                 \mathcal B\sqsubseteq\mathcal A,&\delta_{\mathcal A}=\omega .
              \end{cases}
 \end{aligned}                                                       \tag{7}
$$

若 $\delta_{\mathcal A}=\omega$，则任何 $R_z^{\mathcal B}$ 都不包含于 $R_y^{\mathcal A}$。

先由 72–75 知

$$
 R_z^{\mathcal A}=
 \begin{cases}
    G_{\delta_{\mathcal A}}[\vec p_{\mathcal A}]=R_y^{\mathcal A},
                                              &\delta_{\mathcal A}<\omega,\\
    P[\vec p_{\mathcal A}],                    &\delta_{\mathcal A}=\omega .
 \end{cases}                                                        \tag{8}
$$

有限时 $d_i$ 最终恒为 $\delta_{\mathcal A}$，故改变有限开头即可。无穷时用 74 式 (2)。各 $R_y^{\mathcal B}$ 都含 $\vec\rho_{\mathcal B}$，各 $R_z^{\mathcal A}$ 都包含于 $G[\vec p_{\mathcal A}]$。由 (2) 得 $\le$ 的必要性。又 $\mathcal B\le\mathcal A$ 蕴涵 $\delta_{\mathcal B}\ge\delta_{\mathcal A}$，因为输出块若具有形式 (1)，其长度至少是该组最大所选输出的原有长度。因此 (6)、(8) 及 $G_e\subseteq G_d$（$d\le e<\omega$）给出前两行和有限情况下第三行的充分性。若 $\delta_{\mathcal A}=\omega$，由 74 式 (2) 有 $R_y^{\mathcal A}\cap P=G_\omega\subsetneq P$，故它不包含任何 $R_z^{\mathcal B}$。

最后处理无穷时第三行。$\mathcal B\sqsubseteq\mathcal A$ 给出 $\vec y_{\mathcal B}$ 是 $\vec y_{\mathcal A}$ 的子列，允许有限例外，均在 $G_\omega$ 中。反设已有包含，且 (1) 中无穷多次有 $|E|\ge2$。对这些 $T=T_i$，置 $h=\max E,\ e=|T|-1$。则 $e>|F_n\cap h|$，且这些 $e$ 趋向无穷。在 $\mathcal A$ 的合列中，记 $a$ 为标准种子 $t_{e-1}$ 所在的位置，$\gamma_j=\operatorname{crit}z^{\mathcal A}_j$。有

$$
                \gamma_a=\lambda_{e-1}<\rho_T<\gamma_{a+1}.       \tag{9}
$$

下界由 71 §3。若下一位置为 $t_e$，上界直接成立。否则下一位置是高度 $e$ 的输出，它在 $h$ 之后。如果属于更晚的组，则整个块都晚于 $T$。若仍属于同一组，则它的块由 $F_n$ 的前 $e$ 项及更晚的该输出构成。相比之下，$T$ 中在 $h$ 以前掺入了至少一个先前输出，而所有小于 $h$ 的因子都已选入。故 $T$ 按递增枚举的字典序严格较小。用 iterate 23 §3 得上界。

在 $\widehat H_z^{\mathcal A}$ 的目标中用其原始见证列 $J'_j$，临界列为 $\gamma_j$。每个属于 $R_y^{\mathcal A}$ 的对象，在充分晚的标准种子位置 $a$ 都满足 $J'_a(u)=J'_{a+1}(u)$，见 [迭代 11](../iterations/11-equalizers.md) 的必要性，或直接由 (3) 对子列的证明沿 $\widehat H_z^{\mathcal A}$ 搬运。但 (9) 意味着 $J'_a$ 移动 $\rho_T$ 而 $J'_{a+1}$ 固定它。于是 $\vec\rho_{\mathcal B}\notin R_y^{\mathcal A}$，矛盾。故只有有限例外，(7) 得证。
