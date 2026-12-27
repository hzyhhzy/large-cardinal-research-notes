# 6　只在一个宇宙重排，导出任意目标高度

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

## 定义 $K(h,H)$

取两个[封闭高度](00-baseline.zh-CN.md) $h<H$。对所有 $P\subseteq V_h$ 同时给出以下数据。

1. 严格递增的封闭高度列 $(r_\xi)_{\xi<H}$，$r_h=h$。
2. 每个严格递增自映射 $f:H\to H$ 对应 $J_f:V_H\to V_H$ 初等。要求 $J_f(r_\xi)=r_{f(\xi)}$，非恒等时临界点恰为首个被移动下标对应的高度。恒等对应恒等，$J_gJ_f=J_{g\circ f}$。
3. 写 $t_\xi(\eta)=\xi+\eta$。要求 $J_{t_h}(P\cap V_{r_0})=P$。对不同 $P$，集合 $D_P=\{\lambda<h:r_\lambda^P=\lambda\}$ 两两相交。

全部图在同一 $V_H$ 上作用。不假设任意两秩段之间存在图，也没有单独的目标高度函数。外层可选地再给一个谓词 $Z\subseteq V_H$，要求所有图对 $(V_H,\in,Z)$ 初等，记为 $K_Z(h,H)$。

## 用首个失败目标推出 $G$

**定理。** $K(h,H)$ 蕴涵 $V_H\models G(h)$，其中 $G$ 为[任意目标的图列原则](05-moving-heights.zh-CN.md)。

反设有首个失败目标 $\theta$。在 $V_H$ 中令 $b(r)$ 为首个失败目标，若无则取 $r+\omega+1$。这是一个统一的一阶定义，不用各输入的指定数据作参数。

固定 $P$ 的上述见证。对每个 $\alpha<h$，

$$
\theta_\alpha=b(r_\alpha)< r_{\alpha+1}\le h .
$$

原因是任意 $\gamma>\alpha$ 皆可作为 $\alpha+1$ 的像，同时固定直到 $\alpha$ 的所有下标。对应 $J$ 固定 $b(r_\alpha)$，却能把 $r_{\alpha+1}$ 搬到任意高的 $r_\gamma$。这迫使严格不等式。并且 $\theta_h=b(h)=\theta$。

将任意保末点的递增 $f:\alpha+1\to\beta+1$ 以尾部平移的方式唯一指定延伸

$$
\widehat f(\xi)=f(\xi)\quad(\xi<\alpha),\qquad
\widehat f(\alpha+\eta)=\beta+\eta .
$$

序数的尾段有唯一的这种坐标。该延伸保恒等和复合，且 $\widehat f\circ t_\alpha=t_\beta$。记 $P_\alpha=J_{t_\alpha}(P\cap V_{r_0})$。于是 $J_{\widehat f}(P_\alpha)=P_\beta$。对于 $\alpha<h$，取 $\beta=h$ 且保持所有 $\xi<\alpha$ 的那张图，它的临界点为 $r_\alpha$，故 $P_\alpha=P\cap V_{r_\alpha}$。

现在限制 $J_{\widehat f}$ 到 $V_{\theta_\alpha}$，目标为 $V_{\theta_\beta}$。因为 $\theta_\alpha,\theta_\beta$ 定义相同，限制是初等图。由顶端 $\theta_h>h+\omega$ 反射可知所有 $\theta_\alpha>r_\alpha+\omega$。限制不改变所需临界点。对所有 $P$ 用同一外部函数作限制，所得整张指定表是 $V_H$ 中的集合，因为下标至多 $h$，各个域和值的秩被 $\theta+\omega<H$ 所控制。交点要求原样保留。于是首个失败目标竟有见证，矛盾。

## 模型下界

同一图列中 $V_{r_\alpha}\prec V_H$ 对所有 $\alpha<H$ 成立。对 $\beta>\alpha$，取固定所有 $\xi<\alpha$、把 $\alpha$ 移到 $\beta$ 的重排。限制其图到 $V_{r_\alpha}$，在源中逐点恒等，目标是 $V_{r_\beta}$。故这些段构成初等链，取并即得结论。若还保持外部谓词，以上论证也适用于相应的带谓词秩段。

固定任一输入的图列。因为 $J_{t_h}(r_0)=h$，由初等性 $V_H\models G(r_0)$。再用 $t_\xi$ 得 $V_H\models G(r_\xi)$ 对所有 $\xi<H$ 成立。所以

$$
\boxed{V_H\models\mathrm{ZF}+\text{有无界多个 }G\text{ 高度},
\quad V_h\prec V_H.}
$$

特别是较小的 $V_h$ 也满足相同的一阶理论。这个模型下界不需要 $G$ 在外部宇宙所有高度都成立。

## 陷阱。外层不能随意换成任意极限

只要 $\lambda\in(h,H)$ 同时对所有输入的高度列封闭，即 $\xi<\lambda$ 时 $r_\xi^P<\lambda$，就能把上述全部动作截到 $V_\lambda$。将任意自重排 $\lambda\to\lambda$ 在 $[\lambda,H)$ 上补成恒等。它保持复合。因高度列在 $V_\lambda$ 内共尾，图把 $V_\lambda$ 映入自身，且 $V_\lambda\prec V_H$。所以限制仍初等。

这样的 $\lambda$ 构成闭无界集。确实，每个位置所有输入所得值的集合在 $H$ 有界，因为 $\mathcal P(V_h)$ 在一个有界秩段内，且 $H$ 封闭。对这些上界组成的函数取闭包点即可。

若 $H$ 为给定 $h$ 的最小 $K(h,H)$ 外层，则这个闭无界集内不可能有更小的封闭高度。特别地，只要求 $V_H\models\mathrm{ZF}$ 而去掉真正的外部封闭性，对上面这个特定 $H$ 总能截出更低的、甚至共尾度为 $\omega$ 的实例。不能在这样的较低实例上未经证明继续使用正则性作同样的下降。

## 引入外部挑战

定义 $K^\dagger(H)$ 为 $H$ 封闭且每个 $Z\subseteq V_H$ 都有某个 $h<H$ 满足 $K_Z(h,H)$。这里不同 $Z$ 的 $h$ 可以不同，也不指定跨 $Z$ 的一个选择函数。

若 $Z$ 编码闭无界集 $C\subseteq H$，则 $V_h\prec (V_H,\in,Z)$ 按带谓词限制理解，故 $C\cap h$ 在 $h$ 无界，$h\in C$。所以这样的 $h$ 平稳。对任一个已得到的 $K(h,H)$，上面的共同封闭点的闭无界集必遇到更高的这样的 $h'$。因此有 $K(h,h')$，整张见证在 $V_H$ 内。这给出

$$
K^\dagger(H)\Longrightarrow
 V_H\models\mathrm{ZF}+\forall a\in\mathrm{Ord}\;\exists h,H'\ (a<h<H'\land K(h,H')).
$$

这里第一层外部挑战改变了整体模型强度。若把 $h$ 预先固定，再要求处理任意 $Z$，取 $Z$ 单独点名 $h$ 即出矛盾。当前未排除按挑战移动标记的版本，也未建立一致性上界。
