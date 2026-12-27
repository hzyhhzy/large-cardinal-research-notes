# 外层 HOD 无法包含在新 $N$ 的实数集参数 HOD 中

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿把 [27](27-new-hod.md) 中必须保留的内外层区别写成一个反面结论。采用 [Blue–Sargsyan 第 8 节 Proposition 8.3 中 Goldberg 的观察](https://doi.org/10.1017/fms.2025.10082)，具体的集合秩段论证在下文给出。关于尾部平稳性与 Kunen 论证还可参照 [Hamkins–Kirmayer–Perlmutter, Generalizations of the Kunen Inconsistency](https://arxiv.org/pdf/1106.1951#page=37)。

## 1. 结论

令 $U,\lambda,E,M=N^E$ 如 27。令 $H=\mathrm{HOD}^E$，$K_A=\mathrm{HOD}_A^M$，其中 $A\in\mathcal P(\mathbb R)^M$ 是单个附加定义参数，类 $M$ 可以带手稿指定的谓词。$K_A$ 的定义只容许 $A$ 本身为参数，不另外容许其所有元素。这样 $K_A$ 是满足选择公理的内模型，有定义码给出的良序。

**命题。** 存在一个与 $A$ 无关的序数界 $\zeta$，使对任意在 $E$ 中强不可达的 $\theta>\zeta$，均有

$$
       \forall A\in\mathcal P(\mathbb R)^M\quad
               H_\theta\not\subseteq (K_A)_\theta .                 \tag{1}
$$

本文的下标 $\theta$ 均指秩截段。特别地，对每个这样的 $\theta$，$H$ 中编码 $(H_\theta,\in)$ 的任一良基外延序数关系均不属于

$$
                      \bigcup_{A\in\mathcal P(\mathbb R)^M}K_A .
$$

否则该关系在相应 $K_A$ 中传递坍缩，便有 $H_\theta\in K_A$。因 $M$ 连同谓词都在 $E$ 中无参数可定义，$\mathrm{HOD}^M\subseteq H$，而 (1) 给出此包含严格。

这没有排除某个这样的关系属于 $M$ 本身。$M$ 中的高秩参数不止实数集。

## 2. 一个小泛型同时容纳所有有界参数定义的序数集

在 $E$ 中固定一个足够高的秩段 $V_\xi$，包含 $U$ 的一个地面定义参数 $r_0$，全部实数集，及 27 第 3 节所用每个有界初段泛型 $H_\nu$。这里在塔扩张情形 $H_\nu$ 由 27 第 4 节最后一段属于 $E$，秩也有统一界。地面定义参数可用 [Fuchs–Hamkins–Reitz, Set-theoretic geology, Theorem 5](https://arxiv.org/pdf/1107.4776#page=2)。用 $E$ 的选择公理把整个 $V_\xi$ 的成员关系编为一个有界序数集 $r\subseteq\tau$。因此每个 $V_\xi$ 元素在 $E$ 中都能由 $r$ 和某个序数定义。

Vopěnka 强迫给出 $H$ 中的一个集合强迫 $\mathbb P$ 和 $E$ 中的 $H$-泛型 $g$，使

$$
                 J=H[g]\supseteq \mathrm{HOD}_r^E .
$$

这里直接说明所需的版本。给 $E$ 中所有非空 OD 子集 $D\subseteq\mathcal P(\tau)$ 按其最小定义码良序编号，按实际包含关系排序这些编号，小集较强。所得偏序是 OD 的序数关系，属于 $H$。令 $g$ 为所有满足 $r\in D$ 的编号。它是滤子。对 $H$ 中任一稠密子集，其中所指各 $D$ 的并覆盖 $\mathcal P(\tau)$，否则补集为非空 OD 条件，矛盾。故 $g$ 泛型。

任一由 $r$ 和序数参数定义的序数集，其各位测试可写成上述 OD 子集，把 $r$ 换成变量即可。测试编号的序列连同恒假位的标记是 OD 序数关系，因而属于 $H$。通过 $g$ 读取就得到原集合。用定义码良序将遗传定义对象的传递闭包编码为一个良基外延关系，再坍缩，便得上述包含。

取 $\zeta$ 大于 $\lambda$ 且在 $H$ 看来超过 $|\mathbb P|$，并留出一个后继基数的余量。$\theta>\zeta$ 在 $E$ 强不可达时，在 $H,J,K_A$ 都强不可达。$H,J$ 在 $\zeta$ 以上的基数、正则性判定一致。

## 3. 对 $(K_A)_\theta$ 的一张自映射就在 $J$ 中

由第 2 节，$K_A\subseteq J$，且 $(K_A)_\theta$ 与其定义码良序均在 $J$。确实，每个成员及传递闭包中每个元素都是由 $A$ 和序数在 $M$ 内定义的，故在 $E$ 中由 $r$ 和序数定义。截段和良序本身也符合这一条件。

这里专取 27 第 4 节的大结构本身，不要求固定其中的任一额外位置。取 $U_0=U[H_\nu]$ 和 $A_0$ 如该节，在 $U_0$ 以 $\lambda$ 为高塔。把 $(K_A)_\theta$ 编号为序数关系结构 $\mathfrak B$，底集为 $\eta$。令 $d$ 为解码双射，按该节把小于 $\lambda$ 的序数留在相同位置。$d\in J$，因为它仍由 $A,\theta$ 定义，且值都在 $K_A$。

取 $U_0$ 中的不可达 $\rho$ 和超紧 $\kappa$，满足 $\rho<\kappa<\lambda$。按 [26 第 2 节](26-fixed-parameters.md)，在 $U_0$ 上先作 $\rho$ 塌缩，再取 $\kappa$ 塔嵌入 $h$，即有 $h(\mathfrak B)=\mathfrak B$。其序数图

$$
                           b=h\upharpoonright\eta
$$

事实上属于 $J$。先由手稿 Theorem 2.3 (1) 在 $\rho$ 塌缩扩张中通过塔强迫关系逐项定义 $b$。这里只用 $\kappa,\eta$ 作为参数。再由 $\rho$ 塌缩的齐次性，由 $U_0$ 内的强迫关系逐项计算 $b$。故 $b$ 在 $U_0$ 中由序数参数定义。$U_0$ 在 $E$ 中可用 $r_0,H_\nu$ 定义，两者均在第 2 节的 $V_\xi$ 内。因此 $b$ 是 $E$ 的 $\mathrm{OD}_r$ 序数关系，属于 $J$。

用 $d$ 还原，得到

$$
            e=d\circ b\circ d^{-1}:(K_A)_\theta\longrightarrow
                                      (K_A)_\theta,\qquad e\in J ,
                      \quad\operatorname{crit}(e)=\rho.             \tag{2}
$$

满足关系在这些传递模型间绝对。这里没有声称 27 的最小反例法在任意指定位置上给出的全部不同见证图都属于 $J$。

## 4. 尾部平稳性矛盾

假设对某个 $A,\theta$ 有 $H_\theta\subseteq(K_A)_\theta$。于是这三个传递模型的秩段满足

$$
                       H_\theta\subseteq(K_A)_\theta\subseteq J_\theta.
$$

在 $\zeta$ 以上、$\theta$ 以下，它们有相同的基数和正则性判定。若 $\nu$ 为这个区间内的正则基数，$J$ 中 $\nu$ 的每个 club 都包含一个属于 $H$ 的 club，因为 $\mathbb P$ 在 $H$ 为 $\nu$-cc。因此 $(K_A)_\theta$ 中 $\nu$ 的平稳集在 $J$ 中仍平稳。此处不需要中间模型本身是强迫扩张。

在 $J$ 中，$\theta$ 的一个 club 由满足 $e[\beta]\subseteq\beta$ 的极限序数 $\beta$ 组成。取其中一个大于 $\zeta$ 且在 $H$ 中共尾度为 $\omega$ 的 $\beta$。这是可能的，因为 $\theta$ 在 $H$ 中正则，而上述 club 包含一个 $H$ 的 club。共尾列也在 $(K_A)_\theta$ 中，故 $e(\beta)=\beta$。令 $\nu=(|\beta|^+)^{K_A}$，则 $\zeta<\nu<\theta$ 且 $e(\nu)=\nu$。

在 $(K_A)_\theta$ 中将 $\nu$ 上共尾度为 $\omega$ 的点分拆为 $\rho$ 个平稳集 $\langle S_\alpha:\alpha<\rho\rangle$。取其 $e$ 像为 $\langle T_\alpha:\alpha<e(\rho)\rangle$。由前面的保持性，$T_\rho$ 在 $J$ 中仍平稳。故有 $\tau\in T_\rho$，使 $e[\tau]\subseteq\tau$。$\tau$ 在 $(K_A)_\theta$ 中共尾度为 $\omega$，所以 $e(\tau)=\tau$。另一方面 $\tau\in S_\alpha$ 对某个 $\alpha<\rho$ 成立，因而 $\tau=e(\tau)\in T_{e(\alpha)}=T_\alpha$，与 $T_\rho$ 不交矛盾。此即 (1)。

### 推广

实际只用到 $(K_A)_\theta$ 含有 $H$ 的足够高的正则基数上的 club，以及固定点步骤所用的共尾列。因此也不可能在所有足够高的基数处，让 $H$ 的序数幂集被同一个 $K_A$ 全部包含。对 $A=\varnothing$，本稿直接给出从 $N^E$ 到 $E$ 的 HOD 严格增加。
