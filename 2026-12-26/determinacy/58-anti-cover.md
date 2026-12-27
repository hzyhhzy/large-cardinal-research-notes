# 原始 canonical 模型中良序小集族的强反覆盖

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里仅假设外层 $V$ 满足 ZFC 和真类多个超紧，采用典范模型手稿的 $N=N^V$ 及 [02](02-external-games.md)、[03 第 2 节](03-reflected-games.md) 的外部连续前像确定性。**无需** $N$ 满足普遍弱准确定性。只处理通常的 $\omega$ 长游戏。可测基数 $\kappa$ 可以是真类超紧中最小者以下的任意可测基数。

## 1. 结论

设 $X\in N$，$\kappa$ 在外层可测。取外层任意单射 $e:\kappa\to X$ 和 $\kappa$ 上的正规测度 $U$。设 $\rho<\kappa$ 为基数，$\langle A_\xi:\xi<\eta\rangle\in N$，各项是 $X$ 的子集，满足

$$
                       |A_\xi\cap e[\kappa]|^V\le\rho .            \tag{1}
$$

则有 $H\in U$，使得

$$
                     \forall\xi<\eta\quad |A_\xi\cap e[H]|<\omega .
                                                                    \tag{2}
$$

可以对外层少于 $\kappa$ 个这样的族同时取同一个 $H$。$e,U$ 和这批族形成的集合都不必属于 $N$。

从而无论 $X$ 有多大，在它的任一外部大小 $\kappa$ 的子集中都可取大小仍为 $\kappa$ 的集，几乎避开给定良序族的每一项。尤其这个良序族不能覆盖全部可数样本，即不能对每个 $s\in[X]^\omega$ 都有某个 $A_\xi\supseteq s$。所有这些外部样本由手稿 Proposition 2.4 本来就属于 $N$。

## 2. 外部报价，内部判定

先说明所需的外部齐性。对任意 $B\in N$，$B\subseteq X^\omega$，有 $H\in U$，使

$$
 x\in[H]^\omega_{\rm inc}\quad\longmapsto\quad
                          \mathbf 1_B(e\circ x)                  \tag{3}
$$

恒定。I 报任意 $C_n\in U$，II 取 $x_n\in C_n$，判胜依 (3)。这个游戏确定。取外部离散棋盘容纳全部报价和取点，把标有 $e(x_n)$ 的合法回合及违规者标签送入 $N$ 的棋盘。每回合的编码只需两手的信息，故为外部连续函数。首个违规者输和终局属于 $B$ 的判定合为一个 $N$ 的胜集，可用 03。

若 II 有获胜策略，在任一有限相容历史后，II 对所有可能报价的答复形成的集合属于 $U$。否则 I 可报其补集。于是可把 II 的策略转成 I 对相反颜色的策略，每步报出这个答复集，实际取点后选一份产生该答复的内部报价继续。这里必须允许 I 的全部外部 $U$ 报价。只许 I 报 $U\cap N$ 时，答复集未必属于 $N$，上面的补集步骤就不可靠。

因此某一颜色可以由 I 保证。按实际取点的有限前缀 $s$ 记相应报价为 $C_s$，无关前缀取全空间。对 $\delta<\kappa$ 令

$$
                    D_\delta=\bigcap_{s\in\delta^{<\omega}}C_s.
$$

取 $D_\delta$ 的正规对角交并限制于非零极限序数。所得 $H\in U$ 一切严格递增 $\omega$ 列都符合报价。这证明 (3)。对小于 $\kappa$ 多个测试分别作此事，再取交即可。

## 3. 删除首项

在 $N$ 中定义

$$
    f(z)=\min(\{\xi<\eta:\operatorname{ran}z\subseteq A_\xi\}
                         \cup\{\eta\}),\qquad z\in X^\omega .
$$

令 $t$ 删去首项，总有 $f(tz)\le f(z)$。对 $f(tz)<f(z)$ 和 $f(z)<\eta$ 两项测试使用第 2 节，共同取 $H$。第一项不能恒真，否则对同一列反复删首项产生序数的无限下降列。于是对所有 $x\in[H]^\omega_{\rm inc}$，

$$
                        f(e\circ x)=f(e\circ t x).
$$

若第二项恒真，取一条 $y\in[H]^\omega_{\rm inc}$，使在 $y_0$ 以前已有 $\rho^+$ 个 $H$ 的元素。可测 $\kappa$ 不可达，故这可行。任取 $h\in H\cap y_0$，在 $y$ 前添 $h$，由等式得 $e(h)\in A_{f(e\circ y)}$。这违反 (1)。故第二项恒假，而任何无限交 $A_\xi\cap e[H]$ 都提供一条相反的递增下标列。得 (2)。

## 4. 所有可定义的小集同时处理

特别在 [40](40-one-upper-supercompact.md) 的选择恢复模型对中，沿用本稿记号把外层记为 $V$，内层记为 $N$。固定任意 $p,X\in N$。对每个外层基数 $\rho<\kappa$ 和实数 $r$，考虑

$$
   \mathcal A_{\rho,r}=\{A\subseteq X:|A|^V\le\rho,\
                            A\text{ 可由 }p,X,r\text{ 及序数在 }V\text{ 中定义}\}.
$$

这一整族在 $V$ 中有用这些固定参数和 $\rho$ 定义的良序枚举，使用定义的最小序数码即可。把枚举视为一个序数和 $X$ 的乘积上的关系。按 [57 第 5 节](57-outer-ramsey.md)，这个关系属于 $N$。故上节逐个适用。这一步没有认定一般的原始外层已满足 $\mathrm{HOD}^V\subseteq N$。

对每个 $\rho$，同时处理所有实数 $r$，得到 $H_\rho\in U$，因为 $\kappa$ 不可达。再取正规对角交 $H$，即得

$$
       \forall\rho<\kappa\ \forall r\in\mathbb R\
       \forall A\in\mathcal A_{\rho,r}\qquad
             \bigl|A\cap e[H\setminus(\rho+1)]\bigr|<\omega .       \tag{4}
$$

这里 $\rho$ 只遍历基数。也可同时对少于 $\kappa$ 个 $p$ 成立。若固定 $\rho$，直接使用 $H_\rho$，不用删掉开头一段。

当 $X$ 是序数时，这特别包括 $\mathrm{HOD}_{p,r}$ 中各个相应小集。若取任意集合 $S\in N$，其外部大小 $\ge\kappa$，还可把 (4) 用于 $V$ 中可定义的任意集合与 $S$ 的交，前提是把 $S$ 作为共同参数，并在相交后大小满足该界。任意给定大小为 $\kappa$ 的点集可以来自外层。

取 $\lambda$ 为奇异可测极限时，每个 $\rho<\lambda$ 都有 $\rho<\kappa<\lambda$ 的可测 $\kappa$。于是 $\lambda$ 上的每个固定参数可定义小集族不能以任何统一的 $<\lambda$ 大小界覆盖全部可数子集。这里统一界不能无条件去掉。例如在 $\kappa$ 上用全体有界初段组成的族，每项大小都 $<\kappa$，每个可数样本却都被某项包含。

## 5. 地面的版本

在 ZF + DC + 普遍弱准确定性中，假设 $X$ 有一个可数完备真超滤 $\mu$，每个大集都含 $\rho^+$ 个不同点，并且下述 $Q$ 对 $\rho^+$ 多个交封闭。对同样的良序族，不需要外层也可推出至少有一个可数样本不被覆盖。此处 $\rho$ 可取无限良序基数。

用 [43](43-ordered-products.md) 取 $Q=\mu^{[\omega]}$。由尾投影和可数完备性，$f=f\circ t$ 在 $Q$ 下几乎处处成立，否则几乎处处严格下降，连续相交其各次尾逆像即矛盾。若每个样本都被覆盖，按 $Q=\mu*Q$，对 $\mu$ 几乎所有 $a$ 都有

$$
               Q\text{-几乎所有 }y\qquad a\in A_{f(y)} .
$$

若 $X$ 已给良序，关于大集所含点数的条件等价于每个大小至多 $\rho$ 的集合都不大。取出这些点，再用 $Q$ 的相同完备性取交，即得矛盾。这里 $Q$ 的完备性可由 [48](48-high-completeness.md) 在其弱 Löwenheim–Skolem 和小指标完备性假设下取得，或直接作为本节额外前提。此版本只得到不覆盖，并不单靠这一点推出整块的 (2)。
