# 90　只去掉幂集公理后，一个带 club Berkeley 的传递集合模型

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

**条件定理。** 在 ZF 中，假设有一个 totally Reinhardt 基数 $\lambda$，并有一次初等嵌入

$$
p:V_{\lambda+1}\longrightarrow V_{H+1},\qquad
\operatorname{crit}(p)=\lambda,\quad p(\lambda)=H.
$$

则有传递集合 $N$ 满足

$$
\boxed{N\models(\mathrm{ZF}\setminus\{\text{Power Set}\})+
  \text{完整收集}+\text{“}\lambda\text{ 是 club Berkeley 基数”}.}
$$

$V_{\lambda+1}$ 在 $N$ 里存在，且没有幂集。这里的 $\lambda$ 就是原来的 $\lambda$。两个前提本身的一致性仍未确定。

本文只使用 [Bagaria 讲义第 10 页](https://events.math.unipd.it/aila2017/sites/default/files/BAGARIA.pdf#page=10) 中 totally Reinhardt 定义的以下内容。对任意 $P\subseteq V_\lambda$，有 $\kappa<\lambda$，使每个 $\eta<\lambda$ 均有初等自嵌入 $q:V_\lambda\to V_\lambda$，临界点 $\kappa$，$q(\kappa)>\eta$ 且

$$
q^+(P):=\bigcup_{\xi<\lambda}q(P\cap V_\xi)=P.
$$

可直接以此句与外移作假设。只要求一次从 $V_{\lambda+1}$ 出发的外移，无须 $\lambda$ extendible。

## 一　有限参数提升

$p$ 逐点固定 $V_\lambda$，且 $\lambda,H$ 都是不可数正则基数。更强地，对 $\xi<\lambda$，从 $V_\xi$ 的任何子集到 $\lambda$ 的函数都具有有界像。否则把一张共尾函数编码成 $V_\lambda$ 的子集，沿 $p$ 搬运。定义域、全部输入和实际取值都逐点不动，所得函数却应在 $H$ 共尾，矛盾。临界点不可能是有限序数、$\omega$ 或后继序数。$\lambda$ 的这一封闭性质能在 $V_{\lambda+1}$ 中用函数图表述，沿 $p$ 搬到 $H$。因此 $W=V_H$ 满足 ZF。

令 $X=V_{\lambda+1}$。给定有限个 $X$ 中的参数，有限个 $H$ 以下序数，和一个闭无界 $C\subseteq\lambda$。我们证明有初等自图 $t:W\to W$ 固定所有这些参数和 $\lambda$，临界点在 $C$ 内。

给每个低参数和 $C$ 加上有限标签，合并为一个 $P\subseteq V_\lambda$。选择上述 $\kappa$，并取 $q$ 使 $q(\kappa)$ 大于 $C$ 中首个大于 $\kappa$ 的数。由 $q^+(C)=C$ 得 $\kappa\in C$。事实上若 $\kappa\notin C$，则 $C\cap\kappa$ 有严格上界 $\eta<\kappa$。$C$ 中首个大于 $\eta$ 的数 $c$ 必大于 $\kappa$，它在低截段内由 $C,\eta$ 读出，故被 $q$ 固定，与 $q(\kappa)>c$ 冲突。进而 $q^n(\kappa)\in C$ 对所有自然数 $n$ 成立。

在 $V_\lambda$ 上将自图编码为子集，定义

$$
q_0=q,\qquad q_{n+1}=q^+(q_n).
$$

应用图的初等性和作用式见[第 83 篇](83-synchronous-tails.zh-CN.md)。这些图都保持原来的低参数作谓词，临界点为 $q^n(\kappa)$。保持只需对每一段都有 $q_n(P\cap V_\xi)=P\cap V_{q_n(\xi)}$。将这条等式沿 $q$ 搬到共尾多个 $q(\xi)$ 处，再限制到中间各段，就得到下一张图的相同等式。

把图编码沿 $p$ 搬运，得 $t_n=p(q_n)$，初等自嵌入 $W$。对每条固定公式，将其相对化到 $V_\lambda$ 的断言沿 $p$ 搬运即可。这些 $t_n$ 是 $t_0$ 的相同应用尾项，且 $t_n$ 限制到 $V_\lambda$ 等于 $q_n$。因为 $H$ 正则，取极限 $\gamma<H$ 超过 $\lambda+\omega$ 和所有给定序数，满足 $t_0(\gamma)=\gamma$。从足够高的一点反复取 $t_0$ 像再取后继，最后取 $\omega$ 步上确界即可。

对 $T=t_0\restriction V_\gamma$，有 $t_n\restriction V_\gamma=t_0^n(T)$，各 $t_n$ 固定 $\gamma$。这是由应用公式逐次归纳得到的。序列 $\langle t_0^n(T):n<\omega\rangle$ 在 $W$ 中且被 $t_0$ 送到自身尾列。若有 $\alpha<\gamma$ 被无穷多项移动，最小的这种 $\alpha$ 被 $t_0$ 固定，于是被第一项固定，搬运后被每项固定，矛盾。故某个 $t_n$ 同时固定 $\lambda$ 及给定的所有序数。它固定各低参数 $A\subseteq V_\lambda$，因为

$$
t_n(A)=\bigcup_{\xi<\lambda}q_n(A\cap V_\xi)=A.
$$

上式用到 $t_n(\lambda)=\lambda$ 和 $q_n[\lambda]$ 在 $\lambda$ 中共尾。取这张 $t=t_n$。

## 二　不用选择地构造模型

本节完全在 $W$ 中计算。称集合为 $\mathrm{OD}_X$，若可由有限个序数和有限个 $X$ 成员唯一定义。精确地，可用某个 $V_\xi^W$ 的满足关系，$\xi$ 作为额外序数参数。由反射，这给出同样的概念。所有名字可统一为一对 $(\alpha,x)$，其中 $\alpha$ 是序数，$x\in X$。前者记录公式、秩段和有限个序数，后者用有限标签记录若干 $V_\lambda$ 子集。特别地，有限个 $X$ 成员及一个自然数可编码成一个 $X$ 成员，且有可定义的解码法。

定义 $N$ 为所有满足下述条件的 $z$ 的集合。存在一张 $\mathrm{OD}_X$ 函数

$$
g:D\longrightarrow \operatorname{tc}(\{z\}),\qquad D\subseteq X
$$

且 $g$ 满射。传递闭包包括 $z$ 本身。

$N$ 的确是 $W$ 中的集合。忽略可定义性条件后，一份这样的满射给出 $D$ 上的等价关系、成员关系和一个标出的顶点。所有编码组成集合。在商上作良基外延塌缩，顶点取值为 $z$。用 $W$ 的替代和分离即得 $N$。它由 $\lambda$ 在 $W$ 中定义。每个 $z\in N$ 都是 $\mathrm{OD}_X$，因为它是 $g$ 的某个函数值。把 $g$ 限到某个成员的传递闭包便得传递性。$X\in N$，由 $X$ 上的恒等图再加一枚标签覆盖 $X$ 自己即可。

外延、空集、无穷和正则由传递性及 $X\in N$ 得到。配对、并集都可把原有覆盖加标签并合，限制到所需部分，再加一个表示结果的标签。若 $y\subseteq z\in N$ 且 $y$ 是 $\mathrm{OD}_X$，则 $y\in N$，因为在原覆盖中限制到所需传递闭包并添入 $y$ 即可。$N$ 可定义，其中的参数都是 $\mathrm{OD}_X$，故对 $N$ 的每条公式都给出分离。

**完整收集。** 设 $a\in N$，在 $N$ 中对每个 $u\in a$ 有某个 $v$ 满足 $\varphi(u,v,\vec d)$。对每个 $u$，找到最小的序数 $\alpha(u)$，使某个名字 $(\alpha(u),x)$ 定义一对 $(v,g)$，其中 $v\in N$ 是证人，$g$ 是对 $\operatorname{tc}(\{v\})$ 的上述覆盖。两者都是 $\mathrm{OD}_X$，故这样的名字存在。保留这个最小序数下**全部**合格的 $x\in X$。令 $b$ 为由此得到的所有 $v$ 组成的集合。

$b$ 是 $\mathrm{OD}_X$，而且属于 $N$。具体地，用原覆盖的一项给出 $u$，第二个 $X$ 参数给出名字里的 $x$，第三个给出 $g$ 的输入。三者合并为一个 $X$ 成员即覆盖了所有 $\operatorname{tc}(\{v\})$，再添加表示 $b$ 的一项即可。该映射本身从原参数及原覆盖可定义。因此 $b$ 满足强收集。对唯一证人的情形便有完整替代。全程没有同时挑出一族代表。

**幂集失败。** $N$ 含有 $X$，但 $X$ 在 $N$ 中没有幂集。若有 $Y\in N$ 为之，利用 $Y$ 的覆盖限制出一张 $\mathrm{OD}_X$ 的部分满射 $g:X\rightharpoonup Y$。则

$$
B=\{x\in\operatorname{dom}(g):x\notin g(x)\}
$$

是 $X$ 的一个 $\mathrm{OD}_X$ 子集，故 $B\in N$，从而 $B\in Y$。这与对角论证冲突。另一方面 $N$ 有 $V_\lambda$ 及其所有真实子集，$X$ 就是模型里的 $V_{\lambda+1}$。

## 三　club Berkeley 见证确实属于模型

若 $z\in N$ 传递且 $\lambda\in z$，$C\in N$ 是 $\lambda$ 的闭无界子集，则闭无界性向上绝对，$\lambda$ 的不可数正则性也向下保持。取一个 $\mathrm{OD}_X$ 满射 $g:D\to z$，$D\subseteq X$。用第一节令 $t$ 固定 $z,\lambda,C$，并且临界点在 $C$ 内。固定 $z$ 只须固定一份定义它的名字。限制 $t\restriction z$ 是 $z$ 上的初等自嵌入，临界点不变。

还须证明这张限制图属于 $N$。图 $t\restriction V_\lambda$ 的编码属于 $X$。对每个 $A\in X$，$t(A)$ 是 $t(A\cap V_\xi)$ 取并，$\xi<\lambda$，故 $u=t\restriction X$ 是 $\mathrm{OD}_X$。$t(g)$ 也是 $\mathrm{OD}_X$，因为 $t$ 保持 $W$ 中从 $\lambda$ 定义的可定义性谓词。于是

$$
t(g(x))=t(g)(u(x)),\qquad x\in D
$$

显示 $t\restriction z$ 为 $\mathrm{OD}_X$。它的有序对及其成员都由 $x\in D$ 和有限标签覆盖，更低成员属于传递集 $z$，同样有覆盖。因此函数图属于 $N$。对集合结构 $z$ 的初等性在此传递模型中仍成立。逐条公式的满足关系只用有限元组及有界于公式复杂度的递归，完整收集足够。于是得证。

这个条件构造说明，给定两条起始假设，保留完整替代和收集、只去掉幂集便有带真正 club Berkeley 见证的模型。原先 ZF 的[反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)不适用于它。构造不提供无条件相容性，也不解决去掉替代而保留幂集的 Zermelo 集合论。
