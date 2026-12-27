# 将测度加到整个 $V_{\lambda+1}$ 后的反射代价

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿使用 [14](14-measure-sharp.md)、[Goldberg, Theorems 6.17–6.19](https://arxiv.org/pdf/2006.01084#page=53) 中所引的 Cramer 反射、Woodin 强迫及其中的 sharp 可定义性事实，以及 [Schlutzenberg, Proposition 3.5 和 Lemma 4.1](https://arxiv.org/pdf/2006.01077#page=10)。下面关于 $V_\lambda$ 的论证不需选择公理，不用外部的 canonical 模型手稿。

**假设。** 在 ZF + DC 中，有某个极限序数 $\lambda$、初等映射

$$
 k:V_{\lambda+2}\longrightarrow V_{\lambda+2},
       \quad \operatorname{crit}(k)<\lambda,
       \qquad B=V_{\lambda+1},
$$

及 $[B]^{\le\omega}$ 上的正规细可数完备超滤子 $\mu$。正规指对角交。若原假设以全体博弈的普遍弱准确定性代替测度，则按 [Taranovsky 的可数并游戏](https://mathoverflow.net/questions/480783/a-version-of-determinacy-for-all-sets) 也给出所需测度。

**结论。** 取这样的最小 $\lambda$。那么 $V_\lambda$ 是传递集模型，满足

$$
 \mathrm{ZF}+\mathrm{DC}
 +\text{“}\omega_1\text{ 超紧”}
 +\text{“有真类多个 extendible”}
 +\text{“有真类多个 I0 高度”}.
$$

其中 $\omega_1$ 超紧采用全体集合上有正规细可数完备测度的形式。I0 采用可从集合参数定义的初等映射，见第 2 节。每个固定的 $n<\omega$，在这个模型中还可得无界多个对 $\Sigma_n$ 正确的 I0 高度。若原有 $\mathrm{AD}_{\mathbb R}$，低模型也有它。另有地面的可数传递集模型满足 ZFC 加 I0。后一结论使用所引的 Woodin 强迫定理。

## 1. 最小高度与 sharp

$\lambda$ 及 $B$ 被 $k$ 固定。令 $\kappa=\operatorname{crit}(k)$，$\kappa_n=k^n(\kappa)$。若 $\tau=\sup_n\kappa_n<\lambda$，则 $k(\tau)=\tau$，因为共尾列属于其域。限制到 $V_{\tau+2}$ 给出较小的同类映射，测度可按 $s\mapsto s\cap V_{\tau+1}$ 推前，违背最小性。因此

$$
                                  \lambda=\sup_n\kappa_n.
$$

这里没有使用 ZFC 下的 Kunen 定理。

$\kappa$ 是基数，且对于任何 $Z\in V_\kappa$，不存在共尾映射 $Z\to\kappa$。否则对它应用 $k$，域及其元素逐点固定，所有值也不变，与像映射共尾于 $k(\kappa)$ 矛盾。特别 $\kappa$ 是不可数基数。对 $V_\kappa$ 中的替换实例，若所有值的秩在 $\kappa$ 无界，就会在外部给出这样的共尾映射。因此 $V_\kappa$ 满足 ZF，其余公理由传递性与极限秩直接核对。用集合满足关系，$k$ 把这些性质传给每个 $\kappa_n$，$\lambda$ 也是基数。$\omega_1<\lambda$，所以 [14](14-measure-sharp.md) 给出 $B^\#$。

有 $V_{\kappa_n}\prec V_\lambda$。对 $n=0$，任一存在句的参数若在 $V_\kappa$，其在 $V_\lambda$ 中的见证最低秩被 $k$ 固定，必小于 $\kappa$。再用 $k$ 传递正确性。故 $V_\lambda\models\mathrm{ZF}$。DC 可由每个 $V_{\kappa_n}$ 的秩闭包下传。同样每个 $X\in V_\lambda$ 都是 $B$ 的子集，$\mu$ 投影到 $[X]^{\le\omega}$ 所得测度有秩小于 $\lambda$，故在 $V_\lambda$ 中可用。所有实数游戏及策略也都有界。

在 $V_\lambda$ 中，$\kappa$ 是 extendible。对任何所需原域高度 $\alpha$，取 $m$ 使 $\kappa_m>\alpha$，用 $k^m\upharpoonright V_\alpha$，其图有界于 $\lambda$。初等性给出所有 $\kappa_n$ 同理。这里也有 [Goldberg, Definition 6.15](https://arxiv.org/pdf/2006.01084#page=52) 所需的超紧性。给定闭包高度 $\alpha$，将原域取为 $V_{\kappa_r}$，$\kappa_r>\alpha$，目标为更高的临界像处的秩。由上段无小共尾映射的性质，定义在 $V_\alpha$ 上且取值于该目标的函数，其值的秩有界，故函数也属于目标。

按 [Goldberg 的 Theorem 6.19 证明，第 53 页](https://arxiv.org/pdf/2006.01084#page=53)，$B^\#$ 在 $V_{\lambda+2}$ 中无参数可定义。因此 $k$ 限制为 $(B,\in,B^\#)$ 上的初等自嵌入。应用该文 Theorem 6.17 所述 Cramer 定理，得到

$$
     \bar\lambda<\lambda,\qquad V_{\bar\lambda}\prec V_\lambda,\qquad
     e:L(V_{\bar\lambda+1})\to L(V_{\bar\lambda+1})
                     \text{ 初等，临界点低于 }\bar\lambda .           \tag{1}
$$

这里沿用该文的类嵌入约定，可在外部使用其集合上的限制。所需的 $\mathrm{DC}_{V_{\lambda+1}}$ 由 DC 满足，指在给定底集上的可数依赖选择。Goldberg 原命题从 $V_{\lambda+3}$ 的 $\Sigma_1$ 嵌入出发，本稿只沿用已取得 $B^\#$ 和 $k$ 后的推理。

## 2. 一个可在低模型中反射的 I0 表述

对极限 $\gamma$，记 $Y=V_{\gamma+1}$，$P=L(Y)$。用条件 $\Phi(\gamma)$ 表示存在集合 $m$，由它在 $P$ 的 $Y$-域函数上按模 $m$ 比较相等和成员，得到阐明如下的映射。

* $m$ 是 $\mathcal P^P(Y)$ 上的超滤子。对上述函数商，使用最小秩代表集作代码，前驱闭包逐个是集合且良基外延。
* 常值函数经局部坍缩所给的映射是从 $P$ 到 $P$ 的共尾 $\Delta_0$ 初等嵌入，临界点低于 $\gamma$，并固定 $\gamma$。共尾指每个 $P$ 中的对象都属于某个像对象。

这是固定的一阶条件，$P$ 及其相对化都可由给定的 $Y$ 定义。对 $\Delta_0$ 公式使用有界满足关系。由共尾初等性引理，该映射是全初等的。回顾证明，若已保 $\Sigma_n$ 和 $\Pi_n$ 公式，要把目标的一个 $\Sigma_{n+1}$ 见证拉回，先用共尾性把见证放到一个像集合中，将存在量词有界化，再用 $\Pi_n$ 正确性。此处两个模型均满足 ZF，量词阶数按 ZF 下等价形式计算。

反过来，若有 (1) 那样的 $e$，则对 $\gamma=\bar\lambda$，$e|V_\gamma$ 是 $Y$ 的元素。按 [Schlutzenberg, Definition 2.5、Proposition 3.5](https://arxiv.org/pdf/2006.01077#page=10)，用种子 $e|V_\gamma$ 派生

$$
                  m=\{A\in\mathcal P^P(Y):e|V_\gamma\in e(A)\}
$$

就得到这种表示，记相应的映射为 $e_0$。共尾性由它保 $Y$、保构造层并在序数上共尾给出。$m$ 的秩低于 $\gamma+\omega$。

## 3. 把见证放进 $V_\lambda$

以下固定 $\gamma=\bar\lambda$。取任一 $\delta=\kappa_n>\gamma$。先证

$$
                              P\cap V_\delta=L_\delta(Y).           \tag{2}
$$

从右到左由构造层的秩界。反向给 $x\in P\cap V_\delta$。取足够高的 $L_\zeta(Y)$ 和一个包含 $Y\cup\{Y\}$、$x$ 及 $x$ 传递闭包全体元素的初等包。可要求它在外部由某个 $Z\in V_\delta$ 满射覆盖。确实，从上述参数集出发，对各个存在问题保留给定的序数良序中最先能成功的定义码所给的**全部**成功 $Y$ 元组见证。也可以在共同的更大构造层内取这些码，只要求输出是 $L_\zeta(Y)$ 的见证。迭代可数步，所得元素均由有限表达式、有限个初始参数及 $Y$ 元组给出。故可用一个取有限序列和自然数标记的 $Z\in V_\delta$ 满射。

由相对构造层的凝聚，坍缩为某个 $L_{\bar\zeta}(Y)$，且固定 $x$。此处可在原结构中加入各构造层及其集合满足关系作谓词，以便逐层验证。对属于包的每个层，下一层所需的有限定义参数在包内有见证，极限层由包内较小层穷尽，故坍缩确实重建原来的相对层级。若 $\bar\zeta\ge\delta$，就有从 $Z$ 到 $\delta$ 的满射，违反第 1 节。这证明 (2)。

在 $V_\delta$ 中由同一 $m$ 计算上述超幂。给定

$$
                     f\in P\cap V_\delta,\qquad\operatorname{dom}f=Y,
$$

其类的每个前驱可由取值属于 $\bigcup\operatorname{ran}(f)\cup\{\varnothing\}$ 的函数表示，在不满足逐点成员关系处取空集即可。这些代表都属于 $P\cap V_\delta$。对整个前驱闭包，同样用 $\operatorname{tc}(\operatorname{ran}f\cup\{\varnothing\})$ 加上 $\operatorname{ran}f\cup\{\varnothing\}$ 作为值域界。由 (2)，这些代表及其相等和成员测试内外一致。外部良基性下传，局部坍缩在 $V_\delta$ 中完成，结果相同。对常值函数得到 $e_0$ 真正的限制，映入 $L_\delta(Y)$。

这个限制保 $\Delta_0$ 真值，又共尾。的确对 $\xi<\delta$ 有 $e_0(\xi)<\delta$，其值在 $\delta$ 共尾，而且 $e_0(L_\xi(Y))=L_{e_0(\xi)}(Y)$。故 $V_\delta$ 满足 $\Phi(\gamma)$，见证为 $m$。由 $V_\delta\prec V_\lambda$ 也有 $V_\lambda\models\Phi(\gamma)$。可定义性是指**在 $V_\delta$ 中**从 $m$ 定义作用于 $L_\delta(Y)$ 的映射。并未在 $L_\delta(Y)$ 自己内部定义其初等自嵌入。

如某个 $\beta<\gamma$，则 $V_\lambda$ 认为存在高于 $\beta$ 的 $\Phi$ 高度，见证就是 $\gamma$。由 $V_\gamma\prec V_\lambda$，$V_\gamma$ 对每个这样的 $\beta$ 都满足这个存在句。于是 $V_\gamma$ 认为有无界多个 $\Phi$ 高度，将此全称句再传给 $V_\lambda$ 即得结论。对任一固定 $n$，给 $\Phi(\eta)$ 加上“$V_\eta$ 是 $\Sigma_n$ 正确的”后，$\gamma$ 仍是 $V_\lambda$ 中的见证，相同证明给出加强形式。

## 4. 低 I0 的临界点可取得任意高

在 $R=V_\lambda$ 中，任给一个上述 I0 高度 $\eta$。其见证 $j:L^R(V_{\eta+1})\to L^R(V_{\eta+1})$ 的临界列必共尾于 $\eta$。否则其上确界 $\tau<\eta$ 且 $j(\tau)=\tau$。这里共尾列为 $j|V_\eta$ 生成，若上确界有界，这列本身属于 $V_\eta$，故可用初等性。于是 $j|V_{\tau+2}$ 是对**全** $V_{\tau+2}$ 的非平凡初等自嵌入，与 $\lambda$ 的最小性冲突，因为该板所需测度可从 $\mu$ 推前。为见这里的 $j|V_\eta$ 确为集，只用第 2 节给出的定义与 $R$ 中的替换。

在 $R$ 中用所引 Proposition 3.5 改为 proper 见证，不改变低作用。按 [Schlutzenberg, Lemma 4.1 证明中 Claim 1 的第 8 项](https://arxiv.org/pdf/2006.01077#page=16)，有限次移位给出同一 $L(V_{\eta+1})$ 的初等自嵌入。其低作用依次为 $i_0=j|V_\eta$，$i_{n+1}=(i_n)^+(i_n)$，上标 $+$ 是到下一秩的自然延拓。临界点为 $j^n(\operatorname{crit}(j))$。例如每个移位把前一条临界列送到去首项的尾列，因为该临界列的码在 $V_{\eta+1}$。所以对任意固定的低参数秩界，取更高的 I0 高度后，可使见证的临界点也超过该界。

## 5. 关于 ZFC 加 I0 的传递集模型

从第 1 节的 (1) 起也可按 [Goldberg, Theorems 6.18–6.19](https://arxiv.org/pdf/2006.01084#page=53) 的证明行事。这里逐项说明其输入。仍取 $\gamma=\bar\lambda$，$Y=V_{\gamma+1}$，$\delta=\kappa_n>\gamma$。在 $R$ 内 $\delta$ 超紧，$V_\gamma\prec V_\delta$，并且 $e_0|Y$ 是集合。Woodin 的强迫定理给出 $P_0\subseteq Y$ 和随后的 $\dot Q$，在指定条件以下若 $G*H$ 为泛型，则

$$
 \begin{gathered}
     Y[G]=V_{\gamma+1}^{R[G]}=V_{\gamma+1}^{R[G][H]},\qquad e_0[G]\subseteq G,\\
                    V_\delta^{R[G][H]}\models\mathrm{ZFC}.
 \end{gathered}
$$

这里第二步不再改动 $Y[G]$ 用该定理给出的第一步后 $\gamma$-DC 和第二步的 $\gamma^+$-闭性，按所引证明计算。第一步的强迫在 $Y$ 上无参数定义，故在 $L_\delta(Y)$ 中且由 $e_0$ 固定。由第 3 节 $e_0|L_\delta(Y)$ 初等，故提升到 $L_\delta(Y)[G]$，再相对化到其中的 $L_\delta(Y[G])$。所得映射仍非平凡，且临界点低于 $\gamma$。它在有界集上的限制均可在高一层取得，特别其低秩种子测度属于 $V_\delta^{R[G][H]}$。如第 2 节的表示，按该文结论这个秩满足 ZFC 加 I0。

为从强迫结论取得地面中的传递集模型，选定一个条件和一个强迫名字，强迫后者为传递集且满足所需一阶理论，I0 用第 2 节形式或所引文献的等价种子形式。这里可只用 $R$ 中的强迫计算。把强迫、条件、名字和有关的强迫记录放在 $R$ 中足够高的反射秩，取它的可数初等子结构并坍缩。也可把整个 $R$ 当作外层的集合结构，取一个包含这些参数的可数初等子结构并坍缩。后者直接得到一个可数传递 ZF 模型。取可数包只要 DC，逐步为可数多个问题取见证。枚举坍缩模型的稠密集，在地面构造含指定条件像的泛型。相应名字被解释为所求的传递集模型。满足关系针对一个集合结构，因而绝对。这个模型在地面可数，也可取在 $V_\lambda$ 里，因为整个坍缩扩张为可数传递集，秩小于 $\omega_1$。

第 5 节只说明有传递集模型，未断言原 $V_\lambda$ 满足选择公理。第 3 节的真类 I0 是在该无选择秩模型中计算，未把其所有见证提升回外部全宇宙。
