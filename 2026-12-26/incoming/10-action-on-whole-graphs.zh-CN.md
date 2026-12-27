# 10　只要求入射图的重合位置在变换后仍重合

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[09](09-coherent-jump.zh-CN.md) 的因子恒等式作用于 $V_{x+\delta}$。这里研究另一种增强，使该等式作用于整张共尾入射图。规则本身可以只比较两张图在指定输入处是否给出同一值。全文使用 ZF，强度比较都是条件结论。

## 1　把切点移动写成图上的要求

固定 $R(\theta,\gamma)$ 及 [07](07-regressive-cover.zh-CN.md) 的记号。令 $E=E(\varnothing,\theta)$，即保留 Q 的图条件而不加着色和临界点限制，仍约定 $\beta>\operatorname{cf}\gamma$。取一个无界集 $I\subseteq(\theta,\gamma)$。

对 $\alpha<\nu$ 都在 I 中，要求有关系 $\mathcal P\subseteq E\times E$，满足以下条件。

* 每张 $e\in E$ 有某个相关的 $e'$，且两图有相同源。
* 若 $(e,e'),(f,f')\in\mathcal P$ 且 $e(x)=f(y)$，则 $e'(x)=f'(y)$。
* 对 $(e,e')\in\mathcal P$，当 $e(x)<\alpha$ 为序数时，$e'(x)=e(x)$。当 $e(x)=\alpha$ 时，$e'(x)=\nu$。当 $e(x)>\nu$ 是 I 的成员时，$e'(x)=e(x)$。

对每一对分别要求存在，不选取所有关系。称这个附加条件为切点作用。也可将 $I$ 换成一个指定的严格递增共尾列的值域。

**等价刻画。** 对每对 $\alpha<\nu$ 都有一张初等自图 $h:V_\gamma\to V_\gamma$，临界点为 $\alpha$，$h(\alpha)=\nu$，且固定 I 中大于 $\nu$ 的每一点。对应关系恰为 $e\mapsto h\circ e$。

由 R，每个有限参数组都同时属于某个 e 的值域。故可以定义 $h(e(x))=e'(x)$。第二条确保它单值，包括一张 e 的两个可能回答必相同。给任何一阶公式的参数组，先用一张 e 的初等性比较真值，沿相同源的 $e'$ 再比较回来，就得 h 初等。序数条件给出临界点、首跳和后续固定点。反过来，给定 h，复合 $h\circ e$ 保留 $\rho,\sigma,\beta$ 和 $D_e$，因为 h 逐点固定 $V_{\theta+1}$。两张图共尾，复合仍共尾。这也说明变换自动保持每个原有的 $E(A,H)$，即使定义时只用了 E。

由于 $\operatorname{cf}\gamma<\theta<\alpha$，由 [02](02-countable-normality.zh-CN.md) 可把任意外部谓词 P 随 h 送到 $h^+(P)$，并有 $(h\circ e)^+=h^+\circ e^+$。这里只承诺搬运，不要求 h 固定每个 P。

## 2　整图上的共同终点

给定 $\Omega\in I$，取另一个更高的成员，令 $j$ 为把 $\Omega$ 送到该成员的自图。取 $\delta<\theta$，以及任意 $A,H$。由 R 可取 $q\in E(A,H)$，令 $\operatorname{crit}(q)>\delta$，且 $\Omega=q(x)$。写 $V_\sigma$ 为其源，$\rho=q^{-1}(\theta)$。则 $x>\rho+\delta$。

这一节加一个自然的后继秩条件。要求上述 j 的 $j^+$ 是 $V_{\gamma+1}\to V_{\gamma+1}$ 的初等图。第 4 节会给出满足这一条件的已有来源。记 $U_j=\{X\subseteq\Omega:\Omega\in j(X)\}$。

**结论。** 对 $U_j$ 大的 $\alpha<\Omega$，有 $e\in E(A,H)$ 与 $q$ 同源同临界点，且有初等自图 $h:V_\gamma\to V_\gamma$ 满足

$$
    e(x)=\alpha,\qquad \operatorname{crit}(h)=\alpha,\qquad
               h(\alpha)=\Omega,\qquad h\circ e=q.
 \tag{1}
$$

这里不要求 h 固定 I 的整个尾段。可以另给有限组 j 固定的参数，要求 h 也固定它们。

**证明。** 令 S 是满足 (1) 的 $\alpha\in(\theta,\Omega)$ 的集合。它可在 $V_{\gamma+1}$ 中由 $q,\Omega,x,A,H$ 和低处图的序数参数定义。共尾图、自图及相应的 $V_\gamma$ 一阶真值表都可以编码为 $V_\gamma$ 的子集。把定义沿 $j^+$ 搬运，在 $j(S)$ 的 $\Omega$ 位置取 $e=q$、$h=j$。因 j 逐点固定 $V_\sigma$，有

$$
                         j\circ q=j^+(q).
$$

于是 $\Omega\in j(S)$。同理可同时处理事先给出的有限组 j 固定的参数。证毕。

若 $X\subseteq V_x$，则所有这些 e 都有 $e(X)=q(X)\cap V_\alpha$，且在 $V_x$ 上完全相同。与 [09](09-coherent-jump.zh-CN.md) 相比，(1) 在整张图上成立。但这里尚未断言任意两个不同的低处原像图之间都有相应因子。它们作为集合可能有高达 $\gamma$ 的秩，不能用 09 第 2 节中式 (5) 的低秩固定理由。

## 3　作用的选择不能天然唯一

设 $\alpha<\nu<\zeta<\eta$ 都在 I 中，i 是把 $\alpha$ 送到 $\nu$ 的作用，h 是把 $\zeta$ 送到 $\eta$ 的作用。则

$$
             h_n=(i^n)^+(h)\qquad(n<\omega)
$$

也都是把 $\zeta$ 送到 $\eta$ 的作用。这里 $i^n$ 为通常复合幂，图作为外部谓词。第 1 节的谓词搬运给出新自图的初等性。对每个更晚的切点，i 和 h 都固定它，故新图仍固定它。临界点及首跳由 i 固定 $\zeta,\eta$ 得到。

这些图两两不同。若 $h_n=h_m$ 且 $n<m$，由 $i^+$ 的单射性得 $(i^{m-n})^+(h)=h$。令 $p=i^{m-n}$。由于 $p(\zeta)=\zeta$，p 固定有界图 $h|V_{\zeta+1}$ 这一对象，且固定其目标高度 $\eta$。但 [可数障碍，第 4、5 节](../../2026-12-25/main/63-countable-test.zh-CN.md) 从这张临界点为 $\zeta$ 的图和 $\zeta$ 确定地产生一列超滤，任何足够高处固定 $\zeta$ 及这一列的自图都不能有低于 $\zeta$ 的临界点。p 的临界点为 $\alpha$，矛盾。这里 $\gamma$ 上方无需外加秩，充分靠后的切点已提供所有有限秩余量。

因此即使作用只按重合位置定义，任何在全体允许作用中唯一指定每对切点的加强都不可能。这个论证不排除从多个合格者中另行选择代表。

## 4　来自无界首跳族的模型下界

采用 [固定方程分支第 13 稿](../stronger-ranks/13-unbounded-jumps-to-samples.md) 的假设。闭高度 $\Theta$ 上有一族 K，同一临界点为 $\theta$，首跳集合 J 无界，较早的图固定较晚的图在 $V_{\theta+1}$ 上的全部值。取 J 中任一条给定的严格递增极限长度列 I，长度的共尾度小于 $\theta$，令 $\gamma=\sup I<\Theta$。必要时从一开始把首项取在 $\theta+\omega$ 以上。

在 $V_\Theta$ 内，相应长列样本给出 $D_{11}(\theta,\gamma)$，故有 R。具体地，把 $\theta$ 放在 I 之前作为最低切点，取一条长度 $\mu=\operatorname{cf}\gamma$ 的共尾子列，选低处临界点 $\kappa>\mu$。固定的每个切点在坍缩中通过一元 club 测试，逆坍缩图在该共尾子列上的所有切点条件可同时通过，因为样本 $\kappa$ 完备。该稿第 3 节还给出所有 $\mu<\kappa$ 长序列的多值正规性，故 [07 第 5 节](07-regressive-cover.zh-CN.md) 适用。

对给定的 $\alpha<\nu$，取 $i,k\in K$ 分别以这两点为首跳。第 13 稿第 2 节证明 $i\cdot k$ 的临界点为 $\alpha$，送 $\alpha$ 到 $\nu$，固定 J 中更大的成员。因此固定 $\gamma$。严格来说，若列共尾度的固定性尚未核验，先取共尾子列，其长度小于 $\theta$，逐点固定末尾这段即给出 $\gamma$ 的固定性。限制到 $V_{\gamma+1}$ 得到第 2 节所需后继秩图。它的低处限制在 $V_\gamma$ 上共尾，故后继秩作用正是自然的加号延伸。

这说明该已有假设给出整图切点作用，而非只给分布不可分。实际上可以在任何固定的后续 J 切点处截断，获得更高的初等延伸。本文没有反推 K 的方程。

## 5　后继秩反射

假定 $D_{11}(\theta,\gamma)$ 以及第 1 节的切点作用。应用 $D_{11}$ 并将 I 放入 $M_g^1$，得到 $g^+:V_{\tau+1}\to V_{\gamma+1}$ 初等。令 $g^+(\bar I)=I$，$g(\lambda)=\theta$。按 [07 第 4 节](07-regressive-cover.zh-CN.md) 可同时得到 $R(\lambda,\tau)$。第 1 节的自图描述是 $V_{\gamma+1}$ 的一阶断言，所需图和真值表可用其元素编码。因此 $\bar I$ 在低处仍是具有切点作用的共尾集。

若在高处各对切点还可取满足第 2 节后继秩初等性条件的作用，另用一个外部谓词标出所有这类自图的编码。由 $D_{11}$ 的后继秩展开初等性，对每一对低处切点都能在 $M_g^1$ 中取到相应的高图 h。令 $g^+(\bar h)=h$。对每个固定公式，$\bar h^+$ 保全该公式的断言可在 $V_{\tau+1}$ 内用 $\bar h$ 写出，因为加号作用逐个参数可定义。沿 $g^+$ 与高处比较即知它成立。故后继秩初等性也保留。此步骤使用外部谓词来同时识别所有真正合格的 h，没有假设 $V_{\gamma+1}$ 可以定义自身的真值。

让 $\lambda$ 命中任意预定的 club，得到 $V_\theta$ 中无界多个这样的底高度。这一模型下界并不证明带切点作用的原则相容。
