# 同列插入的测度不会认可自己的不动点集

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

在无选择的 ZF 中，$H$ 为[封闭高度](../main/00-baseline.zh-CN.md)。固定一列严格递增的封闭高度 $r_i<H$，分别有保恒等、保复合的重排作用 $f\mapsto J_f$。这里只要每个从某处开始逐点恒等的 $H$ 上严格增映射 $f$ 都有对应的图。图作用在 $V_H$ 上即可，$J_f(r_i)=r_{f(i)}$，非恒等图的临界点是首动下标所标的高度。写

$$
D=\{i<H:r_i=i\}.
$$

## 一　同列排斥

设 $\ell\in D$。令 $\sigma_\ell$ 将 $H$ 按序枚举到 $H\setminus\{\ell\}$，令 $v=J_{\sigma_\ell}$，并设

$$
W_\ell=\{X\subseteq\ell:\ell\in v(X)\}.
$$

$v$ 的临界点是 $\ell$，所以 $W_\ell$ 是正规测度。对任意 $g\in\operatorname{Inc}(\ell)$，把它在 $[\ell,H)$ 上补成恒等，记为 $\bar g$。两个下标映射 $\sigma_\ell,\bar g$ 的活动区间互不相交，无论 $g$ 是否有界支持，都有

$$
jv=vj,\qquad j=J_{\bar g},\qquad j(\ell)=\ell .
$$

于是对每个 $X\subseteq\ell$，

$$
X\in W_\ell\quad\Longleftrightarrow\quad
j(X)\in W_\ell .
$$

即使不知 $j(W_\ell)=W_\ell$，上式已迫使 $\{\alpha<\ell:j(\alpha)=\alpha\}\in W_\ell$。证明是定义 $Y\subseteq\ell$ 满足

$$
\alpha\in Y\quad\Longleftrightarrow\quad
\alpha\notin j(Y\cap\alpha).
$$

在 $j(\alpha)>\alpha$ 的位置，右边等价于 $\alpha\notin j(Y)$。若这些位置属 $W_\ell$，则 $Y$ 和 $j(Y)$ 的测度判断相反，矛盾。取 $g(i)=i+1$，得到

$$
\boxed{D\cap\ell\notin W_\ell.}
$$

更一般地，$\{r_i:i<\ell\}$ 也不在 $W_\ell$ 中。

另一种检查是取 $Y=D\cap\ell$。若其属 $W_\ell$，则 $v(r)_\ell=\ell$，因为 $\ell\in v(D\cap\ell)$。但 $v$ 不必固定原列 $r$，所以不能从 $r_\ell=\ell$ 直接推回 $v(r)_\ell=\ell$。

## 二　异列的区别

若另有一套作用 $T$ 被 $v$ 作为集合固定，则

$$
v(T_{\bar g})=T_{v(\bar g)}.
$$

当 $g$ 是 $\ell$ 上的全后继移位时，$v(\bar g)$ 在 $\ell$ 处依然执行后继，$\bar g$ 在该处却恒等。故与同列情形的真交换不同，不能从 $v(T)=T$ 就断言 $v\circ T_{\bar g}=T_{\bar g}\circ v$。这解释了[第 22 篇](../main/22-variable-measure.zh-CN.md)取得另一列 $D_T\cap\ell\in W_\ell$ 时为何没有立即矛盾。高处若只允许最终恒等的重排，第 22 篇本身产生的 $\ell$ 处作用仍能执行全部 $\operatorname{Inc}(\ell)$，因为每个 $\bar g$ 在 $H$ 上最终恒等。

## 三　固定测度下的任意短串同色定理

再假设有一个真滤子 $U$，对任何谓词 $P\subseteq V_H$ 都有一套上述作用保持 $P$，且对应 $D\in U$。不要求同时选择所有 $P$ 的见证。则对每个 $\beta<H$ 以及每个染色

$$
c:[H]^\beta\longrightarrow 2
$$

都有一个 $D\in U$，使 $[D]^\beta$ 全部同色。此处 $[H]^\beta$ 表示序型恰为 $\beta$ 的子集，或等价地长度 $\beta$ 的严格递增串。

把 $\beta$ 和染色打包成一个谓词。每条短串的秩都小于 $H$。取相应作用。因每张图固定 $\beta$，而 $r_0$ 可被初段平移搬到任意高处，所以 $\beta<r_0$。给定 $s:\beta\to D$ 严格递增，将 $s$ 延伸为 $H$ 上最终恒等的严格增映射 $f$。具体地，对 $i=\beta+\xi$ 令

$$
f(i)=\sup_{\nu<\beta}(s(\nu)+1)+\xi .
$$

选取一个大于两处首段长度的加法不可分序数即可看出该延伸最终恒等。于是 $J_f$ 逐点固定下标 $i<\beta$，并把 $\langle r_i:i<\beta\rangle$ 送到 $\langle r_{s(i)}:i<\beta\rangle=s$。所有这些串颜色相同。若目标颜色集合本身位于某个有界秩段，只需再指定其秩界，也能保证颜色逐点固定。

对固定的 $\beta$ 由此得到 $\operatorname{Inc}(\beta,H)$ 上的超滤，定义为包含某个 $[A]^\beta$，其中 $A\in U$。所有按递增坐标投影的边缘超滤正好是相应短串超滤。为核对此点，若原像的补集含某个 $[A]^\beta$，而短串测试本身含 $[B]^\gamma$，则取来自 $[A\cap B]^\beta$ 的任一串即矛盾。这个证明没有主张每个短串都能在原地补指定坐标。

若 $\beta$ 是某个无限正则基数且 $\beta<H$，对 $c(s)=\mathbf1_X(\sup s)$ 应用上式，说明 $H$ 以下共尾度 $\beta$ 的一切平稳子集在闭无界滤子意义下只能取同一侧。确实 $D$ 的极限点组成闭无界集，其中共尾度 $\beta$ 的 $\gamma$ 都是某条 $[D]^\beta$ 串的上确界。给定 $\gamma$，沿一条已有的共尾序列依次在 $D\cap\gamma$ 中取最小可用元素即可，无须选择公理。此为候选必然付出的组合条件，单独并非矛盾。
