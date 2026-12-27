# 一个可数完备超滤的 $\omega_1$ 值商完全由闭无界投影生成

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 ZF、AD、$\mathrm{DC}_{\mathbb R}$。令 $\kappa=\omega_1$，$D$ 为其闭无界测度，$\gamma(\alpha)$ 为 [150](150-arbitrary-countable-support.md) 的有限支撑商。下文不假设超滤定义域是序数，也不要求给所有商点选代表。

$\omega_1$ 上的每个可数完备超滤同构于 $D$ 的某个有限次幂是已知结果，参见 [Goldberg，AD and UA，第 16 张](https://www.mv.helsinki.fi/home/jvaanane/arctic/2025/Slides/Goldberg_UAandAD.pdf#page=70)。从这项分类出发可以很快得到下面的有限生成，见第 4 节。本稿也给一份从单步序型和坐标填隙出发的直接证明，并确定所有生成位置在实际序数商中的序号。

## 1. 陈述

令 $W$ 为任意集合 $X$ 上可数完备超滤，假设

$$
                  T=({}^X\kappa/W,<)
$$

良基，取其序型认同。若有全 DC，或只考虑 [145](145-rank-without-dc.md) 的 Solovay 测度的这一低商，或 $X$ 为小于 $\Theta$ 的非零序数，此条件自动满足。对 $T$ 上任一商点 $\xi=[f]_W$，其向前像超滤 $f_*W$ 与代表无关。记

$$
                K=\{\xi<T:f_*W=D\},\qquad \sigma=\operatorname{otp}K .
$$

称这些点为闭无界投影。对于任一有限元函数 $h:\kappa^n\to\kappa$，用 $h^W$ 表示逐点作用于商的函数，不必假设整个宇宙超幂满足 Łoś 定理。

**定理。**

$$
                T=\gamma(\sigma),\qquad
                K=\{\gamma(i):i<\sigma\}.                          \tag{1}
$$

每个 $\xi<T$ 都是某个 $h^W$ 在有限个按序取出的 $\gamma(i)$ 上的值。比较任意两份这种表示，只须在合并的有限位置集上用 $D$ 的有限次有序积。每个点有唯一最小有限支撑。

## 2. 闭包点及下一个闭包点

先注意 $T$ 中的常值 $\alpha<\kappa$ 恰好给出序号 $\alpha$，用可数完备性即可。对 $0<\beta<T$，

$$
 \beta\in K
      \quad\Longleftrightarrow\quad
       \forall\zeta<\beta\ \forall g:\kappa\to\kappa\quad
                                               g^W(\zeta)<\beta.    \tag{2}
$$

正向是对 $g$ 取闭包点的闭无界集。反向，取任意闭无界 $C$ 和 $\beta$ 的代表 $b$。若几乎处处 $b(x)\notin C$，可假定 $b(x)>0$。因 $b(x)$ 不是 $C$ 的极限点，在 $b(x)$ 以下存在某点 $\alpha$，使 $C$ 中严格大于 $\alpha$ 的首个点不小于 $b(x)$。取最小这样的 $\alpha$，例外处补零，就给出 $\zeta<\beta$ 使这个取下一点的函数违反右边。故 $b_*W$ 包含每个闭无界集，等于 $D$。

由 (2)，$K$ 在 $T$ 内闭。若 $T>\kappa$，则 $K$ 的首项是 $\kappa$。若 $\beta\in K$，置

$$
                       H(\beta)=\sup_{g:\kappa\to\kappa}g^W(\beta).
$$

这个上确界大于 $\beta$，且所取值无最大项。它正是下一个 $K$ 点，若没有下一个则为 $T$。实际对 $\xi<H(\beta)$ 取 $g$ 使 $\xi<g^W(\beta)$。对任何 $h:\kappa\to\kappa$ 令

$$
              g'(\alpha)=\sup_{\rho<g(\alpha)}(h(\rho)+1)<\kappa .
$$

便有 $h^W(\xi)<(g')^W(\beta)<H(\beta)$，所以 $H(\beta)<T$ 时由 (2) 属于 $K$。反过来任一更大 $K$ 点都严格大于每个 $g^W(\beta)$，故不小于这个上确界。

## 3. 填满两个闭包点之间的间隙

使用 $\operatorname{otp}({}^\kappa\kappa/D)=\kappa^+$，文献见 [139 第 1 节](139-first-high-fixed.md)。若原定理用全 DC，可在 $L(\mathbb R)$ 计算。它在目前假设下有 AD、DC，后者由实数参数重算的论证。由 [Moschovakis 编码引理](https://paulblarson.github.io/Tutorial_AD_plus.pdf#page=11)，$L(\mathbb R)$ 含所有 $\kappa$ 子集，故也含所有 $\kappa\to\kappa$ 的函数及 $\kappa$ 上的良序关系。因此 $D$、该商和 $\kappa^+$ 的两个计算一致。

对每个 $g:\kappa\to\kappa$ 有一份函数 $h:\kappa^2\to\kappa$，满足

$$
              \forall^D\alpha\quad
                          g(\alpha)\subseteq h[\alpha\times\{\alpha\}].       \tag{3}
$$

事实上，取 $\delta=[g]_D<\kappa^+$ 及一份单射 $e:\delta\to\kappa$。由 [137 第 2 节](137-finite-lifts.md) 的标准代表计算，

$$
                  g(\alpha)=\operatorname{otp}\{v<\delta:e(v)<\alpha\}
                                                \quad\text{几乎处处}.
$$

给 $\rho<\alpha$，若 $\rho=e(v)$，令 $h(\rho,\alpha)$ 等于该 $v$ 在此有序集合中的位置，其余处补零，即得 (3)。这避开了为所有可数序数任意选择枚举。

若 $\beta\in K$ 及 $\xi<H(\beta)$，则对某个 $\zeta<\beta$ 和某个二元 $h$ 有

$$
                              \xi=h^W(\zeta,\beta).                 \tag{4}
$$

先取 $g$ 使 $\xi<g^W(\beta)$，再取 (3) 的 $h$。给 $\xi,\beta$ 的代表，在每个成功样本上取最小的第一变元使 $h$ 取所需值，例外处补零。$\beta$ 的像测度正是 $D$，所以 (3) 在大集上可用，给出 (4)。

对 $\xi<T$ 归纳。$\xi<\kappa$ 用常值。否则 $K\cap(\xi+1)$ 非空且闭，取其最大项 $\beta$。由第 2 节，$\xi<H(\beta)$，于是 (4) 和 $\zeta$ 的归纳假设给出 $\xi$ 的有限表示。

任取有限多个严格递增的 $K$ 点，选有限多份代表。它们对 $W$ 几乎所有样本严格递增，且给定一个闭无界 $C$ 时各项同时属于 $C$。故按 [149 式 (1)](149-simultaneous-projections.md)，联合分布正是相应的 $D$ 有序积。因此将 $\gamma(\sigma)$ 中有限位置项送至相应 $K$ 点上的计算结果，保持且反映严格比较。已证其满射，必为认同两序型后的恒等。在有限位置商中，第 $i$ 个投影的序号为 $\gamma(i)$，验证见 [144 第 5 节](144-theta-indiscernibles.md)。这给出 (1)。

唯一最小支撑也可直接验证。若同一序号分别由两个有限位置集 $a,b$ 上的函数给出，把它们放到 $a\cup b$ 上。对某个 $i\in a\setminus b$，复制该位置，分别用前后两个拷贝读第一个函数，第二个函数不变。由有限投影，两次读数几乎处处相同。在一份齐次闭无界集上，对所有递增元组同时成立，故其值与该位置无关。把其余位置限制到该闭无界集的非零极限点，按首个可插入的点补该变量，就得到去掉该位置的表示。有限次即得 $a\cap b$ 也可表示。选最短表示便得唯一最小支撑。

## 4. 与已有分类的关系及实数样本

亦可把已知的 $\omega_1$ 上的测度分类作为输入。对每个 $[f]_W<T$，把 $f_*W$ 经同构变成有限个 $D$ 的有序积，取其有限个坐标与 $f$ 复合，就得到 $K$ 中的有限个点。再用同构的逆给出 $[f]_W$ 的有限表示。此后的序型和投影计算同第 3 节末段。这一方向不需第 2、3 节中的填隙计算。

回到 $\mathrm{AD}_{\mathbb R}$ 的 Solovay 测度 $m$。由 [145 式 (1)](145-rank-without-dc.md)，$T=\Theta$。又由 [150 式 (2)](150-arbitrary-countable-support.md)，$\gamma(\Theta)=\Theta$。严格单调性遂给 $\sigma=\Theta$，即

$$
    \boxed{\quad
          \{\xi<\Theta:\text{其代表把 $m$ 推到 $D$}\}
                       =\{\gamma(i):i<\Theta\}. \quad}              \tag{5}
$$

每个 $S\to\omega_1$ 函数都模 $m$ 等于这些位置中有限多个的某个有限元函数。所有位置的**商点**有规范编号，对每个有限组作比较也只需那一组的代表。但 [148](148-long-table-criterion.md) 排除了同时为这 $\Theta$ 个位置选取真实代表的一张表。故 (5) 与 [149](149-simultaneous-projections.md) 的否定结果完全相容。

尤其对 $i<\Theta$，有

$$
    \gamma(i+1)=\sup_{g:\kappa\to\kappa}g^m(\gamma(i)).
$$

每个大于 $\gamma(i)$ 而低于 $\gamma(i+1)$ 的点，都按 (4) 由该位置和一个较低点给出。这条递归只使用有限元函数的实际商作用，不把整个无选择的宇宙超幂当作初等嵌入。
