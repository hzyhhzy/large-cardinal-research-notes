# 用恢复选择公理的强迫取一次新的 canonical 模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

以下使用手稿 *A canonical model of set theory*，简称手稿。目的是为 [08](08-all-games.md) 的任意集合博弈论证提供一个在 ZF 内可重复定义的运算。全篇属条件证明，尤其请独立复核第 3 节。本文不用 [05](05-canonical-image-tables.md) 提出的高像表。

## 1. 一步结论

在传递模型 $M$ 中假设 ZF、DC，以及下列二者之一。其一为 AC，其二为 $\mathrm{DC}_{\omega_1}$ 失败。称 $\beta$ 为截段界，若 $M$ 认为 $\beta$ 是 extendible 且 $M_\beta\prec_{\Sigma_3}M$。称 $\lambda$ 为选取点，若它是截段界且下方有无界多个截段界。假设 $M$ 有无界多个选取点。

将构造一个无参数一阶公式定义的内模型 $F(M)\subseteq M$，具有如下性质。

1. 在每个选取点 $\lambda$ 有 $M$ 的一个可数闭强迫 $Q_\lambda$。若 $G$ 是泛型，记 $U_\lambda=(M[G])_\lambda$，下标指秩截段。则

$$
       U_\lambda\models\mathrm{ZFC}+\text{有真类多个 extendible},
       \qquad N^{U_\lambda}=F(M)_\lambda.                         \tag{1}
$$

   左侧 $N$ 取手稿的 canonical 模型，在 $U_\lambda$ 中计算。右侧是固定地面模型的截段。
2. $F(M)$ 满足 ZF，且对 $M$ 中的可数列闭。它有全部地面实数，满足 $\mathrm{AD}_{\mathbb R}$。
3. 对 $M$ 中的每个 extendible $\delta$，下述逼近推理有效。若 $B\in M$，$B\subseteq F(M)$，且对每个在 $F(M)$ 中由某个 $F(M)_\xi$ 满射覆盖的 $\sigma\in F(M)$，其中 $\xi<\delta$，都有 $B\cap\sigma\in F(M)$，则 $B\in F(M)$。
4. 取 $X\ne\varnothing$ 和 $A\subseteq X^\omega$ 在 $F(M)$ 中。取任意 $M$ 中非空 $Y$ 及 $b:Y\to X$。在 $M$ 中，以 $(b^\omega)^{-1}A$ 为 I 获胜集的游戏有一方有获胜弱准策略，按 [06](06-weak-strategies.md) 第 1 节的定义。$b$ 和 $Y$ 都无需属于 $F(M)$。

第 4 条可换为任意带有逐支总定义的有限前缀表的连续前像，但 [08](08-all-games.md) 只用逐字代换。

## 2. 强迫及其截段

AC 时一律用平凡强迫。其它情形用 [Aguilera–Bagaria–Lücke, Theorem 6.6(i)–(iii) 及其证明](https://arxiv.org/pdf/2411.11568#page=36) 所述 Woodin 迭代。该文第 6 节使用 ZF 下的秩嵌入版超紧和通常的 extendible 定义。另见 [Asperó–Karagila, Lemma 8.1 和 Claim 8.3](https://arxiv.org/pdf/1806.04077#page=17)。前一来源给出了无参数定义和保留 extendible 的结论，后一来源有可数闭版本的尾段说明。这里固定用前一来源证明中的迭代。开头的最小失败依赖选择长度为 $\omega_1$，因为有 DC 且 $\mathrm{DC}_{\omega_1}$ 失败。

记录所用的截段事实。若 $\beta<\lambda$ 是截段界，则 $Q_\beta$ 是 $Q_\lambda$ 的初段，$Q_\beta\subseteq M_\beta$。在 $\beta$ 处取直极限，且

$$
          V_\beta^{U_\lambda}=(M[G_\beta])_\beta,\qquad
          G_\beta=G\upharpoonright\beta.                          \tag{2}
$$

具体地，固定所引 Theorem 6.6 证明中同一表示的迭代，使用有界秩名字，条件省去平凡尾段。$Q_\lambda$ 在 $M_\lambda$ 中和 $Q_\beta$ 在 $M_\beta$ 中由同一 $\Sigma_3$ 定义给出。故 $Q_\lambda\cap M_\beta=Q_\beta$。$\beta$ 以下的所有初段及相应基数、名字秩界均在 $M_\beta$，这是该文证明对 $\Sigma_3$ 正确层的初段分析。由此 $\sup_{\xi<\beta}\kappa_\xi=\beta$，这里用所引证明的指标 $\kappa_\xi$。因 $\beta$ 强不可达，有 $\kappa_\beta=\beta$，第 $\beta$ 项取直极限，恰是上面的 $Q_\beta$。所以这是完全初段。[该文第 37 页对 $\kappa_\gamma=\gamma$ 的使用](https://arxiv.org/pdf/2411.11568#page=37) 亦给出 (2) 所用的秩截段事实。

再说明闭包的作用。尾强迫在 $M[G_\beta]$ 为 $<\beta$-闭，由同一迭代的闭包与支撑规则得出。初段强迫给出 $\mathrm{DC}_{<\beta}$，所以尾强迫不增加长度小于 $\beta$ 的序数列。由所引 Theorem 6.6 和证明，$\beta$ 在初段后仍强不可达，初段的秩 $\beta$ 满足 ZFC。于是每个更低秩的集合在初段后都有长度小于 $\beta$ 的枚举。按秩归纳，尾强迫不增添秩 $\beta$ 以下的新集合，得到 (2)。全强迫可数闭同样来自每一步的闭包和支撑规则。可在每一坐标用所强迫的下降列的并作下界，以名字表示，避免使用一般 ZF 最大原则。

这里只对截段界要求上述正确度。在 [08](08-all-games.md) 每个 $M$ 里，可把外部平稳多个临界点与同时正确的 club 相交得到足够多的这样的界。第 1 节第 3 条中的 $\delta$ 不承担截段比较，无需另加正确度。

## 3. 两个互泛型的比较

固定选取点 $\lambda$，取 $G,G'$ 乘积泛型，记 $U=U_\lambda$，$U'=(M[G'])_\lambda$。二者都是 ZFC 加真类多个超紧的模型。要证

$$
                            N^U=N^{U'}.                              \tag{3}
$$

以下对任意 $\eta<\lambda$ 取足够大的截段界 $\eta+\omega<\beta<\lambda$，如第 2 节约定。在 $U,U'$ 中，$\beta$ 都为 extendible。置

$$
                     E=U[G'_\beta],\qquad E'=U'[G_\beta].
$$

两个扩张都使用地面 $Q_\beta$。它在 $U,U'$ 中仍可数闭，因为全迭代没有增加地面元素的可数列。

### 3.1 共同的小码

$Q_\beta$ 在 $U$ 中有 $\beta$-链条件。实际它的元素属于 $V_\beta^U$，每个条件的支撑有界于 $\beta$。给出一列长度 $\beta$ 的条件，在 $U$ 中平稳多个不可达指标 $\xi<\beta$ 处，条件在 $\xi$ 下的支撑有界。因为这样的 $\xi$ 在 $M$ 已强不可达，对于支撑规则中按迭代基数上确界取直极限的版本，还要先与所有前段界闭合的 club 相交。以 Fodor 引理固定一个公共界。公共界以下的初段强迫在 $V_\beta^U$，大小小于 $\beta$，可以固定同一初段。再取后一个指标高于前面条件的支撑上界，得到两个相容条件。$U'$ 中同理。

因此对每个 $\alpha<\beta$，有

$$
                         \mathcal P(\alpha)^E=\mathcal P(\alpha)^{E'}.
$$

若 $z\subseteq\alpha$ 在 $E$ 中，取 $U$ 中每个位置的决定反链，合计少于 $\beta$ 个条件。由正则性，相应名字属于 $V_\beta^U$，故据 (2) 在 $M[G_\beta]$ 中。解释它得到 $z\in M[G_\beta,G'_\beta]$，且用到的名字和泛型在 $E'$ 中，故 $z\in E'$。另一方向对称。更一般地，$\alpha<\beta$ 时 $[\alpha]^{\leq\omega}$ 在各层相同，大小在 $U,U'$ 中小于 $\beta$。它的 $U$-枚举可取在 $V_\beta^U$，故在 $E'$ 中也可用。于是下文诸函数和 club 的码在 $E,E'$ 中一致。

还要用一点。任何以 $[\alpha]^{\leq\omega}$ 为域的序数值函数，若属于 $E$，就已属于某个

$$
                       U_\xi=U[G'_\xi],\qquad \xi<\beta .
$$

沿上述 $U$-枚举取决定序数值的反链。虽值域未必有低秩界，条件总数仍小于 $\beta$，因而集中于某个有界初段。这里 $Q_\xi$ 在 $U$ 中大小小于 $\beta$，仍可数闭。故 $\beta$ 在 $U_\xi$ 中超紧，手稿 Theorems 2.24, 2.27 适用。

从 $U_\xi$ 至 $E$ 的商可数闭。具体地，在 $U_\xi$ 中取下降的商条件列，条件表示为 $p_n\in Q_\beta$ 且 $p_n\upharpoonright\xi\in G'_\xi$。$Q_\xi$ 可数分配，故此列属于 $U$，进而属于 $M$，因为产生 $U$ 的强迫也不添地面元素的可数列。在 $U$ 中，对每个 $n$，与 $p_n\upharpoonright\xi$ 不相容或延伸该条件的初段条件构成稠密开集。其可数交仍稠密。$G'_\xi$ 遇到这个交，所得条件同时延伸全部所给初段。用它作前缀，之后逐坐标使用下降列的并，得到商中的下界。拼贴的数据都在 $M$ 中，因而得到的是原 $Q_\beta$ 的条件。故各初段关于旧函数的 GH 比较在 $E$ 中不变。$E'$ 一侧同理。

### 3.2 有界支持上的 GH 计算

这里**没有假设**双泛型之后 $\beta$ 仍超紧，甚至不用它仍是强极限。定义 $E$ 里的 GH 序，支持的大小小于 $\beta$，先允许任意序数值。可只用支持为某个序数 $\alpha<\beta$ 的函数。为比较固定支持 $X$ 上的函数与任一前驱，先把固定支持标成初段，给前驱加上 $X$ 作为虚坐标，把其余支持双射标到新的一段序数。这样的坐标改名保持 club 比较及秩，虚坐标也不改变秩。由对前驱的归纳可见，限制成序数初段的计算在已保留函数上给出原秩。最小性亦可按同一方法检查。对无界的值域，讨论某个固定函数的秩，只需把前驱模 club 截至该函数的值域上界，故仍为集计算。

每个在 $U$ 中 $\beta$-canonical 且为秩 $\zeta$ 的函数，在 $E$ 中仍为秩 $\zeta$ 的最小函数。证明按 $\zeta$ 归纳。在 $U$ 中取每个更小秩 $\xi$ 的最小函数 $g_\xi$，它们存在由手稿 Theorems 2.13, 2.15。任一秩 $\zeta$ 的最小函数 $f$ 严格上界这些 $g_\xi$。它在 $E$ 中仍如此。若 $u$ 是 $E$ 中另一严格上界，按上段只需考虑序数支持，故 $u$ 在某个 $U_\tau$ 中。每个 $g_\xi<_{\rm GH}u$ 在该初段也成立。手稿 Theorem 2.27 说明 $f,g_\xi$ 在初段都保持原秩和最小性，因此 $f\leq_{\rm GH}u$，这个比较保持到 $E$。于是 $f$ 在 $E$ 是这些函数的最小严格上界。

为核实最后的秩论证，任一秩严格大于 $\xi$ 的函数都严格高于秩 $\xi$ 的最小函数。确实取秩至少 $\xi$ 的前驱中秩最小者，则它恰有秩 $\xi$。因此 $f$ 的秩至少为 $\zeta$，而若更大则有秩 $\zeta$ 的前驱，仍严格高于所有 $g_\xi$，与最小上界矛盾。又每个秩 $\zeta$ 的函数都是上述严格上界，所以 $f$ 最小。$\zeta=0$ 时用空族即可。

现在把检测 $S\subseteq\eta$ 所需的 GH 计算限于唯一的共同片段

$$
    \left\{f:[\alpha]^{\leq\omega}\to\eta+1:\alpha<\beta\right\}.
$$

常值 $\eta$ 函数 $c_\eta$ 在 $U$ 是某一秩的最小函数，在 $E$ 保持这一性质。更高秩函数的 $S$-逆像避开一个 club。较低秩的最小函数模 club 小于 $c_\eta$，可以截断到 $\eta$。对已逐点不超过 $\eta$ 的函数，计算秩时可同样截断它的任一前驱，故保留全部相关秩。每一相关秩原已有一个 $U$ 中的最小函数留在片段内，因而片段内的最小者与之模 club 相等。特别地，片段计算只涉及第 3.1 节已经比较的小码。

若 $S\subseteq\eta$ 在 $E$ 中，取含它的有界初段 $U_\tau$。以此初段为出发点，以上证明原样说明 $U_\tau$ 的每一 $\beta$-canonical 函数都保秩到 $E$。因此 $S$ 满足共同片段的 canonical 检测，当且仅当 $S\in C_\eta^{U_\tau}$。前者蕴含后者只需把 $U_\tau$ 的最小函数及对应 club 检测向下读取。后者蕴含前者用片段中各秩的最小函数由 $U_\tau$ 提供。又手稿 Theorem 2.24 给出 $C_\eta^{U_\tau}=C_\eta^U$。对 $E'$ 同样论证，得到

$$
                           C_\eta^U=C_\eta^{U'}.
$$

### 3.3 指定谓词与地面性

对共同的 $C_\eta$，各边的 $[C_\eta]^{\leq\omega}$ 相同。可以在 $V_\beta^U$ 中枚举 $C_\eta$ 及其可数子集，枚举在 $E'$ 也可用，反向同理。故当 $D\subseteq[C_\eta]^{\leq\omega}$ 同时属于 $U,U'$，两个双扩张对 $D$ 是否含 club 一致。各自的可数闭扩张保留这件事的真与假。于是 $U,U'$ 的 club 谓词在共同参数上一致。逐层比较 $L(C_\eta)[F_\eta]$，每一层和每个定义步骤均一致。让 $\eta$ 变化得到 (3)。

对每一对乘积泛型上述结论都成立。两个互泛型扩张的交等于地面模型，这一点在 ZF 也适用。对地面集的子集可直接用乘积中两份名字被强迫相等的条件，它的两坐标各自必须决定每个元素的归属，再按秩归纳即可。故 $N^U\subseteq M_\lambda$，而对每个地面元素，是否属于 $N^U$ 与所取泛型无关，否则两个相反条件可置于乘积两边。这就给出固定的

$$
 D_\lambda=\{x\in M_\lambda:\mathbf1_{Q_\lambda}\Vdash
                     \check x\in N^{(M[\dot G])_\lambda}\}.
$$

## 4. 定义运算及逼近

若 $\lambda<\lambda'$ 都是选取点，在 $Q_{\lambda'}$ 扩张取初段 $Q_\lambda$。由 (2)，所得低模型就是高模型的秩 $\lambda$。在高模型中 $\lambda$ 超紧，所以其秩 $\lambda$ 是 $\Sigma_2$ 正确的。固定一个低于 $\lambda$ 且在两边超紧的基数，用手稿 Theorem 3.7 证明中指出的 $N$ 的 $\Sigma_2$ 定义，得到 $D_\lambda=D_{\lambda'}\cap V_\lambda$。因此

$$
                             F(M)=\bigcup_\lambda D_\lambda
$$

由一阶公式定义且满足 (1)。采用第 2 节的选取约定，整个公式只要求固定复杂度的正确性、通常的集合强迫关系和集合大小模型的满足关系。

为见 ZF，在 $M$ 中对此可定义类作通常的反射，或逐一使用其秩截段。对分离，每个参数和待分离的集合在某一 $D_\lambda$ 中。在 $M$ 内取足够高的反射秩 $\alpha$ 使待用公式在 $F(M)_\alpha$ 正确，再取更高 $D_{\lambda'}$，在其中用该集合结构的满足关系分离。替换先在 $M$ 中界住所有像的秩，再同样反射；幂集直接由截段取得。可数闭性由任取包含该列的 $M_\lambda$，在 $U_\lambda$ 内用手稿 Proposition 2.4 即得。$\mathrm{AD}_{\mathbb R}$ 由低段的手稿 Corollary 2.11 及实数与实数列的一致性得出。

若 $B$ 如第 1 节第 3 条，取 $\lambda$ 足够高使 $B,\delta\in M_\lambda$。$U_\lambda$ 中 $\delta$ 仍为 extendible，$B\subseteq D_\lambda$。在 $D_\lambda$ 中通过低秩满射判为小的 $\sigma$，同一满射在 $F(M)$ 有效。故 $B\cap\sigma\in F(M)$，并且其秩足够低而在 $D_\lambda$。手稿 Theorem 3.7 在 $U_\lambda$ 中给出 $B\in N^{U_\lambda}=D_\lambda$。

## 5. 博弈下降一步

取包含 $Y,X,b,A$ 的充分高 $M_\lambda$。由 (1)，$A,X\in N^{U_\lambda}$。此时 $Y,b\in U_\lambda$ 已足够。按 [02](02-external-games.md) 和 [03](03-reflected-games.md) 第 2 节，在 $U_\lambda$ 有一方的普通获胜策略。全强迫可数闭，故 $M[G]$ 与 $U_\lambda$ 对 $Y^\omega$ 一致。该策略在 $M[G]$ 中也获胜。取某条件强迫某名字为指定方的获胜策略。每次记住当前条件，请裁判提供更强条件及它已决定的下一着。任一完整对局有一个同时延伸历次条件的下界，由强迫定理，该局必胜。见 [06](06-weak-strategies.md) 第 4 节。这样得到的弱准策略在 $M$ 中。
