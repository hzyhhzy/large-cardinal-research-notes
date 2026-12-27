# 35　预测函数在平稳集上的两个共尾性参数

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

以下是 ZF 中假设存在 rank Berkeley 基数后必须出现的现象。尚无矛盾。使用 [第 31 篇](31-ordinal-prediction.zh-CN.md) 的 $f:\operatorname{Ord}\to\delta$。本篇只用到以下条件。对一切充分大的 $\beta$，有某个高度 $\eta>\beta+\omega$ 和一张 $V_\eta$ 上的初等自图 $q$，满足

$$
\operatorname{crit}(q)=f(\beta),\qquad
q(\delta)=\delta,\qquad q(f\restriction\beta)=f\restriction\beta.
$$

因而 $q$ 固定 $\beta$ 和 $\operatorname{cf}\beta$。本文说取一张这样的图，只是对一个 $\beta$ 的个别选择，未选出一族同时工作的图。

## 一　两类共尾性

给定无限正则基数 $\rho$ 与 $i<\delta$，记

$$
F_i^\rho=\{\xi:\operatorname{cf}\xi=\rho,\ f(\xi)=i\},
\qquad
R_i^\rho=\{\theta:\operatorname{cf}\theta>\rho,\
       F_i^\rho\cap\theta\text{ 在 }\theta\text{ 平稳}\}.
$$

$\rho$ 是平稳集合中各点的共尾性，$\operatorname{cf}\theta$ 是承载这个平稳集的序数的共尾性。定义中允许 $\theta$ 为奇异序数。

由 [Goldberg，Theorem 2.20 及 Theorem 3.3](https://arxiv.org/pdf/2106.05916#page=11)，有任意大的正则基数 $\theta$，其中充分大的 $\theta$ 的闭无界滤子对 $\delta$ 长交封闭。故固定 $\rho$，对每个这样的 $\theta>\rho$，都有某个 $i<\delta$ 使 $\theta\in R_i^\rho$。确实，$\{\xi<\theta:\operatorname{cf}\xi=\rho\}$ 与每个闭无界集相交，只需在其中递归取一条长 $\rho$ 的连续严格递增列，再取上确界。如果每一个颜色的部分都非平稳，滤子完备性就给出矛盾。

## 二　高处的平稳性向下反射

若 $\rho<h$，$h$ 是 almost extendible，$\theta\in R_i^\rho$ 且 $\operatorname{cf}\theta\ge h$，则对每个 $\gamma<h$，

$$
\{\xi\in R_i^\rho:\xi<\theta,\ \operatorname{cf}\xi\ge\gamma\}
\quad\text{在 }\theta\text{ 中无界。} \tag{1}
$$

此步只依赖于点的共尾性相同，不需要关于 $f$ 的条件。

取充分高的初等嵌入 $j:V_\Gamma\to V_{\Gamma'}$，使 $j(h)>\theta$ 且固定 $\gamma,\rho$。可用一个小于 $h$ 的序数编码两个参数。令 $\lambda=\sup j[\theta]$，则

$$
\lambda<j(\theta),\qquad
\operatorname{cf}\lambda=\operatorname{cf}\theta.
$$

前者由 $\operatorname{cf}j(\theta)=j(\operatorname{cf}\theta)>\theta$，后者由严格递增共尾映射得到。源和目标均取足够秩余量，从而涉及集合的共尾性与平稳性均真实。

记 $A=F_i^\rho\cap\theta$。任取闭无界集 $C\subseteq\lambda$。对于极限序数 $\xi<\theta$，令 $u(\xi)=\sup j[\xi]$。这是在极限序数上连续、严格递增且共尾的映射，故 $u^{-1}[C]$ 包含 $\theta$ 中的闭无界集。这只需 $\operatorname{cf}\theta>\omega$。取 $\xi\in A\cap u^{-1}[C]$，则因 $j(\rho)=\rho$ 得 $j(\xi)=u(\xi)\in C$。于是 $j(A)\cap\lambda$ 在 $\lambda$ 中平稳。

现在任取 $z<\theta$，就有 $j(z)<\lambda<j(\theta)$。$\lambda$ 见证目标中介于这两者之间的平稳反射点具有共尾性超过 $j(\rho)$ 且至少为 $j(\gamma)$。由初等性回到源即得 (1)。这里对 $j(A)$ 的使用不依赖于 $j$ 保持 $f$ 或 $i$。

## 三　最低颜色的平稳点至多有一个

令 $x$ 是给定序数。若 $d$ 是最小的 $i<\delta$，使 $R_i^\rho$ 中有共尾性至少 $x$ 的点，并且对有关的所有 $\beta\in F_d^\rho$ 的图 $q$ 都能要求 $q(x)=x$，那么在足以使用预测图的范围，满足条件的点至多有一个。

具体地，若 $\theta_1<\theta_2$ 都满足条件，且 $\theta_2$ 足够高，取 $\beta\in F_d^\rho\cap\theta_2$ 严格大于 $\theta_1$ 与预测图所需下界。可要求 $x<\beta$。在 $V_\eta$ 中只用 $\rho,x,\delta,f\restriction\beta$ 就能读出

$$
d=\min\{i<\delta:\exists\xi<\beta\
  (\operatorname{cf}\xi\ge x,\ \xi\in R_i^\rho)\}.
$$

右侧全部判断只使用 $\beta$ 以下历史。$\rho=\operatorname{cf}\beta$ 被固定，故 $d$ 应被固定，但 $d=\operatorname{crit}(q)$，矛盾。特别是 $x=\rho$ 自动满足要求。

## 四　同时改变两个共尾性参数

取最小 $d<\delta$ 使

$$
P_d=\{\rho:\rho\text{ 是无限正则基数，且 }R_d^\rho\ne\varnothing\}
$$

为无界类。这样的颜色存在，否则由替代公理取每个 $P_i$ 的上界，再取共同上界，与第一节矛盾。由同一理由，取一个 $a$ 超过以前全部 $P_i$ 的成员，并超过预测图的起始界。

对于任意 $\rho\in P_d$ 且 $\rho>a$，有如下结论。

1. $R_d^\rho$ 恰有一个成员，记作 $\theta_\rho$。
2. 若 $\rho\le\tau$ 且 $\tau\in P_d$，则 $\theta_\rho\le\theta_\tau$。
3. 若 $h$ 是 $\rho$ 以上第一个 almost extendible，则 $\rho<\operatorname{cf}\theta_\rho<h$。
4. $F_d^\rho\subseteq\theta_\rho$。

第一条由第三节。第二条若反过来，就在 $\theta_\rho$ 内取 $\beta\in F_d^\rho$ 高于 $\theta_\tau$。此时

$$
d=\min\{i<\delta:\exists\tau'\ge\rho\ \exists\xi<\beta\
            (\xi\in R_i^{\tau'})\}.
$$

仍只用 $q$ 的固定参数，矛盾。第三条由 (1)，否则有第二个成员。第四条同样，任一 $\beta>\theta_\rho$ 且 $\beta\in F_d^\rho$ 会使第三节的最小值可读。又 $\operatorname{cf}\theta_\rho>\rho$，故 $\theta_\rho\notin F_d^\rho$。

特别地，首个出现于无界多种点共尾性的平稳颜色，只能在每种足够大的该类点共尾性上出现一次平稳高峰，此后同一共尾性的点再也不能取该颜色。它并非在一个固定点共尾性上有任意高平稳点的颜色。

## 五　固定点共尾性后，较低颜色的上界必须奇异

此节固定 $\rho$。令 $b$ 为最小的 $i$ 使 $\{\operatorname{cf}\xi:\xi\in R_i^\rho\}$ 无界。由第一节和替代公理，$b$ 存在。对 $i<b$，定义

$$
X_i=\sup\{\operatorname{cf}\xi:\xi\in R_i^\rho\},\qquad
X=\sup_{i<b}(X_i+1).
$$

则

$$
\operatorname{cf}X=b,\qquad
\sup_{i<b}\operatorname{otp}\bigl(\{X_j:j\le i\}\bigr)=b. \tag{2}
$$

这里第一式中的 $b$ 是一个不可数正则基数。事实上取任意充分高 $\beta\in F_b^\rho$，它是 $q$ 的临界点。临界点为不可数正则基数的通常证明在这里适用，因 $\delta$ 以下所有需要的图都属于 $V_\eta$。

对于任意给定的序数 $K$，可在某个 $\theta\in R_b^\rho$ 中取足够高的 $\beta\in F_b^\rho$，使

$$
X_i^\beta=\sup\{\operatorname{cf}\xi:\xi\in R_i^\rho,\ \xi<\beta\}=X_i\quad(i<b),
\qquad X_b^\beta\ge K. \tag{3}
$$

先对每个 $i<b$ 和 $X_i$ 下每个可达到的共尾性取第一个实现点，再由替代公理取共同上界。若 $X_i$ 本身能达到，也要包括这一点。为得到最后一式，令 $\theta$ 的共尾性达到某个大于 $K,\rho$ 的 almost extendible，使用 (1) 再在 $\theta$ 里取 $\beta$。

$q$ 固定各 $X_i^\beta$，$i<b$，且

$$
q\bigl(\langle X_i:i<b\rangle\bigr)=\langle X_i^\beta:i<q(b)\rangle.
$$

特别地 $q(X)>K$ 可任意大。如果 $\sup_{i<z}(X_i+1)=X$ 对某个 $z<b$ 成立，则 $q$ 固定这个较短前缀及其上确界，矛盾。因此每个真前缀都给出严格较小的上确界。$X$ 不可能有最大实现项，取长度 $<b$ 的共尾列则各项首次被超过的下标在 $b$ 中有界，亦不可能。这给出 (2)，第二式还用到 $b$ 为初始序数，任一真前缀的取值序型小于 $b$。

此处若能给出任何在上述所有充分高 $q$ 下有共同像上界的序数 $Z\ge X$，即有矛盾。尤其不能直接把 $\rho$ 当成这个 $Z$。本节也没有排除 $X$ 在越来越高的作用下跨越任意预定高度。
