# 在无选择的 $V_\lambda$ 中下降，同时保留无界多个 I0 高度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿接 [15](15-reflection-cost.md)。额外使用手稿 *A canonical model of set theory*、[02](02-external-games.md)、[07](07-descent.md)、[08](08-all-games.md) 和 [09](09-i0-low-ranks.md) 的论证。这里说明在下降列之外的宇宙本身没有选择公理时，怎样把低限制的可定义性恢复出来。证明不需要先在原宇宙里取一个恢复选择的全局泛型。

**条件性结论。** 从 ZF + DC 加上某个极限 $\lambda$ 处的非平凡初等自嵌入 $k:V_{\lambda+2}\to V_{\lambda+2}$、临界点低于 $\lambda$，以及 $[V_{\lambda+1}]^{\le\omega}$ 上的正规细可数完备超滤子，可在所列输入下得到传递集模型 $W$，使

$$
    W\models \mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
      +\text{普遍弱准确定性}
      +\text{真类多个 extendible}
      +\text{真类多个 I0 高度}.
$$

每个固定 $n<\omega$，还可在 $W$ 中取无界多个 $\Sigma_n$ 正确的 I0 高度。已知的大基数和确定性都在这个同一个模型中。未在此 $W$ 中构造整个 $V_{\eta+2}^W$ 的自嵌入。

## 1. 低递归

取 [15](15-reflection-cost.md) 的最小高度 $\lambda$，令 $R=V_\lambda$，$\kappa_n=k^n(\operatorname{crit}(k))$。则 $R$ 满足 ZF、DC、$\omega_1$ 超紧及 15 所得的各项高度结论。$R$ 不满足 $\mathrm{DC}_{\omega_1}$。事实上 $R$ 中 $\omega_1$ 上有可数完备非主超滤子，若能单射进实数，逐位取超滤子指定的比特将使这列实数在大集上常值。而 $\mathrm{DC}_{\omega_1}$ 会为每个可数序数同时选一个实数良序码。

在 $R$ 的外部按 09 第 1 节形成长度 $\lambda$ 的下降列，首项改为 $M_0=R$。全列谓词 $P$ 仍在 $V_{\lambda+1}$ 中无参数可定义，$k$ 固定它。存在见证最低秩论证及其逐次传递仍给

$$
                (V_{\kappa_n},\in,P\cap V_{\kappa_n})
                                \prec(R,\in,P).
$$

以 $E$ 表示在 $R$ 中相对于 $P$ 为 extendible 的序数，按秩截段的集合嵌入作定义。由 $k$ 的幂的有界限制，继而由初等性，有 $\kappa_n\in E$ 且 $E\cap\kappa_n$ 无界。各 $\kappa_n$ 均为正则不可数基数，这里用 15 第 1 节的无小共尾映射性质。每个 $d\in E$ 也具有该性质，理由是任一从 $V_\xi$ 到 $d$ 的共尾映射，$\xi<d$，都会与含有其图的一个高秩域上的见证冲突。于是照 09 记 $\delta_r$ 为 $E$ 的递增枚举，取

$$
        t=\min\{d\in E:\sup(E\cap d)=d\}<\kappa_0,\qquad W=M_t.
$$

说明 [09](09-i0-low-ranks.md) 归纳所需选择的范围。首行虽无 AC，但满足 07 的另一选择假设，并有无界的截段界与选取点，后者用 $\kappa_n$ 的正确性与 $P$-extendibility。后继步的 [07](07-descent.md) 适用于这样的 ZF 模型，应用手稿和树生产时是在相应恢复了 AC 的 $U_\theta$ 内。嵌入限制归纳使用投影上的内部小满射，见 08 第 3 节，不选外部枚举。极限步用 $\kappa_n$ 同时反射各早期行，见 09 第 2 节。对 $R$ 内可数列的闭性逐步传递，并从 $R$ 的 DC 得每个所用模型的 DC。由第一后继层保留全部实数得以后各层的 AD 和 $\mathrm{DC}_{\omega_1}$ 失败，故不缺后继步的选择假设。

综上，09 第 2、3 节的证明仍给 $W$ 满足 ZF、DC、$\mathrm{AD}_{\mathbb R}$、普遍弱准确定性、真类多个 extendible。$W$ 对 $R$ 中其元素的可数列闭。需注意 09 最后用外部 AC 把弱准策略固定成普通策略、从而判定外部 club 的那个推论，这里不用。

## 2. 用秩满射计算小性

在 $R$ 中称 $u$ 为 $\delta$-小，若有从某个 $V_\xi$ 到 $u$ 的满射，$\xi<\delta$。对另一模型 $U$ 内部的小性则用该模型的 $V_\xi^U$ 和该模型的满射。包括空集。对 $\delta=\delta_r$，$r\ge 2\cdot t+1$，$W$ 相对于 $R$ 有这种意义下的覆盖和逼近。

证明与 [10](10-cover.md) 第 2、3 节相同。给定足够高的 $\alpha$，取临界点为 $\delta$ 的高秩 $P$-嵌入 $i$，使 $i(\delta)>\alpha+\omega$，域含 $V_{\alpha+\omega}$。因 $i(t)=t$，有 $i(W_\alpha)=W_{i(\alpha)}$，且 $i|W_\alpha\in W$。于是 $i[W_\alpha]$ 在目标结构的 $W$ 内对 $i(\delta)$ 小。对 $\sigma\subseteq W_\alpha$ 若 $f:V_\xi\twoheadrightarrow\sigma$、$\xi<\delta$，则 $i(f)$ 的域及其元素不动，故 $i(\sigma)=i[\sigma]$。反射覆盖即得，不用外部 AC。对逼近，若 $A\subseteq W_\alpha$ 满足全部小测试，取目标的测试集 $i[W_\alpha]$，得到 $i(A)\cap i[W_\alpha]\in W$，沿限制图取逆像即可。

取一个这样的 $\delta$，再取 $R$ 中的 extendible $\eta>\delta$。称 $\xi>\eta$ 为合用高度，若 $\xi$ 是极限序数且没有任何 $\rho<\xi$ 使 $V_\rho$ 可共尾映入 $\xi$，换言之不存在从该秩到 $\xi$ 的共尾函数。这样的高度无界，因为可用 $\kappa_n$。可再明确要求 $\gamma+\omega<\xi$ 对每个 $\gamma<\xi$ 成立。

每个合用高度处，$W_\xi$ 是 ZF 模型，且对 $V_\xi$ 满足同样的 $\delta$-覆盖和逼近。替换所用秩界由没有小共尾映射得到。覆盖可以截到预定低秩，满射可对留下的非空值域补一个默认值。低秩集合的所有小测试也可以截到相同固定秩，截后的见证满射的秩仍小于 $\xi$。这与 10 第 4 节相同。以下用一个直接证明给出足够的唯一性。

## 3. 同一高度上两个模型的比较

在 $R$ 中给定合用高度 $\xi$。设 $U_0,U_1$ 是高度 $\xi$ 的传递 ZF 模型，都在 $V_\xi$ 中具有上节的 $\delta$-覆盖和逼近，且 $U_0\cap V_\eta=U_1\cap V_\eta$。则二者相等。这个论证采用无选择集合论地质学中的小初等子结构方法，参照 [Usuba 关于 LS 基数与唯一性的讲义](https://imsarchives.nus.edu.sg/oldwww2/events/2019/recur/files/usuba.pdf#page=34)。下面只需 $\eta$ 的秩嵌入见证。

按秩归纳。已同意到 $Z=U_0\cap V_\gamma=U_1\cap V_\gamma$，可设 $\eta\le\gamma<\xi$。给 $A\subseteq Z$，$A\in U_0$，要证 $A\in U_1$。给 $U_1$ 的任意内部 $\delta$-小测试集 $u$，先截为 $Z$ 的子集。取足够高的 $V_\alpha$，$\alpha>\xi+\omega$，取

$$
                               C\prec(V_\alpha,\in)
$$

使它含有 $U_0,U_1,Z,\gamma,u,\delta$ 为元素，$V_\delta\subseteq C$，坍缩的秩小于 $\eta$，并且有如下闭包

$$
         \rho<\delta,\quad f:V_\rho\longrightarrow C\cap Z
                           \quad\Longrightarrow\quad f\in C.       \tag{3}
$$

这一选取在 $R$ 内可做。取临界点为 $\eta$ 的高秩嵌入 $h$，定义域含 $V_{\alpha+\omega}$，$h(\eta)>\alpha+\omega$。目标中的 $h[V_\alpha]$ 是合用的见证。它坍缩成 $V_\alpha$。若 $f:V_\rho\to h[V_\alpha]\cap h(Z)$，沿 $h|Z$ 逐点拉回得到 $f':V_\rho\to Z$，由秩界 $f'\in V_\alpha$。由于 $h$ 固定 $V_\rho$ 的每一元素，$f=h(f')$。于是可把这些条件反射回来，得到所需 $C$。原域和目标的高度均留出足够有限秩余量，故 (3) 对 $R$ 的全部这类函数成立。

置 $S=C\cap Z$。因 $u\in C$，在 $C$ 内可找到 $U_1$ 的小满射到 $u$，其定义域逐点属于 $C$，故 $u\subseteq S$。对任一 $i=0,1$ 及任一 $U_i$ 的内部小测试集 $v$，置 $a=S\cap v$。$a$ 在 $R$ 中小，非空时可从 $v$ 的小满射限制并补默认值。由 (3)，$a\in C$。由覆盖，存在 $U_i$ 内小的 $w$ 满足 $a\subseteq w\subseteq Z$，且这样的 $w$ 和见证满射可在 $C$ 中取得。这是对 $U_i$、$a$、$Z$ 的集合量化断言。于是 $w\subseteq C$，得

$$
                                a=w\cap v\in U_i .
$$

空集情形直接。逼近给出 $S\in U_0\cap U_1$。

$S$ 是 $(Z,\in)$ 的初等子结构，因 $Z\in C$，所以外延。因 $Z$ 传递，$S$ 的坍缩就是 $C$ 的坍缩在 $S$ 上的限制，秩小于 $\eta$。在 $U_0$ 中将 $A\cap S$ 随之坍缩，像仍在 $V_\eta$ 内，因此属于 $U_1$。再在 $U_1$ 中按同一坍缩拉回，有 $A\cap S\in U_1$，从而 $A\cap u\in U_1$。逼近得 $A\in U_1$。交换两者即完成归纳。

所以在 $R$ 中，$W$ 可由固定参数

$$
                              \delta,\ \eta,\ p=W_\eta
$$

定义。对任一合用高度，取具有两项性质且截到 $V_\eta$ 为 $p$ 的唯一高度 $\xi$ 模型，再取它们的并。此处外部已给出每个高度上的存在性，$W_\xi$ 是 $R$ 中的集合，因为 $\xi<\lambda$。定义只用固定的一阶公式及上述参数。

## 4. 把 I0 高度传给 $W$

以下在 $R$ 中工作。取足够大的固定自然数 $m$，以覆盖第 3 节定义 $W$ 的公式和所需相对化。由 [15](15-reflection-cost.md) 第 3、4 节，有无界多个 $\gamma>\eta+\omega$，满足

$$
       V_\gamma\prec_{\Sigma_m}R,\qquad
       j:L(Y)\longrightarrow L(Y),\qquad Y=V_{\gamma+1},
       \quad \eta+\omega<\operatorname{crit}(j)<\gamma,
       \quad \sup_n j^n(\operatorname{crit}(j))=\gamma .
$$

$I0$ 见证从一个集合参数按固定公式给出。由于 $W_\gamma$ 在 $V_\gamma$ 中由同一公式和固定低参数定义，$j(W_\gamma)=W_\gamma$。又

$$
     B_\gamma^W=V_{\gamma+1}^W
       =\{b\subseteq W_\gamma:\forall\alpha<\gamma\
                                    (b\cap V_\alpha\in W_\gamma)\}.
$$

这是因为 $W$ 对 $R$ 的可数列闭，$\gamma$ 有一条在 $R$ 中的可数共尾列。右边可在 $L(Y)$ 中检查，故 $j(B_\gamma^W)=B_\gamma^W$。

对任何 $\alpha<\gamma$，$j|W_\alpha\in W$。的确，图属于 $R$，且每个图点在 $W$ 中。给一个 $W$ 内小测试集，把它投影到图的第一坐标所在的 $W_\alpha$，得 $u\subseteq W_\alpha$。非空时取 $W$ 内满射 $f:W_\rho\to u$，$\rho<\delta$，则 $f\in W_\gamma$，并且 $j(f)\in W_\gamma$。由临界点的界

$$
          j|u=\{(f(z),j(f)(z)):z\in W_\rho\}\in W.
$$

空集直接。按第 2 节的逼近得所断言。沿可数共尾列取并，得 $j|W_\gamma\in W$。对任意 $b\in B_\gamma^W$，有

$$
                        j(b)=\bigcup_{\alpha<\gamma}j(b\cap V_\alpha),
$$

因为 $j[\gamma]$ 在 $\gamma$ 共尾。由此 $j|B_\gamma^W\in W$。

现在令 $K=L(B_\gamma^W)$。同一个 $K$ 在 $R$、$W$ 和 $L(Y)$ 中计算一致。相对化给出 $j|K:K\to K$。$R$ 对 $B_\gamma^W$ 有可数样本测度，故由 [14](14-measure-sharp.md) 有 $(B_\gamma^W)^\#\in R$。可在 $R$ 中应用 [01](01-sharp-transfer.md) 第 1 节得到

$$
                        j|\mathcal P^K(B_\gamma^W)\in W.
$$

具体地，sharp 使 $K$ 中 $B_\gamma^W$ 的所有子集在 $R$ 中可由可数多个属于 $K$ 的函数覆盖，每个函数定义在基底有限幂上。把每个函数连同它的像列成可数表，整表由闭性进入 $W$，在 $W$ 中用 $j|B_\gamma^W$ 恢复全部所需限制。此处只使用 $W$ 在 $R$ 中的可数闭性，未要求 $K$ 具有这种闭性。

以 $j|W_\gamma$ 为种子给出 [15](15-reflection-cost.md) 第 2 节的测度 $m_\gamma$，刚得的图保证 $m_\gamma\in W$。$R,W$ 对用于这种超幂的全部 $K$ 函数一致，局部前驱闭包及其坍缩也相同。于是 $W$ 内由 $m_\gamma$ 定义的映射是 $K$ 的初等自嵌入，临界点低于 $\gamma$。这就给出了所需的真类多个 I0 高度。

对任一固定的 $n$，把 $m$ 先取大到涵盖所有 $\Sigma_n$ 公式的相对化复杂度。由于 $W$ 由固定公式定义，$V_\gamma\prec_{\Sigma_m} R$ 保证 $W_\gamma\prec_{\Sigma_n}W$。这也给出所陈述的加强形式。

## 5. 范围

在这一论证中，外层的 $k$ 只在建立低递归与 [15](15-reflection-cost.md) 的反射时使用。最终的各个 I0 见证作用于各自的 $L(V_{\gamma+1}^W)$。若要求它们作用于 $V_{\gamma+2}^W$ 全体，证明没有给出所需的图。事实上 [14](14-measure-sharp.md) 说明 $W$ 一定含有 $(V_{\gamma+1}^W)^\#$，所以在这个秩上 $W$ 比该 $L$ 模型含有更多子集。
