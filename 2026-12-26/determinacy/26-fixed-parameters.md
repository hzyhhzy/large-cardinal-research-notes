# 固定任意额外序数参数，并在一次扩张里处理整段 HOD

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [24](24-local-berkeley.md) 中得到的是对一个无额外序数参数描述的结构做高塔取像，再构造一张低塔自映射。这里用一个最小反例论证，使这一个高塔像的**每个**位置都可以单独固定。目标是一份扩张里同时有覆盖整段 HOD 所需的映射。关键输入仍是手稿 *A canonical model of set theory* 和 [05](05-canonical-image-tables.md) 的高塔比较。

## 1. 关于小强迫的一个一般观察

暂在 ZFC 的 $U$ 内，令 $\lambda$ 为强不可达，$\mathfrak B$ 为一个底集是序数 $\xi\ge\lambda$ 的集合结构，包括通常的序数序。下文说一个映射有临界点 $\delta$，指它固定 $\delta$ 以下的所有序数并把 $\delta$ 上移。

给 $\beta<\xi$，定义 $G(\beta)$ 表示对每个 $\gamma<\lambda$ 都有某个大小小于 $\lambda$ 的集合强迫及一个条件，迫使存在初等自映射 $e:\mathfrak B\to\mathfrak B$，满足

$$
           \gamma<\operatorname{crit}(e)<\lambda,\qquad e(\beta)=\beta .
                                                               \tag{1}
$$

这里不同 $\gamma$ 可以使用不同强迫。每个 $\beta$ 的 $G(\beta)$ 对大小小于 $\lambda$ 的强迫绝对。

从地面向扩张，见证偏序可不变。在扩张上再对它取泛型，就是地面上的泛型，初等性为原结构的绝对性质。从扩张向地面，给一个 $\gamma$，取某个条件及所需名字，用两步迭代。第二步的偏序可先用一个固定小于 $\lambda$ 的序数重新编号，必要时再加强一次第一步条件。这给出大小小于 $\lambda$ 的稠密表示。因 $\gamma$ 任意即得所述绝对性。等价地可以使用 $\operatorname{Col}(\omega,{<}\lambda)$ 吸收。

还需要一个单向观察。若 $P\subseteq E$ 为含同样序数的传递内外模型，共有 $\mathfrak B,\xi,\lambda,\beta$，且 $\lambda$ 在两边都还是基数，则

$$
                         P\models G(\beta)
                \quad\Longrightarrow\quad E\models G(\beta).        \tag{2}
$$

每个 $P$ 中的小强迫在 $E$ 仍小。可在 $E$ 上取泛型比较，理由如上。此处没有说 $P$ 中的某个平稳集在 $E$ 中仍平稳。

### 1.1. 最小反例引理

假设对于任意 $\gamma<\lambda$，有一份大小小于 $\lambda$ 的初步强迫扩张 $U'$，再有另一份这样的扩张 $E\supseteq U'$，其中存在初等嵌入

$$
                       h:U'\longrightarrow P\subseteq E
$$

使

$$
 \gamma<\operatorname{crit}(h)<\lambda,\qquad
 h(\lambda)=\lambda,\qquad h(\mathfrak B)=\mathfrak B.
$$

这里 $P$ 为内模型，且 $h\upharpoonright\xi\in E$。则 $U$ 中对每个 $\beta<\xi$ 都有 $G(\beta)$。

假设失败，取最小的失败位置 $\beta$。到 $U'$ 它仍是最小反例。故 $P$ 中 $h(\beta)$ 是最小反例。若 $h(\beta)>\beta$，则 $P\models G(\beta)$，由 (2) 得 $E\models G(\beta)$，再由小强迫绝对性回到 $U$，矛盾。所以 $h(\beta)=\beta$。可是 $h\upharpoonright\xi$ 本身就在所用的两次小强迫后见证 (1)。对每个 $\gamma$ 均可这样做，又与 $\neg G(\beta)$ 矛盾。

这个论证只能断言单独每个位置都有许多映射可以固定它。没有要求一张非平凡映射同时固定所有位置。

## 2. 在高塔的固定地面像上应用

现在 $U$ 满足真类多个超紧。取超紧 $\lambda$，其下有无界多个超紧。在 $N^U$ 中设 $\mathfrak A$ 是底集为序数 $\eta\ge\omega_1$ 的关系结构，由固定公式从一个实数集 $A$、以及一个有限或可数序列 $\vec\theta$ 定义。要求各 $\theta_n$ 在 $U$ 中强不可达且大于 $\lambda$。允许该列为空。结构可有固定可数个有限元关系，并含通常序数序。取 $g:U\to P_\lambda\subseteq U[K]$ 为高塔嵌入，置

$$
                \mathfrak B=g(\mathfrak A),\qquad \xi=g(\eta).
$$

按 24 的方法，$\mathfrak B,\xi$ 为固定地面对象。且 $g(\vec\theta)=\vec\theta$。小于强不可达 $\theta_n$ 的塔，其支持与函数值域的代码给出对每个 $\alpha<\theta_n$，$g(\alpha)<\theta_n$；再由 $\theta_n$ 正则得 $g(\theta_n)=\sup g[\theta_n]=\theta_n$。列的长度被固定，故整列也被固定。

给定 $\gamma<\lambda$，取 $\gamma<\rho<\kappa<\lambda$，其中 $\rho$ 不可达，$\kappa$ 超紧。先强迫

$$
       U'=U[H_\rho],\qquad H_\rho\subseteq\operatorname{Col}(\omega,{<}\rho).
$$

于是 $\omega_1^{U'}=\rho$。$\kappa,\lambda$ 仍超紧，所有 $\theta_n$ 仍不可达。令 $h$ 为 $U'$ 中 $\kappa$ 处的塔嵌入，$E$ 为该塔扩张。两步均小于 $\lambda$。

**断言。** $h(\mathfrak B)=\mathfrak B$。

在 $U'$ 中重新用同一公式从 $A^{U'}$ 和 $\vec\theta$ 定义一个结构 $\mathfrak A'$。由 04 的含实数集参数的不变性及高塌缩对 $\vec\theta$ 的固定，定义仍有效。具体地，两边均初等嵌入各自 $\lambda$ 塌缩的 canonical 模型，且这些塌缩可取共同的扩张。原来和现在的实数集均解释为其中同一个实数集。故在 $U'$ 对 $\mathfrak A'$ 取 $\lambda$ 塔像，仍得同一个 $\mathfrak B$。在 $U'$ 内应用 24 第 2 节，其证明中低塔和高塔都固定 $\vec\theta$，遂得断言。

于是第 1 节引理适用。现在回到 $U[K]$。对每个 $\beta<\xi,\gamma<\lambda$，其见证小强迫在 $U[K]$ 已经可数，连同地面稠密集族也可数，因为 $\lambda$ 在 $U$ 强不可达且塔扩张将它变成 $\omega_1$。所以在 $U[K]$ 里已经能取出需要的 $U$-泛型。**同一个 $U[K]$ 中对每个 $\beta<\xi$，都有临界点在 $\lambda$ 内无界的自嵌入固定 $\beta$。**

这里也说明为何不需要先得到 $U[K]$ 与 $U$ 的高塌缩扩张之间的商强迫是可数闭的。手稿 Theorem 2.31 给出的 proper 和可数分配性质本身并不蕴涵可数闭。

## 3. 保住指定不可达基数的可数闭强迫

在 $U[K]$ 中收集一套见证映射。手稿 Corollary 2.18 使这套见证属于 $P_\lambda$ 的一份可数闭强迫扩张，介于 $P_\lambda$ 与 $U[K]$ 之间。$P_\lambda$ 和 $U[K]$ 有相同的 $\omega_1=\lambda$。每个 $\theta_n$ 在 $U[K]$ 中仍强不可达，所以在该中间模型也强不可达。用真值引理并沿 $g$ 反射，得到如下命题。

**命题。** 在 $U$ 有同一个可数闭集合强迫，保留 $\vec\theta$ 的每一项为强不可达，且迫使对**每个** $\beta<\eta$，$\mathfrak A$ 上固定 $\beta$ 的初等自嵌入的临界点在 $\omega_1$ 中无界。

还可在同一份强迫扩张里，要求整个 $\mathfrak A$ 的自嵌入临界点组成平稳集，此项不另要求固定 $\beta$。给出理由。依手稿 Theorem 2.31 取 $U[K][H]$，它亦为 $U[H]$ 的 proper 扩张，其中 $H$ 是 $\operatorname{Col}(\omega,{<}\lambda)$ 泛型。所有地面中小于 $\lambda$ 的不可达 $\rho$ 组成的集合在 $U$ 平稳，在 $\lambda$-cc 的 $U[H]$ 仍平稳，且在共同扩张中仍平稳。对每个这样的 $\rho$，可取 $H_\rho=H\upharpoonright\rho$ 以及一个 $\rho<\kappa<\lambda$ 的超紧 $\kappa$。第 2 节的 $h\upharpoonright\xi$ 实际属于 $U[H_\rho]$，这是由手稿 Theorem 2.3 (1) 用强迫关系逐项收集的地面图。又 $H_\rho$ 属于 $U[K]$，因为它是一个可数低秩滤子，可用可数序数列记录，且共同扩张不添这类列。因此每个这样的 $\rho$ 在 $U[K]$ 已有见证。上述平稳集和这些见证都可在 $U[K]$ 中收集，再放入同一份 Poveda 扩张中。平稳性向该中间模型下降。由此得到所说的附加要求。

## 4. 同时处理原 HOD 的一整个高度

现在取 [25](25-closed-virtual-berkeley.md) 中的 $U,M$，其中 $U$ 满足 ZFC、真类多个 extendible，$M=N^U$ 为 07 的不动点。取在 $U$ 中强不可达的 $\theta$，使它下方有如上第 2 节的 $\lambda$。有一份 $U$ 中的可数闭强迫，保留 $\theta$ 强不可达，且在扩张中使得

$$
\begin{gathered}
  \text{对每个 }X\in (\mathrm{HOD}^U)_\theta
  \text{ 传递且 }\omega_1\in X,\ \text{每个 }\gamma<\omega_1,\ \text{存在}\\
        j:X\longrightarrow X\text{ 初等},\qquad
             \gamma<\operatorname{crit}(j)<\omega_1 .              \tag{3}
\end{gathered}
$$

更强地同时允许 $X=\left(\mathrm{HOD}^U\right)_\theta$ 本身。若只关注在高度 $\theta$ 处截出的 ZFC 模型，可将 (3) 中的 $\mathrm{HOD}^U$ 换成 $\mathrm{HOD}^{U_\theta}$。

为处理这一点，要容许第 3 节的结构带额外任意序数参数。用 25 的方法，但把筛选反例的断言整个放回 $M$ 中书写。记 $D(\mathfrak A,\vec\theta)$ 是第 3 节命题的强迫存在性，包括可选的平稳性结论。在 $M$ 内考虑

$$
 \widehat D(\mathfrak A,\vec\theta)\quad\Longleftrightarrow\quad
 \exists\zeta\ \bigl(\zeta\text{ 为充分高截段界，且 }
  1_{Q_\zeta}\Vdash
  V_\zeta\models D(\check{\mathfrak A},\check{\vec\theta})\bigr).
$$

「充分高」只指超过所给结构、常数及其有限元真值表的秩并留出 $\omega$ 的余量。这里要求所用 $\zeta$ 在 $M$ 中为 07 的截段界，因 $M=W_\tau\prec W$，这些界也是 $W$ 的截段界。则

$$
                M\models\widehat D(\mathfrak A,\vec\theta)
                  \quad\Longleftrightarrow\quad
                  U\models D(\mathfrak A,\vec\theta).             \tag{4}
$$

事实上 $U_\zeta$ 是 $M[G_\zeta]$ 的相应秩段，$\zeta$ 在 $U$ 强不可达。对于 $U_\zeta$ 中的见证强迫，扩张后仍有 $(U[P])_\zeta=U_\zeta[P]$，这里以 $P$ 代指该强迫的同一泛型。因强迫小于 $\zeta$，通常的小秩名字可在 $U_\zeta$ 中取到。故见证及强迫后要求在两边一致。若在 $U$ 先有见证，就取 $\zeta$ 更高使见证在内。最后用 $Q_\zeta$ 的齐次性把真值换成最大条件强迫。这证明 (4)。

给定实数集 $A$ 及固定的 $\vec\theta$，如有任何从 $A,\vec\theta$ 和额外序数参数定义的结构失败，按 (4) 在 $M$ 内选定义码最小的反例。它本身就由 $A,\vec\theta$ 定义。第 3 节与 (4) 排除了它。故第 3 节的命题对所有这样的结构都成立。

由 25 第 4 节的齐次性论证，$U$ 内从序数参数定义的序数关系在 $M$ 内仍由序数参数定义。将 $\left(\mathrm{HOD}^U\right)_\theta$ 连同其成员关系、标记 $\omega_1$ 以下序数的谓词和一个定义码良序用序数编号，仍把头 $\omega_1$ 个位置留给小序数。这个编码在 $U$ 内由序数参数定义。故可把上述命题用于这一份结构。给定其中的 $X$，固定它的编号，映射便把 $X$ 作为集合固定，限制后得到 $X$ 的初等自映射。临界点不变，因为 $\omega_1\in X$。取空标记或任一固定位置则得到大结构本身的映射。同理可对 $\mathrm{HOD}^{U_\theta}$ 作该编码。

事实上可同时对多个所需结构做带标记的不交并，使用同一个编号系统和同一份见证强迫。若要加入实数参数 $x$，用 $\mathrm{HOD}_x$ 和单个 $x$ 作附加参数即可。

### 限制

在强迫扩张中，(3) 的每个 $X$ 及相应映射均在保留下来的高度 $\theta$ 以下。因此这给出一个 ZFC 模型，对指定的**旧** HOD 的整段传递集都有实际初等自嵌入。尚未证明新模型的 HOD 组成的全集合族仍被旧 HOD 包含。Poveda 所给的可数闭强迫在这里也没有主张是齐次的。不能因此就在新模型中去掉 (3) 的旧模型上标。
