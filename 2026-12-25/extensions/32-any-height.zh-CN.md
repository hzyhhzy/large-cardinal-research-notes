# 32　一次端点反射给出任意高处的分离表

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 31 篇](31-disjoint-rows.zh-CN.md)从一次端点反射获得低处的表。这里进一步把目标从 $V_h$ 抬到任意给定秩段，同时允许目标中的任意参数。关键点是各行过渡图在任一给定序数上最终不动。

## 32.1　目标条件

对封闭高度 $h$，记 $\mathsf R_{\rm high}(h)$ 为下列集合论断言。

给定任意 $\theta>h+\omega$ 和 $p\in V_\theta$，存在下标 $\xi,i<h$ 的表 $J$。第 $\xi$ 行是初等自嵌入

$$
j_i^\xi:(V_\theta,\in,h,p,J_{<\xi})
\longrightarrow(V_\theta,\in,h,p,J_{<\xi}).
$$

这里 $h,p$ 作常元，先前的行作一个四元谓词。此行有公共临界点 $e_\xi$ 在 $(\xi,h)$ 内，满足同行吸收 $j_i^\xi j_t^\xi=j_t^\xi$ 对 $i<t$，并要求 $\{i<h:j_i^\xi(e_\xi)=i\}$ 在 $h$ 中平稳。

把 $p$ 取成任意 $P\subseteq V_h$，限制各图到 $V_h$ 即得 $\mathsf R(h)$。对任意包含 $h$ 为元素的传递集 $M$、任意闭无界 $D\subseteq h$，取 $p=(M,D)$，将第一行在 $D$ 上的任一个端点见证限制到 $M$，便得临界点在 $D$ 的初等自图。所以 $h$ 是 club Berkeley 基数。

## 32.2　过渡图稳定

给一行 $K$，跳跃 $b_s=k_s(d)$。对 $s<t$ 记 $H_{s,t}=k_s^+(k_t)$，详见[三角等式](23-triangle-limit.zh-CN.md)。它保持该行原本保持的谓词，在全高度上初等，且

$$
\operatorname{crit}(H_{s,t})=b_s,\qquad H_{s,t}(b_s)=b_t,\qquad
H_{t,u}H_{s,t}=H_{s,u},\qquad H_{s,t}H_{s,u}=H_{s,u}.
$$

**引理。** 对任意极限序数 $\lambda<L$，存在 $r<\lambda$ 使得

$$
r\le s<t<\lambda\quad\Longrightarrow\quad H_{s,t}(\lambda)=\lambda.
$$

事实上 $H_{s,\lambda}(\lambda)$ 随 $s$ 不增，故某一截段以后全相等。若 $H_{s,t}$ 仍移动 $\lambda$，则 $H_{s,\lambda}(\lambda)=H_{t,\lambda}(H_{s,t}(\lambda))>H_{t,\lambda}(\lambda)$。同理可同时固定任意指定的有限多个序数。此处即[第 44 篇](../main/44-local-products.zh-CN.md)中对序数支撑的计算。

## 32.3　抽取整张任意高表

**定理。** 设 $K$ 是第 31 篇在封闭高度 $L$ 上的表，有

$$
\lambda\in S_0\cap C(K).
$$

取 $h=d_0$。则

$$
\boxed{V_L\models\mathsf R_{\rm high}(h).}
$$

此外 $V_h\prec V_L$，故 $V_h$ 自身满足存在这样的基数。

证明。记 $a=k_\lambda^0$，故 $a(h)=\lambda$。第一行的初等链给出 $V_\lambda\prec V_L$。如果结论在 $V_L$ 中失败，因 $h<\lambda$，可在 $V_\lambda$ 中取到同样失败的 $\theta>h+\omega$ 和 $p\in V_\theta$。因此 $\theta<\lambda$、$p\in V_\lambda$，且失败断言在 $V_L$ 中仍真。

写 $\gamma=a(\theta)$、$q=a(p)$。在 $V_L$ 中，按 $a$ 的初等性，高度 $\lambda$ 对 $\gamma,q$ 没有所求的表。以下直接构造。

对每个 $\xi<\lambda$ 取本行过渡图 $H^\xi_{s,t}$。由反射条件，$b^\xi[\lambda]\subseteq\lambda$ 且在其中无界。按 $\xi<\lambda$ 递归取最小的 $s_\xi<\lambda$，要求

* $s_\xi$ 严格大于 $\xi$ 和先前的每个 $s_\eta$；
* $b^\xi_{s_\xi}>\operatorname{rank}(p)$；
* 每个 $s_\xi\le s<t<\lambda$ 对应的 $H^\xi_{s,t}$ 都固定 $\lambda,\gamma$。

前两项由正则性及无界性可取，末项由引理可取。整个选取只对序数取最小。置

$$
j_i^\xi=H^\xi_{s_\xi,s_\xi+1+i}\restriction V_\gamma \qquad(i<\lambda).
$$

所有下标都小于 $\lambda$。这些图固定 $\lambda$ 且在 $V_\gamma$ 上初等。第零行另满足 $H^0_{s,t}a=a$（$s<t<\lambda$），故固定 $q$。其余各行保持第一行记录，固定 $\lambda$ 和 $p$，所以也固定 $q=k_\lambda^0(p)$。

若 $\eta<\xi$，第 $\xi$ 行的全高度过渡图保持第 $\eta$ 行记录，且固定 $s_\eta,\lambda,\gamma$。第 $\eta$ 行的新行作为一个集合由这三项和原记录定义，故被整体固定。这里过渡图的取值可直接在带原记录的全高度结构中定义，只须任选一个足够高的共同不动秩段来计算。第 $\xi$ 行还逐点固定 $\xi$，所以保持第 $\xi$ 行以前的联合记录。相对化到 $V_\gamma$ 就得所需语言的初等性。

三角等式给出同行吸收。第 $\xi$ 行临界点为 $b^\xi_{s_\xi}\in(\xi,\lambda)$，其跳跃为 $b^\xi_{s_\xi+1+i}$。当 $i\in S_\xi\cap\lambda$ 大于 $s_\xi$ 时，$i$ 是不可数基数，故 $s_\xi+1+i=i$。于是新行的端点集包含 $S_\xi\cap\lambda$ 的一条尾段，仍然平稳。这张表违背失败断言。证毕。

最后因 $V_h\prec V_L$，对“存在这样的基数”使用无参数初等性，便得到上述自身模型的断言。若起点是假设 $\mathsf R^+(L)$，还能在 $V_L$ 中得到平稳多个满足 $\mathsf R_{\rm high}$ 的 $h$，做法见第 31 篇末尾。

## 32.4　不需整表的特例

若只给一行 $K$ 以及 $\lambda\in S$，并有 $S\cap\lambda$ 平稳，则同样得到 $V_L$ 中以该行临界点 $h$ 为高度的任意高目标**单行**结论。单行取固定 $a(p)$ 的自图即可，因吸收已直接给出这一点，无需 $p\in V_\lambda$。

事实上加上 $V_\lambda\prec V_L$ 还能得到[固定整段像的原则 $Y$](../main/32-range.zh-CN.md)，即

$$
V_L\models Y(h),\qquad V_h\models \exists x\,Y(x).
$$

若 $V_L$ 认为有坏目标 $\theta>h+\omega$，可在 $V_\lambda$ 取到同样坏的 $\theta$，故 $\theta+\omega<\lambda$。取

$$
e=k_\lambda\restriction V_{\theta+\omega},\qquad
p_i=k_i\restriction V_{e(\theta)}\quad(i<\lambda).
$$

这里 $e(h)=\lambda$，$p_i$ 的公共临界点是 $h$。由吸收，$p_i$ 逐点固定 $e[V_\theta]$，端点集为 $S\cap\lambda$，所以在 $V_L$ 内见证 $D(h,\theta)$，矛盾。最后再用 $V_h\prec V_L$ 传递存在量化句即可。

这一论证也适用于[上引第 32 篇](../main/32-range.zh-CN.md)单份 $D(r,\tau)$ 的目标 $H$。先把其中的行限制到 $V_H$，若有一个 $\lambda\in S$ 使 $S\cap\lambda$ 平稳，就得到 $V_H\models Y(r)$。为此不需要事先假设这样的点无界。

这也精确说明额外要求的作用。只要某个单行端点处反射了原端点集，就在较低处有对任意参数的高目标解。原端点集并未因此属于任何高阶外向嵌入导出的测度。[已知禁令](../obstructions/15-one-row-projection-no.zh-CN.md)正好排除这种测度要求。
