# 64　两张吸收图、两轮 $P_2$ 与两个 Berkeley 基数

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本篇整理[可数次检测](63-countable-test.zh-CN.md)的后果。以下都是 ZF 中的纸面推导，尚未作端到端形式化。由于后果涉及已有文献研究的假设，尤其值得独立核查。

## 一　最常用的局部形式

对极限高度 $h>\omega$，写 $R_0(h)$ 为如下局部要求：

> 每给定 $x\in V_{h+\omega}$，都有一张 $q:V_{h+\omega}\to V_{h+\omega}$ 初等，固定 $x,h$，临界点低于 $h$。

$R_0(h)$ 是关于集合的普通性质。在 $V_{h+\omega\cdot 2}$ 中即可正确判定，包括涉及有限公式的全部满足关系。由第 63 篇，

$$
\boxed{
\text{若 }e:V_{h+1}\to V_{L+1}\text{ 初等，临界点为 }h,
\quad\text{则 }\ \neg R_0(h).
}
$$

只要对该文的可数列用一次 $R_0(h)$ 即可。任何定义域更高的秩段嵌入，只需限制到 $V_{h+1}$。

## 二　不能有第一张图吸收第二张图的整个像

设 $j,k:V_\gamma\to V_\gamma$ 初等，公共临界点为 $h$，$\gamma>h+\omega\cdot 2$，且 $j\circ k=k$。令 $L=k(h)$，因 $k$ 初等，$\gamma>L+\omega\cdot 2$。

给定 $x\in V_{h+\omega}$。$j$ 固定 $L,k(x)$，故其限制是 $V_{L+\omega}$ 的初等自图，固定这两个参数且临界点为 $h<L$。限制图及全部检验都在 $V_\gamma$ 内。通过 $k$ 拉回存在性，得到 $V_{h+\omega}$ 的初等自图，固定 $h,x$ 且临界点低于 $h$。

这就给出 $R_0(h)$，而 $k$ 自身给出第一节禁止的向外图。证毕。没有用 $k\circ j=j$，也没有用端点集平稳或后续再有保行嵌入。

更一般地，只要求 $\operatorname{crit}(j)<k(h)$，并且 $j$ 固定 $k(h)$ 与 $k[V_{h+\omega}]$ 中的每一项，同一证明即够用。

## 三　任意 Berkeley 高度以后的临界点

这里的 proto-Berkeley 性质只要求每个以 $\delta$ 为元素的传递集都有一张临界点低于 $\delta$ 的初等自嵌入。通常 Berkeley 还要求临界点在 $\delta$ 中无界。club Berkeley 要求命中每个闭无界集，故也有无界性。相关定义可对照 [Cutolo，第 2.1 节](https://www.fedoa.unina.it/11570/1/cutolo_raffaella_29.pdf#page=19)。

**若 $\delta\le h$ 有 proto-Berkeley 性质，就有 $R_0(h)$。** 令 $W=V_{h+\omega}$，把 $h,x$ 打包成 $p\in W$，取传递集

$$
M=W\cup\{W\setminus\{p\}\}.
$$

新加元素具有秩 $h+\omega$，且是唯一不属于任何其他元素的点。旧点在 $W$ 里都有单点集。故 $W$ 作为谓词及其中唯一漏掉的 $p$ 都在 $M$ 内可定义。因 $\delta\in M$，给 $M$ 的图限制到 $W$ 即可。

因此若存在一个 Berkeley 基数 $\delta$，则所有能作为第一节向外图临界点的 $h$ 都严格小于 $\delta$。若还有一个更大的 Berkeley 基数 $\theta$，在 $V_{\theta+\omega\cdot 2}$ 上挑一个临界点 $h$ 落在 $(\delta,\theta)$ 的自图。将它限制到 $V_{h+1}$ 就矛盾。

$$
\boxed{\text{Berkeley 基数至多一个。}}
$$

同理，若有 Berkeley 基数，则所有这类临界点的上确界正好是它。小于该上确界的若干单独临界点并不自动满足 $R_0$。尤其不能从这一步断言单个 Berkeley 或单个 club Berkeley 矛盾。

## 四　具体影响

* [原始的 $P_2$ 和自下标原则](../early/diagonal.zh-CN.md)要求在足够高处出现一个本身是 club Berkeley 的临界点。它直接违反第三节。连要求该临界点具有 proto-Berkeley 性质都不行。
* [交叉版本](../early/crossing.zh-CN.md)的 $\kappa$ 由第一张图的任意参数要求满足 $R_0(\kappa)$。选一次高度充分大的第二张图 $i$，设临界点为 $\mu$，$i(\mu)=\kappa$。把 $R_0$ 沿 $i$ 拉回即可得到 $R_0(\mu)$，与 $i$ 冲突。保留这两项的多图版本全都一样。
* [单行记录](32-range.zh-CN.md)、[单部字典](54-single-dictionary.zh-CN.md)以至[先选高度再给谓词](62-predicate-extension.zh-CN.md)，都含第二节的吸收对。字典中用 $\xi\mapsto1+\xi$ 和 $\xi\mapsto\omega+\xi$ 两次严格递增改写即可。第一张在第二张之后作用时，复合正好还是第二张。

* limit club Berkeley 要求一个 club Berkeley 同时是 Berkeley 基数的极限。单凭第三节便已排除这个假设。文献中从该假设建立的条件蕴涵没有因此失效。应当区分条件蕴涵与前提相容，例如 [Cutolo，定理 2.2.3](https://www.fedoa.unina.it/11570/1/cutolo_raffaella_29.pdf#page=22)。

还有一个直接后果。在普通定义下，Berkeley 基数和 extendible 基数不能共存。设 $\delta$ 为最小 Berkeley。第三节已禁止 $h\ge\delta$ 为 extendible。对 $h<\delta$，取极限 $\theta>\delta+\omega$ 足够大，使 $V_\theta$ 知道没有比 $\delta$ 更小的 Berkeley。只需将每个较小序数有反例时的最小见证秩统一界住，再留出足够的有限秩。若 $h$ 为 extendible，取 $j:V_\theta\to V_\eta$ 以 $h$ 为临界点、$j(h)>\theta$，目标高度取极限。$V_\eta$ 仍知道 $\delta$ 的 Berkeley 性质，因为其中每个挑战和在外部给它的任一见证图都在该极限秩段内。于是 $V_\eta$ 看到 $j(h)$ 以下有 Berkeley，拉回便与 $V_\theta$ 的选取冲突。较低方向的反射也见 [Cutolo，第 4.1 节](https://www.fedoa.unina.it/11570/1/cutolo_raffaella_29.pdf#page=40)。

上述结论依靠第 63 篇，未用先前关于 $\Omega$ 共尾性的推论，也不需要对每项输入同时选出回应。
