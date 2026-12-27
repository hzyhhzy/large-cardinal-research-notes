# 55　一张由真测度任意逼近、却不可能由任何短外图直接导出的正规测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇的结论是 [54](54-one-more-seed-coordinate.zh-CN.md) 的两个嵌入假设下的 ZF 定理。只需封闭高度 $\Lambda$、在 $\Lambda$ 处的一张足够长的向外图以及一张 $V_\Lambda$ 非平凡初等自图。在首跳族下可由首式单独得到。这里的非真实指不存在任何高度的第一幂集外图以临界点本身作种子。逼近它的图则是真正的高秩段自图。

## 一　条件游戏和结论

对封闭的 $d<\Lambda$、$X\subseteq d$ 和 $\xi<d$，在 54 的 $G(d,\xi)$ 上增添一项要求。每个用于见证终局的 $F:V_\Gamma\to V_\Gamma$ 都必须满足

$$
                   X\in U_F,\qquad
                   U_F=\{A\subseteq d:d\in F(A)\}.
$$

记提问方无制胜策略为 $P(d,\xi;X)$。称 d 合格，若有一张 d 上非主、d 完备正规超滤 E，使

$$
                (\forall X\in E)(\forall \xi<d)\ P(d,\xi;X).
\tag{1}
$$

真图 $j:V_\Lambda\prec V_\Lambda$ 使其临界点合格，用它直接导出的测度即可。

**定理。** 取最小的合格 d。则每一张满足 (1) 的 E 均有下列性质。

1. 对任给 $X\in E$，有任意高的 $\Gamma<\Lambda$ 和临界点 d 的真初等自图 $F:V_\Gamma\to V_\Gamma$，满足 $X\in U_F$。还可一次要求 $U_F$ 和 E 在任何预先给定的、以 $V_d$ 的子集为指标的 d 上集合族中处处相同。
2. 不存在任何序数 L 和初等嵌入

$$
                  p:V_{d+1}\prec V_{L+1},\qquad
                  \operatorname{crit}(p)=d,\qquad
                  E=\{X\subseteq d:d\in p(X)\}.
\tag{2}
$$

3. 有一张明确的表 $Q\subseteq V_d$，在每个低处封闭 e 上给出一族 $\mathcal I_e\subseteq\mathcal P(e)$。每张 e 上非主 e 完备正规超滤都含有 $\mathcal I_e$ 的某个成员。然而对每个 $X\in E$，有

$$
                \boxed{\quad
                  \{e<d:X\cap e\notin\mathcal I_e\}\in E .
                \quad}
\tag{3}
$$

以上在外部世界成立。第 2 项不只排除 $V_\Lambda$ 内出现的图。

## 二　低处失败一定不能沿 E 返回

对 $e<d$ 封闭、$A\subseteq e$ 和 $\xi<e$，定义

$$
          Q(e,A,\xi)\iff\neg P(e,\xi;A),\qquad
          \mathcal I_e=\{A\subseteq e:\exists\xi<e\ Q(e,A,\xi)\}.
$$

非封闭 e 填空。Q 的关系码是 $V_d$ 的子集，尽管计算它要用整个 $\Lambda$ 上的游戏。d 的最小性立即给出每个低处正规超滤都与当处的 $\mathcal I_e$ 相交。

假如 (3) 对某个 $X\in E$ 失败，按正规性应用最小失败位置这个退缩函数，得到一个固定的 $\xi<d$ 使

$$
                     T=\{e<d:Q(e,X\cap e,\xi)\}\in E .
$$

用 $P(d,\xi+1;X\cap T)$。对每个 $e\in T$ 收集击败 $P(e,\xi;X\cap e)$ 的策略，按 54 第二节同时模拟，只模拟这些 e。仍在 $e+\xi+1$ 处登记失败高度界 $B_e$，对其他 e 补零。

取成功局及 54 第三节的两张图 $F_*,F$。它们现在还满足

$$
                d\in F(T),\qquad
                d\in F_*(X),\qquad F(X)\cap d=X .
$$

在 54 第四节被搬运的存在断言中，另加 $e\in T$ 和 $X\cap e\in U_G$。上面的等式说明 $G=F_*$、$e=d$ 仍然是搬运后的见证。其余序数界均不变。沿 F 拉回就得某个 $e\in T$ 的禁止见证，矛盾。这证明 (3)。

## 三　即使第一幂集上的直接实现也不行

设有 (2)。以下是 $V_{d+1}$ 中以 Q 为一个参数的单一断言。

$$
  \begin{gathered}
   \text{对每个封闭 }e<d\text{ 和每张 e 上的非主 e 完备正规超滤 W，}\\
                     \exists A\in W\ \exists\xi<e\quad Q(e,A,\xi).
  \end{gathered}
$$

它在第二节已经证明。这里只读 Q 的成员关系，完全不在 $V_{d+1}$ 内重新计算策略。所有低处超滤和校验正规性所需的集合都是完整的。

沿 p 搬运，在 $e=d$、$W=E$ 处得某个 $A\in E$、$\xi<d$ 使 $p(Q)(d,A,\xi)$。用 $p(A)\cap d=A$ 读回，得到

$$
                  \{e<d:Q(e,A\cap e,\xi)\}\in E,
$$

与第二节冲突。可见阻碍来自整张低处失败表及其对任意正规测度的检验。仅将一条已经选好的低处测度序列向上搬运，不会自动给出此处所用的全称断言。

## 四　一次保留全部低处标签

先说明 E 对任何由 $I\in V_d$ 编号的已给交封闭。设 $A_i\in E$，按

$$
                    \alpha\longmapsto\{i\in I:\alpha\in A_i\}
$$

分型。各型按第一次出现可良序，型数小于 d，否则 $\mathcal P(I)$ 的一个子集可以满射到 d。由 d 完备性某一型属于 E，它只能是整个 I。故交仍属于 E。

给定 $X_z\subseteq d$，$z\in J\subseteq V_d$，取 $Y_z$ 是 $X_z$ 与其补集中属于 E 的一边。对 $\alpha<d$ 记

$$
                    C_\alpha=\bigcap_{z\in J\cap V_\alpha}Y_z .
$$

由上一段 $C_\alpha\in E$。对角交 $C=\Delta_{\alpha<d} C_\alpha$ 也属于 E。凡是包含 C 的非主正规 d 完备超滤，都在所有 $X_z$ 上同意 E，因为每个 $Y_z$ 包含 C 的一段尾部。故以 C 输入 (1) 就有第一节的同时逼近结论。实际上对每个位置的游戏都可以加上这整批约束。

作为一项后果，给定任意 $Z\subseteq V_d$、任意固定自然数 n 及任意一阶公式 $\varphi$，若

$$
                       (V_{d+\omega\cdot n},\in,d,Z)\models\varphi
$$

且取 $n>0$，则使

$$
               (V_{e+\omega\cdot n},\in,e,Z\cap V_e)\models\varphi
$$

的 $e<d$ 组成 E 大集。若否，取补集为输入，得一张充分高的 F。把反射点集沿 F 搬运，在 d 处用 $F(Z)\cap V_d=Z$ 即矛盾。有限个低参数同理。这种逐个真值反射并未给出第三节所需的整张超滤选择。

## 五　还能同时搬运任意低处的正确性检验

给定任意真值表 $\mathcal T\subseteq V_d$，可把它作为第四节的一个参数 Z。例如对每个低处 $X\subseteq V_e$ 和自然数 m 记录是否存在某类高图，允许计算本身超出 $V_d$。沿一张真图 F 搬运时，$F(\mathcal T)$ 在 d 处的读数由 $U_F$ 决定。对每个事先指定的 $A\subseteq V_d$，有

$$
   F(\mathcal T)(d,A)
      \quad\Longleftrightarrow\quad
    \{e<d:\mathcal T(e,A\cap V_e)\}\in U_F .
$$

故对任给的 $V_d$ 下标族，可以使这些读数同时等于 E 的读数。取 $\mathcal T=Q$ 时，若要求在 d 处对所有 $A\in E$ 同时照此判断，就会与第三节的全称断言冲突。因此 (3) 在逐项与整族之间给出了一个具体的分界。
