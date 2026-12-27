# 11　用一张跨三处的图产生读出

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

## 新原则 $N$

取极限序数 $\lambda<\mu<\nu$ 和一张初等嵌入

$$
v:V_{\mu+\omega}\longrightarrow V_{\nu+\omega},
\qquad \mathrm{crit}(v)=\lambda,\qquad
v(\lambda)=\mu,\qquad v(\mu)=\nu .
$$

对每个 $Z\subseteq V_\lambda$，要求有[第 6 篇的重排系统](06-marked-reindex.zh-CN.md) $K_Z(h,\lambda)$，使其每条轨道 $R$ 都满足 $\lambda\in v(R)$。

这是与第 10 篇附加轨道条件的版本相比更少的原始要求。没有另给早期的图 $u$，没有左分配或复合等式，也没有读出函数的假设。

## 定理

$$
\boxed{N\ \Longrightarrow\
V_\lambda\models\mathrm{ZF}+\text{有无界多个 }B\text{ 高度}.}
$$

其中 $B$ 是[第 9 篇](09-two-directions.zh-CN.md)的任意目标上同时覆盖指定对象和支持轨道的原则。

**第一步。** $\lambda$ 是封闭高度，且 $V_\lambda\prec V_\mu$，因为 $v$ 逐点固定 $V_\lambda$。搬运这个秩段的初等性，得到 $V_\mu\prec V_\nu$。这里预留 $+\omega$ 足以保证秩段满足关系的正确编码。

**第二步。** 固定一组重排中的任一输入，记 $\kappa=r_0$、$R=\{r_\xi:\xi<\lambda\}$。令

$$
W_v=\{X\subseteq\lambda:\lambda\in v(X)\}.
$$

该正规超滤包含 $R$。在轨道列的闭包点 $\alpha$ 上，若 $\alpha\in R$，则 $\alpha=r_\alpha$，故 $D=\{\alpha:r_\alpha=\alpha\}$ 也在 $W_v$ 中。对 $\alpha\in D$ 定义

$$
F(\alpha)=J_{t_\alpha}\restriction V_\alpha,\qquad t_\alpha(\xi)=\alpha+\xi.
$$

其余处填空。这是 $V_\alpha\to V_\lambda$ 的初等嵌入，因为 $V_\alpha\prec V_\lambda$，而 $J_{t_\alpha}$ 本身初等。它把 $\kappa$ 送到 $\alpha$，临界点为 $\kappa$。该图确实属于 $V_\lambda$，因为域是一个有界秩段，所有输出秩由 $\lambda$ 的封闭性统一有界。故 $F:\lambda\to V_\lambda$。

**第三步。** 把第二步关于 $F$ 在 $D$ 上的断言沿 $v$ 搬运，在 $\lambda\in v(D)$ 处得到

$$
u=v(F)(\lambda):V_\lambda\longrightarrow V_\mu,\qquad
\mathrm{crit}(u)=\kappa,\qquad u(\kappa)=\lambda.
$$

这里直接使用目标中真实的集合结构。对每个 $x\in V_\lambda$，定义 $f_x(\alpha)=F(\alpha)(x)$，在无定义处填空。因 $v(x)=x$，有 $v(f_x)(\lambda)=u(x)$。

**第四步。** 取 $\kappa+\omega<\theta<\lambda$，$x\in V_\theta$。在 $V_\nu$ 中用 $v\restriction V_{u(\theta)}$ 和 $f_x$，即得到 $B(\lambda)$ 在 $u(\theta),u(x)$ 这一对参数上的见证。确实

$$
\lambda+\omega<u(\theta)<\mu=v(\lambda),\qquad v(u(\theta))<\nu.
$$

每个 $K_Z(h,\lambda)$ 及其所需检验在 $V_{\lambda+\omega}$ 内可编码，全部轨道 $R$ 在限制图的域中。先由 $V_\mu\prec V_\nu$ 将存在判断拉回 $V_\mu$，再由 $u$ 的初等性拉回 $V_\lambda$。故 $V_\lambda\models B(\kappa)$。

令挑战 $Z$ 点名任意 $\xi<\lambda$，则所有 $J_{t_\alpha}$ 都固定 $\xi$，而它们把 $\kappa$ 送到共尾列 $r_\alpha$，所以 $\kappa>\xi$。甚至可让 $\kappa$ 在任意给定闭无界集中。这就给出所称模型下界。

## 进一步压缩

若只想得到[第 10 篇的独立结论](10-pair.zh-CN.md) $D_0(\kappa)$，第二步只需一个函数 $F$，在 $W_v$ 几乎所有 $\alpha$ 上给出临界点为 $\kappa$、将 $\kappa$ 送到 $\alpha$ 的初等图 $V_\alpha\to V_\lambda$。此时无需给任何重排。若只有逐点存在而没有函数，不可在 ZF 中径直同时选取。

## 反证检验

第 10 篇的对角论证在这里仍有效。若 $U$ 为 $u$ 在 $\kappa$ 导出的测度，则 $W_v\ne u(U)$。此处 $u$ 只有秩段源域，因而不能随意将 $u$ 代入先前的自图复合公式。用读出等式本身已足够证明测度不相等。另一方面，$W_v$ 只须对 $\lambda$ 处的低阶挑战支持轨道，不要求它准确预言全体高阶染色。本候选无相容性证明。
