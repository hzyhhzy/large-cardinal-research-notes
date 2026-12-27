# 92　没有幂集时，Berkeley 仍迫使低处出现许多封闭高度

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

令 $T^-$ 为 ZF 去掉幂集，保留分离、替代，另有完整收集。此处连[相对化到 $L$ 的幂集](91-power-in-L.zh-CN.md)也不需要。$\operatorname{rank}(x)$ 由传递闭包上的良基递归定义，所有秩小于 $h$ 的集合所成的类不必是集合。

## 一　不用同时选出一族共尾映射

写 $B(h)$ 表示 $h$ 是不可数正则基数且

$$
\forall a\quad \operatorname{rank}(a)<h\Longrightarrow
\forall f:a\to h\quad\sup f[a]<h.
$$

**定理。** 设 $\delta$ 是 Berkeley。则在 $\delta$ 以下有无界多个 $h$ 满足 $B(h)$。若 $\delta$ 是 club Berkeley，则有平稳多个。更精确地，对于每一份任意给定的集合参数，可以同时让见证自嵌入固定它并使其临界点满足 $B$。若只假定 $\delta$ 是 proto-Berkeley，也能得到至少一个这样的临界点。

在 $\delta\times\delta$ 上分离出有下列见证的 $(\xi,\beta)$。见证是一对 $(a,f)$ 使

$$
\operatorname{rank}(a)\le\xi<\beta,\qquad
f:a\to\beta\text{ 共尾}.
$$

用收集公理取得一份覆盖全部可行情形的见证集。不需要为每个问题只选一个答案。

取含这份记录、$\delta,\omega$ 和所有指定参数的传递集 $M$，把实际的秩函数 $\operatorname{rank}\upharpoonright M$ 作为额外参数。具体地，令 $b$ 为 $M$、秩函数及参数的元组，令 $y$ 传递且 $b\in y$。在

$$
y\cup\{y,\{y,b\}\}
$$

上使用所给性质。顶端的二元集是唯一不属于任何元素的项，两个成员又可用成员关系区分。因此可以限制得到固定 $M$ 和秩函数的图 $j$，临界点 $h<\delta$，其余要求不变。$M$ 包含 $\delta$ 的全部元素。

由秩归纳，$M$ 中所有秩小于 $h$ 的成员都逐点不动。事实上 $j$ 保持它们的秩，像的每个元素也在 $M$ 中且秩更低，故已固定，反向使用成员关系即得相等。$h>\omega$ 且是极限序数。若从某个秩低于 $h$ 的集合能共尾映到 $h$，则原记录中有一份同一秩界的见证 $(a,f)$。于是 $j(a)=a$，每一自变量和每一函数值都固定，故 $j(f)=f$。但 $j(f)$ 应共尾于 $j(h)>h$，矛盾。这个检验只用有界公式，传递集已足够。取自变量为序数得到正则性和基数性。证毕。

## 二　对每个低秩集合给出真正的传递 ZF 模型

若 $B(h)$ 成立，给定 $\operatorname{rank}(A)<h$，令 $D=\operatorname{tc}(\{A\})\cup\omega$，取

$$
M_0=D,\qquad M_{\xi+1}=\operatorname{Def}(M_\xi),\qquad
M_\nu=\bigcup_{\xi<\nu}M_\xi\quad(\nu\text{ 极限}).
$$

$\operatorname{Def}$ 允许有限参数。该递归只用分离和替代。各层传递递增且 $\xi<h$ 时 $\operatorname{rank}(M_\xi)<h$。于是 $M_h$ 传递、含 $A$、高度 $h$，而且

$$
M_h\models \mathrm{ZF}.
$$

为验证，先对任意有限公式表在 $M_h$ 内作外部反射。对本层所有元组的每一存在子公式，取有见证时首个出现见证的层号。元组集合秩小于 $h$，由 $B(h)$ 得到统一界，迭代 $\omega$ 步得正确层。分离随之成立。对替代用同样的有界性，把给定集合上各唯一值的首次出现层号界住，再在足够高的正确层定义值域。

**关键在幂集。** 给 $x\in M_h$，在外面用分离得到

$$
b=\{u\in M_h:u\subseteq x\}.
$$

即使 $x$ 的外部幂集不存在，$b$ 的秩仍小于 $h$。由 $B(h)$，$b$ 各项的首次出现层号有共同上界 $\xi<h$。再提高 $\xi$ 以包含 $x$，则在 $M_\xi$ 中以“是 $x$ 的子集”定义出来的恰是 $b$，所以 $b\in M_h$。其余公理由传递性、起层和可定义闭合给出。由此不用外部选择或外部幂集，就得到论断。

**推论。** 对任意秩小于 Berkeley $\delta$ 的集合，含它的传递 ZF 模型的高度在 $\delta$ 中无界。取 $\delta$ 为 proto 时，至少能推出存在传递 ZF 模型。假若又有 $\epsilon<\delta$ 是 proto-Berkeley，第二节的模型在高度大于 $\epsilon$ 时必须漏掉某个内部传递集在外部的全部所需见证，否则与[完整 ZF 的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)相冲突。还未排除这种遗漏。

## 三　与先前的条件构造对照

英文证明 [Restricted-Power-Set.md](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md) 已包含更直接的情形。一旦完整 $V_\delta$ 存在，取 $h\in(\epsilon,\delta)$ 满足 $B(h)$，则完整 $V_h$ 满足 ZF。所有对里面的传递集作见证的函数图都在 $V_h$ 里，从而连较小的 proto-Berkeley 都不可能有。

若 $V_\delta$ 未必存在，本篇把论证推进到对每个低秩参数单独产生 ZF 模型，仍有全体见证能否同时保留的问题。
