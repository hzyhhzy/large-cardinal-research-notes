# 28　上图域高的序号、任意集合参数的原像与双重平稳性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [27](27-unbounded-upper-fork.md) 的假设和记号下工作。$p$ 是有限序数标记，包含 $H,\delta,b,\theta$，并保证各真图固定低码表 $\pi$。可以预先加入 [03](03-outer-reflection.md) 所需的全部 OD 常元。以下只使用 ZF。没有假定各域高能同时选出一张真图。

## 1　把上图域高编成序列

对 $y\le L$，令

$$
 D_y=\{\tau>G(y)+\omega^2:\exists(d,e,x)
      \ [\text{合格且 }a(e)=\tau,\ e(x)=y]\}.
$$

这里的合格完全按 [27 §2](27-unbounded-upper-fork.md)，特别有 $G(d(x))\le a(d)\le a(e)$。若 $y<L$，则 $D_y$ 是集合，记 $f(y)=\operatorname{otp}D_y$。$D_L$ 在全体序数中无界。用 $\tau^y_\alpha$ 表示 $D_y$ 递增枚举的第 $\alpha$ 项，从零编号。$\tau^L_\alpha$ 对每个序数 $\alpha$ 存在，因为对每个集合长度都能按序数的良序递归取下一项。

记 $m(y)$ 为 $V_{G(y)}$ 上额外固定 $y$ 的真图的最小临界点。给定 $\tau=\tau^y_\alpha$，取任一见证 $(d,e,x)$。有

$$
 \begin{gathered}
 b<x=d(x)<e(x)=y,\qquad d\restriction x=e\restriction x,\\
 \operatorname{crit}(d)=\operatorname{crit}(e)=m(x),
 \qquad e(m(x))=m(y),\\
 \boxed{e(D_x)=D_y\cap\tau,\qquad e(f(x))=\alpha.}     \tag{1}
 \end{gathered}
$$

$x,y$ 是外界不可数正则基数。下图可以限制到域高恰为 $G(x)$。

事实上，[27 §§3–6](27-unbounded-upper-fork.md) 中固定一对见证后的论证对这个 $y$ 仍成立。排除更小上像只用到新对的上图域高至少为 $G(y)>A(y)$，并不要求 $D_y$ 无界。特别 $e(G(x))=G(y)$，域高的余量给出 $e(m(x))=m(y)$。这也说明 $m(x)<m(y)$。

在 $V_\tau$ 中，$G(u)$ 对 $u\le y$ 都算得正确。整个 $D_x$ 连同其见证都已在内，因为域高加 $\omega^2$ 至多为 $A(x+1)\le A(y)$。同理，内部按 $D_y$ 公式逐个检查较低的候选高度，恰好得到外界 $D_y\cap\tau$。这里小于 $\tau$ 的极限高度 $\lambda$ 满足 $\lambda+n<\tau$ 对每个有限 $n$ 成立。集合结构 $V_\lambda$ 的满足性可用有限赋值及公式号组成的关系，关系本身和检验所需的有限次打包都有这点余量。内部也没有伪见证。由于 $D_x$ 是域内集合，沿 $e$ 转移，内部这个初段必为集合且等于 $e(D_x)$。转移其序型即得 (1)。

因此 $D_y$ 的每一个成员都是孤立于此前成员的，精确地说

$$
                     \sup(D_y\cap\tau)<\tau .
$$

一个更强的界来自 $e(A(x+1))$。它严格小于 $\tau$，并且对每个 $\lambda\in D_y\cap\tau$ 有 $\lambda+\omega^2\le e(A(x+1))$。这里只向域内转移关于每个合格对的上界断言，不把 $A(y+1)$ 当作外界有定义。

## 2　上图的域高恰是一个可数上确界

对 (1) 的每个见证均有

$$
             \tau=\sup_{n<\omega}e^n(G(x)).
             \tag{2}
$$

右边用普通复合。若该上确界 $\lambda$ 小于 $\tau$，则 $\lambda$ 被 $e$ 固定。又 $\lambda>G(y)+\omega^2$，因为 $e(G(x))=G(y)\ge G(x)+\omega^2$，再取一次像就不低于 $G(y)+\omega^2$。于是限制后的两图

$$
                  d\restriction V_{G(x)},\qquad e\restriction V_\lambda
$$

仍是合格对，故 $\lambda\in D_y\cap\tau$。但 $A(x+1)<G(y)<\lambda$，取像得 $e(A(x+1))<\lambda$，违反上一节的上界。由 (2)，$e$ 在 $[G(x),\tau)$ 没有不动点，且 $\operatorname{cf}(\tau)=\omega$。

这一步只限制了同一上像的这些最小分歧见证。任意高并没有给出可任意选取共尾性的见证。

## 3　每个 OD 对象都能有原像

固定任意有限批 OD 对象 $Q$。这里把它们编码为一个有序元组。则有任意高的 (1) 型 $y=L$ 见证满足

$$
                       Q\in\operatorname{ran}e .              \tag{3}
$$

这里的 $Q$ 完全可以在选定 $p,G,L$ 后再给定。只得原像，未断言 $e(Q)=Q$。通常还要更换 $x$。

为说明这点，取一个序数 $\sigma$ 及有限序数表 $\vec\xi$，使 $Q$ 在 $V_\sigma$ 中从 $\vec\xi$ 唯一可定义。把 $\sigma,\vec\xi$ 和任意给定的高度下界一并编码为一个序数 $\alpha$。可按最大坐标、再按字典序排列固定长度的序数元组，取当前元组的前段序型，并选择足够大的额外坐标，使 $\alpha$ 大于各个需要的高度。编码和解码是绝对的。更具体地，在 $V_{\tau^L_\alpha}$ 中，坐标和前段序型都不超过 $\alpha$，相应的前段良序及序型见证只需有限打包。

取 $\tau^L_\alpha$ 的任一见证。由 (1)，$\alpha=e(f(x))$，故整个元组和各坐标均在 $e$ 的值域中。集合结构 $V_\sigma$ 及参数的原像给出 $Q$ 的原像。也可以同时保证这个原像是 OD 对象，因为把定义所在的秩段与序数参数一起拉回了。

还有一个关于同一个 $\tau=\tau^L_\alpha$ 的限制。记 $X_\beta$ 为 $\tau^L_\beta$ 上全部见证的输入 $v$ 所成的集合，$C_\beta=\{m(v):v\in X_\beta\}$。若 $\beta<\alpha$ 且 $\beta\in\operatorname{ran}e$，则 $X_\beta,C_\beta$ 也是值域中的集合，因为 $p,L,\beta$ 均有原像，且这两个集合所需的全部见证都在 $V_\tau$ 中。因此

$$
           \min X_\beta < x,\qquad \min C_\beta < m(x).      \tag{4}
$$

前一式用 $\operatorname{ran}e\cap L=e[x]\subset x$，后一式用 $\operatorname{ran}e\cap m(L)=m(x)$。特别 $\alpha=\beta+1$ 时两列最小值都严格增加。对一般极限 $\alpha$，不能把先前全部 $\beta$ 当作自动有原像。

## 4　去掉 OD 限制，同时限制原像高度

任给序数 $\sigma$ 和任意 $z\in V_\sigma$，有任意高的 $y=L$ 见证满足

$$
       e(\bar\sigma)=\sigma,\qquad
       \bar\sigma\le f(x)<G(L),\qquad
       z\in\operatorname{ran} e .                              \tag{5}
$$

这一步借鉴 [Goldberg, *Measurable cardinals and choiceless axioms*, §2 脚注 8](https://arxiv.org/pdf/2106.05916#page=6) 把序数原像推广到任意参数的论证。这里要额外保持上图见证条件和任意高的域。

固定 $\sigma$。令 $T$ 为所有满足 (5) 中任意高要求的 $z\in V_\sigma$ 所成的集合。它是 OD 的。对每个 $z\in V_\sigma\setminus T$ 取失败的最小高度阈值，再取界，得到某个 $\rho$。也就是说，若一张见证上图的域高超过 $\rho$ 且它满足 (5) 的两个序数条件，则必有

$$
                     \operatorname{ran}e\cap V_\sigma\subseteq T .
$$

按第 3 节把 $T,\sigma$ 放进同一张域高超过 $\rho$ 的上图的值域。使所用序号 $\alpha$ 大于 $\sigma$。于是 $\bar\sigma<f(x)$，因为 $e(f(x))=\alpha$，且 $f(x)\le A(x+1)<G(L)$。设 $e(\bar T)=T$，则每个 $u\in V_{\bar\sigma}$ 都满足 $e(u)\in T$，故 $u\in\bar T$。于是 $\bar T=V_{\bar\sigma}$，也就有 $T=V_\sigma$，证明 (5)。

可以把有限批目标参数合为一项。特别地，对任意一个新给定的集合 $Q$，仍有任意高的上图把它包含在值域中。原来的 $p,G,L$ 保持不变。在 $\sigma>G(L)$ 时还必有 $\bar\sigma>G(x)$，所以一般不能再把这个原像放进下图的域中。

## 5　双重平稳性

写 $C=m(L)$。它是不可数正则基数，因为是充分高秩段自图的临界点。给定任意集合参数 $Q$，令

$$
 S_Q=\{x<L: \text{任意高处有以 }x\text{ 为输入的 }D_L
                      \text{ 见证，且 }Q\in\operatorname{ran}e\}.
$$

对 $L$ 上任意 club $D$ 和 $C$ 上任意 club $E$，均有

$$
                  \exists x\in S_Q\cap D\quad m(x)\in E .     \tag{6}
$$

事实上，在所有充分高的见证中，只要 $Q\in\operatorname{ran}e$，就有 $x\in S_Q$。否则对 $L\setminus S_Q$ 中每项取首个失败阈值再取界即可。由 (5) 同时把 $Q,D,E$ 放进一张充分高的见证上图的值域。$D$ 的原像为 $x$ 上的 club，由 $e[x]\subseteq x$ 共尾可知 $x\in D$。$E$ 的原像为 $m(x)$ 上的 club，由 $e$ 在 $m(x)$ 以下逐点固定可知 $m(x)\in E$。

若把 $b$ 预先取得足够大，则还有

$$
     \{c<C:\{x\in S_Q:m(x)=c\}\text{ 在 }L\text{ 上平稳}\}
                          \text{ 在 }C\text{ 上平稳}.         \tag{7}
$$

此处使用 [Goldberg, Theorem 2.9、Lemma 2.6 与 Theorem 3.3](https://arxiv.org/pdf/2106.05916#page=12)，取 $\delta$ 以上的一个 almost supercompact 基数作为 $b$ 的严格下界，使 $L$ 上 club 滤子对 $\delta$ 长的交封闭。若有 $C$ 上 club $E$ 避开 (7) 中的集合，则对每个 $c\in E$，相应纤维的补集都属于 $L$ 上的 club 滤子。直接用滤子的完备性把这些补集相交，再取一个包含在交集中的 club $D$，违背 (6)。这里没有为各纤维同时选取 club。

还有一个直接用途。若 $Q=t$ 是 $V_{G(L)}$ 上固定 $L$ 的真图，则

$$
                         S_t\subseteq\operatorname{Fix}(t).
$$

对 $x\in S_t$，取 $e$ 及 $\bar t$ 使 $e(\bar t)=t$。$\bar t$ 是 $V_{G(x)}$ 上固定 $x$ 的真图。用 [27 §6](27-unbounded-upper-fork.md) 就有 $t(x)=x$。对有限批这样的真图可得到共同的 $S_Q$。这说明它们有外界平稳多的正则不动点，且这些不动点上的 $m$ 值满足 (7)。

以上均没有把 $Q\in\operatorname{ran}e$ 加强为 $e(Q)=Q$。例如 (2) 已经排除在上图域内固定 $G(L)$。本稿尚未推出矛盾。
