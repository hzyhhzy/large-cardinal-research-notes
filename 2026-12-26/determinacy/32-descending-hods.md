# 用不同高度的塌缩构成严格递降的 HOD 序列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿把 [24](24-local-berkeley.md)、[25](25-closed-virtual-berkeley.md) 和 [30](30-hod-separation.md) 放在一起使用。给出一个 ZFC 背景中的模型序列。它的每个真后项都被前项中的实际初等映射作用，在足够高的后项上这些映射是自嵌入。

## 1. 设定与结论

取 [25 第 1 节](25-closed-virtual-berkeley.md) 给出的 $U$。以下只需 $U$ 满足 ZFC，有真类多个超紧，并且

$$
                         \mathrm{HOD}^U=\mathrm{HOD}^{N^U}.          \tag{1}
$$

可对 $N^U$ 使用手稿指定谓词。说明为什么 25 足够。该文第 4 节把 $U$ 内从序数可定义的每个序数关系放回 $N^U$，且在那里仍从序数可定义。把遗传定义对象的传递闭包以定义码良序编号并坍缩即可。反向只需 $N^U$ 以及谓词在 $U$ 内可定义。

起点记为 $\delta_0=\omega_1^U$，置 $K_{\delta_0}=\mathrm{HOD}^U$。其余指标取 $U$ 的全部超紧基数。对这样的 $\delta$ 定义

$$
 K_\delta=\mathrm{HOD}^{N^{U[H_\delta]}},\qquad
             H_\delta\subseteq\operatorname{Col}(\omega,{<}\delta)
                    \text{ 为 }U\text{ 泛型}.                      \tag{2}
$$

这是 $U$ 的一个无须实际泛型的内模型。固定任一秩段，用定义码良序把该秩段编成序数关系。这些关系和底集序数由塌缩齐次性逐项决定，故在 $U$ 就有这段的码，坍缩即可。它们一致地由两个序数参数定义。因此 $(\delta,\alpha)\mapsto(K_\delta)_\alpha$ 在 $U$ 中一阶可定义，且每个结果都属于 $K_{\delta_0}$。这里仍以下标 $\alpha$ 表示秩截段。

将得到如下结论。

1. 若 $\delta<\kappa$ 是两个指标，则 $K_\kappa\subseteq K_\delta$。只要 $\kappa$ 下方另有一个超紧基数，这个包含就严格。因而可取真类长的严格递降子列。
2. 有初等映射 $i_{\delta,\kappa}:K_\delta\to K_\kappa$，临界点为 $\delta$，且 $i_{\delta,\kappa}(\delta)=\kappa$。对每个 $\alpha$ 都有

$$
             i_{\delta,\kappa}\upharpoonright (K_\delta)_\alpha
                                                      \in K_\delta . \tag{3}
$$

3. 若 $\tau>\kappa$ 是另一个指标，则 $i_{\delta,\kappa}$ 把 $K_\tau$ 初等地映入其自身。对所有高于 $\tau$ 的地面强不可达 $\theta$，它也把 $(K_\tau)_\theta$ 初等地映入其自身。这些秩段自映射属于 $K_\delta$。
4. 交 $K_\infty=\bigcap_\delta K_\delta$ 是 ZFC 内模型。它受每个 $i_{\delta,\kappa}$ 的初等自嵌入作用。它还是一个在任意集合强迫后可用同一公式定义的类，且包含于 $U$ 的 generic HOD。

这里的类初等性按逐公式理解。(3) 不表示整个类在 $K_\delta$ 中由一个参数定义。尤其没有断言后项能收录作用于自己的上述映射。

## 2. 切换背景与更高塌缩相容

先在 $U$ 中令 $h:U\to P\subseteq U[G_\delta]$ 为 $\delta$ 处平稳塔超幂，其中 $\delta$ 是超紧指标。由 (1) 的初等像和手稿 Theorem 2.3，

$$
           \mathrm{HOD}^P=\mathrm{HOD}^{N^P}=K_\delta .             \tag{4}
$$

这里 $N^P=N^{U[G_\delta]}$，而后者在手稿的共同扩张中等于 $N^{U[H_\delta]}$。若 $\tau>\delta$ 超紧，则 $\tau$ 在 $P$ 仍超紧，且 $h(\tau)=\tau$。$P$ 中用式 (2) 在 $\tau$ 处重算的结果满足

$$
                           K_\tau^P=K_\tau^U .                     \tag{5}
$$

为证 (5)，取任一地面强不可达 $\theta>\tau$，必有 $h(\theta)=\theta$。在 $N^U$ 中把 $(\mathrm{HOD}^{N^U})_\theta$ 用定义码良序编成序数关系 $\mathfrak A$，含通常序数序，且约定小于 $\omega_1$ 的序数使用自身为位置。它只用 $\theta$ 作参数。以 $g$ 表示 $\tau$ 塔，$g(\mathfrak A)$ 正是 $(K_\tau^U)_\theta$ 的固定地面码，理由与 (4) 相同。由 [24 第 2 节](24-local-berkeley.md) 及 [26 第 2 节](26-fixed-parameters.md) 允许固定 $\theta$ 的版本，

$$
                            h(g(\mathfrak A))=g(\mathfrak A) .
$$

左边由初等性就是 $P$ 重算的 $(K_\tau^P)_\theta$ 的码。同一良基外延关系的坍缩相同。让 $\theta$ 无界增长就得 (5)。这一步用到 [05](05-canonical-image-tables.md) 的高塔比较。

于是 $K_\tau^U=K_\tau^P\subseteq\mathrm{HOD}^P=K_\delta$。对起点直接用式 (2) 的齐次性。若 $\tau$ 下方有另一超紧基数，则在 $P$ 仍如此。这里当较小超紧基数不超过 $\delta$ 时，取它在 $h$ 下的像，仍严格小于 $h(\tau)=\tau$。对 $P$ 的 $\tau$ 塌缩使用 30 的空参数版本，得到

$$
                  K_\tau^P\subsetneq\mathrm{HOD}^{P[H_\tau^P]}
                                  \subseteq\mathrm{HOD}^P .
$$

说明这里不要求 $\tau$ 是超紧的极限。30 中 $A=\varnothing$ 时，第 3 节直接用 $U_0$ 为原背景，省去有界初段解释与 $\rho$ 塌缩。只需在 $\tau$ 之下取一个超紧基数，用其塔在 $\tau$ 塔像上给出的序数图即可。30 的其他论证不变。同样可将 $P$ 换成 $U$。这证明第一项。

## 3. 映射和它的秩段

当 $\delta=\delta_0$ 时在 $U$ 中工作。否则取第 2 节的 $P$ 为工作背景，统一记作 $P$。其中有 $K_\delta=\mathrm{HOD}^P$，$\kappa$ 仍超紧，而 $\omega_1^P=\delta$。令 $k:P\to Q$ 为 $\kappa$ 处的塔嵌入。由 (4)、(5) 在相应背景中的应用，

$$
                k(\mathrm{HOD}^P)=\mathrm{HOD}^Q
                                      =K_\kappa^P=K_\kappa^U.
$$

这里和下文的类像左式表示按同一定义在目标模型解释的类。令 $i_{\delta,\kappa}=k\upharpoonright K_\delta$，即得相应初等性和临界点。

每个 $x\in K_\delta$ 可在 $P$ 中以一个 OD 的良基外延序数关系及一个根位置编码。这些序数关系属于 $K_\delta=\mathrm{HOD}^{N^P}$，从而按手稿 Theorem 2.7 为 $P$ 中 canonical 的序数集。根位置和序数关系的 $k$ 像均可在 $P$ 中通过强迫关系计算，解码就是 $k(x)$。以统一公式计算对 $(K_\delta)_\alpha$ 的限制，该限制在 $P$ 中由序数参数 $\alpha,\kappa$ 定义，且其所有有序对的两个分量都属于 $K_\delta$。故限制属于 $\mathrm{HOD}^P=K_\delta$。这证明 (3)。

还要说明 $P$ 用到泛型时并未因此失去各秩段之间的一致性。若 $\delta>\delta_0$，上段每个输入序数码及其根位置均是 $U$ 地面对象。按 [05 第 3 节式 (2)](05-canonical-image-tables.md)，在 $P$ 计算其 $\kappa$ 塔像与在 $U[H_\delta]$ 中计算相同。后者对地面输入不依赖于塌缩泛型，由齐次性逐位决定。因此整个映射也可以在 $U$ 中用 $\delta,\kappa$ 作为参数定义。输入对象若有多个编码，初等性保证它们给出同一输出。

若 $\tau>\kappa$ 是指标，则在 $P$ 中再次使用 (5)，可见 $k$ 从 $K_\tau^P$ 到 $K_\tau^Q$ 的限制是 $K_\tau^U$ 的初等自嵌入。它就是 $i_{\delta,\kappa}$ 的对应限制。每个地面强不可达 $\theta>\tau$ 在 $P$ 强不可达，且 $k(\theta)=\theta$，故限制至 $(K_\tau)_\theta$ 仍初等。又 $(K_\tau)_\theta\in K_\delta$，因其在 $P$ 中由序数定义且所有成员在 $K_\delta$。故 (3) 给出所说的成员性。

## 4. 交、稳定与强迫不变性

对每个固定秩 $\alpha$，递降序列 $(K_\delta)_\alpha$ 在某个指标以后恒定。对每个最终退出的 $V_\alpha^U$ 元素收集其首次退出的指标，由替换公理可取统一上界。这一步利用第 1 节的统一定义。故

$$
                (K_\infty)_\alpha=(K_\delta)_\alpha
                    \quad\text{对充分大的指标 }\delta.
$$

交显然传递且含所有序数。对分离、替换的任意固定公式，可在 $U$ 中对可定义类 $K_\infty$ 做有限公式反射，取充分高且包含所需参数的反射秩段。若在 $K_\infty$ 内假设替换的前提，则反射可同时保证各点的相应见证位于该段。再取一个大到这段以上 $\omega$ 多层都已经稳定的 $K_\delta$。通过共同的集合满足关系在 $K_\delta$ 中执行构造，结果仍在稳定区间。幂集、配对、并集及良序也只涉及有界秩，于是 $K_\infty$ 满足 ZFC。

在 $P$ 和 $U$ 中交的结果相同。事实上每个 $U$ 中足够高的超紧指标仍为 $P$ 的指标，(5) 使这条共同的无界子列逐项一致。$P$ 本身满足 (1)，故两边都是递降列，共同无界子列已经足够。将此论证再用于 $P,Q$，便知 $i_{\delta,\kappa}\upharpoonright K_\infty$ 是 $K_\infty$ 的初等自嵌入，其每个秩段的图在 $K_\delta$ 中。

为陈述强迫不变性，统一用「对所有充分大的超紧 $\delta$，$x\in K_\delta$」定义所取的类。在 $U$ 这与交相同。令 $V$ 是任意集合强迫扩张。在两个模型中，充分高的超紧基数一致，这是 Lévy–Solovay 小强迫定理。对这样的 $\delta$，$V$ 的 $\delta$ 塌缩吸收前面的强迫，与 $U$ 的同一塌缩等价。故两边按 (2) 计算的 $K_\delta$ 一致。这里不需要 $V$ 满足 (1)。于是同一公式仍给出 $K_\infty$。并且每个高 $K_\delta$ 都包含于 $\mathrm{HOD}^V$，故

$$
                K_\infty\subseteq\bigcap_{V\text{ 为 }U
                         \text{ 的集合强迫扩张}}\mathrm{HOD}^V .
$$

这只建立了对 generic HOD 的一个方向。没有把 $K_\infty$ 与 $U$ 或任何指定扩张的 HOD 等同。

## 5. 两个直接后果

对任意两个超紧指标 $\delta<\kappa$，$K_\delta$ 中存在 $\delta$ 上的正规测度。只须以 (3) 定义

$$
                     W=\{X\in\mathcal P(\delta)^{K_\delta}:
                                         \delta\in i_{\delta,\kappa}(X)\}.
$$

通常的临界点证明给出正规性与完备性。起点同理。这里说的是 $\delta$ 在不同的内模型中分别可测。

另外，在 $K_\delta$ 中，对任一更高的超紧极限指标 $\tau$，每个地面强不可达 $\theta>\tau$ 的结构 $((K_\tau)_\theta,\in)$ 已有临界点在 $\tau$ 以下无界的真实自嵌入。取任意两个指标 $\delta\le\rho<\kappa<\tau$，用 $i_{\rho,\kappa}$ 在这段上的限制。它属于 $K_\rho\subseteq K_\delta$。同样可把 $K_\tau$ 换成 $K_\infty$。这仍是对于指定的秩段结构的结论，未把 $K_\tau$ 改成 $K_\delta$ 自身的 HOD，也未证明任意附加元素都能固定。
