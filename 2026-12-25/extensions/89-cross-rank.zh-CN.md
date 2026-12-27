# 89　交叉的秩与全部序数深度

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 88 篇](88-crossed-heights.zh-CN.md)。这里把“两图”改成一个可直接计算的关系秩，接着给出不用写入秩的更强候选。所有量词均只用集合与序数。

## 89.1　秩

固定 $\lambda$。把每一张

$$
e:V_\theta\to V_\eta,\quad
\theta\ge\lambda+\omega,\quad
\operatorname{crit}(e)=\kappa,\quad e(\kappa)=\lambda,\quad e(\lambda)>\theta
$$

视作记录，附带源和目标高度。定义 $d\lhd_\lambda e$，若 $d$ 也是同类记录，源、目标高度为 $\tau,\sigma$，且

$$
d\restriction V_{\kappa+1}=e\restriction V_{\kappa+1},\qquad
e[\lambda]\subseteq\tau<d(\lambda)<\sigma<e(\lambda).
$$

特别地，$d$ 和 $e$ 有同一个临界点。每个前驱都是 $V_{e(\lambda)}$ 中的实际对象，且关系沿 $e(\lambda)$ 严降。定义

$$
r_\lambda(e)=\sup_{d\lhd_\lambda e}\bigl(r_\lambda(d)+1\bigr).
$$

不用在真类上选择或另加类递归。对于一张给定的图，只需在它及其下方的一个集合上求秩。由严格下降还得到 $r_\lambda(e)\le e(\lambda)$。若 $\lambda$ 封闭，则 $e(\lambda)$ 封闭。对于每个前驱 $d$，其全部更低的记录和关系在 $V_{e(\lambda)}$ 内绝对，里面也给出相同的 $r_\lambda(d)$。

令 $Y_\alpha(\lambda)$ 表示对 [88.1](88-crossed-heights.zh-CN.md) 的各输入，都能取单图版本的回应 $e$，且 $r_\lambda(e)\ge\alpha$。所以

$$
Y_0=X_1,\qquad Y_1=X_2.
$$

这些秩条件对限制源有一项方便的性质。若在 $\gamma\in[\lambda+\omega,\theta)$ 截短某张记录 $e$，目标相应换成 $V_{e(\gamma)}$，新记录的全部前驱与原记录完全相同。因为判断前驱时只使用 $\lambda$ 以下的作用和 $e(\lambda)$。故秩不变。

## 89.2　传递不等式

令 $e$ 为高度 $\lambda$ 的一张合格回应。若 $\beta<\lambda$，则

$$
\boxed{\quad r_\lambda(e)>e(\beta)\quad\Longrightarrow\quad
V_\lambda\models Y_\beta(\kappa).\quad}
\tag{1}
$$

证明与 88.3 相同。取一张前驱 $d$ 使 $r_\lambda(d)\ge e(\beta)$。任意低处输入沿 $e$ 升高后，都可以用 $d$ 的相应截段处理。截短不影响秩，而 $V_{e(\lambda)}$ 正确计算此秩，故拉回的正是 $Y_\beta$。如果 $\lambda$ 又 extendible，则 [83.3](83-height-change.zh-CN.md) 把 (1) 的右边变为外部真命题。这里 $\beta<\lambda$ 在用于内外转换的临界点为 $\lambda$ 的图下固定。

取 $\kappa>\alpha$，就有 $Y_{\alpha+1}(\lambda)$ 给出平稳多个 $Y_\alpha(\kappa)$，适用于任意 $\alpha<\lambda$。而 $Y_{\lambda+1}(\lambda)$ 给出平稳多个 $Y_\kappa(\kappa)$，因为 $e(\kappa)=\lambda$。

## 89.3　任意序数输入

记

$$
Y_\infty(\lambda)\quad\Longleftrightarrow\quad
\forall\alpha\in{\rm Ord}\ Y_\alpha(\lambda).
$$

等价地只须在每个源 $\theta$ 上要求 $r_\lambda(e)\ge\theta$。想要更大的指定深度时先升高源，再使用截短不改变秩。

这个要求有一条明确的危险线。若 $\lambda$ 是最小的 $Y_\infty$ 高度，则对它上面的每一张合格回应，

$$
r_\lambda(e)\le e(\beta)\quad\text{对某个 }\beta<\lambda.
\tag{2}
$$

否则 (1) 会把全部序数深度传给同一个 $\kappa$，得到 $V_\lambda\models Y_\infty(\kappa)$。由 $\lambda$ extendible，又得到外部 $Y_\infty(\kappa)$。后一转换可直接检查，全局任意 $\alpha$ 和任意输入都装入某个临界点为 $\lambda$ 的图的像高度，在其中得到真见证，再带出即可。

尤其，对于见证深度大于或等于当前源的那些图，至少有一个 $\lambda$ 以下的序数跳到源高以上或恰达源高。任一想把 $e[\lambda]$ 同时压在源高以内的做法，若对最小高度的这些见证也有效，就与 (2) 冲突。

## 89.4　不用显式秩也能越过全部序数深度

令 $Z(\lambda)$ 表示在 $X_1$ 的规则中，对每个 $P,C$ 可以先取一个固定的函数 $G$，再对任意高的源 $\theta$ 取得满足

$$
e\restriction V_\lambda=G
$$

的回应。$G$ 是集合，值不必在 $V_\lambda$ 内。和只钉住 $V_{\kappa+1}$ 的做法相比，这里整个 $V_\lambda$ 的像都不能随源高而更换。

固定这样的一份 $G$。所有对应回应有同一个

$$
s=\sup G[\lambda].
$$

对任意序数 $\alpha$ 和任意高界，均有源高超过该界且秩至少为 $\alpha$ 的对应回应。证明对 $\alpha$ 归纳：

* 零级为定义。
* 若已能实现深度 $\gamma$，取一份该深度的记录 $d$，其源在 $s$ 以上。再取新的 $e$，其源超过指定界和 $d$ 的目标。这使 $d\lhd_\lambda e$，故新深度至少为 $\gamma+1$。
* 若 $\alpha$ 为极限，为每个 $\gamma<\alpha$ 取一份源高超过 $s$、深度至少为 $\gamma$ 的记录的最小可行目标高度。只收集这些序数，取一张新的 $e$，其源越过它们的总上界和外加界。每个 $\gamma$ 所需的前驱分别存在，不需要把这些记录同时选成序列。于是新深度至少为 $\alpha$。

特别地 $Z(\lambda)$ 蕴涵 $Y_\infty(\lambda)$，并且在同一批图里可以取 $r_\lambda(e)>s$。按 (1) 和 (2) 的论证，得到

$$
\boxed{V_\lambda\models\mathrm{ZF}+
\text{“有无界多个高度满足全部序数深度的交叉要求”。}}
$$

这些高度在外部也平稳，且真正满足 $Y_\infty$。$Z$ 的定义没有修改内侧自图，也没有引入额外的测度。它的强度来自向外图的整个低源限制能随着目标高度反复出现。

## 89.5　为什么这还没有立即变成同一原理自降

对固定的 $G$，若要把它本身拉回去，就需位于原图 $e$ 的像中。可是这个函数的临界点正是 $\kappa$，而 $\kappa$ 不在 $e$ 的序数值域里。故不能把上述应用于每个 $\beta$ 的拉回改写成一次对同一条固定高限制的拉回。足够多固定限制能否导致别的反证，仍须检查。
