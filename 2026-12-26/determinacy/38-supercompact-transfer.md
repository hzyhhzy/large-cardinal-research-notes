# 超紧处的覆盖、逼近和向无选择模型的传递

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿的第一项结论依赖手稿 *A canonical model of set theory*，特别是 Theorem 3.3 的第一项结论。第二项传递引理独立于手稿的 canonical 模型。第三项用它们调整 [07](07-descent.md) 和 [36](36-cross-height.md) 的输入。

## 1. 手稿模型在较高超紧处已有覆盖和逼近

设 $V$ 满足 ZFC，有真类多个超紧。取两个超紧 $\kappa<d$。则手稿的 $N=N^V$ 在 $d$ 处有 [36 第 2 节](36-cross-height.md) 定义的覆盖，并有针对**序数集**的 $d$-逼近。对任意集合的 $d$-逼近还没有据此证明。

### 1.1 先用小支持比较序数集

设 $P$ 是同序数高度的 ZFC 内模型，对外部长度 $<\kappa$ 的序数列闭，且包含 $V_\kappa$，在 $P$ 中 $\kappa$ 也是超紧。则对每个序数 $\xi$，

$$
                    C_\xi^P=C_\xi^V\cap P.                         \tag{1}
$$

这里 $C_\xi$ 表示相应外层的 canonical 子集。对任意 $\eta$ 用序数初段 $\alpha<\kappa$ 作支持，值限于 $\eta+1$。两侧对 $[\alpha]^{\le\omega}$ 及其枚举相同，枚举长度 $<\kappa$。所以在这一支持上的全部取值函数相同。比较两个这样的函数，重叠坐标按同一个名字表示，club 和公共支持的运算也相同。

具体的限域理由见 [07 第 3.2 节](07-descent.md)。给固定支持和任意前驱，先加上固定支持作为虚坐标，再把其余支持标成一段新的序数。支持改名和虚坐标不改比较。逐秩处理前驱，因此序数支持足够。值截断时，常值 $\eta$ 是其秩的最小函数。计算逐点不超过 $\eta$ 的函数的秩，可把它的每个前驱截断到 $\eta$，不改模 club 值。更低秩的最小函数模 club 小于常值 $\eta$，也可留在这段。更高秩的函数则模 club 大于常值 $\eta$，对 $\eta$ 的子集测试自动为否。在共同片段内的最小函数与来自全体的同秩最小函数模 club 相同。故 $\eta$ 的任何共同子集在两侧的 $\kappa$-canonical 检验一致，使用手稿 Corollary 2.14 得 (1)。这里不要求任意大的序数值函数有小秩。

### 1.2 只把低定义域的限制送到目标模型

固定 $\alpha$。取 $\eta$ 及 $N$ 内满射 $\pi:C_\eta^V\to N_\alpha$，无元素情形略去。取充分大的基数 $\Gamma$，使 $|V_{\alpha+\omega}|,|V_{\eta+\omega}|,|\operatorname{tc}(\{\pi\})|\le\Gamma$。用 $d$ 的超紧性取

$$
               i:V\longrightarrow P,\qquad
               i(d)>\Gamma,\qquad {}^\Gamma P\subseteq P,\qquad
               \operatorname{crit}(i)=d.
$$

可继续放大 $\Gamma$，让 $P$ 含下文要用的 $V_{\eta+\omega}$、$V_{\alpha+\omega}$ 以及手稿 Proposition 3.2 给 $\beta^N(\eta)$ 的某个序数单射 $r$。这里只须 $r\in N\cap P$，为下文在 $N^P$ 中解码，另取 $\Gamma$ 足够大使 $r\in N^P$。说明如下。

任一固定的 $x\in N$，可预先选取手稿 Definition 2.2 的构造表示 $x\in L_\xi(C_\tau)[F_\tau]$。取 $\Gamma$ 大到足以让 $P$ 含该段所需的全部 $\tau$ 的子集，以及 $[C_\tau]^{\le\omega}$ 上的全部 club 运算和检验。由 (1)，两侧 $C_\tau$ 相同，且 club 谓词一致。逐层比较就有 $x\in N^P$。这样只保证指定的旧元素进入目标模型。

由 $P$ 的闭包，$h=i\upharpoonright C_\eta\in P$。令

$$
                D_\xi=\{S\in C_\eta:\xi\in h(S)\},\qquad
                        e(\xi)=r(D_\xi)\quad(\xi<i(\eta)).
$$

每个 $D_\xi$ 在 $N$ 中，由手稿 Proposition 3.1。$h\in N$ 由手稿 Theorem 3.3 的第一项结论，所以 $e\in N$。另一方面，由 $h,r\in P$，有 $e\in P$。按相同的序数配对将 $e$ 编为序数集，(1) 给出 $e\in N^P$。由 $r\in N^P$ 恢复 $h$，得到

$$
                         i\upharpoonright C_\eta\in N^P.           \tag{2}
$$

这里没有要求 $V_{i(\eta)+\omega}\subseteq P$。

### 1.3 覆盖与序数集逼近

由 (2)，

$$
                     Y=i[N_\alpha]=\operatorname{ran}(i(\pi)\circ h)
                                \in N^P=i(N).
$$

$Y$ 的传递坍缩为 $N_\alpha$，在 $N^P$ 中秩为 $\alpha<i(d)$，故 $Y$ 在 $i(N)$ 中相对于 $i(d)$ 小。这里相对于内模型的秩小性可通过坍缩和逆坍缩验证，不要求把 $N_\alpha$ 识别为 $N^P$ 的全部秩 $\alpha$。

给外层大小 $<d$ 的 $\sigma\subseteq N_\alpha$，有 $i(\sigma)=i[\sigma]\subseteq Y$。反射回去就有覆盖。若 $A\subseteq\alpha$ 被 $N$ 在 $d$ 处逼近，在 $P$ 中有 $i(A)\cap Y=i[A]\in N^P$。用 $Y$ 的坍缩得到 $A\in N^P$。由 (1)，$A\in N$。这证明了序数集的逼近。

对一般 $A\subseteq N_\alpha$，同一证明只给出 $A\in N^P$。还缺少由此传回 $N$ 的理由。尤其不能从 $V_\xi\prec_{\Sigma_2}V$ 和 $V_{\xi+\omega}\subseteq P$ 直接推出 $V_\xi\prec_{\Sigma_2}P$。$P$ 中秩很高的 $\Pi_1$ 见证未必对外层仍有效。手稿 Theorem 3.7 中对 extendible 的较强目标包含关系在这一处有实质作用。

## 2. 有完整覆盖和逼近时，外层超紧向下传递

这一节仍设外层为不可达高度 $V_\rho$，其中的不可达基数无界。$R$ 是同高度的传递 ZF 模型，在外层不可达 $d$ 处有**全部集合**的覆盖和逼近。取任一外层超紧 $\delta>d$。则在 $R$ 中 $\delta$ 超紧，采用 [Aguilera–Bagaria–Lücke, Definition 6.4](https://arxiv.org/pdf/2411.11568#page=35) 的秩嵌入定义。以下不用无选择的超幂 Łoś 定理。

固定 $\alpha>\delta$。选外层不可达 $\lambda$ 足够高，使其间另有不可达 $\gamma$，$\alpha<\gamma<\lambda$。在外层有

$$
 k:V_{\bar\lambda+\omega}\longrightarrow V_{\lambda+\omega},
 \quad d<\bar\delta=\operatorname{crit}(k),\quad
 k(\bar\delta)=\delta,\quad k(\bar\lambda)=\lambda,\quad
 k(\bar\alpha)=\alpha,\quad k(\bar\gamma)=\gamma,\quad
 \bar\lambda<\delta .
$$

这是通常的 Magidor 型反射。具体地，对 $\delta$ 取超紧嵌入，令目标对 $|V_{\lambda+\omega}|$ 长的列闭且 $\delta$ 的像超过该基数。目标内的原嵌入在 $V_{\lambda+\omega}$ 上的限制见证相应存在句，反射即可。特别地 $\bar\lambda,\bar\gamma$ 都在外层不可达。

由 [36 式 (4)](36-cross-height.md)，$k(R_{\bar\lambda})=R_\lambda$，并且

$$
                    k\upharpoonright R_{\bar\gamma}\in R.
$$

在外层取

$$
    C\prec R_\gamma,\qquad
    k[R_{\bar\gamma}]\cup R_{\bar\alpha+1}\subseteq C,\quad
    C\in R,\quad |C|<\bar\lambda,\qquad
                       {}^{R_{\bar\alpha}}C\cap R\subseteq C .       \tag{3}
$$

为此用 36 第 2 节 (a) 的闭包，长度改为 $\max(d,|R_{\bar\alpha}|^+)$，每一步还加入所有属于 $R$ 的从 $R_{\bar\alpha}$ 到当前集合的函数。这些函数因 $\gamma$ 外层不可达而属于 $R_\gamma$，每次所加个数 $<\bar\lambda$。最后闭包的长度正则，$d$-小测试在某一阶段已被覆盖，故 $C\in R$。长度又大于 $|R_{\bar\alpha}|$，故有最后的函数闭性。

在 $R$ 中取坍缩 $\pi:C\to H$，置 $l=\pi\circ(k\upharpoonright R_{\bar\gamma})$。$H,l$ 均在 $R_{\bar\lambda}$，因为外层的大小界和相应传递闭包的大小界低于 $\bar\lambda$。$l:R_{\bar\gamma}\to H$ 初等，临界点 $\bar\delta$，且 $l(\bar\delta)>\bar\alpha$。后两条用 $R_{\bar\alpha+1}\subseteq C$ 和 $k(\bar\delta)=\delta>\bar\alpha$。由 (3)，$H$ 在 $R$ 中对 $R_{\bar\alpha}$ 长的函数闭。把函数沿逆坍缩作用在每个值上，用 (3) 再坍缩即可，因定义域逐点不动。

这就在 $R_{\bar\lambda}$ 中给出所需见证。由 $k$ 的初等性，$R_\lambda$ 中有 $R_\gamma$ 到某个传递集的相应初等嵌入，临界点 $\delta$，其像大于 $\alpha$，目标对 $R_\alpha$ 长的函数闭。该闭性在 $R$ 中仍成立，因为所涉函数的秩都低于 $\lambda$。让 $\alpha$ 变化便得结论。

## 3. 把 07 的低截段界放宽到超紧

在 [07](07-descent.md) 中把截段界的定义改为「超紧且 $\Sigma_3$ 正确」，选取点仍要求其下无界多个截段界。为应用手稿模型只需在恢复选择后有真类多个超紧。相应调整如下。

* 07 第 1 节第 1 条的 $U_\lambda$ 有真类多个超紧。若要保留真类多个 extendible 的结论，另须 $\lambda$ 以下有无界多个内部 extendible。第 3 条的完整逼近仍以某个内部 extendible 为前提。其余陈述照旧。
* 07 第 2 节对任一截段界只用强不可达、$\Sigma_3$ 正确以及 [Aguilera–Bagaria–Lücke, Theorem 6.6](https://arxiv.org/pdf/2411.11568#page=36) 的三个强迫结论。后三者的假设就是秩嵌入版超紧。在 $U_\lambda$ 中更低的截段界仍为超紧。第 3 节的链条件用其在 $U_\lambda$ 中的 Mahloness，较小有界初段后只需保留超紧，第 4 节的 $N$ 截段比较只须超紧带来的 $\Sigma_2$ 正确度。这些均未用低界自身的 extendibility。
* 07 第 4 节比较不同选取点和第 5 节游戏结论，仍以手稿在真类多个超紧下的结论为输入。对第 1 节证明的序数集逼近和覆盖，可在有两个适当低超紧时同样用局部 $U_\lambda$ 逐层传回。

记改动后的运算为 $F_*$。若 07 的原选取点无界，两者一致。因为在每个原选取点取的是同一个恢复选择强迫和同一个 canonical 模型。

若外层 $V_\rho$ 有无界多个普通 extendible，$R$ 是第 2 节那样的模型，则每个高于 $d$ 的外层 extendible $\lambda$ 都是这个修订版的选取点。由 36 第 3 节，它在 $R$ 已是 $\Sigma_3$ 正确的 extendible。又在外层，$\lambda$ 以下有平稳多个真正的超紧。验证如下。给 $C\subseteq\lambda$ 为 club，取外层不可达 $\chi>\lambda$，高到能正确识别 $\lambda$ 以下的所有超紧。对每个非超紧的基数先取一个失败的目标高度，一次取界即可，因为固定目标处正规细测度的存在由该目标上方有限多个秩决定。取临界点为 $\lambda$ 的 extendibility 嵌入，把 $V_{\chi+\omega}$ 送到 $V_{\chi'+\omega}$，其中 $\chi'$ 不可达。$\lambda$ 在 $V_{\chi'}$ 中超紧，由外层每个目标的低秩测度即可见，而且 $\lambda$ 在所给 club 的像中。反射得到 $C$ 中真正的超紧。与外层保证 $R_\beta\prec R_\lambda$ 的 club 相交，再用第 2 节，即有无界多个修订版低截段界。

因此在 [36 第 4 节](36-cross-height.md) 的递归中，使用 $F_*$，有无界多个普通 extendible 就足够维持各层 ZF、可数列闭性、完整覆盖和逼近及其高处的大基数。若还要在 [37](37-rank-pairs.md) 选出指标 $t$，该处仍用了 $t$ 以下无界多个普通 extendible。
