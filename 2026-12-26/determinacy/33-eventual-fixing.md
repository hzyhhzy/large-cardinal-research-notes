# 更高两塔的序数图及最终固定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [32](32-descending-hods.md) 的设定中，取 $U$ 为 [25](25-closed-virtual-berkeley.md) 的特定模型。以下第 2 节要用其恢复选择公理的构造，而不只是 32 式 (1)。设 $\tau$ 为超紧基数，是超紧基数的极限。写

$$
    S_\tau=\{\rho<\tau:U\models\rho\text{ 超紧}\}.
$$

此集合在 $U$ 定义。没有预设它属于后文的任何一个新 $N$ 或该 $N$ 的 HOD。

## 1. 先用模型递降固定任意元素

本节只用 32 的模型和映射结论。取任意指标 $\delta<\tau$。对每个 $X\in K_\tau$，若 $X$ 传递且 $\tau\in X$，则在 $K_\delta$ 中有临界点在 $\tau$ 以下无界的 $X$ 的实际初等自嵌入。

固定一个高于有关各参数的地面强不可达 $\theta$。用 $(K_\tau)_\theta$ 的定义码良序编码其成员关系，第一段 $\tau$ 个位置留给小于 $\tau$ 的序数，谓词标记此段。记所得序数结构为 $B$，底集为 $\eta$。这份码及相应解码双射属于 $K_\tau$。对 $\delta\le\rho<\kappa<\tau$，按 32 的第 2、3 节，$i_{\rho,\kappa}$ 固定此码和解码双射。具体地，在以 $\rho$ 为低端的工作背景里，这正是将带参数 $\theta$ 的相应整份编码取高度 $\tau$ 的塔像。再取较小 $\kappa$ 塔时，24 第 2 节固定该序数码，传递坍缩的唯一性给出解码双射也固定。

在每个 $K_\rho$ 考虑断言 $G(\beta)$，即对每个 $\gamma<\tau$，在 $B$ 上有一个固定 $\beta$ 且临界点严格介于 $\gamma,\tau$ 之间的初等自映射。若在 $K_\delta$ 有最小失败位置 $b_\delta$，则在后来每个 $K_\rho$ 都有最小失败位置 $b_\rho$。事实上自映射的见证向较大外模型保持，所以 $b_\rho\le b_\delta$。另一方面初等性给出

$$
                       b_\rho=i_{\delta,\rho}(b_\delta)\ge b_\delta .
$$

故所有 $b_\rho$ 相同，且所有 $i_{\rho,\kappa}$ 都固定这个位置。取任意充分高的 $\rho<\kappa<\tau$，$i_{\rho,\kappa}$ 在整个 $B$ 上的限制属于 $K_\rho\subseteq K_\delta$，临界点为 $\rho$，恰好见证所需断言，矛盾。用 $X$ 的位置并解码后限制到 $X$ 就得所述结论。也可用一个有限元组的位置来固定任意指定的有限多个元素。

## 2. 固定一个更高的序数图

写 $T_\kappa$ 为 $U$ 中 $\kappa$ 塔在序数上的作用。按手稿 *A canonical model of set theory* 的 Theorem 2.3 (1)，它是从 $\kappa$ 定义的类函数。对两个超紧基数 $\rho<\kappa$，记

$$
         L_{\rho,\kappa}=i_{\rho,\kappa}\upharpoonright\mathrm{Ord}.
$$

若 $g_\rho:U\to P_\rho$ 为 $\rho$ 塔，$\theta>\kappa$ 为强不可达，则

$$
           L_{\rho,\kappa}\upharpoonright\theta
               =g_\rho(T_\kappa\upharpoonright\theta).             \tag{1}
$$

右边就是在 $P_\rho$ 内计算的 $\kappa$ 塔序数图。以下说明它是独立于 $\rho$ 塔泛型的地面对象，而且被任何更低的塔固定。

先证明 $T_\kappa\upharpoonright\theta$ 在 $M=N^U$ 中可用 $\kappa,\theta$ 以及若干高于 $\theta$ 的 $U$ 强不可达基数定义。$U$ 是一次恢复选择后的秩截段，$M$ 是相应的原模型截段。按 [07](07-descent.md) 的截段等式和 25 第 4 节，取一个充分高的截段界 $\zeta>\theta$。$\zeta$ 在 $U$ 仍为强不可达，且 $U_\zeta$ 是 $Q_\zeta$ 扩张的秩 $\zeta$。

$T_\kappa\upharpoonright\theta$ 在 $U_\zeta$ 里计算与在 $U$ 一样。为见此，对 $\alpha<\theta$，塔超幂中常值 $\alpha$ 以下的所有序数代表可以取为大小小于 $\kappa$ 的塔支持上的、取值小于 $\alpha$ 的函数。它们、比较所用的平稳塔条件以及泛型商的名字都在 $U_\zeta$。其序型低于 $\theta$，因为 $\theta$ 在地面强不可达，且塔大小小于 $\theta$。同一泛型下比较关系和序型绝对。这个检验也可直接在全模型与其秩截段使用同一塔泛型进行。于是对 $\alpha,\beta<\theta$，在 $M$ 中可用最大条件关于 $Q_\zeta$ 的强迫关系，询问 $V_\zeta$ 中上述序数值是否为 $\beta$。强迫齐次性使这个判据与实际所得一致。所需附加参数只有 $\zeta$。若在 $M$ 中定义截段迭代需要指明其所用的原截段，仍可取更高的截段界。整个论证没有把某个任意的额外序数定义码当作被低塔固定的参数。

将 [24 第 2 节](24-local-berkeley.md)、[26 第 2 节](26-fixed-parameters.md) 应用于此序数图。参数 $\kappa,\theta,\zeta$ 全是高于 $\rho$ 的强不可达，均被有关塔固定。故若 $\epsilon<\rho$ 为超紧，$h_\epsilon:U\to P_\epsilon$ 为其塔，则

$$
          h_\epsilon(L_{\rho,\kappa}\upharpoonright\theta)
                                =L_{\rho,\kappa}\upharpoonright\theta .
                                                                    \tag{2}
$$

特别地，(1) 的图可以直接用塔强迫关系在 $U$ 中定义。从 $P_\epsilon$ 出发用同一公式对 $\rho,\kappa$ 计算，所得在 $\theta$ 上的图与 $U$ 完全相同。$\theta$ 可以任意高。这一步比只知道各个 $K_\rho$ 在更早的背景间一致更强。

## 3. 每个序数在足够高的所有对上固定

**定理。** 对每个序数 $\beta$，有 $\xi<\tau$ 使

$$
       \rho,\kappa\in S_\tau,\quad \xi<\rho<\kappa
                      \quad\Longrightarrow\quad L_{\rho,\kappa}(\beta)=\beta.
                                                                    \tag{3}
$$

$\beta$ 可以高于 $\tau$ 任意多。

**证明。** 将 (3) 的性质记为 $D(\beta,\tau)$。可以写成普通一阶公式。对 $\rho,\kappa$ 和 $\beta$，直接要求 $\rho$ 塔迫使其超幂内计算的 $\kappa$ 塔序数图将给定的 $\check\beta$ 送回 $\check\beta$。这不需要在定义式里提到 $U$ 的外部构造。

若有最小失败序数 $\beta$，取任一 $\epsilon\in S_\tau$ 及 $h_\epsilon$ 如上。$h_\epsilon(\tau)=\tau$，所以 $P_\epsilon$ 中 $h_\epsilon(\beta)$ 是同一断言的最小失败者。若它大于 $\beta$，则 $P_\epsilon\models D(\beta,\tau)$。取其尾段界 $\xi$。每个 $U$ 中 $\epsilon$ 以上的超紧基数在 $P_\epsilon$ 中仍超紧，因为被 $h_\epsilon$ 固定。又由 (2)，这些指标对所给的图在 $P_\epsilon$ 与 $U$ 一致。因此 $\max\{\xi,\epsilon\}$ 就是 $U$ 的尾段界，矛盾。这里没有要求 $P_\epsilon$ 的超紧基数全部也是 $U$ 的超紧基数。

所以每个这样的 $h_\epsilon$ 都固定 $\beta$，即 $T_\epsilon(\beta)=\beta$。现在取 $\rho<\kappa$ 在 $S_\tau$，取 $\theta>\max\{\beta,\kappa\}$ 强不可达。由 (1) 得

$$
 \begin{aligned}
 L_{\rho,\kappa}(\beta)
   &=g_\rho(T_\kappa\upharpoonright\theta)(g_\rho(\beta))\\
   &=g_\rho(T_\kappa(\beta))=g_\rho(\beta)=\beta .
 \end{aligned}
$$

这甚至说明每一对都固定该反例，矛盾。证毕。

同一结论适用于 $U$ 中任意大小小于 $\tau$ 的序数集，取各尾段界的上确界即可。因此 $\lambda<\tau$ 的任何固定长度、任意高的序数参数表，都可被同一尾段的全部映射逐项固定。这句话只说表的成员，表本身不一定属于映射的作用域。

## 4. 对高 HOD 中任意一小组参数的同时固定

在 $U$ 中取 $X\subseteq K_\tau$，$|X|^U<\tau$，不要求 $X\in K_\tau$。先取充分高的地面不可达 $\theta$，在第 1 节同一编码内读出各个元素的位置。由 (3) 对位置集取一个公共尾段。于是

$$
             \forall x\in X\quad i_{\rho,\kappa}(x)=x
$$

在该尾段每一对指标上都成立。换成 $K_\infty$ 同理。因 32 式 (3)，对固定 $\delta<\tau$ 和高于 $\delta$ 的 $\rho$，这些映射在所需秩上的图均属于 $K_\delta$。特别地，若 $X$ 是传递集且 $\tau\in X$，并且 $X\in K_\tau$，则将 $X$ 本身作为需要固定的一个元素，得到在 $K_\delta$ 中对 $X$ 的实际自嵌入。可同时固定任意预先给定的外部大小小于 $\tau$ 的一组 $X$ 的成员。

还有一个不可辨识性结论。在 $(K_\tau,\in)$ 中，针对任一组这样的参数，$S_\tau$ 的一个尾段是序不可辨识元。同理可在 $(K_\infty,\in)$ 中取尾段。为此，给两列等长递增元组，再取同一尾段的一列更高的目标元组。由最右端向左逐个把原元组的元素 $\rho$ 送到相应的目标元 $\kappa$。$i_{\rho,\kappa}$ 固定以前各个较小的元素，又固定已经就位的较高地面不可达基数。其余给定参数由上段固定。于是两列都与同一目标列有相同的带参数一阶型。这不要求 $S_\tau$ 属于 $K_\tau$。

后面的不可辨识性只用到最终固定，不能由第 1 节每次存在某个固定位置的映射直接推出。
