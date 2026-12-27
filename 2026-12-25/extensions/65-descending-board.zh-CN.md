# 65　由外向内给谓词，由同一张图实现多处跳跃

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

下面将[第 62 篇](62-free-high-jump.zh-CN.md)的条件扩展到可变长度。各回合共享同一张最终自图。没有采用上一轮全部像必须被固定的吸收条件。

## 65.1　局面和秩

固定不可数正则 $\delta$。局面是有限非空列

$$
B=((\lambda_0,P_0),\ldots,(\lambda_m,P_m)),
\qquad
\lambda_0>\cdots>\lambda_m>\delta,
\qquad P_i\subseteq V_{\lambda_i},
$$

其中各个高度封闭。若以下要求成立则称局面合格。任给闭无界 $C\subseteq\delta$ 和序数 $\eta_i<\lambda_{i-1}$（$1\le i\le m$），有一张

$$
j:(V_{\lambda_0},\in,P_0)\longrightarrow(V_{\lambda_0},\in,P_0)
$$

初等，满足 $j(\delta)=\delta,\ \operatorname{crit}(j)\in C$。在每个内层 $1\le i\le m$，同一张图还要满足

$$
j[\lambda_i]\subseteq\lambda_i,\qquad j(\lambda_i)>\eta_i,
\qquad
j\restriction V_{\lambda_i}:(V_{\lambda_i},\in,P_i)
\longrightarrow(V_{\lambda_i},\in,P_i)\text{ 初等}.
$$

取最内高度作下降参数，定义

$$
r(B)=
\begin{cases}
0,&B\text{ 不合格},\\
\displaystyle\left(\sup_{\delta<\mu<\lambda_m,\ \mu\text{ 封闭}}
\ \min_{Q\subseteq V_\mu}r(B^\frown(\mu,Q))\right)+1,&B\text{ 合格}.
\end{cases}
$$

约定空上确界为零。最后定义

$$
r_\delta(L)=\min_{P\subseteq V_L}r(((L,P))).
$$

在一个给定最高层 $L$ 下，所需对象全是集合。递归只用替换和良基性。选择条件是能找某个更低高度接受所有下一步谓词，无须同时为所有输入选好回应。

对最内高度归纳得 $r(B)\le\lambda_m+1$。删去若干最外层，局面仍非空时，秩不减。因为原合格图限制到新最高层后仍合格，未指定的原目标界可补零。对每个允许的下一步相应删层，再用归纳假设即可。

## 65.2　与单次跳跃的关系

$r_\delta(L)>1$ 等价于 $W(\delta,L)$。从这里回到 $W$，取 $\xi<\lambda_1$，则

$$
j(P_1)\cap V_{j(\xi)}
=j(P_1\cap V_\xi)
=P_1\cap V_{j(\xi)}.
$$

最后一步由低层带谓词初等性。因 $j[\lambda_1]$ 在 $\lambda_1$ 共尾，取并得到取迹条件。

反过来，从 $W$ 先选出 $\lambda_1$，然后同时给出 $P_1$ 和带谓词结构 $(V_{\lambda_1},\in,P_1)$ 对全部低参数的真值编码。用自然数标签装进一个谓词。两者的取迹使 $j\restriction V_{\lambda_1}$ 对每个公式初等。

## 65.3　每再多一轮就得到低一级的集合模型

若 $\alpha<L$ 且 $r_\delta(L)>\alpha+1$，则有平稳多个封闭 $\lambda<L$ 满足

$$
V_\lambda\prec V_L,\qquad r_\delta(\lambda)>\alpha.
$$

给定闭无界 $E\subseteq L$，把 $E$ 装入 $P_0$。起始秩大于 $\alpha+1$，故能选出 $\lambda$，使所有 $P_1\subseteq V_\lambda$ 形成的新局面都有秩大于 $\alpha$。删去最外层得到第二项。所有新局面合格，故[第 62 篇](62-free-high-jump.zh-CN.md)的正确性证明给出第一项和 $\lambda\in E$。

下方任意 $\mu<L$ 的 $r_\delta(\mu)$ 在 $V_L$ 内计算正确。整个关系、所有允许谓词及检验初等性所用的集合均属于 $V_L$，递归唯一。因此 $V_L$ 认为有任意高的 $\mu$ 满足 $r_\delta(\mu)>\alpha$。上式取 $\lambda>\alpha$ 后，$V_\lambda$ 也这样认为。

这个模型下界使用的是外部存在的真正集合模型。尚未证明这些条件相容，不能由强度比较本身推出相容性。

## 65.4　自下标的边界

一个自然的封顶条件是

$$
r_\delta(L)=L+1.
$$

此时对任意 $\alpha<L$ 均能使用上节，不会得出 $V_L$ 中已经有某个 $\mu$ 满足 $r_\delta(\mu)=\mu+1$。得到的是每个给定阈值分别有无界多处超过它。要求最高层秩再多一步则直接违反 $r(B)\le\lambda_m+1$。

本机制不能在固定较低层后再任给较高层谓词。例如若较低层为 $\lambda$，高处输入单点集 $\{\lambda\}$ 就禁止移动它。这也是定义按严格下降顺序给层的原因。
