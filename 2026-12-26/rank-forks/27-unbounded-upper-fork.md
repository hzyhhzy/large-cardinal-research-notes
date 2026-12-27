# 27　按较小上像递归的域高门槛与任意高的上图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZF 中设 $\delta$ 是 rank Berkeley，$b>\delta$ 极限，$B=V_b$，$X=V_{b+1}$，$\theta$ 是 [01](01-od-coding.md) 中的 OD 截点。本篇对 [02](02-separated-pair.md) 的最小上像论证改动域高要求。可令上图的域高任意大，同时保持同一张下图和同一处首分歧。**下图并未取得任意高的延拓**。

## 1　结论

给定 $\xi<\theta$、任意域高下界和任意有限批预先指定的 OD 对象。把它们所需的定义参数和正确计算定义的高度、$\xi,\delta,b,\theta,\pi$ 等所需标记写成有限序数表 $p$，如 [02 §§2–3](02-separated-pair.md)。加上一个高于全部这些参数、指定域高下界与 $\theta$ 的序数 $H$。记真图为固定这些标记的秩段初等自嵌入，临界点低于 $\delta$。令 $a(t)$ 表示 $t$ 的域高，只取充分高于 $H$ 的域，如下文给出的具体门槛。

存在正则基数和一张下图

$$
        \max(b,\xi)<\kappa<L<\theta,\qquad
        d:V_{G(\kappa)}\longrightarrow V_{G(\kappa)}
$$

使得对任意序数 $\rho$，存在真图 $e:V_\tau\to V_\tau$，$\tau>\rho$，满足

$$
 \boxed{d(\kappa)=\kappa,\qquad e(\kappa)=L,\qquad
        d\restriction B=e\restriction B,\qquad
        d\restriction\kappa=e\restriction\kappa .}             \tag{1}
$$

这里 $G$ 是下一节的递归函数。下图也是真图。还可以同时要求 $e$ 在任意一个**预先给定**的更高固定秩段上的限制相同，意思是先给定该秩段，再选一批任意高且具有相同限制的 $e$，条件是该段的像秩有共同的集合界。特别对 $V_\theta$ 可以这样做。没有声称随意提高这个固定秩段后总有像秩界。

## 2　递归到第一次无界

只取极限序数作为域高。把 $G$ 从小到大定义。称 $(d,e,x)$ 合格，如果这两张真图在 $B$ 上相同，且

$$
 \begin{aligned}
 x\le d(x)=w<e(x)=z<\theta,\qquad
                G(w)\le a(d)\le a(e).
 \end{aligned}                                                 \tag{2}
$$

称 $w$ 为下像，$z$ 为上像。上像为 $z$ 的合格性只用已经给出的 $G\restriction z$。

在定义 $G(y)$ 时先问，上像严格小于 $y$ 的合格对的上图域高是否有界。若有界，令

$$
 \begin{aligned}
 A(y)&=\sup\{a(e)+\omega^2:(d,e,x)\text{ 合格且 }e(x)<y\},\\
 G(y)&=H+A(y)+\omega^2\cdot(y+1).
 \end{aligned}                                                 \tag{3}
$$

空集的上确界取零。若未有界则停止。这个递归是 ZF 中的通常一阶定义，可以把停止后的项填为一个专用符号再用超限递归。只要已定义，$A$ 非降，$u<v$ 时

$$
                       G(u)+\omega^2\le G(v).                 \tag{4}
$$

递归在某个 $L+1\le\theta$ 首次停止。否则整个 $\theta$ 以前的 $G$ 已有公共界，取超过它的任意高极限高度。由 [02 §2](02-separated-pair.md)，该同一高度上存在同迹且在 $\theta$ 中某处有分歧的两图，按像的大小定向即为合格对，所以上图域高任意大，违背 $A(\theta)$ 有定义。首次停止不能在极限，因为此前各项是一个集合，取上确界即可。也不能在零。

因此有上像**恰为** $L$ 的合格对，且上图域高任意大。下像 $w<L$ 与输入 $x\le w$ 只有集合多个可能，故可固定 $x,w$ 同时保留任意高的上图。否则对每组有界者取最小界即可给出总界。写 $w=\kappa$，并仅使用 $a(e)>G(L)+\omega^2$ 的对。

## 3　域内计算的正确性

若 $y\le L$ 且 $V_\sigma$ 的高度是至少 $G(y)$ 的极限序数，则在其中按第 2 节的公式递归，**$A(u)$ 对所有 $u\le y$ 都正确，$G(u)$ 对 $u<y$ 都正确**。若 $\sigma>G(y)$，$G(y)$ 亦正确。没有要求高度正好 $G(y)$ 的段把自己的高度当作元素。

按 $u$ 归纳。计算 $A(u)$ 所涉及的每一张真实合格对都满足

$$
             a(d)\le a(e),\qquad a(e)+\omega^2\le A(u)<\sigma .
$$

因而两张图、相应秩段及满足关系等计算都在域内，合格性只涉及已经正确的更早门槛，故真实见证不遗漏。反过来，域内任何见证给出真实初等图。可以把初等性写为有相应集合结构的满足性证明表，满足性递归在传递段和外界之间一致。其余检验是有界的，或由先前 $G$ 的正确性处理。因此也没有伪见证。所有实际用到的序数算术按显式良序的序型计算，在极限域高留下的余量内一致。$A\restriction(u+1)$ 作为序数值表有足够余量，$G\restriction u$ 同样有余量，由 (4) 和 $A(u)$ 的界可见。于是 (3) 的每一步都成立。

这里要在同一段里容纳一对图。若去掉 (2) 最后的 $a(d)\le a(e)$，对上图域高的界没有自动给下图的界，以上归纳就缺少一步。

## 4　输入就是下像

反设 $x<\kappa$。对 $u=x,\kappa$，记 $m(u)$ 为固定 $u$ 的 $V_{G(u)}$ 真图的最小临界点。[有限标记引理](../../2026-12-25/Rank-Berkeley-Mahlo.md) 给出存在性。取一张达到 $m(x)$ 的 $t$。

$d$ 和 $e$ 的域都可用第 3 节及 (4) 正确计算 $G(x),m(x)$。它们将 $G(x)$ 分别送到 $G(\kappa),G(L)$。对 $d$ 这一点需先说明，若域恰为 $G(\kappa)$，由初等性它仍必须在域内算出 (3) 在 $\kappa$ 处的序数值。根据第 3 节中 $A(\kappa)$ 已正确，任何这样的值只能是真实 $G(\kappa)$，不可能属于该域。更一般地，转移 $G(x)+\omega\cdot 3$ 的存在性就知 $d$ 的域高足够正确计算 $m(\kappa)$。上图的余量已在第 2 节指定。

令 $q=d(t)$，$r=e(t)$。它们是对应高度 $G(\kappa)$ 和 $G(L)$ 的真图，分别固定 $\kappa$ 和 $L$，且

$$
        \operatorname{crit}(q)=d(m(x))=e(m(x))
                    =\operatorname{crit}(r)=m(\kappa).
$$

两图在 $B$ 上相同。事实上每个 $\alpha<b$ 有 $t\restriction V_\alpha\in B$，将这些限制分别沿两图搬运并取并即可。

若 $r(\kappa)=\kappa$，由第 3 节在 $V_{G(L)}$ 内求 $G(\kappa),m(\kappa)$ 均正确，故 $r$ 固定 $m(\kappa)$，矛盾。于是

$$
                    \kappa=q(\kappa)<r(\kappa)<L .
$$

由 (4)，$(q,r,\kappa)$ 是合格对。其上图域高为 $G(L)>A(L)$，与 (3) 矛盾。因此 $x=\kappa$。

## 5　下方一致与固定下图

对 $i<\kappa$，若 $e(i)>d(i)$，则 $(d,e,i)$ 仍合格，因为 $d(i)<\kappa$，但其上像小于 $L$，上图域高超过 $A(L)$，矛盾。故

$$
                      e(i)\le d(i)<\kappa\qquad(i<\kappa).
$$

这里不能直接交换两图的方向，交换后未必仍有最后的域高不等式。

若 $\mu=\operatorname{cf}(\kappa)<\kappa$，则 $d$ 固定 $\mu$，故 $e$ 也固定它。将 $\mu$ 长的共尾列沿 $e$ 搬运，原列各值的逐点像共尾于 $L$ 又全在 $\kappa$ 以下，不可能。所以 $\kappa$ 正则，$L$ 也正则。又由 $\pi_\xi$ 的低码恢复和固定标记，$\kappa>\max(b,\xi)$。现在在 $\kappa$ 以下同时闭合两图，取可数上确界，得到共尾多个共同不动点。对每个这样的正不动点 $\alpha$，用 $\pi_\alpha[d[X]]=\pi_\alpha[e[X]]$ 的递增枚举得到相同的较低作用。因此 $d\restriction\kappa=e\restriction\kappa$。

若 $a(d)>G(\kappa)$，第 3 节及 $d(\kappa)=\kappa$ 说明 $d$ 固定 $G(\kappa)$，可以限制到此高度。否则已经恰好达到这个高度。现在所有下图都来自一个集合，仍可固定其中一张并保留任意高的上图，否则取各自最小高度界即可。对上图在有共同像秩界的固定秩段上的限制同理。由此得到 (1)。

## 6　仍然存在的端点

让 $m(\kappa)$ 仍为第 4 节的最小值。取任意固定 $\kappa$ 的 $V_{G(\kappa)}$ 真图 $t$。仿[端点核验稿](../rank-berkeley/06-fork-endpoint.md)，$d\cdot t$ 是同一高度的真图，固定 $\kappa$，并在 $B$ 上与 $e(t)$ 一致。这里应用运算可在极限高度作有界并，初等性见该稿引用的应用引理。若 $e(t)(\kappa)>\kappa$，则 $(d\cdot t,e(t),\kappa)$ 合格而上像小于 $L$，上图域高 $G(L)>A(L)$，矛盾。所以

$$
                   e(t)(\kappa)=\kappa .
$$

取临界点最小的 $t$，则 $e(t)$ 固定 $m(\kappa)$，故其临界点 $e(m(\kappa))$ 不等于 $m(\kappa)$。由 $d$ 与 $e$ 在 $B$ 上相同，$d$ 移动 $m(\kappa)$。而 $d$ 自身是定义 $m(\kappa)$ 时的一张图，故

$$
                  \operatorname{crit}(d)=\operatorname{crit}(e)=m(\kappa).
$$

下图若能在同一批常元下延拓到高出 $G(\kappa)+\omega\cdot 3$ 的秩段，就会固定 $m(\kappa)$，不能成立。这一项说明这对图的非对称性并非只来自叙述上的选择。
