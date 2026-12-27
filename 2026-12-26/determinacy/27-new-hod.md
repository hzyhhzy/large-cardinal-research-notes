# 同一个塌缩扩张中，对新 $N$ 的 HOD 结构作实际自嵌入

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿从手稿 *A canonical model of set theory* 的原始模型出发。这里不使用 [08](08-all-games.md) 的不动点构造。用 [26](26-fixed-parameters.md) 的最小反例论证，把固定一个额外位置的无界多临界点加强为平稳多临界点。再证明新模型中任意一个实数集参数都能从某个有界塌缩阶段解释而来。

## 1. 结论

在满足 ZFC 加真类多个超紧的 $U$ 中，取超紧基数 $\lambda$，其下有无界多个超紧。取下列两种扩张之一

$$
 E=U[H],\quad H\subseteq\operatorname{Col}(\omega,{<}\lambda),
 \qquad\text{或}\qquad E=U[K],\quad K\subseteq\mathbb Q_{<\lambda}
$$

为相应泛型。记 $M=N^E$，于是 $\omega_1^M=\omega_1^E=\lambda$。对 $M$ 允许使用手稿指定的谓词。

**命题。** 对每个 $A\in\mathcal P(\mathbb R)^M$ 及每个 $\mathrm{HOD}_A^M$ 中含 $\lambda$ 为元素的传递集 $X$，在同一 $E$ 中有平稳多个 $\delta<\lambda$ 满足

$$
   \exists e:X\longrightarrow X\quad
             (e\text{ 初等}\ \land\ \operatorname{crit}(e)=\delta).
                                                               \tag{1}
$$

这里下标 $A$ 指用这个集合为单个附加定义参数。还可要求 $e$ 固定事先指定的有限多个 $X$ 的元素。允许的 $A$ 包括任何单个实数的编码。所有 $A,X$ 共用 $E$，平稳集可依赖于它们。事实上当 $E=U[H]$ 时，在某个地面 club 上的每一个地面强不可达基数都是这样的临界点。

所获映射存在于 ZFC 外层 $E$。这里的 HOD 取自**该层的** canonical 内模型 $M=N^E$，尚未把它换成 $\mathrm{HOD}^E$，也未把映射放回 $M$。

## 2. 加强最小反例引理

设 $\mathfrak B$ 如 26 第 1 节，底集为序数 $\xi\ge\lambda$，含通常序。对 $\beta<\xi$ 考虑

$$
\begin{split}
 G^+(\beta)\iff{}& \exists C\subseteq\lambda\text{ club}\
 \ \forall\rho\in C\text{ 强不可达},\\
 &\quad\exists\text{ 大小小于 }\lambda\text{ 的集合强迫及其条件迫使}\\
 &\quad\exists e:\mathfrak B\longrightarrow\mathfrak B
       \text{ 初等},\qquad e(\beta)=\beta,\qquad \operatorname{crit}(e)=\rho .
\end{split}                                                        \tag{2}
$$

对每个固定的 $\rho$，最后两行的潜在性仍按 26 第 1 节对大小小于 $\lambda$ 的强迫绝对。此类强迫保留某个尾段上的不可达性判定。又 $\lambda$-cc 强迫后的每个 $\lambda$ 的 club 包含地面 club，故整体的 (2) 对大小小于 $\lambda$ 的强迫绝对。

若 $P\subseteq D$ 是共享有关参数及序数的传递内外模型，$\lambda$ 在两边均强不可达，则

$$
                       P\models G^+(\beta)
                  \ \Longrightarrow\ D\models G^+(\beta).
$$

确实，$P$ 的 club 仍是 club，$D$ 的强不可达在 $P$ 中也强不可达，见证偏序按 26 式 (2) 向上可用。

现在令 $\mathfrak B$ 是 26 第 2 节的固定地面像。该节对**每个**地面强不可达 $\rho<\lambda$ 都给出两步小强迫

$$
       U\subseteq U'=U[H_\rho]\subseteq D=U'[G_\kappa],
       \qquad h:U'\to P\subseteq D ,
$$

其中 $\rho<\kappa<\lambda$，$\operatorname{crit}(h)=\rho$，$h(\mathfrak B)=\mathfrak B$，$h(\lambda)=\lambda$。若有最小的 $\beta$ 使 (2) 失败，则在 $U'$ 中它仍是最小反例，在 $P$ 中 $h(\beta)$ 是最小反例。如果 $h(\beta)>\beta$，则 $P\models G^+(\beta)$，经 $D$ 返回 $U$ 得矛盾。因此 $h(\beta)=\beta$，而 $h\upharpoonright\xi$ 就是在 $D$ 中的见证。因这对每个强不可达 $\rho<\lambda$ 均可做，又得矛盾。

故所有位置都满足 (2)。在把 $\lambda$ 以下所有地面集合的大小塌缩为可数的意义下，即将 $V_\lambda^U$ 中每个集合变为可数的扩张中，每个给定的地面小强迫及其地面稠密集族均已可数。于是对每个 $\beta$ 和相应的 $\rho$ 已可直接得到实际的映射。如果 $\lambda$ 在扩张中仍正则且相应的地面不可达集合仍平稳，所获临界点便组成平稳集。

## 3. 任意新实数集参数来自一个早期阶段

先看 $E=U[H]$。写 $H_\nu=H\upharpoonright\nu$。对任一 $A\in\mathcal P(\mathbb R)^M$，有强不可达 $\nu<\lambda$ 及一个

$$
 A_0\in\mathcal P(\mathbb R)\cap N^{U[H_\nu]}
 \qquad\text{使得}\qquad A=A_0^{U[H]} .                              \tag{3}
$$

右上角取 [04](04-real-sets.md) 所用的普遍 Baire 解释。

由 04，$A$ 在 $U[H]$ 普遍 Baire。取地面超紧 $\chi>\lambda$，再取更高的 Woodin 极限 $\Lambda$，例如超紧基数的极限，再取更高的正则基数 $\tau$。可使所用的 Woodin 由小强迫保存，例如使用由更高超紧性所保证的 Woodin 基数。由 [Steel, The Derived Model Theorem, §§1–3](https://math.berkeley.edu/~steel/papers/dm.pdf#page=9)，在 $U[H]$ 中有以某个序数 $Z$ 为支持的 $\tau$-完备齐次系统

$$
              \langle m_s:s\in\omega^{<\omega}\rangle,\qquad
                       A=S_{\vec m}.
$$

这里 $m_s$ 为 $Z^{|s|}$ 上的超滤子，沿分支满足投影相容性，$S_{\vec m}$ 按各分支上的测度塔是否可数完备定义。

先逐个取 $m_s$ 在地面幂集上的迹 $u_s$。这些迹单独都属于 $U$，并且各 $m_s$ 均由各自的迹生成。给出小强迫的直接证明。设 $\mathbb P$ 的大小小于 $\tau$，一个条件迫使 $\dot m$ 是地面集 $Y$ 上的 $\tau$-完备超滤子。若在某段上没有条件决定全部地面 $B\subseteq Y$ 的测度值，就为这段上每个 $p$ 取一个其不能决定的 $B_p$。在泛型扩张中，按照超滤子的选择取 $B_p$ 或其补，交仍非空。交中的一个 $y\in Y$ 属于地面，且决定了这整个选择序列。故某个泛型中的条件迫使所有选择都按此 $y$ 计算，与该条件自身的 $B_p$ 矛盾。由稠密性即得迹属于地面。若 $D\in m$，则

$$
                 D=\bigcup_{p\in H}\{y:p\Vdash \check y\in\dot D\},
$$

其中 $H$ 在此式中为相应泛型。由完备性某个地面项属于迹，证明生成断言。

固定地面对有关测度集合的良序。整个 $(u_s)$ 由一个可数序数列记录，而 $\lambda$-cc 和正则性使每一个这样的列的名字都可局限在有界初段。故取一个充分高的强不可达 $\nu<\lambda$ 即有 $(u_s)\in U[H_\nu]$。在该层取由 $(u_s)$ 逐项生成的超滤子。它们恰好是 $(m_s)$ 在该层幂集上的限制，故在该层仍构成 $\tau$-完备齐次系统。

令 $A_0$ 为这个系统在 $U[H_\nu]$ 识别的实数集。由 [Steel，Proposition 1.5 和 §1 的 Martin–Solovay 树论证](https://math.berkeley.edu/~steel/papers/dm.pdf#page=7)，$A_0$ 有对所有大小 $<\tau$ 强迫互补的树，且在尾塌缩后的解释正好是 $A$。利用 $\chi<\Lambda<\tau$，04 第 1 节的逆向证明给出 $A_0\in N^{U[H_\nu]}$。这是因为该证明只需在 $\Lambda$ 的层次有尺度和比较关系，且这些关系的树能处理 $\chi$ 大小的塔强迫。$\Gamma^\infty$ 假设只用来保证这个有限高度的输入。现在再用手稿 Theorem 2.10，就知 $A_0$ 在该层也对任意集合强迫普遍 Baire。这证明 (3)。

## 4. 用一个固定结构涵盖全部额外序数参数

先仍取 $E=U[H]$。给定 $A,X$，按 (3) 取 $U_0=U[H_\nu]$ 和 $A_0$。选一个充分高的地面强不可达 $\theta>\lambda$，使 $X\in(\mathrm{HOD}_A^M)_\theta$。在 $N^{U_0}$ 中用定义码良序将

$$
                    \left((\mathrm{HOD}_{A_0}^{N^{U_0}})_\theta,\in\right)
$$

编成一个序数结构 $\mathfrak A$。将头 $\omega_1^{U_0}$ 个位置依次留给小序数，加谓词标记这段，加上底集序数序。若要同时固定有限多个元素，也可加入带编号的配对、有限元组编码等关系。等价地，可在大结构中直接考虑有限元组本身的编号。由于 $\theta$ 为极限，有限元组仍在这段 HOD 内。

对此 $\mathfrak A$ 在 $U_0$ 使用 26 第 2 节的高塔像 $\mathfrak B$。它在 $U[H]$ 正是用同一定义从 $A,\theta$ 编码 $(\mathrm{HOD}_A^M)_\theta$ 得到的结构。理由是 $\theta$ 被 $\lambda$ 塔固定，$A_0$ 按 (3) 解释，且 $\mathfrak B$ 的序数关系及底集由塌缩齐次性逐项决定。尾塌缩可以直接看作 $U_0$ 上的全 $\lambda$ 塌缩的等价表示，省略的有界初段被尾部吸收。

在 $U_0$ 应用第 2 节的 (2)，取为 $\beta$ 的是 $X$ 在目标结构里的位置，或包含 $X$ 与各个指定参数的有限元组的位置。无须这个序数在原高塔的像域内。于是相应 club 上每个 $U_0$ 的强不可达 $\rho<\lambda$ 都给出 $U[H]$ 中的真实自映射，固定 $\beta$。通过编码双射将其还原并限制到 $X$ 即得 (1)。$\lambda$ 在 $U$ 超紧，故地面强不可达集合平稳。$U_0$ 的 club 包含一个地面 club，$\nu$ 以上的不可达判定没有变化，$\lambda$-cc 保留平稳性。

最后若 $E=U[K]$，按手稿 Theorem 2.31 取共同扩张 $D=U[K][H]$。在其中 $N^{U[K]}=N^{U[H]}$，故仍可在 $U[H]$ 用 (3) 处理所有 $A$。整个 $H_\nu$ 是可数个低秩地面条件的集合，因 $D$ 不增加 $U[K]$ 的可数序数列，故 $H_\nu\in U[K]$。于是 $U_0\subseteq U[K]$。在 $U[K]$ 中，$\lambda=\omega_1$，所有 $U_0$ 中大小小于 $\lambda$ 的集合均已可数，而大小小于 $\lambda$ 的偏序的地面稠密集族也在此列。故 (2) 给出的实际自映射可直接在 $U[K]$ 内取。相应不可达集合与 club 的交在 $U[H]$ 平稳，$D$ 是其 proper 扩张，平稳性保持，故该交在中间模型 $U[K]$ 也平稳。

### 补充

第 2 节还可回用于 26 第 3 节。先在 $U[K]$ 为每个 $\beta<\xi$ 分别取平稳多个临界点及相应映射，然后一次收集，放入同一个 Poveda 扩张。平稳性向内模型下降。这样反射得到的可数闭强迫可同时让**每个**指定位置各有平稳多个临界点，仍可保住给定的不可达基数列。
