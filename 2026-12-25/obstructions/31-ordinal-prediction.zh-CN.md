# 31　由反复出现的最小临界点导出序数预测函数

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

以下在 ZF 中假设存在 rank Berkeley，取最小的一个 $\delta$。这是必要条件。目前没有由它得到矛盾。文中固定有限个序数的方法、临界列为何共尾于 $\delta$，见[第 27 篇](27-rank-berkeley-finite-obstructions.zh-CN.md)。本篇第三节使用主线提出的应用图法。

## 一　取第一次反复的颜色

令 $D$ 为所有充分高的封闭序数。这里封闭指没有任何更低秩 $V_\xi$ 的子集能映满该序数。把 $D$ 的起点 $h$ 作为参数，选它超过 $\delta$，且超过第 27 篇中全部低反例的统一判定高度。令

$$
a_\nu=\min\{\operatorname{crit}(t):t:V_\nu\to V_\nu\text{ 初等},\
 t(h)=h,\ t(\delta)=\delta,\ \operatorname{crit}(t)<\delta\}
\quad(\nu\in D).
$$

最小者存在，因为可先在更高处取同时固定 $\nu,h,\delta$ 的图，再限制。令 $b_\nu$ 是实现该最小值的图中 $t(a_\nu)$ 的最小值。

取最小的 $c$ 使 $\{\nu\in D:a_\nu=c\}$ 是无界的序数类。若没有这样的 $c$，就可用替代公理把每一颜色的最小上界收成集合，与 $D$ 无界矛盾。对 $\beta<c$ 定义

$$
Y_\beta=\{\xi\in D:a_\xi=\beta\},\quad
P(\beta)=\operatorname{otp}(Y_\beta),\qquad
Q(\beta)=\sup_{\xi\in Y_\beta}(\xi+1).
$$

均为集合。再令

$$
S=\sup_{\beta<c}Q(\beta).
$$

对于任意充分高且 $a_\nu=c$ 的 $\nu\in D$，取实现 $a_\nu$ 的任一张 $t$。$V_\nu$ 能正确计算 $D\cap\nu$ 以及此前各 $a_\xi,b_\xi$，因为各个真值关系、初等图、检验证据都在 $\nu$ 以下。$\beta<c$ 被 $t$ 固定，故 $Y_\beta,P(\beta),Q(\beta)$ 被 $t$ 作为整体固定。于是

$$
t(P)\restriction c=P,\qquad
t(P)(c)=\operatorname{otp}\{\xi<\nu:\xi\in D,\ a_\xi=c\}.
\tag{1}
$$

第二项是 $\nu$ 在整个无界类中的顺序位置。该无界类可按序数递增枚举，故 (1) 右侧可取遍每一个充分大的序数。这里没有宣称能同时规定 $t(c)$。

## 二　支持的形状

事实上

$$
\sup_{\beta<c}P(\beta)=S,\qquad \operatorname{cf}(S)=c,
\qquad S\text{ 封闭}.
$$

令左端为 $S_0$，显然 $S_0\le S$。若 $S_0<S$，某个 $Q(\beta)$ 严格大于 $S_0$。由 (1)，$t(S_0)\ge t(P)(c)$ 可任意大，但 $Q(\beta)$ 被所有这些 $t$ 固定，矛盾。

同理 $S$ 不可能是某个 $Q(\beta)$ 或者某个有界初段 $Q\restriction\gamma$ 的上确界，因而 $S$ 是极限序数。$c$ 是正则基数。否则任一长度小于 $c$ 的共尾列经 $t$ 仍是原列，却要在 $t(c)>c$ 中共尾。若 $\operatorname{cf}(S)<c$，为每个共尾项取第一个严格超过它的 $Q(\beta)$，所用下标在 $c$ 中有界，矛盾。

给定 $\xi<S$，取 $\beta<c$ 使 $\xi<Q(\beta)$。$\Theta(V_{Q(\beta)})$ 是没有 $V_{Q(\beta)}$ 的子集满射到其上的最小序数，在足够高的 $V_\nu$ 中正确，故被任意高的上述 $t$ 固定。它必小于 $S$，否则 $t(S)$ 不能任意大。于是 $S$ 封闭。

只要 $\nu$ 前已有一个高于 $S$ 的 $c$ 色，则 $t(S)>S$，而且

$$
t^n(S)=\sup\{\xi+1:\xi<\nu,\ \xi\in D,\ a_\xi<t^n(c)\}.
$$

临界列在 $\delta$ 中共尾，所以这条严格递增的列的上确界是 $\sup_{\xi\in D\cap\nu}(\xi+1)$。它是极限序数，因此恰为 $\sup(D\cap\nu)$。$D$ 闭，无最大前项，所以上确界必等于 $\nu$。可见

$$
\operatorname{cf}(\nu)=\omega,\qquad
\text{$t$ 在 $[S,\nu)$ 上没有不动点。}
$$

## 三　应用图固定任意长的历史

按序数递增枚举全部 $c$ 色高度 $\nu_\alpha$，记 $f(\alpha)=b_{\nu_\alpha}$。令 $F(\beta)$ 为按递增的 $\xi\in Y_\beta$ 列出 $b_\xi$ 的序列，$\beta<c$。与 (1) 同理

$$
t(F)(c)=f\restriction\alpha
$$

对 $\nu=\nu_\alpha$ 及其任意上述 $t$ 均成立。取一张实现 $b_{\nu_\alpha}$ 的 $t$，于是 $t(c)=f(\alpha)$。固定某个足够高的早期 $c$ 色高度 $\mu>S+\omega$ 与实现 $a_\mu=c$ 的 $s$，对所有充分大的 $\alpha$ 有 $\mu+\omega<\nu_\alpha$。$s$ 固定每一个 $F(\beta)$，所以 $s(F)\restriction c=F$。令 $q=t(s)$。从

$$
q(t(F))\restriction t(c)=t(F)
$$

以及 $\operatorname{crit}(q)=t(c)>c$ 可知 $q$ 固定 $t(F)(c)=f\restriction\alpha$，因而也固定 $\alpha$。$q$ 是 $V_{t(\mu)}$ 上的初等自图，$t(\mu)>t(S)+\omega\ge\alpha+\omega$，且

$$
\boxed{\operatorname{crit}(q)=f(\alpha),\quad
 q(h)=h,\quad q(\delta)=\delta,\quad q(c)=c,\quad
 q(f\restriction\alpha)=f\restriction\alpha.}
$$

尤其当 $\xi<\alpha$ 被 $q$ 固定，就有 $f(\xi)<f(\alpha)$，因为 $q$ 的临界列在 $\delta$ 中共尾。于是 $f(\alpha+1)>f(\alpha)$。每个小于 $\delta$ 的目标 $\beta$ 都能用任意大的 $\alpha=\delta\cdot\gamma+\beta$ 编码，从而相应 $f(\alpha)>\beta$。

上述结论有限制。$t(\mu)<\nu_\alpha$，图 $q$ 通常不能检验在 $\nu_\alpha$ 本身的最小化。若它能从已经固定的参数中在自己的域内确定 $f(\alpha)$，将立刻矛盾。仅凭所有 $\alpha$ 的历史能被保持不能作这一步推断。

## 四　为什么仅挑反复出现的第二点还不够

令 $d$ 是使 $(a_\nu,b_\nu)=(c,d)$ 无界出现的最小第二点。若把 $P$ 改为

$$
P_z(\beta)=\operatorname{otp}\{\xi\in Y_\beta:b_\xi=z\},
$$

则 $t(P_c)(c)$ 在满足 $t(c)=d$ 的这些高度上确实可以取遍充分大的序数。但是此处 $s(P_c)\restriction c=P_{s(c)}$，未必等于 $P_c$。所以 $q$ 不一定固定这一任意大的序数。若改用 $b_\xi\ge z$，函数值随着 $z$ 非增，故 $s$ 作序数上升的性质逼出相等。代价是只得到 $t(P_{\ge c})(c)$ 计算全体 $b_\xi\ge d$ 的次数，无法保证 $b_\nu=d$ 的位置在这个新计数中仍取遍全部序数。
